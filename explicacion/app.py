#* ⭐⭐⭐⭐ pip install supabase python-dotenv
import os
from dotenv import load_dotenv
from supabase import create_client
import json
#! import env

def main():
    try:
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
        KEY = os.environ.get('SUPABASE_KEY')
        
        print(URL, KEY) #! Esto es posible 
        # supabase  = create_client(URL, KEY)
        
        if not URL or not KEY:
            raise ValueError('Faltan las variables de entorno SUPABASE_URL y SUPABASE_KEY') #este sera el obj Error, que se imprima

    except Exception as e:
        print(f'❌ Error al cargar configuracion: {e}')
        return

    #* 2 Creamos al cliente supabase
    try:
        supabase = create_client(URL, KEY)
        print('✅ Clinete supabase creado exitosamente !!')
    except Exception as e: 
        print(f'❌ Error en credenciales, {e}') 
        return  
    
    #* 3 Consulta de los datos
    try:
        response = supabase.table('trabajadores').select('*').execute()
        # ✅response.date y ❌response.error
        if hasattr(response, 'error') and response.error:
            error = response.error
            raise Exception(f'Error en la consulta: {error.message}, codigo: {error.code}')
        print(response)
        print()
        print(response.data[0]['nombre'])
        
    #* 4. mostrar los datos en formato JSON
        data = response.data
        print('Mostrando los datos en formato JSON')
        for i, row in enumerate(data, 1):
            print(f'Registro No. {i}')
            print(json.dumps(row, indent=2, ensure_ascii=False))
            print()
    except Exception as e: 
        print(f'❌ Error al obtener los datos, {e}')
        return


print(__name__) #__main__

if __name__ == '__main__':
    main()