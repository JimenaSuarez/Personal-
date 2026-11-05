
import pandas as pd

# EJERCICIO 2: RESTRICCIONES DEL DGP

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

df = pd.DataFrame(datos_caja)

# Crear una copia con tres errores intencionales
df_roto = df.copy()

df_roto.loc[0, "peso_estimado_g"] = -12.0
df_roto.loc[3, "num_aristas"] = -1
df_roto.loc[7, "objeto_id"] = 1

# Función de validación
def validar(datos):
    problemas = []

    # 1. El peso debe ser estrictamente positivo
    n = (datos["peso_estimado_g"] <= 0).sum()
    if n:
        problemas.append(f"{n} peso(s) no positivo(s)")

    # 2. La certeza debe estar entre 1 y 5
    certeza = pd.to_numeric(
        datos["certeza_observador"],
        errors="coerce"
    )
    n = (~certeza.between(1, 5)).sum()
    if n:
        problemas.append(
            f"{n} valor(es) de certeza fuera de 1-5"
        )

    # 3. El número de aristas no puede ser negativo
    n = (datos["num_aristas"] < 0).sum()
    if n:
        problemas.append(
            f"{n} conteo(s) de aristas negativo(s)"
        )

    # 4. Los identificadores no pueden repetirse
    n = datos["objeto_id"].duplicated().sum()
    if n:
        problemas.append(f"{n} objeto_id repetido(s)")

    return problemas


# Verificación de resultados
print("Dataset original:")
print(validar(df))

print("\nDataset con errores:")
print(validar(df_roto))

