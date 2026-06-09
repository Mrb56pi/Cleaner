import pandas as pd
import os
import sys

def clean_data(input_file, output_file="output_clean.csv"):
    """
    Limpia un archivo CSV o Excel: elimina duplicados, 
    rellena nulos y normaliza nombres de columnas.
    """
    if not os.path.exists(input_file):
        print(f"Error: El archivo '{input_file}' no existe.")
        return

    try:
        print(f"Procesando {input_file}...")
        
        # Detectar extensión
        if input_file.endswith('.csv'):
            df = pd.read_csv(input_file)
        elif input_file.endswith(('.xls', '.xlsx')):
            df = pd.read_excel(input_file)
        else:
            print("Formato no soportado. Usá .csv, .xls o .xlsx")
            return

        # Acciones de limpieza
        initial_rows = len(df)
        df = df.drop_duplicates()
        df = df.fillna(0) # Se puede cambiar por .ffill() o .bfill() según necesidad
        
        # Normalizar columnas (evita caracteres raros o espacios)
        df.columns = [str(c).lower().strip().replace(" ", "_") for c in df.columns]
        
        # Exportar
        df.to_csv(output_file, index=False)
        
        print(f"--- Proceso completado ---")
        print(f"Filas originales: {initial_rows}")
        print(f"Filas finales: {len(df)}")
        print(f"Archivo guardado en: {output_file}")

    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")

if __name__ == "__main__":
    # Permite pasar el archivo por consola: python cleaner.py datos.csv
    file_to_clean = sys.argv[1] if len(sys.argv) > 1 else 'input.csv'
    clean_data(file_to_clean)