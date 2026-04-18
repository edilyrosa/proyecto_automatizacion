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


#* ========== TRABAJADOR Y SU INFO ==========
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

def calcular_antiguedad(fecha_str):  # Valor calculado en la tabla, a partir de la fecha de ingreso, 
    # por ejemplo: "2 años 3 meses" o "5 meses" o "1 año"
    #& data.append([w.get("nombre","-"), w.get("cargo","-")... calcular_antiguedad(w.get("fecha_ingreso",""))])
    try:
        # Convierte la fecha (str) en un objeto datetime, con los primeros 10 charts (YYYY-MM-DD).
        fecha = datetime.strptime(fecha_str[:10], "%Y-%m-%d")
        #💡 https://docs.python.org/3/library/datetime.html#strftime-and-strptime-format-codes
        hoy = datetime.today()
        años = hoy.year - fecha.year - ((hoy.month, hoy.day) < (fecha.month, fecha.day))
        # 2026-04-11 y 2020-06-11 = 5 años y 10 meses → 
        # True = 1, el aniversario de este año aún NO ocurrió, debe restar 1 año al cálculo.
        
        #cuantos meses han pasado desde el último aniversario, usando módulo para ajustar a 0-11.
        meses = (hoy.month - fecha.month) % 12 
        if años == 0: return f"{meses} mes(es)"
        if meses == 0: return f"{años} año(s)"
        return f"{años} año(s) {meses} mes(es)"
    except:
        return "N/D"


#* ========== EMPRESA Y SU INFO PARA EL MEMBRETE DEL PDF ==========
EMPRESA = {
    "nombre": "RECURSOS HUMANOS S.A.",
    "subtitulo": "Gestión de Talento Humano",
    "direccion": "Av. Principal 1234, Piso 3 | Tel: (555) 000-0000",
    "email": "rrhh@empresa.com"
}

# → Obtiene el directorio donde se encuentra el script actual (crea_reporte_dos.py).
BASE_DIR = os.path.dirname(os.path.abspath(__file__)) 

LOGO_PATH = os.path.join(BASE_DIR, "logo.png") 
BLUE_COLOR = "#1A3A5C"
BABY_BLUE_COLOR = "#D6E4F0"
GRAY_COLOR = "#F2F2F2"
ORANGE_COLOR = "#E8700A"

