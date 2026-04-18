import time
from datetime import datetime # import datetime
import schedule
#💡 https://docs.python.org/3/library/datetime.html#strftime-and-strptime-format-codes

#* ⭐Timeset

# print('iniciando')
# time.sleep(5) #lo utilizaremos para esperar el tiempo necesario de la siguiente ejecu
# print('Han pasado 5 sg')


#* ⭐schedule
# def tarea_simple():
#     print(datetime.now().strftime('%H %M %S'))

# tarea_simple()
#* ejecucion programada con schedule
# print('eje')
# #1. Declaracion....
# schedule.every(5).seconds.do(tarea_simple) #& programamo la eje automatizada de la fun cada 5s

# # 2. no corremos el tiempo
# try:
#     while True:
#         schedule.run_pending()
#         time.sleep(1)
# except KeyboardInterrupt:
#     print('Usuario a interrumpido la eje')

#* ⭐funciones programadas que esperan parametros

def tarea_con_nombre(nombre):
    print(f'Hola {nombre}son las {datetime.now().strftime('%H %M %S')}')
    
tarea_con_nombre('Edily')
schedule.every(10).seconds.do(tarea_con_nombre, nombre='Carlos')
schedule.every(5).minutes.do(tarea_con_nombre, nombre='Carlos')
schedule.every().minute.do(tarea_con_nombre, nombre='Carlos')
schedule.every().hour.do(tarea_con_nombre, nombre='Carlos')

#* cada dia a determinada hora
schedule.every().day.at('15:30').do(tarea_con_nombre, nombre='Carlos')
schedule.every().monday.at('15:30').do(tarea_con_nombre, nombre='Carlos')

#todo: investigar que son y como funcionanlos jobs
#getattr(schedule.every(), config.DIA_SEMANA).at(config.HORA_EJE).do(tarea_con_nombre, nombre='Carlos') → job 




try:
    while True:
        schedule.run_pending()
        time.sleep(1)
except KeyboardInterrupt:
    print('Usuario a interrumpido la eje')