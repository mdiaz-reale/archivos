import pandas as pd

INPUT_FILE = "solicitudes.csv"
ROWS_PER_FILE = 999
NUM_FILES = 8

# Leer CSV (una columna llamada "solicitudes")
df = pd.read_csv(INPUT_FILE)

# Normalizar encabezado por si viene con espacios
df.columns = [c.strip() for c in df.columns]

# Asegurar que existe la columna esperada
if "solicitudes" not in df.columns:
    raise ValueError(f"No se encontró la columna 'solicitudes'. Columnas encontradas: {df.columns.tolist()}")

# Crear 8 archivos de 999 filas
for i in range(NUM_FILES):
    start = i * ROWS_PER_FILE
    end = start + ROWS_PER_FILE
    part = df.iloc[start:end]
    out_name = f"solicitudes_{i+1:02d}.csv"
    part.to_csv(out_name, index=False, encoding="utf-8")

# Crear archivo de sobrantes
rest = df.iloc[NUM_FILES * ROWS_PER_FILE:]
rest.to_csv("solicitudes_restante.csv", index=False, encoding="utf-8")

print("Archivos generados:")
for i in range(NUM_FILES):
    print(f"- solicitudes_{i+1:02d}.csv")
print("- solicitudes_restante.csv")
print(f"Total filas originales: {len(df)}")
print(f"Total filas en 8 archivos: {NUM_FILES * ROWS_PER_FILE}")
print(f"Filas sobrantes: {len(rest)}")