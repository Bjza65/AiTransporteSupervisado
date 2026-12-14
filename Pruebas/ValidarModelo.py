
from pathlib import Path

import pandas as pd
import joblib


# ==========================================
# CONFIGURACIÓN
# ==========================================

DIRECTORIO_PROYECTO = Path(__file__).resolve().parent.parent

RUTA_DATASET = (
    DIRECTORIO_PROYECTO
    / "Datos"
    / "DemandaEstaciones.csv"
)

RUTA_MODELO = (
    DIRECTORIO_PROYECTO
    / "Modelos"
    / "ModeloDemanda.pkl"
)

CLASES_ESPERADAS = {"Baja", "Media", "Alta"}


# ==========================================
# VALIDACIÓN DEL DATASET
# ==========================================

def validar_dataset():

    print("\n--- VALIDACIÓN DEL DATASET ---")

    dataset = pd.read_csv(RUTA_DATASET)

    assert len(dataset) == 17280, "Cantidad incorrecta de registros"

    assert dataset.isnull().sum().sum() == 0, "Existen valores nulos"

    assert set(dataset["Demanda"].unique()) == CLASES_ESPERADAS, (
        "Las categorías de demanda son incorrectas"
    )

    assert dataset["Estacion"].nunique() == 8, (
        "Cantidad incorrecta de estaciones"
    )

    print("Cantidad de registros: OK")
    print("Valores nulos: OK")
    print("Categorías de demanda: OK")
    print("Estaciones: OK")

    return dataset


# ==========================================
# VALIDACIÓN DEL MODELO
# ==========================================

def validar_modelo(dataset):

    print("\n--- VALIDACIÓN DEL MODELO ---")

    modelo = joblib.load(RUTA_MODELO)

    print("Carga del modelo: OK")

    X = dataset.drop(columns=["Demanda"])

    predicciones = modelo.predict(X.head(20))

    assert len(predicciones) == 20, (
        "Cantidad incorrecta de predicciones"
    )

    assert set(predicciones).issubset(CLASES_ESPERADAS), (
        "El modelo generó categorías desconocidas"
    )

    print("Generación de predicciones: OK")
    print("Categorías predichas: OK")

    print("\nEjemplo de predicciones:")

    for i, prediccion in enumerate(predicciones[:5]):
        print(f"Registro {i + 1}: {prediccion}")


# ==========================================
# EJECUCIÓN DE PRUEBAS
# ==========================================

def main():

    try:

        dataset = validar_dataset()

        validar_modelo(dataset)

        print("\n===================================")
        print(" TODAS LAS PRUEBAS SUPERADAS")
        print("===================================")

    except Exception as error:

        print("\nERROR EN LA VALIDACIÓN:")
        print(error)


if __name__ == "__main__":
    main()
