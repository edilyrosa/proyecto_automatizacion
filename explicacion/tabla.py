#* ⭐⭐⭐⭐ pip install supabase python-dotenv
import os
import streamlit as st
from dotenv import load_dotenv
from supabase import create_client
import pandas as pd

#* 1. Cargar credenciales del .env ───────────
load_dotenv() # No añade cifrado ni ocultamiento; solo carga los datos.

#* configuracion de la pag
st.set_page_config(page_title='Lista de trabajadores', layout='wide') #& <link>
st.title('📋 Lista de trabajadores')                                   #& <h1>
st.markdown('Datos desde supabase!')

URL = os.environ.get('SUPABASE_URL')
KEY= os.environ.get('SUPABASE_KEY')

#* 2 Creamos al cliente supabase
try:
    supabase = create_client(URL, KEY)
    response = supabase.table('trabajadores').select('*').execute()
#* 3 Consulta de los datos
    if hasattr(response, 'error') and response.error:
        error = response.error
        raise Exception(f'Error en la consulta: {error.message}, codigo: {error.code}')
    print('✅ Clinete supabase creado exitosamente !!')
    data = response.data
    if data:
        df = pd.DataFrame(data)
        st.subheader(f'Registros encontrados {len(data)}')
        st.dataframe(df, use_container_width=True)
        with st.expander('Ver estadisticas'):
            st.write(df.describe())
    
    else:
        st.info('No se encontraron registros')
except:
    print('❌ Error en supa')  
    

        
