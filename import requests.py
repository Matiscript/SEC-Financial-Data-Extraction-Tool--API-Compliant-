import requests
import pandas as pd
import time

def get_sec_filings(cik, user_email):
    """
    Descarga los filings de una empresa usando la API oficial de la SEC.
    """
    # 1. Configuración de la URL y Headers (COMPLIANCE)
    # La SEC requiere que el CIK tenga 10 dígitos (rellenar con ceros a la izquierda)
    cik_padded = str(cik).zfill(10)
    url = f"https://data.sec.gov/submissions/CIK{cik_padded}.json"
    
    # IMPORTANTE: La SEC bloquea requests sin un User-Agent válido
    headers = {
        'User-Agent': f'IndividualDeveloper {user_email}',
        'Accept-Encoding': 'gzip, deflate',
        'Host': 'data.sec.gov'
    }

    print(f"[INFO] Conectando a la SEC para CIK: {cik_padded}...")
    
    try:
        # 2. Hacemos la petición (Requests en lugar de Selenium)
        response = requests.get(url, headers=headers)
        
        if response.status_code == 403:
            print("[ERROR] 403 Forbidden. La SEC te ha bloqueado. Revisa el User-Agent.")
            return None
        
        if response.status_code != 200:
            print(f"[ERROR] Fallo en la conexión. Código: {response.status_code}")
            return None

        # 3. Procesamos el JSON
        data = response.json()
        company_name = data.get('name', 'Unknown')
        print(f"[OK] Datos recibidos de: {company_name}")

        # Los datos de los reportes están bajo 'filings' -> 'recent'
        filings_data = data['filings']['recent']
        
        # 4. Creamos el DataFrame
        df = pd.DataFrame(filings_data)
        
        # Filtramos columnas útiles para que el CSV sea legible
        columns_to_keep = ['accessionNumber', 'filingDate', 'reportDate', 'form', 'primaryDocument', 'size']
        # Aseguramos que las columnas existan antes de filtrar
        final_cols = [c for c in columns_to_keep if c in df.columns]
        
        df_clean = df[final_cols]
        
        # Añadimos el nombre de la empresa y CIK para contexto
        df_clean.insert(0, 'Company', company_name)
        df_clean.insert(1, 'CIK', cik_padded)

        return df_clean

    except Exception as e:
        print(f"[CRITICAL] Error inesperado: {e}")
        return None

# --- EJECUCIÓN ---
if __name__ == "__main__":
    # ELEGIMOS UNA EMPRESA DE PRUEBA: APPLE INC. (CIK 320193)
    target_cik = 320193 
    
    # !!! PON TU EMAIL AQUÍ PARA QUE FUNCIONE !!!
    my_email = "tu_email_real_o_falso@gmail.com" 

    df_result = get_sec_filings(target_cik, my_email)

    if df_result is not None:
        # Filtramos solo los reportes importantes (10-K anual, 10-Q trimestral, 8-K eventos)
        important_forms = ['10-K', '10-Q', '8-K']
        df_filtered = df_result[df_result['form'].isin(important_forms)]

        # Guardamos a CSV
        filename = "apple_sec_filings.csv"
        df_filtered.to_csv(filename, index=False)
        
        print("-" * 50)
        print(f"[EXITO] Archivo generado: {filename}")
        print(f"Total reportes encontrados: {len(df_result)}")
        print(f"Reportes filtrados (10-K, 10-Q, 8-K): {len(df_filtered)}")
        print("Primeras filas:")
        print(df_filtered.head(3))
        print("-" * 50)