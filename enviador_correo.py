# ============================================
#*  AUTOMATIZACIÓN: Clase que desarrolla el protocolo de Envío del correo
# ============================================
# 💡 NO requieren instalación con pip, pertenecen a la biblioteca estándar de Python.
import smtplib                                    # Para conectarse al servidor de correo
from email.mime.multipart import MIMEMultipart    # Estructura del correo, el sobre
from email.mime.text import MIMEText              # Cuerpo del correo, que es texto plano (Str)
from email.mime.base import MIMEBase              # Base para adjuntos
from email import encoders                        # Codificar el PDF
import os                                         # Para leer variables de entorno

#* Clase para enviar correos con PDF adjunto. Utiliza el servidor SMTP de Gmail.
class EnviadorDeCorreo:
    SERVIDOR_SMTP = 'smtp.gmail.com'
    PUERTO = 587
    def __init__(self, email_remitente, password):
        self.email_remitente = email_remitente
        self.password = password
    
    #* Metodo privado, solo sera llamado dentro de la clase
    def _construir_mensaje(self, destinatario, asunto, cuerpo, ruta_pdf): # creo el mensaje con las multipartes
        #* 1. Creamos el sobre
        mensaje = MIMEMultipart()
        #* 1.1 Agregamos los campos del sobre, como la estmpilla
        mensaje['From'] = self.email_remitente
        mensaje['To'] = destinatario
        mensaje['Subject'] = asunto
        
        #*Adj del cuerpo y del PDF
        mensaje.attach(MIMEText(cuerpo, 'plain')) # adjuntamos el cuerpo del mensaje
        with open(ruta_pdf, 'rb') as archivo_pdf:
            adjunto = MIMEBase('application', 'octet-stream') #Reepresenta el PDF
            adjunto.set_payload(archivo_pdf.read()) # Leemos el PDF y lo cargamos en el adjunto
            nombre_pdf = os.path.basename(ruta_pdf) # obtenemos el nombre del PDF
            # D:curso/py/proyecto/reportes/reporte_trabajadores.pdf
            encoders.encode_base64(adjunto) # Codificamos el PDF para que pueda ser enviado por correo
            adjunto.add_header('Content-Disposition', f'attachment; filename={nombre_pdf}') # Agregamos el encabezado para indicar que es un adjunto
            mensaje.attach(adjunto) # Adjuntamos el PDF al mensaje
        #TODO: return mensaje.as_string() # Convertimos el mensaje a una cadena para enviarlo por correo
        return mensaje
    
    
    def enviar(self, destinatario, asunto, cuerpo, ruta_pdf): # establecer al conex con el servidor SMTP y enviar el correo
        try:
            #* 1 Construir el correo con sus partes, listo para enviar. 
            mensaje = self._construir_mensaje(destinatario, asunto, cuerpo, ruta_pdf)
            print('✅ Intento de Conexion con el servidor SMTP establecida')
            with smtplib.SMTP(self.SERVIDOR_SMTP, self.PUERTO) as servidor:
                servidor.ehlo() # Saludo al servidor
                servidor.starttls() # Iniciamos la conexión segura
                servidor.login(self.email_remitente, self.password) # Iniciamos sesión en el servidor SMTP
                servidor.sendmail(
                    self.email_remitente, 
                    destinatario,
                    mensaje.as_string() 
                    ) # Enviamos el mensaje
            
            print('📤📧 El correo se ha enviado correctamente')

        except FileNotFoundError as e:
            print(f'❌ No se encontro el archivo en la ruta {ruta_pdf}, {e}')
        except smtplib.SMTPAuthenticationError as e:
            print(f'❌ Error en las credenciales de email del remitente, {e}')
        except Exception as e: #!esta debe siempre debe ser la ultima
            print(f'❌ An exception occurred, {e}')
    

#TODO: en otra clase.
# correoEdily = EnviadorDeCorreo('edily819@gmail.com', 'tu_contraseña')
# correoEdily.enviar(destinatario, asunto, cuerpo, ruta_pdf)