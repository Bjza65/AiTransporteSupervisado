# AiTransporteSupervisado

### Clasificación de demanda en estaciones de transporte mediante árboles de decisión

## 1. Descripción del proyecto

AiTransporteSupervisado es un proyecto académico desarrollado para la asignatura de Inteligencia Artificial, enfocado en la aplicación del aprendizaje supervisado mediante árboles de decisión.

El proyecto utiliza como referencia una red ficticia de transporte público inspirada en Cartagena, Colombia, denominada AiTransporte.

Su objetivo es desarrollar un modelo capaz de clasificar el nivel de demanda de las estaciones en tres categorías:

- Baja.
- Media.
- Alta.

Para ello se construyó un conjunto de datos sintético y se implementó un clasificador utilizando la biblioteca Scikit-learn.

## 2. Objetivos

**Objetivo general**

Desarrollar un modelo de aprendizaje supervisado basado en árboles de decisión para clasificar los niveles de demanda de las estaciones de una red ficticia de transporte público.

**Objetivos específicos**

- Construir un conjunto de datos sintético relacionado con el comportamiento de las estaciones.
- Identificar y analizar las variables que intervienen en la clasificación.
- Implementar un modelo de árbol de decisión mediante Scikit-learn.
- Comparar el modelo con un clasificador de referencia.
- Evaluar el rendimiento mediante métricas de clasificación.
- Interpretar las reglas aprendidas por el modelo.

## 3. Tecnologías utilizadas

| Tecnología | Aplicación |
|---|---|
| Python | Desarrollo del proyecto |
| Pandas | Manipulación de datos |
| NumPy | Generación de datos sintéticos |
| Scikit-learn | Entrenamiento y evaluación |
| Matplotlib | Visualización de resultados |
| Joblib | Serialización del modelo |
| Git y GitHub | Control de versiones y colaboración |

## 4. Dataset

Se construyó un dataset sintético de 17.280 registros, considerando:

- 8 estaciones de transporte.
- 90 días simulados.
- 24 observaciones horarias por día y estación.

Cada registro representa una observación de demanda de una estación durante una hora.

### Variables utilizadas

| Variable | Descripción |
|---|---|
| Estacion | Identificador de la estación |
| Hora | Hora de observación |
| DiaSemana | Día de la semana |
| EsFinSemana | Indicador de fin de semana |
| Clima | Condición climática simulada |
| EventoCercano | Indicador de evento cercano |
| Demanda | Categoría objetivo |

La variable objetivo se obtiene a partir de una cantidad interna simulada de pasajeros, calculada mediante factores asociados a la estación, horario, día, clima, eventos y variabilidad aleatoria.

La cantidad simulada de pasajeros no se incluye entre las características utilizadas para entrenar el modelo.

### Distribución de las categorías

| Categoría | Registros | Porcentaje |
|---|---:|---:|
| Baja | 8.811 | 50,99 % |
| Media | 6.711 | 38,84 % |
| Alta | 1.758 | 10,17 % |
| **Total** | **17.280** | **100 %** |

## 5. Metodología de aprendizaje supervisado

El desarrollo se realizó mediante las siguientes etapas:

1. Generación del dataset sintético.
2. Análisis exploratorio de los datos.
3. Separación de características y variable objetivo.
4. Codificación de variables categóricas mediante OneHotEncoder.
5. División estratificada de los datos: 75 % para entrenamiento y 25 % para prueba.
6. Entrenamiento de un DummyClassifier como modelo de referencia.
7. Entrenamiento de un DecisionTreeClassifier.
8. Optimización de hiperparámetros mediante GridSearchCV.
9. Validación cruzada estratificada con cinco particiones.
10. Evaluación del modelo mediante métricas de clasificación y matriz de confusión.

Se utilizó Pipeline de Scikit-learn para integrar el preprocesamiento y el clasificador, evitando ajustar el codificador con información del conjunto de prueba.

## 6. Resultados obtenidos

Se compararon tres configuraciones durante el desarrollo:

