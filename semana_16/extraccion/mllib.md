# MLlib - extraccion de la presentacion `semana_12/09 SparkMllibBasices.pdf`

Numeracion: "pag. N" = numero de pagina del PDF.
Nota: el PDF tiene 37 paginas; esta parte cubre las paginas 1-20.

## Pag. 1
- Titulo: "Introduccion a MLLIB".

## Pag. 2 - Historia de MLlib
- **Mlbase (2012)**: comenzo en AMPLab. Objetivo: facilitar el aprendizaje automatico distribuido.
- **MLlib ingresa en Spark v0.8 (2013)**: una de las cuatro grandes bibliotecas desarrolladas sobre Spark; buena cobertura de algoritmos de aprendizaje automatico distribuido.
- **Nueva API de alto nivel para MLlib (2015)**: `spark.ml`, API de nivel superior construida sobre DataFrames para construir pipelines de ML.
- Diagramas (captura):
  - Pila de Mlbase: ML Optimizer / MLI / MLlib / Apache Spark.
  - Pila de Spark: Spark SQL, Spark Streaming, MLlib (machine learning, resaltada), GraphX (graph), sobre Apache Spark.

## Pag. 3 - Mision de MLlib
- Hacer que el aprendizaje automatico practico sea **escalable y sencillo**.
  - Los datos son desordenados y a menudo provienen de multiples fuentes.
  - La seleccion de caracteristicas y el ajuste de parametros son muy importantes.
  - Un modelo debe tener un buen rendimiento en produccion.
- Pregunta de la diapositiva: "Como logro MLlib el objetivo de escalabilidad?"
  - Respuesta de la diapositiva: implementando algoritmos de aprendizaje automatico distribuidos mediante Spark.

## Pag. 4 - Conceptos basicos (preguntas)
- Que es ML distribuido?
- Como se diferencia del no distribuido?
- Como evaluar el rendimiento de los algoritmos de ML distribuido?

## Pag. 5 - Que es ML distribuido?
- "Un tema candente!" Sinonimos: machine learning escalable; machine learning a gran escala; Machine Learning para Big Data.
- Cursos citados para aprender mas teoria: SML: Scalable Machine Learning (UC Berkeley, 2012); Large-scale Machine Learning (NYU, 2013); Scalable Machine Learning (edX, 2015).

## Pag. 6 - Una explicacion intuitiva
- Los datos suelen tener forma de tabla (diagrama N x F en captura):
  - N: numero de ejemplos de entrenamiento (p. ej., tweets, imagenes).
  - F: numero de caracteristicas (p. ej., bag of words, histograma de color).
- Un algoritmo de ML puede considerarse como un proceso que convierte la tabla en un modelo (se vera mas adelante).
- El aprendizaje automatico distribuido estudia como hacer que el proceso funcione para los casos:
  - Big N, Small F
  - Small N, Big F
  - Big N, Big F

## Pag. 7 - En que se diferencia de ML no distribuido?
- Requiere almacenamiento y acceso distribuidos a datos (gracias a HDFS y Spark).
- **La comunicacion de red suele ser el cuello de botella.**
  - El ML no distribuido se centra en reducir el tiempo de CPU y el coste de E/S.
  - El ML distribuido suele buscar reducir la comunicacion de red.
- Mas opciones de diseno: difusion (broadcast); almacenamiento en cache (que resultados intermedios deben almacenarse en cache?); paralelizacion (que parte de un algoritmo de ML debe paralelizarse?).

