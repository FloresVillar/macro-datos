# Contenido de las páginas del aula (enlaces de Google Drive)

Origen: páginas Spark del aula virtual (univirtual) guardadas en `semana_9`, `semana_10`, `semana_11` y `semana_13`. Cada página solo tenía enlaces de Google Drive publicados por el docente.

**Método.** Descarga directa con `curl` (sin sesión ni datos personales) desde `drive.usercontent.google.com/download?id=...&export=download`. Los 23 enlaces respondieron HTTP 200 sin pedir login ni permiso. Cada archivo quedó en su propia carpeta `semana_16/drive/<página>/<n>/`.

**Tipo real.** Los 23 archivos son **Jupyter Notebooks (`.ipynb`, JSON)**, no PDF. Su metadata declara kernel "Python 3", pero el código es **Scala / Spark shell** (`spark.read...`, `val`, `println(s"...")`). Por eso se convirtieron a Markdown legible (código, markdown y salidas de texto) con un script que solo lee el JSON. Los notebooks no se ejecutaron. Los `.md` quedaron junto a cada `.ipynb`.

**Advertencia de los originales.** Los notebooks contienen tablas de salida y algunas celdas con texto suelto o incompleto (por ejemplo, la celda `Array[org.apache.spark.sql.Row] = ...` de `ClaSp12_V02`). Se transcriben tal como están.

---

## semana_9/pagina_spark_01_base.md (Spark 01 Base, univirtual id=445295)

| Enlace (id) | Archivo real | Carpeta | Contenido |
|---|---|---|---|
| `1x0dn6B1e24hTkU6fzj12HwI9DP4YtKfF` | ClaSp01_V01.ipynb (1 788 B) | `drive/spark_01_base/1/` | **Instalación de Spark en Windows.** Pasos: descargar Spark 3.0.1 (bin-hadoop2.7), instalar Scala 2.12.10, variables `JAVA_HOME`, `SCALA_HOME`, `SPARK_HOME` y `PATH` (`bin`). Ejemplo: `run-example SparkPi 10`, `spark-shell`. Ejemplo de word count con `sc.textFile("repos.txt")`, `flatMap`, `map`, `reduceByKey`, `cache()`, `saveAsTextFile`. |
| `1CY-AGbYXM4AZgaX_gCN3YN3Q3CNU9agm` | ClaSp01_V02.ipynb (4 014 B) | `drive/spark_01_base/2/` | **Fundamentos de Scala.** Variables (`val`), funciones anónimas (`(x: Int) => x + 2`), funciones con varios parámetros y currying (`mult2(x,y)(aux)`), `print`, clases (`class miclase(nombre, apellido)`), `object` (singleton, con `private var`). Tarea: pasar el `object OpeRand` a `class`. |
| `1I6ljV2lBObSfIIE8MwC5McGm7tqV3mpu` | ClaSp01_V03.ipynb (1 775 B) | `drive/spark_01_base/3/` | **Control de flujo y funciones en Scala.** `if` como expresión, `while` sobre strings, `foreach(println)`, `for ... yield`, funciones con parámetros por defecto y parámetros con nombre, `Array` y acceso `arr(i)`. |

## semana_9/pagina_spark_02.md (Spark 02, univirtual id=445296)

| Enlace (id) | Archivo real | Carpeta | Contenido |
|---|---|---|---|
| `1TQqNzV4uSj3mq0MoZPYJKuurr0RjQis_` | ClaSp01_V06.ipynb (764 B) | `drive/spark_02/1/` | **Word count** sobre `shake.txt`: `textFile`, `flatMap(split)`, `map((word,1))`, `reduceByKey`, `count`, `collect`, `toDebugString`, `cache()`, `saveAsTextFile`. |
| `1vr5VkWUnCx2Kd6Q7qxmXd0IbGrZYybbf` | ClaSp01_V05.ipynb (1 531 B) | `drive/spark_02/2/` | **Filtros y transformaciones RDD** sobre `shake.txt`: `filter(_.startsWith("The"))`, `filter(_.contains(...))`, `map(_.split(" ")(i))`, `persist()`, `count()`. Muestra la diferencia entre "They" y "they" (mayúsculas). |
| `1lGHMttVbtc1eCmlbsCs9kc-SkBibq-AL` | ClaSp01_V04.ipynb (1 116 B) | `drive/spark_02/3/` | **DataFrame/Dataset API con `spark.read.textFile`.** `cache()`, `filter(line => line.contains("a"))`, `count`, `first`, `collect`. Conteo de líneas con "a", con "b", con "without" y con "the". |

## semana_10/pagina_spark_04.md (Spark 04, univirtual id=445302)

