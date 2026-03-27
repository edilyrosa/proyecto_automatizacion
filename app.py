#* ⭐⭐⭐⭐ pip install supabase python-dotenv
import os
from dotenv import load_dotenv
from supabase import create_client
import json
#! import env

def main():
#* 1. Cargar credenciales del .env ───────────
    load_dotenv() # No añade cifrado ni ocultamiento; solo carga los datos.
        # simplemente se lee ese archivo y se cargan sus valores como variables de entorno en tu proceso.
        # ?.env es un archivo de texto plano que debe ser protegido por ti.
        #! ⁉️¿Dónde está la protección?
        # No versionarlo: .gitignore
        # Permisos de archivo: Puedes restringirlo
        # Entorno de producción: En lugar de usar un archivo .env, se recomienda inyectar las variables 
        # directamente en el sistema (variables de entorno del sistema operativo, servicios como AWS Secrets Manager, etc.).
    
    URL = os.environ.get('SUPABASE_URL')
    KEY= os.environ.get('SUPABASE_KEY')
    
    print(URL, KEY) #! Esto es posible 
    supabase  = create_client(URL, KEY)



main()