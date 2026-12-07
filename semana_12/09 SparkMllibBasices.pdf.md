# 09 SparkMllibBasices.pdf

Introducción a MLLIB

![](09 SparkMllibBasices_files/img-001-001.png)

Historia de MLlib

•

### Mlbase (2012)

• Comenzó en AMPLab • Objetivo: facilitar el aprendizaje automático distribuido •

### MLlib ingresa en Spark v0.8 (2013)

• Una de las cuatro grandes bibliotecas desarrolladas sobre Spark. • Una buena cobertura de algoritmos de aprendizaje automático distribuido. •

### Una nueva API de alto nivel para MLlib (2015)

• spark.ml Proporciona una API de nivel superior construida sobre DataFrames para construir pipelines de ML.

![](09 SparkMllibBasices_files/img-002-001.png)

![](09 SparkMllibBasices_files/img-002-002.png)

![](09 SparkMllibBasices_files/img-002-003.png)

![](09 SparkMllibBasices_files/img-002-004.png)

Misión MLlib

•

## Hacer que el aprendizaje automático práctico sea

## escalable y sencillo

• Los datos son desordenados y a menudo provienen de múltiples fuentes. • La selección de características y el ajuste de parámetros son muy importantes. • Un modelo debe tener un buen rendimiento en producción. •

## ¿Cómo logró MLlib el objetivo de escalabilidad?

Implementando algoritmos de aprendizaje automático distribuidos mediante Spark

![](09 SparkMllibBasices_files/img-003-001.png)

Conceptos básicos

• Que es ML distribuido?

• Como se diferencia del no distribuído?

• ¿Cómo evaluar el rendimiento de los algoritmos de ML distribuido?

![](09 SparkMllibBasices_files/img-004-001.png)

Que es ML distribuido?

• ¡Un tema candente! Muchos sinonimos: • Machine learning escalable • Machine learning a gran escala • Machine Learning para Big Data

•

## Echa un vistazo a estos cursos si quieres aprender más

información teórica. • SML: Scalable Machine Learning (UC Berkeley, 2012) • Large-scale Machine Learning (NYU, 2013) • Scalable Machine Learning (edX, 2015)

![](09 SparkMllibBasices_files/img-005-001.png)

Una explicación intuitiva

F • Los datos suelen tener forma de tabla. • N: # de ejemplos de entrenamiento (e.g., tweets, images) • F: # de características(e.g., bag of words, color histogram) •

## Un algoritmo ML puede considerarse como un

N

## proceso que convierte la tabla en un modelo

• Se verá más adeltante •

## El aprendizaje automático distribuido estudia

## cómo hacer que el proceso funcione para los

siguientes casos : • Big N, Small F • Small N, Big F • Big N, Big F

![](09 SparkMllibBasices_files/img-006-001.png)

En que se diferencia de ML no distribuido?

• Requiere almacenamiento y acceso distribuidos a datos. • Gracias a HDFS y Spark!

• La comunicación de red suele ser el cuello de botella. • El aprendizaje automático no distribuido se centra en reducir el tiempo de CPU y el coste de E/S, pero el aprendizaje automático distribuido suele buscar reducir la comunicación de red.

• Más opciones de diseño. • Difusión • Almacenamiento en caché (¿qué resultados intermedios deben almacenarse en caché?). • Paralelización (¿qué parte de un algoritmo de aprendizaje automático debe paralelizarse?). …

![](09 SparkMllibBasices_files/img-007-001.png)

Métricas de rendimiento del aprendizaje

automático distribuido

• Considerar el escenario: • Desarrolla una aplicación de aprendizaje automático con MLlib y la implementa en el producto de su empresa. Funciona bastante bien. Pero después de un tiempo… ideal p u d e e

### Aceleración

1. p s • Su jefe dijo: # of machines “Algunos clientes se quejaron de que nuestro producto es lento. ¿Cuánto podemos mejorar la velocidad comprando más máquinas?”

### 2. Escalamiento

t u ideal o e • Su jefe dijo: “Cada vez más clientes prefieren usar nuestro producto. l a c s Pero, al mismo tiempo, recopilaremos y procesaremos más datos de # of machines and data size clientes. ¿Cuántas máquinas nuevas necesitamos comprar para mantener la misma velocidad?”