| Enlace (id) | Archivo real | Carpeta | Contenido |
|---|---|---|---|
| `1qPUj4Q4rJZigevhUjykmafnf90i2143q` | ClaSp10_V01.ipynb (2 064 B) | `drive/spark_04/1/` | **Pares clave-valor (pair RDDs).** `map(split)` vs `flatMap(split)`; `parallelize` de tuplas; `reduceByKey` (con y sin número de particiones); `mapValues`; `groupByKey` (con y sin número de particiones). Nota: las comillas en la celda son tipográficas (“…”), por lo que el código no compila tal cual. |
| `1egFNw1nXVveK_cDy0qmLNTnyDiGwfIrY` | ClaSp10_V02.ipynb (1 244 B) | `drive/spark_04/2/` | **Tarea (sin solución en el archivo).** Sobre datos de ventas: 1) número de ventas por país; 2) sumar las ventas; 3) contar productos vendidos; 4) contar productos por tipo; 5) producto más vendido; 6) sumar ventas por tipo de producto. |

## semana_11/pagina_spark_5_sql.md (Spark 5-SQL, univirtual id=445303)

| Enlace (id) | Archivo real | Carpeta | Contenido |
|---|---|---|---|
| `1lcoNG_IJDmDU_Ps8MZGBhaolbqs98-jh` | ClaSp11_V03.ipynb (2 808 B) | `drive/spark_5_sql/1/` | **Spark con PostgreSQL por JDBC.** Instalación de PostgreSQL 10 (puerto 5432), driver `postgresql-42.2.18.jar`, creación de la tabla `courses` (serial primary key, `VARCHAR`, `date`) e `INSERT` de 5 cursos. Lectura desde Spark con `spark.read.format("jdbc")` (con `dbtable` y con `query`) y `spark-shell --jars`. Incluye usuario y contraseña en texto plano (datos de práctica). |
| `1mAKj5joYz0HFjw-VfUm-_pjBHJOZtloR` | ClaSp11_V02.ipynb (1 254 B) | `drive/spark_5_sql/2/` | **Spark SQL sobre JSON.** `spark.read.json("jsonstudent.json")`, `printSchema`, `createOrReplaceTempView("alumnos")`, consultas SQL con `WHERE`, `GROUP BY sexo`, `count(1)`. |
| `1EWmIF-1NJr2xTIFHvbSLPbAb-fHU_6Np` | ClaSp11_V01.ipynb (870 B) | `drive/spark_5_sql/3/` | **Spark SQL sobre JSON (ejemplo corto).** `read.json("mijson.json")`, vista temporal `alumni`, `SELECT`, `ORDER BY nombre`, `show(2)`. |

## semana_13/pagina_spark_7.md (Spark 7, univirtual id=445326)

| Enlace (id) | Archivo real | Carpeta | Contenido |
|---|---|---|---|
| `1Nw1WQA7iYI8FEqY9Ora0cdyImBXdkt1n` | ClaSp12_V08_ClaPerceptron.ipynb (3 565 B) | `drive/spark_7/1/` | **Perceptrón multicapa (MLP)** con `MultilayerPerceptronClassifier`. Capas `[4, 5, 4, 3]`, `randomSplit` 60/40, `setMaxIter(100)`, evaluación con `MulticlassClassificationEvaluator` (accuracy). Usa `sample_multiclass_classification_data.txt`. |
| `1QEGywgVYoUjYtsP5uBxJ5Mqqf0E5QqvA` | ClaSp12_V09_LSVM.ipynb (1 326 B) | `drive/spark_7/2/` | **SVM lineal** con `LinearSVC` (`maxIter=10`, `regParam=0.1`). Muestra coeficientes e intercepto. Datos `sample_libsvm_data.txt`. |
| `1mxlKC2FZ1iGw7HAQQOPfR-kqXKZxvzmd` | ClaSp12_V10_Naive Bayes.ipynb (2 361 B) | `drive/spark_7/3/` | **Naive Bayes** con `NaiveBayes`, split 70/30, `accuracy` con el evaluador. |
| `1OmzgzucyIMTqUUdXq1MlgL7QCPCuKArJ` | ClaSp12_V11_Linear Regression.ipynb (1 847 B) | `drive/spark_7/4/` | **Regresión lineal** con `LinearRegression` (`maxIter=10`, `regParam=0.3`, `elasticNetParam=0.8`). Muestra intercepto, coeficientes, RMSE, R2, residuos y `objectiveHistory`. |
| `1iKzlf_YL-3fUHVdcgw3yVtGJsOH93xbn` | ClaSp12_V12_Generalized linear.ipynb (2 276 B) | `drive/spark_7/5/` | **Regresión lineal generalizada** (`GeneralizedLinearRegression`, familia gaussiana, link identidad). Resumen estadístico: errores estándar, t y p-values, dispersión, deviance, grados de libertad, AIC. |

## semana_13/pagina_spark7_b.md (Spark7 B, univirtual id=445324)

