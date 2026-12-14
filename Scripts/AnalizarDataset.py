
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


# ==========================================
# CONFIGURACIÓN
# ==========================================

DIRECTORIO_PROYECTO = Path(__file__).resolve().parent.parent

RUTA_DATASET = DIRECTORIO_PROYECTO / "Datos" / "DemandaEstaciones.csv"

DIRECTORIO_RESULTADOS = DIRECTORIO_PROYECTO / "Resultados"


# ==========================================
# CARGA DE DATOS
# ==========================================

def cargar_dataset():

    dataset = pd.read_csv(RUTA_DATASET)

    print("\n===================================")
    print(" ANÁLISIS EXPLORATORIO DE DATOS")
    print("===================================")

    print(f"\nDimensiones del dataset: {dataset.shape}")

    print("\nInformación general:")
    print(dataset.info())

    print("\nEstadísticas descriptivas:")
    print(dataset.describe(include="all"))

    return dataset


# ==========================================
# ANÁLISIS DE LA VARIABLE OBJETIVO
# ==========================================

def analizar_demanda(dataset):

    distribucion = dataset["Demanda"].value_counts()

    plt.figure(figsize=(8, 5))

    distribucion.plot(
        kind="bar",
        title="Distribución de niveles de demanda"
    )

    plt.xlabel("Nivel de demanda")
    plt.ylabel("Cantidad de registros")
    plt.xticks(rotation=0)
    plt.tight_layout()

    plt.savefig(
        DIRECTORIO_RESULTADOS / "DistribucionDemanda.png"
    )

    plt.close()


# ==========================================
# DEMANDA POR ESTACIÓN
# ==========================================

def analizar_estaciones(dataset):

    tabla = pd.crosstab(
        dataset["Estacion"],
        dataset["Demanda"],
        normalize="index"
    ) * 100

    tabla.plot(
        kind="bar",
        stacked=True,
        figsize=(10, 6),
        title="Distribución de demanda por estación"
    )

    plt.xlabel("Estación")
    plt.ylabel("Porcentaje de registros")
    plt.xticks(rotation=0)
    plt.legend(title="Demanda")
    plt.tight_layout()

    plt.savefig(
        DIRECTORIO_RESULTADOS / "DemandaPorEstacion.png"
    )

    plt.close()


# ==========================================
# DEMANDA SEGÚN LA HORA
# ==========================================

def analizar_horarios(dataset):

    tabla = pd.crosstab(
        dataset["Hora"],
        dataset["Demanda"],
        normalize="index"
    ) * 100

    tabla.plot(
        kind="line",
        marker="o",
        figsize=(11, 6),
        title="Comportamiento de la demanda según la hora"
    )

    plt.xlabel("Hora del día")
    plt.ylabel("Porcentaje de registros")
    plt.xticks(range(0, 24))
    plt.legend(title="Demanda")
    plt.grid(alpha=0.3)
    plt.tight_layout()

    plt.savefig(
        DIRECTORIO_RESULTADOS / "DemandaPorHora.png"
    )

    plt.close()


# ==========================================
# DEMANDA SEGÚN EL CLIMA
# ==========================================

def analizar_clima(dataset):

    tabla = pd.crosstab(
        dataset["Clima"],
        dataset["Demanda"],
        normalize="index"
    ) * 100

    tabla.plot(
        kind="bar",
        figsize=(9, 5),
        title="Distribución de demanda según el clima"
    )

    plt.xlabel("Condición climática")
    plt.ylabel("Porcentaje de registros")
    plt.xticks(rotation=0)
    plt.legend(title="Demanda")
    plt.tight_layout()

    plt.savefig(
        DIRECTORIO_RESULTADOS / "DemandaPorClima.png"
    )

    plt.close()


# ==========================================
# EJECUCIÓN PRINCIPAL
# ==========================================

def main():

    DIRECTORIO_RESULTADOS.mkdir(
        parents=True,
        exist_ok=True
    )

    dataset = cargar_dataset()

    analizar_demanda(dataset)

    analizar_estaciones(dataset)

    analizar_horarios(dataset)

    analizar_clima(dataset)

    print("\n===================================")
    print(" ANÁLISIS COMPLETADO")
    print("===================================")

    print("\nGráficas generadas en:")
    print(DIRECTORIO_RESULTADOS)


if __name__ == "__main__":
    main()
