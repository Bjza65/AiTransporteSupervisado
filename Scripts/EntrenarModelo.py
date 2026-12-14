
from pathlib import Path

import pandas as pd
import joblib
import matplotlib.pyplot as plt

from sklearn.tree import plot_tree, export_text
from sklearn.metrics import ConfusionMatrixDisplay

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.model_selection import GridSearchCV

from sklearn.model_selection import (
    train_test_split,
    StratifiedKFold,
    cross_validate
)

from sklearn.tree import DecisionTreeClassifier
from sklearn.dummy import DummyClassifier

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)


# ==========================================
# CONFIGURACIÓN
# ==========================================

DIRECTORIO_PROYECTO = Path(__file__).resolve().parent.parent

RUTA_DATASET = (
    DIRECTORIO_PROYECTO
    / "Datos"
    / "DemandaEstaciones.csv"
)

SEMILLA = 42

CLASES = ["Baja", "Media", "Alta"]


# ==========================================
# CARGA Y SEPARACIÓN DE VARIABLES
# ==========================================

def cargar_datos():

    dataset = pd.read_csv(RUTA_DATASET)

    X = dataset.drop(columns=["Demanda"])
    y = dataset["Demanda"]

    return X, y


# ==========================================
# PREPROCESAMIENTO
# ==========================================

def crear_preprocesador():

    variables_categoricas = [
        "Estacion",
        "DiaSemana",
        "Clima"
    ]

    preprocesador = ColumnTransformer(
        transformers=[
            (
                "categoricas",
                OneHotEncoder(handle_unknown="ignore"),
                variables_categoricas
            )
        ],
        remainder="passthrough"
    )

    return preprocesador


# ==========================================
# DIVISIÓN DE LOS DATOS
# ==========================================

def dividir_datos(X, y):

    X_entrenamiento, X_prueba, y_entrenamiento, y_prueba = (
        train_test_split(
            X,
            y,
            test_size=0.25,
            random_state=SEMILLA,
            stratify=y
        )
    )

    print("\nDistribución de datos:")
    print(f"Entrenamiento: {len(X_entrenamiento)}")
    print(f"Prueba: {len(X_prueba)}")

    print("\nClases en entrenamiento:")
    print(y_entrenamiento.value_counts(normalize=True).round(3))

    print("\nClases en prueba:")
    print(y_prueba.value_counts(normalize=True).round(3))

    return (
        X_entrenamiento,
        X_prueba,
        y_entrenamiento,
        y_prueba
    )


# ==========================================
# CONSTRUCCIÓN DE MODELOS
# ==========================================

def crear_modelos():

    modelo_base = Pipeline(
        steps=[
            ("preprocesamiento", crear_preprocesador()),
            (
                "clasificador",
                DummyClassifier(strategy="most_frequent")
            )
        ]
    )

    modelo_arbol = Pipeline(
        steps=[
            ("preprocesamiento", crear_preprocesador()),
            (
                "clasificador",
                DecisionTreeClassifier(
                    criterion="gini",
                    max_depth=2,
                    random_state=SEMILLA
                )
            )
        ]
    )

    return modelo_base, modelo_arbol


# ==========================================
# EVALUACIÓN EN DATOS DE PRUEBA
# ==========================================

def evaluar_modelo(nombre, modelo, X_prueba, y_prueba):

    predicciones = modelo.predict(X_prueba)

    accuracy = accuracy_score(
        y_prueba,
        predicciones
    )

    print(f"\n========== {nombre} ==========")

    print(f"\nAccuracy: {accuracy:.4f}")

    print("\nReporte de clasificación:")

    print(
        classification_report(
            y_prueba,
            predicciones,
            labels=CLASES,
            zero_division=0
        )
    )

    print("Matriz de confusión:")

    print(
        confusion_matrix(
            y_prueba,
            predicciones,
            labels=CLASES
        )
    )

    return predicciones



# ==========================================
# OPTIMIZACIÓN DEL ÁRBOL DE DECISIÓN
# ==========================================

