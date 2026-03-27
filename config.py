# que hace este archivo, determina:
#     √ Cuando y frecuencia del envio del correo.
#     √ Aquien lo enviaremos: Destinatario.
#     √ Mensaje adjuntoÑ


#* FRECUENCIA DEL ENVIO
FRECIENCIA = 'diaria' # dependera de la hora. → HORA_ENVIO
                    #'semanal', dependera del dia de la semana → DIA_SEMANA; dependera de la hora. → HORA_ENVIO
                    # 'mensual', dependera del dia de la semana → DIA_MES; 
                    # 'invervalos' ependera de cada N minutos → INVERTALO_MINUTOS
HORA_ENVIO = '08:00' # → '13:00'
DIA_SEMANA = 'monday'
DIA_MES = 1
INVERTALO_MINUTOS = 60

# *OPCION EXTRA
EJECUTAR_AL_NICIAR = False # True es para que, cuando has run de la app, se envie de una y luego a la hora programada.


# *DESTINATARIOS
DESTINATARIOS = [
    'edily819@gmail.com',
    'rodolfojosecs@gmail.com'
]


#*CONTENIDO DEL CORREO

ASUNTO = 'Reporte Diario de Trabajadores'

CUERPO = '''Estimad@
Adjunto...

Ante cual....

Saludos...

Sistema de RRHH...
'''