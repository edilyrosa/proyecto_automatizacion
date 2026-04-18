# que hace este archivo, determina:
#     √ Cuando y frecuencia del envio del correo.
#     √ Aquien lo enviaremos: Destinatario.
#     √ Mensaje adjuntoÑ


#* FRECUENCIA DEL ENVIO
FRECUENCIA = 'diaria' # dependera de la hora. → HORA_ENVIO
                    #'semanal', dependera del dia de la semana → DIA_SEMANA; dependera de la hora. → HORA_ENVIO
                    # 'mensual', dependera del dia de la semana → DIA_MES; 
                    # 'invervalos' ependera de cada N minutos → INVERTALO_MINUTOS
HORA_ENVIO = '16:50' # → '13:00'
DIA_SEMANA = 'monday'
DIA_MES = 1
INVERVALO_MINUTOS = 60

# *OPCION EXTRA
EJECUTAR_AL_INICIAR = True # True es para que, cuando has run de la app, se envie de una y luego a la hora programada.


# *DESTINATARIOS
DESTINATARIOS = [
    'edily819@gmail.com',
    'rodolfojosecs@gmail.com'
]


#*CONTENIDO DEL CORREO

ASUNTO = 'Reporte Diario de Trabajadores'

CUERPO = '''

Estimado/a,

Adjuntamos el reporte diario de trabajadores generado automáticamente
con datos actualizados al día de hoy.

Ante cualquier consulta, no dude en contactarnos.

Saludos cordiales,
Sistema de RRHH Automatizado
'''