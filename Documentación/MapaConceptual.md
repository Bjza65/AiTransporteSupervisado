Mapa conceptual – AiTransporteSupervisado

Aprendizaje supervisado aplicado al transporte público

El proyecto AiTransporteSupervisado utiliza aprendizaje supervisado para
clasificar el nivel de demanda de las estaciones de una red ficticia de
transporte inspirada en Cartagena, Colombia.

Mapa conceptual

    flowchart TD
        A["INTELIGENCIA ARTIFICIAL"] --> B["Aprendizaje supervisado"]
        B --> C["Dataset etiquetado"]
        C --> D["Datos sintéticos de AiTransporte"]

        D --> E["Variables de entrada"]
        D --> F["Variable objetivo"]

        E --> G["Estación"]
        E --> H["Hora"]
        E --> I["Día de semana"]
        E --> J["Fin de semana"]
        E --> K["Clima"]
        E --> L["Evento cercano"]

        F --> M["Demanda"]
        M --> N["Baja"]
        M --> O["Media"]
        M --> P["Alta"]

        E --> Q["Preprocesamiento"]
        Q --> R["Codificación de variables categóricas"]
        R --> S["División entrenamiento y prueba"]

        S --> T["Árbol de decisión"]
        T --> U["DecisionTreeClassifier"]
        U --> V["Entrenamiento del modelo"]
        V --> W["Predicciones"]

        W --> X["Evaluación"]
        X --> Y["Accuracy"]
        X --> Z["Precision"]
        X --> AA["Recall"]
        X --> AB["F1-score"]
        X --> AC["Matriz de confusión"]

        W --> AD["Clasificación de demanda"]
        AD --> N
        AD --> O
        AD --> P

Explicación de los componentes

1.  Aprendizaje supervisado: técnica que utiliza ejemplos previamente
    etiquetados para aprender patrones y realizar predicciones.

2.  Dataset: conjunto de datos sintéticos que representa diferentes
    condiciones de las estaciones de transporte.

3.  Variables de entrada: características utilizadas por el modelo, como
    estación, hora, día de la semana, clima y presencia de eventos
    cercanos.

4.  Variable objetivo: nivel de demanda que se desea predecir, dividido
    en tres categorías: baja, media y alta.

5.  Preprocesamiento: preparación de los datos mediante la codificación
    de variables categóricas y la separación de los conjuntos de
    entrenamiento y prueba.

6.  Árbol de decisión: algoritmo que aprende reglas a partir de las
    características de entrada para clasificar los registros.

7.  Evaluación: permite medir el desempeño del modelo mediante Accuracy,
    Precision, Recall, F1-score y matriz de confusión.

8.  Aplicación: clasificación de los niveles de demanda para facilitar
    el análisis del comportamiento de las estaciones de la red ficticia.

Conclusión

El aprendizaje supervisado permite construir un modelo capaz de
identificar patrones en los datos y clasificar los niveles de demanda de
las estaciones. El árbol de decisión facilita la interpretación de las
reglas utilizadas para realizar las predicciones.

Es importante considerar que los datos utilizados son sintéticos, por lo
que los resultados representan el escenario académico simulado y no
necesariamente el comportamiento real del transporte público de
Cartagena.
