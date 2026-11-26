import pandas as pd
from pathlib import Path
def load_data(dir:str):
    camino = Path(dir)
    if not camino.exists():
        raise FileNotFoundError(f"No se encontró el archivo: {camino}")
    extension = camino.suffix.lower()
    
    if extension == ".xls" or extension == ".xlsx":
        df = pd.read_excel(camino)
    
    elif extension == ".csv":
        df = pd.read_csv(camino)
    
    else:
        raise ValueError("Formato de archivo no soportado")
    
    print(dir)  
    print(df)
    return df


def clean_data(df,columna_fecha,columna_ventas):
    df = df[[columna_fecha, columna_ventas]].copy()
    df.columns = ["fecha","ventas"]
    
    df["fecha"] = pd.to_datetime(df["fecha"],errors="coerce")
    df["ventas"] = pd.to_numeric(df["ventas"],errors="coerce")
    
    df = df.dropna()
    df = df[df["ventas"]>=0]
    df = df.drop_duplicates()
    
    df = (df.groupby("fecha", as_index=False)["ventas"].sum())
    
    df["fecha"] = pd.to_datetime(df["fecha"])
    df = df.sort_values("fecha")
    df.reset_index(drop=True,inplace=True)
    
    if len(df)<30:
        raise ValueError("No hay suficientes datos para entrenar el modelo")
    
    print("CLEAN DATA DF")
    print(df)
    
    return df

def standarize_time_intervals():
    pass