def generar_pdf(trabajadores, ruta_salida):
    # ruta_salida = donde se guardará el archivo PDF (ej: "reportes/reporte.pdf").
    
    # doc = representa el documento PDF, a este le agregaremos los elementos que lo comforman con story
    #? doc → construir el PDF a partir de una lista de elementos (story) con doc.build(story)
    doc = SimpleDocTemplate(
                        ruta_salida, 
                        pagesize=letter, 
                        leftMargin=1.5*cm, 
                        rightMargin=1.5*cm) 
    #por default topMargin, bottomMargin
    story = []
    styles = getSampleStyleSheet() 
    # Devuelve objeto StyleSheet1 conteniendo una colección de estilos predefinidos. 
    # incluyen: "Normal", "Title", "Heading1", "Heading2", "BodyText", etc.
    titulo_estilo = ParagraphStyle(
                        "titulo",
                        parent=styles["Normal"], 
                        fontSize=14, 
                        textColor=colors.HexColor(BLUE_COLOR), 
                        alignment=1, spaceAfter=6
                        )
    
    # Crea un nuevo estilo de párrafo con nombre "titulo"
    # parent=styles["Normal"] → Hereda todas las propiedades del estilo "Normal" (fuente, interlineado, etc.). 
    # Luego se sobrescriben las que se indiquen.
    
    #? CABECERA MEMBRETE DEL PDF con logo (si existe)
    # Tabla - cabecera del PDF, con dos columnas:
        # Columna izquierda: un logo.
        # Columna derecha: información de la empresa (nombre, subtítulo, dirección, email) formateada como texto con estilos.
    if LOGO_PATH and os.path.exists(LOGO_PATH):
        logo = RLImage(LOGO_PATH, width=3*cm, height=3*cm)
        cabecera = Table( #recibe una lista de filas. Aquí hay una sola fila ([[celda0, celda1]]).
            [[
                # celda izquierda
                logo, 
                # celda derecha
                Paragraph(f"<b>{EMPRESA['nombre']}</b><br/>{EMPRESA['subtitulo']}<br/>{EMPRESA['direccion']}<br/>{EMPRESA['email']}", 
                titulo_estilo)
            ]], 
            colWidths=[
                2.5*cm, #2.5cm para el logo, y el resto para la info de la empresa.
                doc.width-2.5*cm #doc.width es el ancho total, le restamos el ancho de 1er columna, ocuparando el resto.
            ]  
        
        )
    else:
        cabecera = Table(
            [[
            Paragraph(f"<b>{EMPRESA['nombre']}</b><br/>{EMPRESA['subtitulo']}<br/>{EMPRESA['direccion']}<br/>{EMPRESA['email']}", 
            titulo_estilo)
            ]], 
            colWidths=[doc.width]
        )
    story.append(cabecera)
    story.append(Spacer(1, 8)) # agregar un espacio vertical dentro del flujo del documento PDF. 

    #* Título del reporte
    story.append(
        Paragraph(f"REPORTE DE TRABAJADORES - {datetime.today().strftime('%d/%m/%Y')}", 
        ParagraphStyle(
            "rep", 
            parent=titulo_estilo, 
            fontSize=11, 
            textColor=colors.HexColor(ORANGE_COLOR),
            alignment=1, spaceAfter=6
            )
        )
    )
    story.append(Spacer(1, 10))  # agregar un espacio vertical dentro del flujo del documento PDF. 

    #* Tabla de datos
    headers = ["N°", "Nombre", "Cargo", "Depto", "Salario", "Antigüedad"]
    data = [headers]
    total_salario = 0
    for i, w in enumerate(trabajadores, 1):
        sal = float(w.get("salario", 0))
        total_salario += sal
        data.append(
            [
                str(i), w.get("nombre","-"), 
                w.get("cargo","-"), 
                w.get("departamento","-"), 
                f"${sal:,.2f}", 
                (w.get("fecha_ingreso",""))
            ]
        )

    col_widths = [0.7*cm, 4*cm, 3.5*cm, 3.5*cm, 2.5*cm, 2.5*cm]
    
    tabla = Table(data, colWidths=col_widths, repeatRows=1)
    #? colWidths
    # Define el ancho de cada columna. Debe tener "col_widths", la misma longitud que el número de columnas de data.
    #? repeatRows
    # Indica cuántas filas desde el inicio se repetirán como cabecera 
    # en cada página cuando la tabla ocupe más de una página. 
    # repeatRows=1 significa que la primera fila se repetirá en todas las páginas donde aparezca la tabla.
    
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

    #* Resumen estadístico para la tabla inferior sencilla.
    promedio = total_salario / len(trabajadores) if trabajadores else 0
    deptos = len(set(w.get("departamento","") for w in trabajadores))
    resumen = [
        ["Total trabajadores:", len(trabajadores), "Total nómina:", f"${total_salario:,.2f}"],
        ["Departamentos:", deptos, "Salario promedio:", f"${promedio:,.2f}"],
        ["Generado:", datetime.today().strftime("%d/%m/%Y %H:%M"), "", ""]
    ]
    res_tab = Table(resumen, colWidths=[3.5*cm, 4*cm, 3.5*cm, 4*cm])
    res_tab.setStyle(TableStyle([
        ("FONTNAME", (0,0), (0,-1), "Helvetica-Bold"),
        ("FONTNAME", (2,0), (2,-1), "Helvetica-Bold"),
        ("GRID", (0,0), (-1,-1), 0.5, colors.lightgrey),
    ]))
    story.append(res_tab)

    #* ----------------FINALMENTE CONSTRUIMOS EL PDF DOCU
    doc.build(story) #*⭐⭐⭐
    print(f"   ✅ PDF generado: {ruta_salida}")

#* ========== FUNCIÓN PRINCIPAL QUE USA envio_automatico.py ==========
def crear_reporte():
    print("\n📄 Iniciando generación del reporte PDF...")
    carpeta = os.path.join(BASE_DIR, "reportes")
    os.makedirs(carpeta, exist_ok=True)
    fecha_nombre = datetime.today().strftime("%m_%d_%Y")
    nombre_pdf = f"reporte_trabajadores_{fecha_nombre}.pdf"
    ruta_pdf = os.path.join(carpeta, nombre_pdf)

    trabajadores = obtener_trabajadores()
    if not trabajadores:
        print("   ⚠️ Sin datos. Se generará PDF vacío como respaldo.")

    generar_pdf(trabajadores, ruta_pdf)
    return ruta_pdf


#* Permite probar el módulo directamente
if __name__ == "__main__":
    ruta = crear_reporte()
    print(f"\n✅ Reporte listo en: {ruta}")
