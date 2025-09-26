import pandas as pd
import numpy as np

# Cargar el dataset desde la ruta donde lo hayas guardado
try:
    df = pd.read_csv('./datos/dataset_prueba_devoluciones.csv')
    
    # Mostrar las primeras filas del dataframe para verificar la carga correcta
    #print(df.columns)
    
    # Limpiar y convertir la columna 'Devolucion_%' a un valor numérico
    if 'Devolucion_%' in df.columns:
        # Eliminar el símbolo '%' y convertir a float
        df['Devolucion_'] = df['Devolucion_%'].astype(str).str.replace('%', '', regex=False)
        # Convertir a numérico y manejar errores
        df['Devolucion_'] = pd.to_numeric(df['Devolucion_'], errors='coerce') / 100
        # Mostrar los primeros valores para verificar
        #print("Columna 'Devolucion_%' limpiada y convertida a formato numérico.")
        #print(df['Devolucion_'].head())
    
    # Asegurar que las columnas clave son de tipo numérico
    numeric_cols = ['Venta_$', '%Inno_Devolucion_$','Devolucion_$', 'Devolucion_Cajas']
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
    #print("Columnas numéricas convertidas correctamente.")
    #print(df[numeric_cols].dtypes)    
    
    # Calcular la tasa de devolución y el total general
    df['Tasa_Devolucion'] = (df['Devolucion_$'] / df['Venta_$']) * 100
    # Manejar casos donde 'Venta_$' es 0 para evitar división por cero
    df.loc[df['Venta_$'] == 0, 'Tasa_Devolucion'] = 0
    # Mostrar los primeros valores para verificar    
    #print(df['Tasa_Devolucion'].head())
    # Calcular la tasa de devolución general
    tasa_general = (df['Devolucion_$'].sum() / df['Venta_$'].sum()) * 100
    print(f"Tasa de Devolución General: {tasa_general:.2f}%")
    
    # Diagnóstico: Focos de Devolución
    print("\nAnálisis de Concentración de Devoluciones:")

    # Top 5 Regiones con la mayor tasa de devolución
    region_returns = df.groupby('Region')['Tasa_Devolucion'].mean().sort_values(ascending=False)
    print("\nTop 5 Regiones con la mayor Tasa de Devolución Promedio:")
    print(region_returns.head().to_string())
    
    # Top 5 Rutas con la mayor tasa de devolución
    routes_with_sales = df[df['Venta_$'] > 0]
    route_returns = routes_with_sales.groupby('ID_Ruta')['Tasa_Devolucion'].mean().sort_values(ascending=False)
    print("\nTop 5 Rutas con la mayor Tasa de Devolución Promedio:")
    print(route_returns.head().to_string())
    
     # Top 5 Canales con la mayor tasa de devolución
    channel_returns = df.groupby('Canal')['Tasa_Devolucion'].mean().sort_values(ascending=False)
    print("\nTop 5 Canales con la mayor Tasa de Devolución Promedio:")
    print(channel_returns.head().to_string())

    # Top 5 Semanas con la mayor tasa de devolución
    week_returns = df.groupby('Semana')['Tasa_Devolucion'].mean().sort_values(ascending=False)
    print("\nTop 5 Semanas con la mayor Tasa de Devolución Promedio:")
    print(week_returns.head().to_string())

    # Exploración de patrones: Correlaciones
    correlation_venta_devolucion = df[['Venta_$', 'Devolucion_$']].corr().iloc[0, 1]
    print(f"\nCorrelación entre Venta_$ y Devolucion_$: {correlation_venta_devolucion:.4f}")

    if '_Inno_Devolucion_$' in df.columns and '_Inno_Devolucion_$' in df.columns:
        correlation_inno = df[['_Inno_Devolucion_$', 'Devolucion_$']].corr().iloc[0, 1]
        print(f"Correlación entre %Inno_Devolucion_$ y Devolucion_$: {correlation_inno:.4f}")
    
except FileNotFoundError:
    print("El archivo 'dataset_prueba_devoluciones.csv' no fue encontrado.")
    print("Asegúrate de que el archivo esté en el mismo directorio que tu script.")