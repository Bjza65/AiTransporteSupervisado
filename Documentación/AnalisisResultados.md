Análisis e interpretación de resultados – AiTransporteSupervisado

1. Introducción

El proyecto AiTransporteSupervisado utiliza un modelo de aprendizaje
supervisado basado en árboles de decisión para clasificar el nivel de
demanda de las estaciones de una red ficticia de transporte público
inspirada en Cartagena, Colombia.

El modelo busca identificar patrones a partir de variables relacionadas
con las estaciones, los horarios, los días de la semana, las condiciones
climáticas y la presencia de eventos cercanos.

La variable objetivo corresponde al nivel de demanda, clasificado en
tres categorías: Baja, Media y Alta.

2. Comparación de modelos

Durante el desarrollo se realizaron pruebas con un clasificador base
DummyClassifier y con un árbol de decisión.

Los resultados obtenidos fueron:

  Modelo                           Accuracy
  ------------------------------ ----------
  DummyClassifier                    0.5100
  Árbol de decisión inicial          0.7394
  Árbol de decisión optimizado       0.8688

El modelo base permite establecer una referencia de rendimiento. El
árbol de decisión inicial consiguió mejorar dicha referencia y,
posteriormente, la optimización de hiperparámetros permitió obtener un
mejor resultado.

3. Resultados del modelo optimizado

El árbol de decisión optimizado obtuvo los siguientes resultados:

  Métrica                                  Resultado
  -------------------------------------- -----------
  Accuracy                                    0.8688
  F1-score macro en validación cruzada        0.8321

El Accuracy representa la proporción de predicciones correctas sobre el
total de registros evaluados.

El F1-score macro permite evaluar el rendimiento promedio entre las tres
categorías, otorgando la misma importancia a cada una.

4. Evaluación por categoría

Los resultados del reporte de clasificación fueron:

  Categoría     Precision   Recall   F1-score
  ----------- ----------- -------- ----------
  Baja               0.92     0.93       0.93
  Media              0.85     0.81       0.83
  Alta               0.71     0.78       0.74

Interpretación

Demanda baja: presenta el mejor rendimiento general, con un F1-score de
0.93. El modelo consigue identificar correctamente la mayoría de los
registros pertenecientes a esta categoría.

Demanda media: obtiene un F1-score de 0.83. Aunque presenta buenos
resultados, existen algunas confusiones con las categorías baja y alta.

Demanda alta: alcanza un F1-score de 0.74. Es la categoría con mayor
dificultad de clasificación, aunque el modelo consigue identificar una
proporción importante de sus registros.

5. Matriz de confusión

La matriz de confusión obtenida fue:

  Demanda real / Predicha     Baja   Media   Alta
  ------------------------- ------ ------- ------
  Baja                        2058     145      0
  Media                        184    1354    140
  Alta                           0      98    341

Las filas representan las categorías reales y las columnas las
categorías predichas por el modelo.

La diagonal principal contiene las clasificaciones correctas.

Se observa que:

-   La demanda baja presenta 2058 clasificaciones correctas.
-   La demanda media presenta 1354 clasificaciones correctas.
-   La demanda alta presenta 341 clasificaciones correctas.

La principal confusión se presenta entre las categorías baja y media,
así como entre media y alta.

Esto indica que el modelo tiene mayor dificultad para distinguir algunos
registros de categorías consecutivas.

6. Optimización del modelo

Durante el desarrollo se realizó una búsqueda de hiperparámetros
mediante validación cruzada.

Se evaluaron diferentes configuraciones del árbol de decisión,
considerando parámetros como:

-   Profundidad máxima del árbol (max_depth).
-   Balance de clases (class_weight).

La mejor configuración encontrada obtuvo un F1-score macro promedio de
0.8321 en validación cruzada.

La optimización permitió mejorar el rendimiento general del modelo y su
capacidad para identificar las diferentes categorías de demanda.

7. Limitaciones

Es importante considerar las siguientes limitaciones:

1.  El dataset utilizado es sintético y no proviene de registros reales
    de pasajeros.
2.  Los patrones identificados dependen de las reglas y supuestos
    establecidos durante la generación de los datos.
3.  El rendimiento obtenido no garantiza que el modelo consiga
    resultados similares al utilizar información real del transporte
    público.
4.  La categoría de demanda alta presenta un rendimiento inferior al de
    las otras categorías.
5.  El modelo requiere validaciones adicionales con datos reales antes
    de considerar su aplicación en un sistema de transporte operativo.

En particular, las etiquetas simuladas pueden contener relaciones
previamente establecidas con las variables de entrada. Por ello, el
modelo podría estar aprendiendo las reglas utilizadas para generar los
datos, en lugar de patrones independientes del comportamiento real de
los pasajeros.

8. Conclusiones

El desarrollo demuestra la aplicación del aprendizaje supervisado
mediante árboles de decisión en un escenario de transporte público
ficticio.

La comparación con DummyClassifier permitió establecer una referencia
inicial, mientras que la optimización del árbol consiguió mejorar los
resultados de clasificación.

El modelo obtuvo un Accuracy de 0.8688 y un F1-score macro de 0.8321 en
validación cruzada para la configuración seleccionada.

Los resultados muestran que los árboles de decisión pueden utilizarse
para clasificar niveles de demanda y que sus reglas permiten interpretar
las relaciones aprendidas entre las variables.

Finalmente, el uso de datos sintéticos permitió desarrollar y evaluar el
modelo en un entorno controlado, aunque será necesario utilizar datos
reales para comprobar su capacidad de generalización.

