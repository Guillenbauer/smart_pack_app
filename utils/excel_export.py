import pandas as pd
import io
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

def export_to_excel(df: pd.DataFrame) -> bytes:
    output = io.BytesIO()
    
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Mi_Maleta')
        worksheet = writer.sheets['Mi_Maleta']
        
        header_fill = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
        header_font = Font(name="Arial", size=11, bold=True, color="FFFFFF")
        
        for col_num in range(1, len(df.columns) + 1):
            cell = worksheet.cell(row=1, column=col_num)
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal="center", vertical="center")

        completed_font = Font(name="Arial", size=10, strike=True, color="808080")
        normal_font = Font(name="Arial", size=10, color="000000")
        thin_border = Border(
            left=Side(style='thin', color='D9D9D9'),
            right=Side(style='thin', color='D9D9D9'),
            top=Side(style='thin', color='D9D9D9'),
            bottom=Side(style='thin', color='D9D9D9')
        )
        
        for row_idx, row in enumerate(df.itertuples(), start=2):
            is_completed = getattr(row, 'Completado', False)
            current_font = completed_font if is_completed else normal_font
            
            for col_idx in range(1, len(df.columns) + 1):
                cell = worksheet.cell(row=row_idx, column=col_idx)
                cell.font = current_font
                cell.border = thin_border
                cell.alignment = Alignment(vertical="center")

        for col in worksheet.columns:
            max_len = max(len(str(cell.value or '')) for cell in col)
            col_letter = col[0].column_letter
            worksheet.column_dimensions[col_letter].width = max(max_len + 4, 12)

    return output.getvalue()