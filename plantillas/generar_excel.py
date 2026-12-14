import os
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

def crear_excel_casos(output_path):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Casos de Prueba"

    # Estilos
    font_title = Font(name="Calibri", size=14, bold=True, color="FFFFFF")
    font_header = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
    font_body = Font(name="Calibri", size=10)
    
    fill_title = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
    fill_header = PatternFill(start_color="2F5597", end_color="2F5597", fill_type="solid")
    
    border_thin = Border(
        left=Side(style='thin', color='D9D9D9'),
        right=Side(style='thin', color='D9D9D9'),
        top=Side(style='thin', color='D9D9D9'),
        bottom=Side(style='thin', color='D9D9D9')
    )

    ws.merge_cells('A1:G1')
    title_cell = ws['A1']
    title_cell.value = "Matriz de Casos de Prueba - Módulo Login"
    title_cell.font = font_title
    title_cell.fill = fill_title
    title_cell.alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[1].height = 30

    headers = [
        "ID Caso", 
        "Título / Funcionalidad", 
        "Precondiciones", 
        "Paso a Paso (Acciones)", 
        "Resultado Esperado", 
        "Estado Ejecución", 
        "Observaciones / Evidencia"
    ]

    ws.append([]) # Fila 2 en blanco
    ws.append(headers) # Fila 3 cabecera
    ws.row_dimensions[3].height = 24

    for col_num in range(1, 8):
        cell = ws.cell(row=3, column=col_num)
        cell.font = font_header
        cell.fill = fill_header
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = border_thin

    casos = [
        (
            "TC-LOGIN-001",
            "Login válido accede al área privada",
            "1. Navegador abierto\n2. Usuario registrado en el sistema",
            "1. Ir a https://the-internet.herokuapp.com/login\n2. Ingresar 'tomsmith' en el campo Usuario\n3. Ingresar 'SuperSecretPassword!' en el campo Contraseña\n4. Hacer clic en el botón Login",
            "El sistema autentica correctamente, redirige al área privada y muestra el banner con el texto 'You logged into a secure area!'",
            "PASÓ",
            "Evidencia: evidencia-login-valido.png"
        ),
        (
            "TC-LOGIN-002",
            "Usuario inválido muestra error",
            "1. Navegador abierto",
            "1. Ir a https://the-internet.herokuapp.com/login\n2. Ingresar 'usuario_invalido' en el campo Usuario\n3. Ingresar 'SuperSecretPassword!' en el campo Contraseña\n4. Hacer clic en el botón Login",
            "El sistema deniega el acceso y muestra el mensaje de error 'Your username is invalid!'",
            "PASÓ",
            "Evidencia: evidencia-usuario-invalido.png"
        ),
        (
            "TC-LOGIN-003",
            "Contraseña inválida muestra error",
            "1. Navegador abierto",
            "1. Ir a https://the-internet.herokuapp.com/login\n2. Ingresar 'tomsmith' en el campo Usuario\n3. Ingresar 'PasswordInvalido' en el campo Contraseña\n4. Hacer clic en el botón Login",
            "El sistema deniega el acceso y muestra el mensaje de error 'Your password is invalid!'",
            "PASÓ",
            "Evidencia: evidencia-pwd-invalido.png"
        )
    ]

    for row_idx, caso in enumerate(casos, start=4):
        ws.append(list(caso))
        ws.row_dimensions[row_idx].height = 65
        for col_num in range(1, 8):
            cell = ws.cell(row=row_idx, column=col_num)
            cell.font = font_body
            cell.border = border_thin
            cell.alignment = Alignment(horizontal="left", vertical="top", wrap_text=True)
            if col_num in [1, 6]:
                cell.alignment = Alignment(horizontal="center", vertical="top", wrap_text=True)

    # Ajustar anchos de columnas
    column_widths = {'A': 16, 'B': 30, 'C': 25, 'D': 45, 'E': 35, 'E': 35, 'F': 16, 'G': 30}
    for col, width in column_widths.items():
        ws.column_dimensions[col].width = width

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    wb.save(output_path)
    print(f"Excel generado exitosamente en: {output_path}")

if __name__ == '__main__':
    crear_excel_casos("C:/Users/manu6/workspace-qa-base/trabajo/casos-prueba-login.xlsx")