![](09 SparkMllibBasices_files/img-008-001.png)

Objetivo de MLlib

Haciendo que el aprendizaje automático práctico sea escalable y sencillo • Los datos son desordenados y a menudo provienen de múltiples fuentes • La selección de características y el ajuste de parámetros son muy importantes • Un modelo debe tener un buen rendimiento en producción ¿Cómo logró MLlib el objetivo de escalabilidad? • Implementando algoritmos de aprendizaje automático distribuido con Spark ¿Cómo logró MLlib el objetivo de facilidad de uso? • La nueva API de ML Pipeline

![](09 SparkMllibBasices_files/img-009-001.png)

Flujo de trabajo

### Objetivo

Load Extract Train Dataset Model Data Features Model

![](09 SparkMllibBasices_files/img-010-001.png)

Flujo complejo

### Our goal

Load Train Extract Dataset Model Data Model Features

Los datos a menudo Esto requiere Hay muchos provienen de mucho trabajo de algoritmos y múltiples fuentes transformación de parámetros de ML datos. para elegir

![](09 SparkMllibBasices_files/img-011-001.png)

Puntos criticos

### 1. Se generarán muchos RDD a lo largo de todo el proceso. Manipular y gestionar estos

RDD es una tarea ardua. En la etapa de selección de características, a menudo necesitamos realizar operaciones de selección, proyección, agregación, agrupación por y unión en los RDD. 2. Escribir el flujo de trabajo como un script dificulta su reutilización. Los datos suelen cambiar con el tiempo. Necesitamos iterar sobre el flujo de trabajo anterior para que funcione con nuevos conjuntos de datos.

### 3. Un flujo de trabajo de aprendizaje automático tiene muchos parámetros. Ajustarlos es

una tarea ardua. Casi todas las etapas del flujo de trabajo tienen parámetros que ajustar (por ejemplo, número de características, número de iteraciones, tamaño del paso, tamaño del gramo, parámetro de regularización).

![](09 SparkMllibBasices_files/img-012-001.png)

La nueva API Pipeline

• Punto critico 1: M anipular y gestionar muchos RDD es doloroso. • Idea base: Uso de DataFrame (en lugar de RDD) para representar el conjunto de datos ML • DataFrame agrega esquema y operaciones relacionales en RDD. Facil de manipular Facil de manejar

VS. VS.

![](09 SparkMllibBasices_files/img-013-001.png)

![](09 SparkMllibBasices_files/img-013-002.png)

![](09 SparkMllibBasices_files/img-013-003.png)

![](09 SparkMllibBasices_files/img-013-004.png)

![](09 SparkMllibBasices_files/img-013-005.png)

The new ML pipeline API (cont’d)

• Punto crítico 2 : escribir como un guión dificulta la reutilización del flujo de trabajo. • Idea basica: Abstraer las etapas de ML en dos componentes • Transformer: → DataFrame DataFrame • Estimator: → DataFrame Model •

### Una tubería consta de una secuencia de Transformadores y Estimadores

• Crear nuevo pipeline: pipeline = Pipeline(stages=[Transformer1, Transformer2, Estimator]) • Aplicar un pipeline a undataset: model = pipeline.fit(dataset) •

### Usar estimado diferente

pipeline’ = Pipeline(stages=[ Transformer1’ , Transformer2, Estimator]) •

### Aplicar a nuevo dataset

model' = pipeline’.fit(new -dataset)

![](09 SparkMllibBasices_files/img-014-001.png)

Las nueva API Pipeline

• Punto crítico 3: Ajustar parámetros es pesado • Idea básica: grid search and cross validation • La búsqueda en cuadrícula enumera todas las combinaciones posibles de parámetros

### Grid Search

numFeatures = 10, 100, 1000 (10, 0.1), (10, 0.01), (100, 0.1), (100, 0.01), (1000, 0.1), (1000, 0.01) regParam = 0.1, 0.01

![](09 SparkMllibBasices_files/img-015-001.png)

Las nueva API Pipeline

• Punto crítico 3: Ajustar parámetros es pesado • Idea básica: grid search and cross validation • La búsqueda en cuadrícula enumera todas las combinaciones posibles de parámetros • La validación cruzada evalúa qué combinación funciona mejor