| Modelo | Accuracy |
|---|---:|
| DummyClassifier | 51,00 % |
| Árbol de decisión inicial | 73,94 % |
| Árbol de decisión optimizado | 86,88 % |

El árbol optimizado presentó una mejora significativa respecto al clasificador de referencia.

### Métricas del modelo optimizado

| Métrica | Resultado |
|---|---:|
| Accuracy | 86,88 % |
| Precision Macro | 0,82 |
| Recall Macro | 0,84 |
| F1 Macro en validación cruzada | 0,8321 |

### Resultados por categoría

| Categoría | Precision | Recall | F1-score |
|---|---:|---:|---:|
| Baja | 0,92 | 0,93 | 0,93 |
| Media | 0,85 | 0,81 | 0,83 |
| Alta | 0,71 | 0,78 | 0,74 |

La categoría de demanda baja presentó el mejor rendimiento, mientras que la demanda alta mostró una mayor dificultad de clasificación.

### Visualizaciones

El proyecto incluye:

- Distribución general de la demanda.
- Comportamiento por estación.
- Comportamiento por hora.
- Comportamiento según el clima.
- Árbol de decisión.
- Matriz de confusión.
- Reglas aprendidas por el clasificador.

Estas visualizaciones permiten interpretar los patrones presentes en el dataset y el comportamiento del modelo.

## 7. Estructura del proyecto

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
│   ├── DescripcionDataset.md
│   ├── MapaConceptual.md
│   └── AnalisisResultados.md
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 8. Instalación y ejecución

### Requisitos

- Python 3.
- Git.
- Visual Studio Code (recomendado).

### Clonar el repositorio

```bash
git clone https://github.com/Bjza65/AiTransporteSupervisado.git
cd AiTransporteSupervisado
```

### Crear entorno virtual

```bash
python -m venv venv
```

### Activar entorno virtual en Windows

```powershell
.\venv\Scripts\Activate.ps1
```

### Instalar dependencias

```bash
pip install -r requirements.txt
```

### Generar el dataset

```bash
python Scripts/GenerarDataset.py
```

### Ejecutar análisis exploratorio

```bash
python Scripts/AnalizarDataset.py
```

### Entrenar y evaluar el modelo

```bash
python Scripts/EntrenarModelo.py
```

### Ejecutar las pruebas

```bash
python Pruebas/ValidarModelo.py
```

## 9. Limitaciones del proyecto

El conjunto de datos utilizado es sintético y fue generado mediante reglas y supuestos definidos durante el desarrollo.

Por lo tanto:

- No representa registros reales de pasajeros.
- Los patrones dependen de las reglas de simulación.
- Los resultados obtenidos corresponden al escenario experimental.
- El rendimiento no garantiza resultados equivalentes con datos reales.

Para una aplicación en un sistema de transporte operativo sería necesario utilizar registros históricos de pasajeros y realizar nuevas pruebas de validación.

## 10. Conclusiones

El proyecto permitió implementar un modelo de aprendizaje supervisado mediante árboles de decisión para clasificar los niveles de demanda de estaciones de transporte.

La comparación con DummyClassifier permitió establecer una referencia de rendimiento y la optimización de hiperparámetros mejoró la capacidad de clasificación.

Los resultados demuestran la utilidad de los árboles de decisión para estudiar patrones y realizar clasificaciones interpretables dentro de un escenario simulado.

El desarrollo también permitió aplicar conceptos de preparación de datos, entrenamiento, validación, evaluación y control de versiones mediante GitHub.

## 11. Integrantes

Proyecto desarrollado por un equipo de tres integrantes como parte de la actividad académica de Inteligencia Artificial.

- Integrante 1: [Nombre completo]
- Integrante 2: [Nombre completo]
- Integrante 3: [Nombre completo]

## 12. Recursos del proyecto

**Repositorio GitHub:**

https://github.com/Bjza65/AiTransporteSupervisado

**Video de presentación:** [Agregar enlace cuando esté publicado]

**Institución:** [Nombre de la universidad]