| Enlace (id) | Archivo real | Carpeta | Contenido |
|---|---|---|---|
| `1cKwd0S1RZvn6eAeTixTI52pFPb6_j6_X` | ClaSp12_V01_GradientBoosted.ipynb (5 495 B) | `drive/spark_7b/1/` | **Árboles con gradient boosting (GBT) como clasificador.** Pipeline: `StringIndexer` (label), `VectorIndexer` (features, `maxCategories=4`), `GBTClassifier` (`maxIter=10`), `IndexToString`. Evaluación por accuracy y `toDebugString` del modelo. |
| `1x8PNjnwhybCjLe0r4oDUsG9PIZdHLZmk` | ClaSp12_V02.ipynb (19 389 B) | `drive/spark_7b/2/` | **Caso "Credit Card German Case"** (clasificación de solvencia crediticia). Carga `germancredit06.csv`, `case class Credit` con 21 campos, `VectorAssembler`, `StringIndexer` sobre `creditability`, `RandomForestClassifier` (30 árboles, profundidad 30, gini), split 80/20, evaluación con `BinaryClassificationEvaluator` (accuracy, areaUnderROC, areaUnderPR). |
| `1pBYxHskfQzRvZ2nK6GKaIKkelednV81p` | ClaSp12_V03.ipynb (9 799 B) | `drive/spark_7b/3/` | **Caso "Health Case"** (título escrito así en el notebook). Datos `wbcd03.csv` (por sus variables: thickness, size, shape, etc., parece el dataset de cáncer de mama de Wisconsin; es una inferencia). `case class Cancer`, etiqueta binaria (4 -> 1), `VectorAssembler`, regresión logística (`maxIter=50`, `regParam=0.01`, `elasticNetParam=0.01`), split 70/30, curva ROC, matriz de confusión a mano (TP, FN, FP, ratios) y umbral óptimo con F-Measure (`setThreshold`). |

## semana_13/pagina_spark_8.md (Spark 8, univirtual id=445323)

| Enlace (id) | Archivo real | Carpeta | Contenido |
|---|---|---|---|
| `1VW76jHt0YAR-LB5g2Znbd5bBijVHUd0y` | ClaSp11_V06_LogBin.ipynb (2 466 B) | `drive/spark_8/1/` | **Regresión logística binomial** (`LogisticRegression`, `maxIter=10`, `regParam=0.3`, `elasticNetParam=0.8`). Coeficientes e intercepto; variante `setFamily("multinomial")`; `objectiveHistory`; umbral óptimo por F-Measure con `setThreshold`. Datos `sample_libsvm_data.txt`. |
| `170GrwZVn2ygFEo182Slm-ibo2NMwcRJ_` | ClaSp11_V07_RegLogMul.ipynb (3 202 B) | `drive/spark_8/2/` | **Regresión logística multiclase.** Coeficientes en matriz, `objectiveHistory`, y métricas por etiqueta (FPR, TPR, precisión, recall, F-measure) y ponderadas (accuracy, precision, recall, F-measure). Datos `sample_multiclass_classification_data.txt`. |
| `1oHHCi-ZpO_V7PbrT8ij3k8CHBpIR_Q-5` | ClaSp11_V08_DeTree.ipynb (5 334 B) | `drive/spark_8/3/` | **Árbol de decisión** (`DecisionTreeClassifier`) en pipeline: `StringIndexer`, `VectorIndexer` (`maxCategories=4`), `IndexToString`. Evaluación con accuracy y `toDebugString` del árbol. |
| `1RgiOsTNz87RHnYI20YrouL3GRiaIiL9J` | ClaSp11_V09_RandFoTree.ipynb (5 530 B) | `drive/spark_8/4/` | **Bosque aleatorio** (`RandomForestClassifier`, `numTrees=10`) en pipeline como el árbol de decisión, con evaluación por accuracy y `toDebugString`. |

---

## Resumen de temas por semana (para el examen)

- **Semana 9 (base de Scala y Spark):** instalación en Windows, sintaxis de Scala (val, funciones, clases, objetos, control de flujo), word count RDD.
- **Semana 10:** transformaciones y acciones de RDD, pares clave-valor (`reduceByKey`, `groupByKey`, `mapValues`) y una tarea de ventas.
- **Semana 11 (pagina_spark_5_sql):** Spark SQL sobre JSON (vistas temporales, consultas) y conexión JDBC a PostgreSQL.
- **Semana 13 (pagina_spark_7, pagina_spark7_b, pagina_spark_8):** perceptrón multicapa, SVM lineal, Naive Bayes, regresión lineal y generalizada, GBT, regresión logística (binomial y multiclase), árboles de decisión, bosques aleatorios, y dos casos de estudio (crédito alemán y cáncer de mama).

## Enlaces que no se pudieron bajar

Ninguno. Los 23 enlaces respondieron sin login. Nota: hubo que renombrar cada archivo de `archivo.bin` al nombre real de la cabecera `Content-Disposition` (no se borró nada).