### pliegue 3

### pliegue 2

### pliegue 1

dataset training testing training testing training testing

### Cross Validation

### (3 folds)

evaluation metric evaluation metric evaluation metric

Average metric

![](09 SparkMllibBasices_files/img-016-001.png)

spark.mllib vs. spark.ml

### Ventajas de spark.ml

• spark.mllib es la antigua API de aprendizaje automático de Spark. Se centra únicamente en la escalabilidad del aprendizaje automático.spark.ml es la nueva API de aprendizaje automático de Spark. Se centra en la escalabilidad y la facilidad de uso del aprendizaje automático.

### Desventajas de spark.mls

• park.ml contiene menos algoritmos de aprendizaje automático que spark.mllib.

### ¿Cómo elegir cuál usar en tus tareas?

Usa spark.ml en la Tarea 1.Usa spark.mllib o spark.ml en otras tareas.

![](09 SparkMllibBasices_files/img-017-001.png)

Spark ML Introducción

• Apache Spark es un sistema de computación en clúster rápido y de propósito general. Proporciona API de alto nivel en Java, Scala, Python y R, y un motor optimizado compatible con gráficos de ejecución general. También es compatible con un amplio conjunto de herramientas de alto nivel, como Spark SQL para SQL y procesamiento de datos estructurados, MLlib para aprendizaje automático, GraphX ​​para procesamiento de gráficos y Spark Streaming. • MLlib es la biblioteca escalable de aprendizaje automático de Spark, compuesta por algoritmos y utilidades de aprendizaje comunes, que incluyen clasificación, regresión, agrupamiento en clústeres, filtrado colaborativo, reducción de dimensionalidad y primitivas de optimización subyacentes. • spark.ml es un nuevo paquete introducido en Spark 1.2, cuyo objetivo es proporcionar un conjunto uniforme de API de alto nivel que ayuden a los usuarios a crear y optimizar procesos de aprendizaje automático prácticos.

![](09 SparkMllibBasices_files/img-018-001.png)

Integración de modelos Spark y datos de transmisión: diseño sugerido

Spark Model

### I/P

SparkMl model O/P Convert datainto JsonData trained with spark Predicted sparkdataframe string dataframe Output

Model Service De-serialize SerialiseModel

### Protobuf

Protobuf I/Pand O/P

### I/P

InvokeTrained Andreturn Model Output

Kafka Data Pipeline Kafka consumer Serialize consumed De-serialize Datastored consumesdata JSONdatastringto Streaming Protobuf Output onKafka fromKafka topic protobuf binary and data( Kafka andconsume Topic using Kafka InvokeModel producer) modeloutput consumerAPI service

![](09 SparkMllibBasices_files/img-019-001.png)

Machine learning con Spark

![](09 SparkMllibBasices_files/img-020-001.png)

Resumen

Apache Spark se define como un motor rápido y general para el procesamiento de datos a gran escala y se ha vuelto muy popular desde su creación. Una de las características clave de Spark es que incluye un conjunto de bibliotecas integradas. Una de ellas es MLlib, la biblioteca de aprendizaje automático de Spark. El aprendizaje automático es un campo consolidado de la ciencia de datos que estudia los algoritmos para aprender y predecir datos. MLlib incorpora estos algoritmos a Spark. En esta presentación se presenta una breve descripción general de Spark y el aprendizaje automático, y mostraremos cómo beneficiarse de ambos mundos.

![](09 SparkMllibBasices_files/img-021-001.png)

Definición de Machine Learning

• El aprendizaje automático explora el estudio y la construcción de algoritmos que pueden aprender de los datos y realizar predicciones sobre ellos. • Fuente: https://en.wikipedia.org/wiki/Machine_learning

![](09 SparkMllibBasices_files/img-022-001.png)

![](09 SparkMllibBasices_files/img-022-002.png)

![](09 SparkMllibBasices_files/img-022-003.png)

Definición de Machine Learning

• Los algoritmos de aprendizaje automático crean modelos basados ​​en ejemplos del conjunto de entrenamiento (observaciones).

Model Observations • Los modelos hacen predicciones o decisiones basadas en datos.

Predictions Data Trained Model

![](09 SparkMllibBasices_files/img-023-001.png)

