import streamlit as st
import pandas as pd
from utils.db import init_db, save_list, load_list
from utils.logic import generate_packing_list
from utils.excel_export import export_to_excel

# Configuración Responsive
st.set_page_config(page_title="SmartPacker", page_icon="🧳", layout="centered", initial_sidebar_state="collapsed")

# Estilos CSS específicos para pantallas móviles
st.markdown("""
    <style>
    /* Ocultar menú lateral nativo */
    [data-testid="stSidebar"] { display: none; }
    
    /* Botones más grandes para pulsar con el dedo en móvil */
    .stButton>button {
        width: 100%;
        height: 3em;
        font-size: 16px !important;
        font-weight: bold;
        border-radius: 10px;
    }
    
    /* Adaptación del tamaño de letra general */
    html, body, [class*="css"] {
        font-size: 16px;
    }
    </style>
""", unsafe_allow_html=True)

init_db()

if "list_id" not in st.session_state:
    st.session_state.list_id = "maleta_principal"
if "df_packing" not in st.session_state:
    st.session_state.df_packing = load_list(st.session_state.list_id)
if "validated" not in st.session_state:
    st.session_state.validated = False

st.title("🧳 SmartPacker")

# Pestañas principales
tab_config, tab_edit, tab_checklist = st.tabs([
    "1. 📝 Configuración", 
    "2. ✏️ Ajustar Lista", 
    "3. ✅ Lista Definitiva"
])

# --- PESTAÑA 1: CONFIGURACIÓN Y PARÁMETROS ---
with tab_config:
    with st.form("form_equipaje"):
        st.subheader("1. Información del Viaje")
        
        dias = st.number_input("Número de Días", min_value=1, max_value=60, value=7)
        estacion = st.selectbox("Estación en destino", ["Verano", "Primavera", "Invierno", "Otoño"])
        
        # Selección múltiple para tipo de viaje
        tipos_viaje = st.multiselect(
            "Tipo de viaje (Puedes elegir varios)",
            ["Playa", "Crucero", "Senderismo", "Ocio/Ciudad", "Negocio"],
            default=["Ocio/Ciudad"]
        )
        
        perfil = st.selectbox("Perfil del viajero", ["Hombre", "Mujer", "Niño/a"])
        transporte = st.selectbox("Medio de Transporte", ["Avión", "Coche", "Tren", "Autobús", "Barco/Crucero"])
        lavadora = st.checkbox("¿Dispones de lavadora en el destino?", value=False)
            
        btn_gen = st.form_submit_button("🔄 Generar Mi Lista")
        
        if btn_gen:
            if not tipos_viaje:
                st.error("Por favor, selecciona al menos un tipo de viaje.")
            else:
                new_df = generate_packing_list(dias, estacion, tipos_viaje, perfil, transporte, lavadora)
                st.session_state.df_packing = new_df
                st.session_state.validated = False
                save_list(st.session_state.list_id, new_df)
                st.success("🎉 ¡Lista generada! Pasa a la pestaña '2. Ajustar Lista' o '3. Lista Definitiva'.")

# --- PESTAÑA 2: EDICIÓN EN TABLA ---
with tab_edit:
    if st.session_state.df_packing is not None:
        st.subheader("Personaliza tu Equipaje")
        st.caption("Añade, elimina o ajusta cantidades antes de hacer la maleta.")

        edited_df = st.data_editor(
            st.session_state.df_packing,
            num_rows="dynamic",
            use_container_width=True,
            column_config={
                "Completado": st.column_config.CheckboxColumn("Tachado", default=False),
                "Categoría": st.column_config.SelectboxColumn("Categoría", options=[
                    "👔 Ropa", "🪥 Neceser", "📄 Documentación", "🩹 Botiquín", "🔌 Tecnología", "🧰 Accesorios útiles"
                ]),
                "Cantidad": st.column_config.NumberColumn("Cantidad", min_value=1, step=1)
            },
            key="editor_tabla"
        )
        
        if not edited_df.equals(st.session_state.df_packing):
            st.session_state.df_packing = edited_df
            save_list(st.session_state.list_id, edited_df)

        st.write("---")
        if st.button("🔒 Validar y Pasar a Lista Definitiva", type="primary"):
            st.session_state.validated = True
            st.success("✅ Lista validada. Dirígete a la pestaña '3. Lista Definitiva'.")
    else:
        st.info("👈 Primero configura tu viaje en la pestaña '1. Configuración'.")

# --- PESTAÑA 3: LISTA DEFINITIVA ---
with tab_checklist:
    if st.session_state.df_packing is not None:
        st.subheader("📋 Lista Definitiva de Equipaje")
        
        df = st.session_state.df_packing.copy()
        
        # Comprobar el progreso total
        total_items = len(df)
        completed_items = int(df["Completado"].sum()) if total_items > 0 else 0
        
        # SI TODOS LOS ELEMENTOS ESTÁN MARCADOS
        if total_items > 0 and completed_items == total_items:
            st.balloons()  # Efecto visual de confeti/globos
            st.success("🎉 **¡¡¡TU MALETA YA ESTÁ LISTA!!!** 🥳✈️🧳\n\n¡No te olvidas de nada, buen viaje!")
            st.write("---")
        else:
            # Mostrar barra de progreso dinámica
            progreso = completed_items / total_items if total_items > 0 else 0
            st.progress(progreso, text=f"Progreso: {completed_items} de {total_items} objetos en la maleta")
            st.write("")

        # Botón para descargar Excel
        excel_data = export_to_excel(df)
        st.download_button(
            label="📥 Descargar Lista en Excel (.xlsx)",
            data=excel_data,
            file_name="Mi_Maleta_SmartPacker.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True
        )
        
        st.write("---")
        
        updated = False
        
        # Agrupar por categorías con emoticonos
        for cat, group in df.groupby("Categoría"):
            st.markdown(f"### {cat}")
            for idx in group.index:
                val = bool(df.loc[idx, "Completado"])
                item_name = f"{df.loc[idx, 'Artículo']} **(x{df.loc[idx, 'Cantidad']} {df.loc[idx, 'Unidad']})**"
                label = f"~~{item_name}~~" if val else item_name
                
                # Checkbox táctil grande
                new_val = st.checkbox(label, value=val, key=f"check_def_{idx}")
                if new_val != val:
                    df.loc[idx, "Completado"] = new_val
                    updated = True
            st.write("")
        
        if updated:
            st.session_state.df_packing = df
            save_list(st.session_state.list_id, df)
            st.rerun()
            
    else:
        st.info("👈 Aún no has creado tu lista. Rellena los datos en la pestaña '1. Configuración'.")