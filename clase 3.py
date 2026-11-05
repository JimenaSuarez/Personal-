
import pandas as pd

# EJERCICIO 1: DEL DICCIONARIO AL DATAFRAME

datos_caja = {
    "objeto_id": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "textura": [
        "suave", "rugoso", "poroso", "suave", "rugoso",
        "suave", "poroso", "rugoso", "suave", "poroso"
    ],
    "rigidez": [
        "blando", "rígido", "medio", "blando", "rígido",
        "rígido", "blando", "medio", "medio", "blando"
    ],
    "num_aristas": [0, 8, 0, 4, 12, 0, 0, 6, 4, 0],
    "peso_estimado_g": [
        45.0, 120.5, 15.0, 85.0, 210.0,
        35.0, 18.5, 95.0, 70.0, 22.0
    ],
    "certeza_observador": [5, 4, 3, 5, 4, 2, 4, 3, 4, 3]
}

# Crear DataFrame
df = pd.DataFrame(datos_caja)

# 1. Textura como categórica nominal
df["textura"] = df["textura"].astype("category")

# 2. Rigidez como categórica ordenada
df["rigidez"] = pd.Categorical(
    df["rigidez"],
    categories=["blando", "medio", "rígido"],
    ordered=True
)

# 3. Certeza como categórica ordenada de 1 a 5
df["certeza_observador"] = pd.Categorical(
    df["certeza_observador"],
    categories=[1, 2, 3, 4, 5],
    ordered=True
)

# Verificar tipos de variables
print("Tipos de datos:")
print(df.dtypes)

# Seleccionar objetos con rigidez mayor a blando
print("\nObjetos con rigidez mayor a blando:")
print(df[df["rigidez"] > "blando"])

# Guardar resultados
df.to_csv("clase03_datos_caja.csv", index=False)