![](09 SparkMllibBasices_files/img-023-002.png)

![](09 SparkMllibBasices_files/img-023-003.png)

![](09 SparkMllibBasices_files/img-023-004.png)

![](09 SparkMllibBasices_files/img-023-005.png)

![](09 SparkMllibBasices_files/img-023-006.png)

Machine Learning Casos de uso

Casos de uso de aprendizaje automático: • Clasificación : clasificar las observaciones en dos o más clases (clasificación binaria).Ejemplos: Detección de spam, detección de fraude, clasificación de clientes. • Regresión : similar a la clasificación, pero el resultado es continuo en lugar de discreto. Ejemplos: Estimación del precio futuro de las acciones, pronóstico del tiempo. • Agrupamiento : dividir las observaciones en grupos desconocidos de antemano. Ejemplos: Búsqueda de patrones comunes, minería de datos exploratoria, segmentación de clientes, detección de anomalías.

![](09 SparkMllibBasices_files/img-024-001.png)

![](09 SparkMllibBasices_files/img-024-002.png)

![](09 SparkMllibBasices_files/img-024-003.png)

![](09 SparkMllibBasices_files/img-024-004.png)

Machine Learning Algoritmos

• Familias básicas de algoritmos: • Aprendizaje supervisado: Creación de un modelo a partir de observaciones con clasificación conocida. Usualmente utilizado para clasificación y regresión. Ejemplos: Árboles de decisión, Redes neuronales, Vecino más cercano. • Aprendizaje no supervisado: Exploración de las observaciones y agrupación según sus propiedades. Usualmente utilizado para agrupamiento. Ejemplos: k- medias, agrupamiento jerárquico (dendrogramas), Análisis de Componentes Principales

![](09 SparkMllibBasices_files/img-025-001.png)

![](09 SparkMllibBasices_files/img-025-002.png)

![](09 SparkMllibBasices_files/img-025-003.png)

Acciones en Machine Learning

1. Extracción y preprocesamiento de datos : obtención de los datos de la fuente (archivos, bases de datos, etc.) 2. Transformaciones : conversión, modificación y formato de las características 3. Selección : selección de las características y subconjunto de datos 4. Modelado: selección del modelo, construcción del modelo y ajuste 5. Pruebas: evaluación del modelo 6. Implementación: implementación del modelo 7. Predicciones: uso del modelo para realizar predicciones 8. Monitoreo y mantenimiento: evaluación y actualización del modelo si es necesario

![](09 SparkMllibBasices_files/img-026-001.png)

Spark MLlib

![](09 SparkMllibBasices_files/img-027-001.png)

![](09 SparkMllibBasices_files/img-027-002.png)

Resumen Spark MLlib

• MLlib: la biblioteca de aprendizaje automático de Spark • Consta de dos paquetes (API): • spark.mllib: API original basada en RDD • En modo de mantenimiento desde la versión 2.0, su eliminación está prevista para la versión 3.0 • Algunos de los algoritmos que se utilizaban en spark.ml • No confundir con Spark MLlib • spark.ml: una API uniforme de alto nivel basada en DataFrames • API de aprendizaje automático principal: ruta recomendada para nuevos desarrollos • Añade el concepto de canalización: extractores de características, transformadores y estimadores • Más fácil de usar, más flexible y escalable • Inspirado en scikit-learn • Implementado en Spark 1.2 (2015)

![](09 SparkMllibBasices_files/img-028-001.png)

Spark MLlib spark.ml

• Principales conceptos • DataFrames (DF) – usado para ML data • Facil importación/exportación de data • Flexible para operaciones y optimizaciones • Puntos etiquetados: una fila asociada con una etiqueta (clasificación) o respuesta (regresión) en el aprendizaje supervisado. • Pipelines – combinar múltiples algoritmos en un único flujo de trabajo • Similar a los procedimientos ML • Consiste en etapas en forma de gráfico acíclico dirigido (DAG) en orden topológico basado en los nombres de las columnas de entrada y salida de cada etapa. • Compuesto por: • Transformers – transformar un DF en otro DF • Estimators – en un DF para producir un transformador • Pipeline es un estimador.

![](09 SparkMllibBasices_files/img-029-001.png)

Spark MLlib

spark.ml - transformers •

