# crea_reporte.py
from supabase import create_client
from dotenv import load_dotenv
import os
from datetime import datetime
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.platypus import Image as RLImage
#import .env #!

#* ========== TRABAJADORES Y SU INFO ==========
load_dotenv()                            #cargar los secretos .env
SUPABASE_URL = os.getenv("SUPABASE_URL") #obtener los secretos de .env
SUPABASE_KEY = os.getenv("SUPABASE_KEY") 

def obtener_trabajadores(): #Sera el 1er parametro de generar_pdf(trabajadores, ruta_pdf)
    supabase = create_client(SUPABASE_URL, SUPABASE_KEY)
    try:
        resp = supabase.table("trabajadores").select("nombre, cargo, departamento, salario, fecha_ingreso").order("departamento").order("nombre").execute()
        return resp.data
    except Exception as e:
        print(f"   ❌ Error Supabase: {e}")
        return []


# print(obtener_trabajadores())

def calcular_antiguedad(fecha_str):  #→ '2026/04/16 10:01:09'
    try:
        fecha = datetime.strptime(fecha_str[:10], "%Y-%m-%d")
        hoy = datetime.today()
        anios = hoy.year - fecha.year - ((hoy.month, hoy.day) < (fecha.month, fecha.day) )
        meses = (hoy.month - fecha.month) % 12
        if anios == 0 : return f'{meses} meses'
        if meses == 0 : return f'{anios} anios '
        return f'{anios} anios {meses} meses'
    except:
        return 'N/D'


# print(calcular_antiguedad('2023-02-14'))

#* ========== EMPRESA Y SU INFO PARA EL MEMBRETE DEL PDF ==========
EMPRESA = {
    "nombre": "RECURSOS HUMANOS S.A.",
    "subtitulo": "Gestión de Talento Humano",
    "direccion": "Av. Principal 1234, Piso 3 | Tel: (555) 000-0000",
    "email": "rrhh@empresa.com"
}

# → Obtiene el directorio donde se encuentra el script actual (crea_reporte_dos.py).
BASE_DIR = os.path.dirname(os.path.abspath(__file__)) 

# print(BASE_DIR) #d:\cursos\Python\SECCION_002\proyecto_automatizacion

LOGO_PATH = os.path.join(BASE_DIR, "logo.png") 
BLUE_COLOR = "#1A3A5C"
BABY_BLUE_COLOR = "#D6E4F0"
GRAY_COLOR = "#F2F2F2"
ORANGE_COLOR = "#E8700A"

def generar_pdf(trabajadores, ruta_salida):
    # ruta_salida = donde se guardará el archivo PDF (ej: "reportes/reporte.pdf").
    doc = SimpleDocTemplate(
        ruta_salida,
        pagesize=letter,
        leftMargin=1.5*cm,
        rightMargin =1.5*cm)

    story = []
    styles = getSampleStyleSheet()
    titulo_stilo = ParagraphStyle(
        'titulo',
        parent=styles['Normal'],
        fontSize=14,
        textColor=colors.HexColor(BLUE_COLOR),
        alignment=1, spaceAfter=6
        )

    #* HEADER DEL PDF CON LA IMG SI EXISTE!
    if  LOGO_PATH and os.path.exists(LOGO_PATH):
        logo = RLImage(LOGO_PATH, width=2*cm, height=2*cm)
        cabecera = Table(
            [[
                #celda iqz
                logo,
                #celda derecha
                Paragraph(
                    f'<b>{EMPRESA[ "nombre"]}</b><br/>{EMPRESA[ "subtitulo"]}<br/>{EMPRESA["direccion"]}<br/>{EMPRESA["email"]}',
                    titulo_stilo
                )
            ]],
            colWidths=[
                2.5*cm,
                doc.width - 2.5*cm
            ]
        )
    else:
        cabecera = Table(
            [[
                Paragraph(
                    f'<b>{EMPRESA[ "nombre"]}</b><br/>{EMPRESA[ "subtitulo"]}<br/>{EMPRESA["direccion"]}<br/>{EMPRESA["email"]}',
                    titulo_stilo
                )
            ]],
            colWidths=[
                doc.width
            ]
        )
    
    story.append(cabecera)    
    story.append(Spacer(1, 8))    

#* CREANDO EL TITULO DEL REPORTE
    story.append(
        Paragraph(
        f' REPORTE DE TRABAJADORES - {datetime.today().strftime('%d/%m/%Y')} ',
        ParagraphStyle(
                'rep',
                parent=titulo_stilo,
                fontSize=11,
                textColor=colors.HexColor(ORANGE_COLOR),
                alignment=1, spaceAfter=6
                )
        )
    )
    story.append(Spacer(1, 10))    

#* TABLA DE LOS DATOS DE LOS TRABAJADORS
    headers = ['N°', 'Nombre', 'Cargo', 'Depto', 'Salario', 'Antigüedad']
    data = [headers] 
    total_salario = 0
    for i, w in enumerate(trabajadores, 1):
        sal = float(w.get('salario', 0))
        total_salario += sal
        data.append(
            [
                str(i),
                w.get('nombre', '-'),
                w.get('cargo', '-'),
                w.get('departamento', '-'),
                f"{sal:,.2f}",
                w.get('fecha_ingreso', '-'),
            ]
        )
    col_width = [0.7*cm, 4*cm, 3.5*cm, 3.5*cm, 2.5*cm, 2.5*cm]
    
    tabla = Table(data, colWidths=col_width, repeatCols=1)

    tabla.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.HexColor(BLUE_COLOR)),
        ("TEXTCOLOR", (0,0), (-1,0), colors.white),
        ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
        ("FONTSIZE", (0,0), (-1,0), 10),   # FontSize 10 solo a la primera fila (encabezados).
        ("FONTSIZE", (0,1), (-1,-1), 6),   # FontSize 8 al resto de las filas (desde fila 1 hasta el final).
        ("ALIGN", (0,0), (-1,0), "CENTER"),
        ("ALIGN", (4,1), (4,-1), "RIGHT"),
        ("GRID", (0,0), (-1,-1), 0.5, colors.grey),
        ("BACKGROUND", (0,1), (-1,-1), colors.HexColor(GRAY_COLOR)),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.HexColor(BABY_BLUE_COLOR), colors.HexColor(GRAY_COLOR)]),
        ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
    ]))
    
    story.append(tabla)
    story.append(Spacer(1, 10))  
    
    #TODO: resumen estadistico.
    
    doc.build(story)
    print(f'⭐ PFD Generado!! {ruta_salida}')
    
#* ========== FUNCIÓN PRINCIPAL QUE USA envio_automatico.py ==========
def crear_reporte():
    print('Iniciando la generacion del reporte!!')
    carpeta =  os.path.join(BASE_DIR, 'reportes')
    os.makedirs(carpeta, exist_ok=True)
    fecha_nombre = datetime.today().strftime('%m_%d_%Y')
    nombre_pdf = f'reporte_trabajadores_{fecha_nombre}.pdf'
    ruta_pdf = os.path.join(carpeta, nombre_pdf)
    
    trabajadores = obtener_trabajadores()
    if not trabajadores:
        print('⚠️ Sin datos que mostrar')
    
    generar_pdf(trabajadores, ruta_pdf)
    
    return ruta_pdf
    


#* Permite probar el módulo directamente
if __name__ == "__main__":
    ruta = crear_reporte()
    print(f"\n✅ Reporte listo en: {ruta}")
