# Descripción técnica del dataset – AiTransporteSupervisado

## 1. Origen de los datos

Para desarrollar el modelo de aprendizaje supervisado se construyó un conjunto de datos sintético, debido a que no se dispone de registros históricos reales de demanda de pasajeros para las estaciones utilizadas en el proyecto.

El dataset está inspirado en AiTransporte, una red ficticia de transporte público basada en Cartagena, Colombia.

Los datos fueron generados mediante Python utilizando las bibliotecas NumPy y Pandas.

La generación utiliza una semilla aleatoria de 42 para facilitar la reproducibilidad del experimento.

## 2. Dimensiones del dataset

El conjunto de datos contiene 17.280 observaciones, distribuidas de la siguiente manera:

- 8 estaciones.
- 90 días simulados.
- 24 observaciones horarias por día y estación.

Cada registro representa una observación de una estación durante una hora determinada.

## 3. Descripción de las estaciones

Se definieron ocho estaciones, cada una con un valor base hipotético de demanda:

| Código | Estación | Demanda base |
|---|---|---:|
| E1 | Centro Histórico | 65 |
| E2 | Bocagrande | 58 |
| E3 | Manga | 43 |
| E4 | Getsemaní | 48 |
| E5 | Castillo San Felipe | 55 |
| E6 | Pie de la Popa | 38 |
| E7 | Crespo | 52 |
| E8 | Marbella | 40 |

Estos valores representan supuestos de simulación y no cantidades reales de pasajeros.

## 4. Variables del dataset

| Variable | Tipo | Descripción |
|---|---|---|
| Estacion | Categórica | Identificador de la estación. |
| Hora | Entera | Hora de observación, entre 0 y 23. |
| DiaSemana | Categórica | Día de la semana. |
| EsFinSemana | Binaria | Indica si la observación corresponde al sábado o domingo. |
| Clima | Categórica | Condición climática simulada. |
| EventoCercano | Binaria | Indica la presencia de un evento cercano. |
| Demanda | Categórica | Variable objetivo del modelo. |

## 5. Reglas de generación

La cantidad hipotética de pasajeros se calcula utilizando diferentes factores:

### 5.1. Factor horario

Se establecieron comportamientos diferenciados según la hora:

- Días laborales: mayor demanda entre las 6:00 y 9:00, y entre las 16:00 y 19:00.
- Fines de semana: mayor actividad entre las 10:00 y 18:00.
- Madrugada: menor actividad en ambos escenarios.

### 5.2. Factor del día

Se utiliza un factor de 0,90 durante los fines de semana y 1,00 durante los días laborales.

### 5.3. Factor climático

Se definieron tres condiciones:

| Clima | Probabilidad | Factor |
|---|---:|---:|
| Soleado | 55 % | 1,00 |
| Nublado | 30 % | 0,95 |
| Lluvioso | 15 % | 0,82 |

### 5.4. Eventos cercanos

Se simula la presencia de eventos mediante una variable binaria:

- Sin evento: 90 % de probabilidad.
- Con evento: 10 % de probabilidad.

La presencia de un evento incrementa el factor de demanda en un 35 %.

### 5.5. Variabilidad aleatoria

Se incorpora una variación aleatoria mediante una distribución normal con media 1,0 y desviación estándar 0,12.

Esto permite introducir variabilidad en las observaciones y evitar que todos los registros con las mismas condiciones produzcan exactamente el mismo resultado.

## 6. Construcción de la variable objetivo

La cantidad simulada de pasajeros se utiliza exclusivamente durante la generación del dataset para construir la categoría de demanda.

Se establecieron los siguientes umbrales:

| Pasajeros simulados | Categoría |
|---|---|
| Menos de 45 | Baja |
| Entre 45 y 84 | Media |
| 85 o más | Alta |

La cantidad de pasajeros simulados no se almacena en el CSV ni se utiliza como característica de entrada del clasificador.

Esto permite que el modelo aprenda a partir de las variables disponibles, sin recibir directamente el valor utilizado para construir la etiqueta.

## 7. Distribución de las clases

El dataset generado presenta la siguiente distribución:

| Categoría | Registros | Porcentaje |
|---|---:|---:|
| Baja | 8.811 | 50,99 % |
| Media | 6.711 | 38,84 % |
| Alta | 1.758 | 10,17 % |
| **Total** | **17.280** | **100 %** |

Se observa un desequilibrio entre las categorías, especialmente en la demanda alta.

Esta característica fue considerada durante el entrenamiento y la evaluación mediante división estratificada y métricas como Recall y F1 Macro.

## 8. Limitaciones y supuestos

El dataset presenta las siguientes limitaciones:

1. No contiene mediciones reales de pasajeros.
2. Los valores base de las estaciones son hipotéticos.
3. Los factores horarios y climáticos fueron definidos mediante supuestos.
4. La presencia de eventos se genera aleatoriamente.
5. Las categorías objetivo dependen directamente de las reglas establecidas para la simulación.

Por lo tanto, el modelo permite estudiar el funcionamiento de los árboles de decisión en un escenario controlado, pero sus resultados no deben interpretarse como predicciones validadas de la demanda real del transporte público de Cartagena.

## 9. Herramientas utilizadas

- NumPy: generación de variabilidad aleatoria.
- Pandas: construcción y almacenamiento del dataset.
- Python: implementación de las reglas de simulación.
- Scikit-learn: entrenamiento y evaluación del modelo supervisado.