## Transformers

• Transformar un DataFrame en otro DataFrame añadiendo una o más columnas (recuerde la inmutabilidad). • Ejemplo: un modelo aprendido transforma un DataFrame con características en un DataFrame con prediccion

### F1 F2 F3 F1 F2 F3 Prediction

Transformer Transform

• Implementar la función transform() • spark.ml brinda algoritmos para: • Extraction – TF (Term Freq), IDF (inverse document freq), Word2Vec, CountVectorizer • Transformation – Tokenizer, PCA, StringIndexer, IndexToString, SQLTransformer, … • Selection – VectorSlicer, RFormula, ChiSqSelector

![](09 SparkMllibBasices_files/img-030-001.png)

Spark MLlib

spark.ml - estimators

•

## Estimators

• encajar en un DataFrame para producir un transformador (modelo) • Ejemplo: un algoritmo de aprendizaje se entrena en DF y produce un modelo

### F1 F2 F3

Estimator Transformer fit • Implementa la función fit • Recordar que pipeline es un estimator • spark.ml brinda algoritmos para: • Classification and Regression – Logistic regression, Decision Trees, Ensembles of Trees (Random Forests, Gradient-boosted Trees), Multilayer perceptron, One-vs-Rest, Naïve Bayes, Generalized Linear Regression • Clustering – k-means, Latent Dirichlet allocation (LDA)

![](09 SparkMllibBasices_files/img-031-001.png)

Spark MLlib spark.ml - pipelines

•

## Pipelines

• Una cadena de transformadores y estimadores. • Pipeline es un estimador. • Representa un flujo de trabajo de aprendizaje automático. • Secuencia de instancias de PipelineStage añadidas por SetStages() para su ejecución en orden. • Para las etapas de Transformador, se llama a transform() en un DataFrame. • Para las etapas de Estimador, se llama a fit() para generar un Transformador que forma parte del modelo ajustado (PipelineModel). Si hay más etapas, se llama a transform() de Transformador en un DataFrame.

![](09 SparkMllibBasices_files/img-032-001.png)

Spark MLlib spark.ml - pipelines

Transformer 1 Estimator Transformer 2 Transform Transform

fit Training Model

Transformer 1 Transformer 2 Model Transform Transform

Predictions Testing/Predictions Transform

![](09 SparkMllibBasices_files/img-033-001.png)

import org.apache.spark.sql.SparkSession import org.apache.spark.ml.Pipeline import org.apache.spark.ml.classification.LogisticRegression import org.apache.spark.ml.feature.

{Tokenizer, HashingTF}

import org.apache.spark.sql.Row

![](09 SparkMllibBasices_files/img-034-001.png)

![](09 SparkMllibBasices_files/img-034-002.png)

val training = data.toDF("id", "texto", "label") // Etapa 1: Transformador - Tokenizer val tokenizer = new Tokenizer() .setInputCol("texto") .setOutputCol("palabras") // Etapa 2: Transformador - HashingTF (convierte palabras en vector) val hashingTF = new HashingTF() .setInputCol("palabras") .setOutputCol("features") .setNumFeatures(1000)

// Etapa 3: Estimador - Logistic Regression val lr = new LogisticRegression() .setMaxIter(10) .setRegParam(0.01)

![](09 SparkMllibBasices_files/img-035-001.png)

![](09 SparkMllibBasices_files/img-035-002.png)

// Crear pipeline con 3 etapas val pipeline = new Pipeline().setStages(Array(tokenizer, hashingTF, lr))

// Entrenar modelo val model = pipeline.fit(training) // Datos nuevos para predecir val test = Seq( (4L, "Gratis ahora"), (5L, "Nos reunimos luego") ).toDF("id", "texto") // Aplicar modelo val predictions = model.transform(test) // Mostrar resultados predictions.select("id", "texto", "probability", "prediction").show()

![](09 SparkMllibBasices_files/img-036-001.png)

![](09 SparkMllibBasices_files/img-036-002.png)

Spark MLlib spark.ml - algoritmos

• Logistic Regression • Decision Tree Classifier Random Forest Classifier • • Multilayer Perceptron (MLP) • Linear Regression • SVM • KMEANS

![](09 SparkMllibBasices_files/img-037-001.png)