## Pag. 8 - Metricas de rendimiento del aprendizaje automatico distribuido
- Escenario: una empresa desarrolla una aplicacion de ML con MLlib y la implementa en su producto. Funciona bastante bien, pero despues de un tiempo...
- **1. Aceleracion** (grafico speedup vs. # of machines, con linea "ideal"). Pregunta del jefe: "Algunos clientes se quejaron de que nuestro producto es lento. Cuanto podemos mejorar la velocidad comprando mas maquinas?"
- **2. Escalamiento** (grafico scaleout vs. # of machines and data size, con linea "ideal" horizontal). Pregunta del jefe: "Cada vez mas clientes prefieren usar nuestro producto. Pero, al mismo tiempo, recopilaremos y procesaremos mas datos de clientes. Cuantas maquinas nuevas necesitamos comprar para mantener la misma velocidad?"

## Pag. 9 - Objetivo de MLlib
- Haciendo que el aprendizaje automatico practico sea escalable y sencillo.
  - Los datos son desordenados y a menudo provienen de multiples fuentes.
  - La seleccion de caracteristicas y el ajuste de parametros son muy importantes.
  - Un modelo debe tener un buen rendimiento en produccion.
- Como logro MLlib la escalabilidad? -> Implementando algoritmos de ML distribuido con Spark.
- Como logro MLlib la facilidad de uso? -> La nueva API de **ML Pipeline**.

## Pag. 10 - Flujo de trabajo
- Diagrama (captura): Dataset -> [Load Data] -> [Extract Features] -> [Train Model] -> Model. Etiqueta: "Objetivo".

## Pag. 11 - Flujo complejo
- Mismo diagrama con globos de comentario ("Our goal"):
  - Load Data: "Los datos a menudo provienen de multiples fuentes".
  - Extract Features: "Esto requiere mucho trabajo de transformacion de datos".
  - Train Model: "Hay muchos algoritmos y parametros de ML para elegir".

## Pag. 12 - Puntos criticos
1. Se generaran **muchos RDD** a lo largo de todo el proceso. Manipular y gestionar estos RDD es una tarea ardua. En la etapa de seleccion de caracteristicas a menudo hay que realizar operaciones de seleccion, proyeccion, agregacion, agrupacion por y union en los RDD.
2. **Escribir el flujo de trabajo como un script dificulta su reutilizacion.** Los datos suelen cambiar con el tiempo; hay que iterar sobre el flujo para que funcione con nuevos conjuntos de datos.
3. **Un flujo de ML tiene muchos parametros. Ajustarlos es una tarea ardua.** Casi todas las etapas tienen parametros que ajustar (p. ej., numero de caracteristicas, numero de iteraciones, tamano del paso, "tamano del gramo" tal como aparece en la diapositiva, parametro de regularizacion).

## Pag. 13 - La nueva API Pipeline (punto critico 1)
- Punto critico 1: manipular y gestionar muchos RDD es doloroso.
- Idea base: usar **DataFrame** (en lugar de RDD) para representar el conjunto de datos de ML. DataFrame agrega esquema y operaciones relacionales sobre RDD.
- Comparacion (captura):
  - "Facil de manejar": `rdd.filter(lambda x: x[1] > 30)` vs. `df.filter("age > 30")`.
  - "Facil de manipular": `rdd.map(...).reduceByKey(...).map(...).collect()` (varias lineas) vs. `df.groupby("name").avg("score").collect()`.

## Pag. 14 - The new ML pipeline API (cont'd) (punto critico 2)
- Punto critico 2: escribir como un guion dificulta la reutilizacion del flujo de trabajo.
- Idea basica: **abstraer las etapas de ML en dos componentes**:
  - **Transformer**: DataFrame -> DataFrame.
  - **Estimator**: DataFrame -> Model.
- Una **tuberia (pipeline)** consta de una secuencia de Transformadores y Estimadores.
- Codigo (captura) con las acciones:
  - Crear nuevo pipeline: `pipeline = Pipeline(stages=[Transformer1, Transformer2, Estimator])`
  - Aplicar un pipeline a un dataset: `model = pipeline.fit(dataset)`
  - Usar estimador diferente: `pipeline' = Pipeline(stages=[Transformer1', Transformer2, Estimator])`
  - Aplicar a nuevo dataset: `model' = pipeline'.fit(new-dataset)`

## Pag. 15 - Las nueva API Pipeline (punto critico 3: grid search)
- Punto critico 3: ajustar parametros es pesado.
- Idea basica: **grid search** y **cross validation**.
- La busqueda en cuadricula (grid search) enumera todas las combinaciones posibles de parametros.
- Ejemplo (captura): numFeatures = 10, 100, 1000; regParam = 0.1, 0.01 -> Grid Search -> (10, 0.1), (10, 0.01), (100, 0.1), (100, 0.01), (1000, 0.1), (1000, 0.01).

## Pag. 16 - Las nueva API Pipeline (cross validation)
- Misma idea de grid search y cross validation.
- La validacion cruzada evalua que combinacion funciona mejor.
- Diagrama (captura): dataset dividido en 3 pliegues (Cross Validation, 3 folds). En cada pliegue se entrena (training) con 2 bloques y se prueba (testing) con 1; cada uno produce una "evaluation metric"; las metricas se promedian -> "Average metric".

## Pag. 17 - spark.mllib vs. spark.ml
- **Ventajas de spark.ml**: spark.mllib es la antigua API de ML de Spark y se centra unicamente en la escalabilidad. spark.ml es la nueva API y se centra en la escalabilidad y la facilidad de uso.
- **Desventajas de spark.ml** (texto de la diapositiva, con la errata "spark.mls" incluida): contiene menos algoritmos de ML que spark.mllib.
- Como elegir: "Usa spark.ml en la Tarea 1. Usa spark.mllib o spark.ml en otras tareas."

## Pag. 18 - Spark ML Introduccion
- **Apache Spark**: sistema de computacion en cluster rapido y de proposito general; APIs de alto nivel en Java, Scala, Python y R; motor optimizado; compatible con Spark SQL, MLlib, GraphX y Spark Streaming.
- **MLlib**: biblioteca escalable de ML de Spark, con algoritmos y utilidades comunes: clasificacion, regresion, agrupamiento en clusteres (clustering), filtrado colaborativo, reduccion de dimensionalidad y primitivas de optimizacion subyacentes.
- **spark.ml**: nuevo paquete introducido en Spark 1.2, cuyo objetivo es proporcionar un conjunto uniforme de APIs de alto nivel que ayuden a crear y optimizar procesos de ML practicos.

## Pag. 19 - Integracion de modelos Spark y datos de transmision: diseno sugerido
Diagrama de tres capas (captura):
- **Spark Model**: I/P Json Data string -> "Convert data into spark dataframe" -> "Spark ML model trained with spark dataframe" -> O/P Predicted Output.
- **Model Service**: Protobuf I/P -> "De-serialize Protobuf I/P and invoke trained model" -> "Serialise model O/P and return output".
- **Kafka Data Pipeline**: Streaming data (Kafka producer) -> "Data stored on Kafka Topic" -> "Kafka consumer consumes data from Kafka topic using Kafka consumer API" -> "Serialize consumed JSON data string to protobuf binary and invoke Model service" -> "De-serialize Protobuf Output and consume model output".
- Flechas en ambos sentidos entre las capas.

## Pag. 20 - Seccion "Machine learning con Spark"
- Solo titulo de la seccion.

## Pag. 21 - Resumen
- Apache Spark se define como un motor rapido y general para el procesamiento de datos a gran escala; una de sus caracteristicas clave es incluir bibliotecas integradas, entre ellas MLlib.
- El aprendizaje automatico es un campo consolidado de la ciencia de datos que estudia los algoritmos para aprender y predecir datos. MLlib incorpora estos algoritmos a Spark.
- La presentacion da una breve descripcion general de Spark y del aprendizaje automatico, y muestra como beneficiarse de ambos mundos.

## Pag. 22 - Definicion de Machine Learning
- El aprendizaje automatico explora el estudio y la construccion de algoritmos que pueden aprender de los datos y realizar predicciones sobre ellos. Fuente citada: Wikipedia (Machine learning).
- Ilustraciones (captura): una persona leyendo, y un pizarron "Business Plan" con el flujo "Does it work? Yes -> $ / No".

## Pag. 23 - Definicion de Machine Learning (continuacion)
- Los algoritmos de ML crean modelos basados en ejemplos del conjunto de entrenamiento (observaciones).
- Los modelos hacen predicciones o decisiones basadas en datos.
- Diagramas (captura): Observaciones -> (flecha) -> Model; Data -> Trained Model (con signo de interrogacion) -> Predictions.

## Pag. 24 - Machine Learning: casos de uso
- **Clasificacion**: clasificar las observaciones en dos o mas clases (clasificacion binaria). Ejemplos: deteccion de spam, deteccion de fraude, clasificacion de clientes.
- **Regresion**: similar a la clasificacion, pero el resultado es continuo en lugar de discreto. Ejemplos: estimacion del precio futuro de las acciones, pronostico del tiempo.
- **Agrupamiento (clustering)**: dividir las observaciones en grupos desconocidos de antemano. Ejemplos: busqueda de patrones comunes, mineria de datos exploratoria, segmentacion de clientes, deteccion de anomalias.

## Pag. 25 - Machine Learning: algoritmos
- Familias basicas:
  - **Aprendizaje supervisado**: creacion de un modelo a partir de observaciones con clasificacion conocida. Usualmente para clasificacion y regresion. Ejemplos: arboles de decision, redes neuronales, vecino mas cercano.
  - **Aprendizaje no supervisado**: exploracion de las observaciones y agrupacion segun sus propiedades. Usualmente para agrupamiento. Ejemplos: k-medias, agrupamiento jerarquico (dendrogramas), Analisis de Componentes Principales.

## Pag. 26 - Acciones en Machine Learning
1. Extraccion y preprocesamiento de datos: obtencion de los datos de la fuente (archivos, bases de datos, etc.).
2. Transformaciones: conversion, modificacion y formato de las caracteristicas.
3. Seleccion: seleccion de las caracteristicas y subconjunto de datos.
4. Modelado: seleccion del modelo, construccion del modelo y ajuste.
5. Pruebas: evaluacion del modelo.
6. Implementacion: implementacion del modelo.
7. Predicciones: uso del modelo para realizar predicciones.
8. Monitoreo y mantenimiento: evaluacion y actualizacion del modelo si es necesario.

## Pag. 27 - Titulo "Spark MLlib" (con logo de Apache Spark)

## Pag. 28 - Resumen Spark MLlib
- **MLlib**: la biblioteca de aprendizaje automatico de Spark. Consta de dos paquetes (API):
  - **spark.mllib**: API original basada en RDD. En modo de mantenimiento desde la version 2.0; su eliminacion esta prevista para la version 3.0.
  - **spark.ml**: API uniforme de alto nivel basada en DataFrames. Es la API de aprendizaje automatico principal y la ruta recomendada para nuevos desarrollos. Anade el concepto de canalizacion (pipeline): extractores de caracteristicas, transformadores y estimadores. Mas facil de usar, mas flexible y escalable. Inspirado en scikit-learn. Implementado en Spark 1.2 (2015).
- La diapositiva incluye tambien la linea "No confundir con Spark MLlib" y "Algunos de los algoritmos que se utilizaban en spark.ml" (orden de la lista tal como aparece en el original).

## Pag. 29 - spark.ml: principales conceptos
- **DataFrames (DF)**: usados para ML data. Facil importacion/exportacion de datos; flexibles para operaciones y optimizaciones; puntos etiquetados: una fila asociada con una etiqueta (clasificacion) o respuesta (regresion) en el aprendizaje supervisado.
- **Pipelines**: combinar multiples algoritmos en un unico flujo de trabajo. Similar a los procedimientos de ML. Consiste en etapas en forma de grafo aciclico dirigido (DAG) en orden topologico, basado en los nombres de las columnas de entrada y salida de cada etapa. Compuesto por:
  - **Transformers**: transforman un DF en otro DF.
  - **Estimators**: se aplican a un DF para producir un transformador.
- Pipeline es un estimador.

## Pag. 30 - spark.ml: transformers
- Transforma un DataFrame en otro DataFrame anadiendo una o mas columnas (recuerde la inmutabilidad).
- Ejemplo (captura): un modelo aprendido transforma un DataFrame con caracteristicas (F1, F2, F3) en un DataFrame con la columna Prediction.
- Implementar la funcion `transform()`.
- spark.ml brinda algoritmos para:
  - **Extraction**: TF (Term Freq), IDF (inverse document freq), Word2Vec, CountVectorizer.
  - **Transformation**: Tokenizer, PCA, StringIndexer, IndexToString, SQLTransformer, ...
  - **Selection**: VectorSlicer, RFormula, ChiSqSelector.

## Pag. 31 - spark.ml: estimators
- Encajar (`fit`) en un DataFrame para producir un transformador (modelo). Ejemplo: un algoritmo de aprendizaje se entrena en un DF y produce un modelo.
- Implementa la funcion `fit`.
- Recordar que pipeline es un **estimator**.
- Diagrama (captura): Estimator --fit--> Transformer (con tabla F1, F2, F3).
- spark.ml brinda algoritmos para:
  - **Classification y Regression**: Logistic regression, Decision Trees, Ensembles of Trees (Random Forests, Gradient-boosted Trees), Multilayer perceptron, One-vs-Rest, Naive Bayes, Generalized Linear Regression.
  - **Clustering**: k-means, Latent Dirichlet allocation (LDA).

## Pag. 32 - spark.ml: pipelines
- Una cadena de transformadores y estimadores. Pipeline es un estimador. Representa un flujo de trabajo de aprendizaje automatico.
- Secuencia de instancias de PipelineStage anadidas por `SetStages()` para su ejecucion en orden.
- Para las etapas de Transformador se llama a `transform()` sobre un DataFrame.
- Para las etapas de Estimador se llama a `fit()` para generar un Transformador que forma parte del modelo ajustado (**PipelineModel**). Si hay mas etapas, se llama a `transform()` del Transformador sobre un DataFrame.

## Pag. 33 - spark.ml: pipelines (diagrama)
- Entrenamiento (Training): Transformer 1 -> Transform -> Transformer 2 -> Transform -> Estimator -> fit -> Model.
- Prueba y prediccion (Testing/Predictions): Transformer 1 -> Transform -> Transformer 2 -> Transform -> Model -> Transform -> Predictions.

## Pag. 34 - spark.ml: pipelines (codigo, imports)
```
import org.apache.spark.sql.SparkSession
import org.apache.spark.ml.Pipeline
import org.apache.spark.ml.classification.LogisticRegression
import org.apache.spark.ml.feature.{Tokenizer, HashingTF}
import org.apache.spark.sql.Row
```

## Pag. 35 - spark.ml: pipelines (codigo de entrenamiento, captura)
```
val training = data.toDF("id", "texto", "label")

// Etapa 1: Transformador - Tokenizer
val tokenizer = new Tokenizer()
  .setInputCol("texto")
  .setOutputCol("palabras")

// Etapa 2: Transformador - HashingTF (convierte palabras en vector)
val hashingTF = new HashingTF()
  .setInputCol("palabras")
  .setOutputCol("features")
  .setNumFeatures(1000)

// Etapa 3: Estimador - Logistic Regression
val lr = new LogisticRegression()
  .setMaxIter(10)
  .setRegParam(0.01)
```

## Pag. 36 - spark.ml: pipelines (crear, entrenar, predecir, captura)
```
// Crear pipeline con 3 etapas
val pipeline = new Pipeline().setStages(Array(tokenizer, hashingTF, lr))

// Entrenar modelo
val model = pipeline.fit(training)

// Datos nuevos para predecir
val test = Seq(
  (4L, "Gratis ahora"),
  (5L, "Nos reunimos luego")
).toDF("id", "texto")

// Aplicar modelo
val predictions = model.transform(test)

// Mostrar resultados
predictions.select("id", "texto", "probability", "prediction").show()
```

## Pag. 37 - spark.ml: algoritmos (lista)
- Logistic Regression; Decision Tree Classifier; Random Forest Classifier; Multilayer Perceptron (MLP); Linear Regression; SVM; KMEANS.