def buscar_mejor_modelo(modelo, X, y):

    particiones = StratifiedKFold(
        n_splits=5,
        shuffle=True,
        random_state=SEMILLA
    )

    parametros = {
        "clasificador__max_depth": [
            2, 3, 4, 5, 8, None
        ],

        "clasificador__class_weight": [
            None,
            "balanced"
        ]
    }

    busqueda = GridSearchCV(
        estimator=modelo,
        param_grid=parametros,
        scoring="f1_macro",
        cv=particiones,
        n_jobs=-1,
        return_train_score=True
    )

    busqueda.fit(X, y)

    print("\n===================================")
    print(" OPTIMIZACIÓN DEL ÁRBOL")
    print("===================================")

    print("\nMejores parámetros:")
    print(busqueda.best_params_)

    print("\nMejor F1 Macro en validación cruzada:")
    print(round(busqueda.best_score_, 4))

    resultados = pd.DataFrame(
        busqueda.cv_results_
    ).sort_values(
        by="mean_test_score",
        ascending=False
    )

    print("\nCinco mejores configuraciones:")

    print(
        resultados[
            [
                "param_clasificador__max_depth",
                "param_clasificador__class_weight",
                "mean_test_score",
                "std_test_score"
            ]
        ].head(5).to_string(index=False)
    )

    return busqueda.best_estimator_


def guardar_resultados(modelo, X_prueba, y_prueba):

    directorio = DIRECTORIO_PROYECTO / "Resultados"
    directorio.mkdir(exist_ok=True)

    # Guardar modelo entrenado
    joblib.dump(
        modelo,
        directorio / "ModeloDemanda.pkl"
    )

    # Obtener árbol y características transformadas
    preprocesador = modelo.named_steps["preprocesamiento"]
    arbol = modelo.named_steps["clasificador"]

    nombres = preprocesador.get_feature_names_out()

    # Exportar reglas aprendidas
    reglas = export_text(
        arbol,
        feature_names=list(nombres)
    )

    with open(
        directorio / "ReglasDecision.txt",
        "w",
        encoding="utf-8"
    ) as archivo:
        archivo.write(reglas)


    # Visualizar árbol (primeros 3 niveles)
    plt.figure(figsize=(24, 12))

    plot_tree(
        arbol,
        feature_names=list(nombres),
        class_names=arbol.classes_,
        filled=True,
        rounded=True,
        max_depth=3,
        fontsize=9
    )

    plt.title(
        "Árbol de decisión - Primeros 3 niveles",
        fontsize=16
    )

    plt.tight_layout()

    plt.savefig(
        directorio / "ArbolDecision.png",
        dpi=200,
        bbox_inches="tight"
    )

    plt.close()


    # Matriz de confusión
    predicciones = modelo.predict(X_prueba)

    ConfusionMatrixDisplay.from_predictions(
        y_prueba,
        predicciones,
        labels=["Baja", "Media", "Alta"],
        cmap="Blues"
    )

    plt.title("Matriz de confusión - Demanda")
    plt.tight_layout()

    plt.savefig(
        directorio / "MatrizConfusion.png",
        dpi=200
    )

    plt.close()

    print("\nResultados guardados correctamente.")



def main():

    X, y = cargar_datos()

    print("Características:", list(X.columns))
    print("\nVariable objetivo:", y.name)

    (
        X_entrenamiento,
        X_prueba,
        y_entrenamiento,
        y_prueba
    ) = dividir_datos(X, y)

    modelo_base, modelo_arbol = crear_modelos()

    # Entrenar modelo de referencia
    modelo_base.fit(
        X_entrenamiento,
        y_entrenamiento
    )

    evaluar_modelo(
        "MODELO BASE - DUMMY CLASSIFIER",
        modelo_base,
        X_prueba,
        y_prueba
    )

    # Buscar la mejor configuración usando
    # exclusivamente los datos de entrenamiento
    mejor_modelo = buscar_mejor_modelo(
        modelo_arbol,
        X_entrenamiento,
        y_entrenamiento
    )

    # Evaluación final sobre datos de prueba
    evaluar_modelo(
        "ÁRBOL DE DECISIÓN OPTIMIZADO",
        mejor_modelo,
        X_prueba,
        y_prueba
    )

    guardar_resultados(
    mejor_modelo,
    X_prueba,
    y_prueba
)


if __name__ == "__main__":
    main()
