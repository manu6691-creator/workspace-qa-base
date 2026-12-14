import os
from docx import Document
from docx.shared import Inches

doc = Document()
doc.add_heading('Reporte de Ejecucion - Casos de Prueba Login', 0)

doc.add_paragraph('Fecha: 2026-12-14\nAmbiente: https://the-internet.herokuapp.com/login\nHerramienta: Playwright / OpenCode QA')

doc.add_heading('Resumen de Resultados', level=1)
table = doc.add_table(rows=5, cols=2)
table.style = 'Table Grid'
hdr_cells = table.rows[0].cells
hdr_cells[0].text = 'Estado'
hdr_cells[1].text = 'Cantidad'

data = [
    ('Paso', '4'),
    ('Fallo', '0'),
    ('Bloqueado', '0'),
    ('No ejecutado', '0')
]

for i, (estado, cant) in enumerate(data):
    row_cells = table.rows[i+1].cells
    row_cells[0].text = estado
    row_cells[1].text = cant

doc.add_heading('Detalle de Casos y Evidencias', level=1)

base_dir = r'C:/Users/manu6/workspace-qa-base/trabajo'
casos = [
    {
        'id': 'TC-LOGIN-001',
        'nombre': 'login valido accede al area privada',
        'resultado': 'PASO',
        'desc': 'Ingresa credenciales validas (tomsmith / SuperSecretPassword!) y comprueba el acceso al area privada.',
        'img': os.path.join(base_dir, 'evidencia-login-valido.png')
    },
    {
        'id': 'TC-LOGIN-002',
        'nombre': 'usuario invalido muestra error',
        'resultado': 'PASO',
        'desc': 'Ingresa usuario incorrecto y verifica el mensaje de error.',
        'img': os.path.join(base_dir, 'evidencia-usuario-invalido.png')
    },
    {
        'id': 'TC-LOGIN-003',
        'nombre': 'contrasena invalida muestra error',
        'resultado': 'PASO',
        'desc': 'Ingresa contrasena incorrecta y verifica el mensaje de error.',
        'img': os.path.join(base_dir, 'evidencia-pwd-invalido.png')
    }
]

for c in casos:
    doc.add_heading(c['id'] + ' - ' + c['nombre'], level=2)
    doc.add_paragraph('Resultado: ' + c['resultado'])
    doc.add_paragraph('Descripcion: ' + c['desc'])
    if os.path.exists(c['img']):
        doc.add_paragraph('Evidencia visual:')
        doc.add_picture(c['img'], width=Inches(5.5))
    else:
        doc.add_paragraph('Evidencia: No encontrada.')

output_path = os.path.join(base_dir, 'evidencia-login.docx')
doc.save(output_path)
print('DOCX_FIXED_SUCCESSFULLY')
