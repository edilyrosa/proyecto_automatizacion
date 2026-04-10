# ============================================
#*  SCRIPT PRINCIPAL — envio_automatico.py
#   PASO 1 → Llama a Supabase y genera el PDF #TODO: DIFERIDO reportes/reporte_trabajadores.pdf
#   PASO 2 → El PDF es enviado por correo con enviador_correo.py con EnviadorDeCorreo()
# ============================================
#? 💡pip install schedule
from enviador_correo import EnviadorDeCorreo 
#from crear_reporte   import crear_reporte #TODO: DESPUES LO CREAMOS, entonces:
#? √ Crea: reportes/reporte_trabajadores.pdf
#? √ Instala extencion para leer PDF en VSC: @id:tomoki1207.pdf → vscode-pdf
from dotenv import load_dotenv
import config
import schedule
import time
import os

# *1. Cargamos las credenciales de .env
load_dotenv()
EMAIL_REMITENTE = os.environ.get('EMAIL_REMITENTE')
EMAIL_PASSWORD = os.environ.get('EMAIL_PASSWORD')

if not EMAIL_REMITENTE or not EMAIL_PASSWORD:
    print('❌ Faltan las variables de entorno EMAIL_REMITENTE y EMAIL_PASSWORD')
    exit()

enviador = EnviadorDeCorreo(EMAIL_REMITENTE, EMAIL_PASSWORD)
#TODO: enviador.enviar(destinatario, asunto, cuerpo, ruta_pdf)

#* TAREA PRINCIPAL
def tarea_principal():
    print(f'📅 Ejecutando tarea programada con Frecuencia: {config.FRECUENCIA} del Envío del reporte')
    print(f'a las: {config.HORA_ENVIO}')
    # print(f'Paso # 1: Generar el PDF con los datos de Supabase')
    print(f'Paso # 1: Obteniendo el PDF en: reportes/reporte_trabajadores.pdf')
    ruta_pdf = 'reportes/reporte_trabajadores.pdf'
    
    
    for destinatario in config.DESTINATARIOS:
        enviador.enviar(
            destinatario = destinatario, 
            asunto = config.ASUNTO, 
            cuerpo = config.CUERPO, 
            ruta_pdf = ruta_pdf)
        
    print('⭐✅ Ciclo de envío completado.')
    
#TODO: PROGRAMACION DEL ENVIO CON LA LIB schedule

#* EJE INMEDIATA
if config.EJECUTAR_AL_INICIAR:
    print('🚀 Ejecutando INMEDIATAMENTE tarea al iniciar la aplicación...')
    tarea_principal()