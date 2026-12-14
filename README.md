# AiTransporteSupervisado

## Sistema de clasificación de demanda en estaciones de transporte mediante árboles de decisión

### 1. Descripción del proyecto

AiTransporteSupervisado es un proyecto académico de Inteligencia Artificial que implementa un modelo de aprendizaje supervisado para clasificar los niveles de demanda de estaciones de transporte público.

El proyecto está inspirado en una red ficticia de transporte público de Cartagena, Colombia, denominada AiTransporte.

Se utiliza un algoritmo de árbol de decisión (`DecisionTreeClassifier`) de Scikit-learn para clasificar la demanda en tres categorías:

- Baja.
- Media.
- Alta.

Debido a la ausencia de registros reales de demanda, se construyó un conjunto de datos sintético que representa diferentes condiciones de operación de las estaciones.

### 2. Objetivos

**Objetivo general**

Desarrollar un modelo de aprendizaje supervisado basado en árboles de decisión para clasificar los niveles de demanda de estaciones de transporte público.

**Objetivos específicos**

- Construir un dataset sintético representativo de una red de transporte.
- Analizar las características y distribución de los datos.
- Implementar un clasificador mediante Scikit-learn.
- Evaluar el rendimiento utilizando métricas de clasificación.
- Comparar el modelo con un clasificador de referencia.
- Interpretar las reglas de decisión aprendidas.

### 3. Tecnologías utilizadas

- Python.
- Pandas.
- NumPy.
- Scikit-learn.
- Matplotlib.
- Joblib.
- Git y GitHub.

### 4. Dataset

Se generó un conjunto de datos sintético de 17.280 registros.

La simulación contempla:

- 8 estaciones.
- 90 días simulados.
- 24 horas por día.

Cada registro representa una observación de una estación durante una hora.

**Variables utilizadas**

| Variable | Descripción |
|---|---|
| Estacion | Identificador de la estación. |
| Hora | Hora de la observación. |
| DiaSemana | Día de la semana. |
| EsFinSemana | Indicador de fin de semana. |
| Clima | Condición climática simulada. |
| EventoCercano | Indicador de evento cercano. |
| Demanda | Categoría objetivo. |

La variable objetivo se construye a partir de una cantidad interna simulada de pasajeros, utilizando factores asociados a la estación, horario, día, clima y eventos.

La cantidad simulada de pasajeros no se utiliza como característica de entrada del modelo.

**Distribución de clases**

- Baja: 8.811 registros (50,99 %).
- Media: 6.711 registros (38,84 %).
- Alta: 1.758 registros (10,17 %).

### 5. Metodología

El desarrollo se realizó mediante las siguientes etapas:

1. Generación del dataset sintético.
2. Análisis exploratorio de datos.
3. Separación de características y variable objetivo.
4. Codificación de variables categóricas mediante OneHotEncoder.
5. División estratificada de los datos en entrenamiento (75 %) y prueba (25 %).
6. Entrenamiento de un DummyClassifier como línea base.
7. Entrenamiento y optimización de un DecisionTreeClassifier.
8. Validación cruzada estratificada con cinco particiones.
9. Evaluación mediante métricas de clasificación y matriz de confusión.

Se utilizó un Pipeline de Scikit-learn para integrar el preprocesamiento y el clasificador, evitando ajustar el codificador con información del conjunto de prueba.

### 6. Resultados

El modelo de referencia DummyClassifier obtuvo un Accuracy de 51,00 %.

El árbol de decisión optimizado obtuvo los siguientes resultados sobre el conjunto de prueba:

| Métrica | Resultado |
|---|---:|
| Accuracy | 86,88 % |
| Precision Macro | 0,82 |
| Recall Macro | 0,84 |
| F1 Macro | 0,83 |

La validación cruzada obtuvo un F1 Macro promedio de 0,8321.

**Resultados por categoría**

| Categoría | Precision | Recall | F1-score |
|---|---:|---:|---:|
| Baja | 0,92 | 0,93 | 0,93 |
| Media | 0,85 | 0,81 | 0,83 |
| Alta | 0,71 | 0,78 | 0,74 |

La matriz de confusión y la visualización del árbol se encuentran en la carpeta `Resultados`.

### 7. Estructura del proyecto

```text
AiTransporteSupervisado/
│
├── Datos/
│   └── DemandaEstaciones.csv
│
├── Modelos/
│   └── ModeloDemanda.pkl
│
├── Resultados/
│   ├── ArbolDecision.png
│   ├── MatrizConfusion.png
│   ├── DistribucionDemanda.png
│   ├── DemandaPorEstacion.png
│   ├── DemandaPorHora.png
│   ├── DemandaPorClima.png
│   └── ReglasDecision.txt
│
├── Scripts/
│   ├── GenerarDataset.py
│   ├── AnalizarDataset.py
│   └── EntrenarModelo.py
│
├── Pruebas/
│   └── ValidarModelo.py
│
├── Documentación/
│
├── requirements.txt
├── .gitignore
└── README.md
```

### 8. Ejecución del proyecto

**Crear entorno virtual**

```bash
python -m venv venv
```

**Activar entorno virtual en Windows**

```powershell
.\venv\Scripts\Activate.ps1
```

**Instalar dependencias**

```bash
pip install -r requirements.txt
```

**Generar dataset**

```bash
python Scripts/GenerarDataset.py
```

**Realizar análisis exploratorio**

```bash
python Scripts/AnalizarDataset.py
```

**Entrenar y evaluar el modelo**

```bash
python Scripts/EntrenarModelo.py
```

**Ejecutar pruebas**

```bash
python Pruebas/ValidarModelo.py
```

### 9. Limitaciones

El conjunto de datos utilizado es completamente sintético. Sus registros y etiquetas se construyeron mediante reglas de simulación y supuestos definidos durante el desarrollo.

Por lo tanto, los resultados obtenidos representan el comportamiento del modelo sobre datos simulados y no constituyen una predicción validada de la demanda real del transporte público de Cartagena.

Para una aplicación real sería necesario disponer de registros históricos de pasajeros, horarios, condiciones operativas y otros factores relevantes.

### 10. Autores

Proyecto desarrollado por un equipo de tres integrantes como parte de la actividad académica de Inteligencia Artificial sobre aprendizaje supervisado mediante árboles de decisión.

**Repositorio:** [Agregar enlace de GitHub]

**Video de presentación:** [Agregar enlace del video]

**Institución:** [Agregar nombre de la universidad]

