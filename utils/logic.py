import pandas as pd
import math
from typing import List

def generate_packing_list(
    dias: int,
    estacion: str,
    tipos_viaje: List[str],
    perfil: str,
    transporte: str,
    lavadora: bool
) -> pd.DataFrame:
    dias_efectivos = min(dias, 7) if lavadora else dias
    items = []

    def add(categoria: str, articulo: str, cantidad: int, unidad: str = "ud"):
        # Evita duplicados asignando la cantidad máxima encontrada
        for item in items:
            if item["Categoría"] == categoria and item["Artículo"] == articulo:
                item["Cantidad"] = max(item["Cantidad"], int(cantidad))
                return
        items.append({
            "Completado": False,
            "Categoría": categoria,
            "Artículo": articulo,
            "Cantidad": int(cantidad),
            "Unidad": unidad
        })

    # ==================== 1. DOCUMENTACIÓN ====================
    add("📄 Documentación", "DNI / Pasaporte (en regla)", 1)
    add("📄 Documentación", "Fotocopia física o digital del DNI/Pasaporte", 1)
    add("📄 Documentación", "Tarjeta de crédito / Débito principal", 1)
    add("📄 Documentación", "Tarjeta de crédito / Débito secundaria (de respaldo)", 1)
    add("📄 Documentación", "Efectivo en moneda local / Divisa", 1, "pack")
    add("📄 Documentación", "Carnet de conducir", 1)
    add("📄 Documentación", "Billetes de avión / tren / autobús", 1, "pack")
    add("📄 Documentación", "Poliza / Tarjeta del Seguro de viaje", 1)
    add("📄 Documentación", "Vouchers / Confirmaciones de Reserva de Hoteles", 1, "pack")
    add("📄 Documentación", "Vouchers de excursiones y actividades", 1, "pack")
    add("📄 Documentación", "Vouchers de traslados / alquiler de coche", 1, "pack")
    add("📄 Documentación", "Etiquetas identificativas para maletas", 2)
    add("📄 Documentación", "Tarjeta Sanitaria Europea / Seguro Médico", 1)

    if "Negocio" in tipos_viaje:
        add("📄 Documentación", "Tarjetas de visita impresas", 20)
    if "Crucero" in tipos_viaje:
        add("📄 Documentación", "Tarjeta / Chek-in de embarque del Crucero", 1, "pack")
        add("📄 Documentación", "Etiquetas de equipaje específicas de la naviera", 2)

    # ==================== 2. ROPA Y CALZADO ====================
    margen_extra = dias_efectivos // 3
    add("👔 Ropa", "Ropa interior / Braguitas / Calzoncillos", dias_efectivos + margen_extra)
    add("👔 Ropa", "Calcetines deportivos / diarios", dias_efectivos + margen_extra)
    add("👔 Ropa", "Pijama de verano / ligero", max(1, math.ceil(dias / 7)))
    add("👔 Ropa", "Pijama de invierno / abrigo", max(1, math.ceil(dias / 7)))
    add("👔 Ropa", "Zapatillas de deporte / Calzado cómodo para caminar", 1, "par")
    add("👔 Ropa", "Sandalias / Calzado casual de día", 1, "par")

    if estacion in ["Verano", "Primavera"]:
        add("👔 Ropa", "Camisetas de manga corta", math.ceil(dias_efectivos * 1.2))
        add("👔 Ropa", "Tops / Tirantes", math.ceil(dias_efectivos * 0.8))
        add("👔 Ropa", "Pantalones cortos / Shorts", math.ceil(dias_efectivos / 2))
        add("👔 Ropa", "Faldas / Vestidos de diario", math.ceil(dias_efectivos / 3))
        add("👔 Ropa", "Chaqueta fina de entretiempo / Cárdegan", 1)
    else:
        add("👔 Ropa", "Camisetas de manga larga", dias_efectivos)
        add("👔 Ropa", "Jerséis / Sudaderas", math.ceil(dias_efectivos / 3))
        add("👔 Ropa", "Pantalones largos / Jeans", math.ceil(dias_efectivos / 2))
        add("👔 Ropa", "Abrigo / Chaquetón de invierno", 1)
        add("👔 Ropa", "Bufanda / Cuello térmico", 1)
        add("👔 Ropa", "Guantes de invierno", 1, "par")

    if "Playa" in tipos_viaje or "Crucero" in tipos_viaje:
        add("👔 Ropa", "Bañadores / Bikinis", 3)
        add("👔 Ropa", "Chanclas de playa / piscina", 1, "par")
        add("👔 Ropa", "Ropa ligera de playa / Pareo / Túnica", 2)
        add("👔 Ropa", "Sombrero / Gorra para el sol", 1)

    if "Senderismo" in tipos_viaje:
        add("👔 Ropa", "Pantalones técnicos de montaña", 2)
        add("👔 Ropa", "Camisetas técnicas transpirables", dias_efectivos)
        add("👔 Ropa", "Botas / Calzado de trekking", 1, "par")
        add("👔 Ropa", "Calcetines anti-ampollas de montaña", 3, "par")
        add("👔 Ropa", "Chubasquero / CORTAVIENTOS impermeable", 1)

    if "Crucero" in tipos_viaje or "Negocio" in tipos_viaje:
        add("👔 Ropa", "Vestido de gala / Traje de noche", 2)
        add("👔 Ropa", "Camisas de vestir / Blusas elegantes", 3)
        add("👔 Ropa", "Pantalones de vestir / Chinos", 2)
        add("👔 Ropa", "Calzado elegante / Tacones / Zapatos de vestir", 1, "par")
        add("👔 Ropa", "Cinturón de vestir", 1)

    # ==================== 3. NECESER Y CUIDADO PERSONAL ====================
    add("🪥 Neceser", "Cepillo de dientes", 1)
    add("🪥 Neceser", "Pasta de dientes", 1)
    add("🪥 Neceser", "Hilo dental", 1)
    add("🪥 Neceser", "Gel de baño", 1)
    add("🪥 Neceser", "Champú", 1)
    add("🪥 Neceser", "Acondicionador / Mascarilla capilar", 1)
    add("🪥 Neceser", "Desodorante", 1)
    add("🪥 Neceser", "Peine / Cepillo de pelo", 1)
    add("🪥 Neceser", "Gomina / Cera / Laca de pelo", 1)
    add("🪥 Neceser", "Cortauñas / Lima de uñas", 1)
    add("🪥 Neceser", "Pinzas de depilar", 1)
    add("🪥 Neceser", "Crema hidratante facial / corporal", 1)
    add("🪥 Neceser", "Cacao de labios / Protector labial", 1)
    add("🪥 Neceser", "Bastoncillos para los oídos", 1, "pack")
    add("🪥 Neceser", "Perfume / Colonia (formato viaje)", 1)

    if perfil in ["Mujer", "Niña"]:
        add("🪥 Neceser", "Productos de higiene femenina (compresas/tampones)", 1, "pack")
        add("🪥 Neceser", "Gomas de pelo / Horquillas", 1, "pack")
        add("🪥 Neceser", "Kit de maquillaje y desmaquillante", 1, "pack")
    elif perfil == "Hombre":
        add("🪥 Neceser", "Maquinilla de afeitar", 1)
        add("🪥 Neceser", "Espuma / Gel de afeitado", 1)
        add("🪥 Neceser", "Aftershave / Loción", 1)

    # ==================== 4. BOTIQUÍN ====================
    add("🩹 Botiquín", "Analgésicos (Paracetamol / Ibuprofeno)", 1, "caja")
    add("🩹 Botiquín", "Fortasec / Antidiarreico", 1, "caja")
    add("🩹 Botiquín", "Suero oral en sobres (rehidratación)", 1, "caja")
    add("🩹 Botiquín", "Protector de estómago (Omeprazol)", 1, "caja")
    add("🩹 Botiquín", "Tiritas de varios tamaños", 1, "caja")
    add("🩹 Botiquín", "Compeed / Tiritas para ampollas", 1, "caja")
    add("🩹 Botiquín", "Antiséptico / Betadine / Cristalmina", 1)
    add("🩹 Botiquín", "Termómetro digital", 1)
    add("🩹 Botiquín", "Antihistamínico / Pastillas para la alergia", 1, "caja")
    add("🩹 Botiquín", "Medicación personal de uso diario", 1, "pack")

    if "Senderismo" in tipos_viaje or "Playa" in tipos_viaje or "Crucero" in tipos_viaje:
        add("🩹 Botiquín", "Crema de protección solar alta", 1)
        add("🩹 Botiquín", "Aftersun / Gel de Aloe Vera", 1)
        add("🩹 Botiquín", "Repelente de insectos", 1)
        add("🩹 Botiquín", "Crema para picaduras / Antiinflamatoria topical", 1)

    if "Crucero" in tipos_viaje:
        add("🩹 Botiquín", "Biodramina / Pastillas para el mareo", 1, "caja")
        add("🩹 Botiquín", "Pulseras de acupresión antimareo", 1, "par")

    # ==================== 5. TECNOLOGÍA (DESAGRUPADA) ====================
    add("🔌 Tecnología", "Teléfono móvil", 1)
    add("🔌 Tecnología", "Cargador del teléfono móvil", 1)
    add("🔌 Tecnología", "Batería externa (Powerbank)", 1)
    add("🔌 Tecnología", "Cable USB adicional de repuesto", 1)
    add("🔌 Tecnología", "Auriculares principales", 1)
    add("🔌 Tecnología", "Adaptador de enchufe internacional", 1)
    add("🔌 Tecnología", "Regleta / Múltiple USB de varios puertos", 1)
    add("🔌 Tecnología", "Cámara de fotos réflex / EVIL", 1)
    add("🔌 Tecnología", "Objetivo / Lente adicional para cámara", 1)
    add("🔌 Tecnología", "Cargador y batería extra de la cámara", 1)
    add("🔌 Tecnología", "Tarjetas de memoria SD / MicroSD de repuesto", 2)

    if "Playa" in tipos_viaje or "Crucero" in tipos_viaje or "Senderismo" in tipos_viaje:
        add("🔌 Tecnología", "Cámara acuática / Go-Pro", 1)
        add("🔌 Tecnología", "Cargador y accesorios de cámara acuática", 1, "pack")
        add("🔌 Tecnología", "Funda acuática estanca para el móvil", 1)

    if "Negocio" in tipos_viaje:
        add("🔌 Tecnología", "Ordenador portátil", 1)
        add("🔌 Tecnología", "Cargador del ordenador portátil", 1)
        add("🔌 Tecnología", "Ratón portátil y alfombrilla", 1)

    # ==================== 6. ACCESORIOS ÚTILES Y CRUCERO ====================
    add("🧰 Accesorios útiles", "Gafas de sol con funda", 1)
    add("🧰 Accesorios útiles", "Gafas graduadas de repuesto / Lentillas y líquido", 1, "pack")
    add("🧰 Accesorios útiles", "Paraguas plegable / Plegable pequeño", 1)
    add("🧰 Accesorios útiles", "Almohada / Cojín de viaje para el cuello", 1)
    add("🧰 Accesorios útiles", "Antifaz y tapones para los oídos", 1, "pack")
    add("🧰 Accesorios útiles", "Bolsa para la ropa sucia", 2)
    add("🧰 Accesorios útiles", "Bolsas de compresión / Organizadores de maleta", 1, "pack")
    add("🧰 Accesorios útiles", "Mochila ligera / Bolso de mano para el día a día", 1)

    if "Crucero" in tipos_viaje:
        add("🧰 Accesorios útiles", "Lanyard / Cuelgatarjetas para la tarjeta del camarote", 1)
        add("🧰 Accesorios útiles", "Pinzas / Gomas para sujetar la toalla a la hamaca", 4)
        add("🧰 Accesorios útiles", "Mochila / Bolsa impermeable para excursiones", 1)
        add("🧰 Accesorios útiles", "Luz de noche pequeña / linterna para el camarote", 1)
        add("🧰 Accesorios útiles", "Imanes potentes para colgar papeles en la pared del camarote", 4)

    return pd.DataFrame(items)