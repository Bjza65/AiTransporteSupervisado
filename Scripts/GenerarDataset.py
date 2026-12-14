
from pathlib import Path

import numpy as np
import pandas as pd


# ==========================================
# CONFIGURACIÓN GENERAL
# ==========================================

SEMILLA = 42
DIAS_SIMULADOS = 90
HORAS_DIA = 24

np.random.seed(SEMILLA)

# Directorio raíz del proyecto
DIRECTORIO_PROYECTO = Path(__file__).resolve().parent.parent

DIRECTORIO_DATOS = DIRECTORIO_PROYECTO / "Datos"
RUTA_DATASET = DIRECTORIO_DATOS / "DemandaEstaciones.csv"


# ==========================================
# INFORMACIÓN DE LAS ESTACIONES
# ==========================================

ESTACIONES = {
    "E1": {"nombre": "Centro Histórico", "base": 65},
    "E2": {"nombre": "Bocagrande", "base": 58},
    "E3": {"nombre": "Manga", "base": 43},
    "E4": {"nombre": "Getsemaní", "base": 48},
    "E5": {"nombre": "Castillo San Felipe", "base": 55},
    "E6": {"nombre": "Pie de la Popa", "base": 38},
    "E7": {"nombre": "Crespo", "base": 52},
    "E8": {"nombre": "Marbella", "base": 40},
}

DIAS_SEMANA = [
    "Lunes",
    "Martes",
    "Miercoles",
    "Jueves",
    "Viernes",
    "Sabado",
    "Domingo"
]

CLIMAS = ["Soleado", "Nublado", "Lluvioso"]


# ==========================================
# FUNCIONES DE SIMULACIÓN
# ==========================================

def obtener_factor_horario(hora, fin_semana):
    """
    Calcula el comportamiento de la demanda
    según la hora y el tipo de día.
    """

    if fin_semana:
        if 10 <= hora <= 18:
            return 1.35
        elif 19 <= hora <= 21:
            return 1.15
        elif 6 <= hora <= 9:
            return 0.85
        else:
            return 0.40

    if 6 <= hora <= 9:
        return 1.55
    elif 16 <= hora <= 19:
        return 1.70
    elif 10 <= hora <= 15:
        return 1.00
    elif 20 <= hora <= 22:
        return 0.75
    else:
        return 0.30


def simular_demanda(estacion, hora, fin_semana, clima, evento):
    """
    Genera una cantidad hipotética de pasajeros.
    Este valor es interno y no se exporta al dataset.
    """

    demanda_base = ESTACIONES[estacion]["base"]

    factor_horario = obtener_factor_horario(
        hora, fin_semana
    )

    factor_dia = 0.90 if fin_semana else 1.00

    factores_clima = {
        "Soleado": 1.00,
        "Nublado": 0.95,
        "Lluvioso": 0.82
    }

    factor_clima = factores_clima[clima]

    factor_evento = 1.35 if evento else 1.00

    variacion = np.random.normal(1.0, 0.12)

    pasajeros = (
        demanda_base
        * factor_horario
        * factor_dia
        * factor_clima
        * factor_evento
        * variacion
    )

    return max(0, round(pasajeros))


def clasificar_demanda(pasajeros):
    """
    Convierte la cantidad simulada de pasajeros
    en una de las tres categorías objetivo.
    """

    if pasajeros < 45:
        return "Baja"
    elif pasajeros < 85:
        return "Media"
    else:
        return "Alta"


# ==========================================
# GENERACIÓN DEL DATASET
# ==========================================

def generar_dataset():

    registros = []

    for dia in range(DIAS_SIMULADOS):

        dia_semana = dia % 7

        nombre_dia = DIAS_SEMANA[dia_semana]

        fin_semana = dia_semana >= 5

        for estacion in ESTACIONES:

            for hora in range(HORAS_DIA):

                clima = np.random.choice(
                    CLIMAS,
                    p=[0.55, 0.30, 0.15]
                )

                evento = np.random.choice(
                    [0, 1],
                    p=[0.90, 0.10]
                )

                pasajeros = simular_demanda(
                    estacion,
                    hora,
                    fin_semana,
                    clima,
                    evento
                )

                nivel_demanda = clasificar_demanda(
                    pasajeros
                )

                registros.append({
                    "Estacion": estacion,
                    "Hora": hora,
                    "DiaSemana": nombre_dia,
                    "EsFinSemana": int(fin_semana),
                    "Clima": clima,
                    "EventoCercano": int(evento),
                    "Demanda": nivel_demanda
                })

    dataset = pd.DataFrame(registros)

    return dataset


# ==========================================
# EXPORTACIÓN Y VALIDACIÓN INICIAL
# ==========================================

def main():

    DIRECTORIO_DATOS.mkdir(
        parents=True,
        exist_ok=True
    )

    dataset = generar_dataset()

    dataset.to_csv(
        RUTA_DATASET,
        index=False,
        encoding="utf-8-sig"
    )

    print("\n===================================")
    print(" DATASET GENERADO CORRECTAMENTE")
    print("===================================")

    print(f"\nRegistros generados: {len(dataset)}")

    print("\nPrimeras cinco observaciones:")
    print(dataset.head())

    print("\nDistribución de clases:")
    print(
        dataset["Demanda"].value_counts()
    )

    print("\nPorcentaje por categoría:")
    print(
        dataset["Demanda"]
        .value_counts(normalize=True)
        .mul(100)
        .round(2)
    )

    print("\nValores nulos:")
    print(dataset.isnull().sum())

    print(f"\nArchivo guardado en: {RUTA_DATASET}")


if __name__ == "__main__":
    main()