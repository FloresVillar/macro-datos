# Survey para el examen final de CC531: Spark como motor unificado de macrodatos

Estado del arte integrador del material posterior al parcial (semanas 9 a 15) de CC531 Análisis en Macrodatos, UNI, 2026-2. La Parte 1 del final son 6 preguntas de teoría individuales, en hoja y con lapicero [FINAL p.1]. No hay temario oficial: el docente remite a las prácticas de clase. Por eso este documento sigue los problemas y las ideas, no el orden de las diapositivas.

**Alcance: solo lo posterior al parcial** (material del 26 de octubre en adelante). Hadoop, MapReduce y HDFS aparecen como contexto para comparar, no como temas de repaso. **Única excepción: la sección 8 (Lakehouse, Data Warehouse, Data Lake) y la pregunta 14 del apéndice.** Esos temas ya entraban en el parcial (semanas del 5 al 18 de octubre) y se volvieron a dar después como reforzamiento: déjalos para el final.

**Cómo leer las referencias.** [SMR p.N] = `09 SparkMapReduce_es.pdf`; [RDD p.N] = `09 RDD_v02.pdf`; [SQL p.N] = `09 SparkSqlDataframees.pdf` (semana 9); [ML p.N] = `09 SparkMllibBasices.pdf` (semana 12); [STR p.N] = `13 Spark.pdf` (Spark Streaming, semana 13); [UBER p.N] = `11 Uber_v07_.pdf`; [LH p.N] = `Data Lakehouse.pdf` (semana 14); [GUÍA p.N] = `GuiaSpark.pdf` (semana 15); [NB nombre] = notebooks (cuadernos interactivos de código) en Scala que el docente publicó en Drive (`semana_16/drive/`); [FINAL], [PC3], [P4] = enunciados. Los números de página son los del PDF. Lo que agrego por mi cuenta va marcado **[fuera de las diapositivas]**.

---

## 0. Lo imprescindible

1. **La tesis del curso.** Hadoop (ecosistema de código abierto para almacenar y procesar datos en un clúster, es decir, un conjunto de máquinas o nodos que trabajan juntos) ejecuta MapReduce (modelo de programación en dos fases, *map* y *reduce*, que en Hadoop lee y escribe todo en disco) y comparte los datos entre pasos a través de HDFS (Hadoop Distributed File System, sistema de archivos distribuido que guarda los archivos en bloques replicados en varios nodos). Apache Spark (motor de código abierto para procesamiento distribuido, escrito en Scala, un lenguaje funcional y orientado a objetos compatible con Java) los comparte en la RAM (Random Access Memory, memoria principal) del clúster. Si se pierden, los **recalcula** en lugar de tenerlos replicados [SMR p.4, p.9, p.14].
2. **RDD** (Resilient Distributed Dataset, colección distribuida de registros, particionada, de solo lectura y tolerante a fallos) es la abstracción base. Solo se crea con operaciones deterministas sobre almacenamiento estable o sobre otros RDD [RDD p.3].
3. **Transformación** (operación que define un RDD nuevo a partir de otro, p. ej. `map`, `filter`, `reduceByKey`) frente a **acción** (operación que obliga a calcular y devuelve un valor o escribe datos, p. ej. `count`, `collect`, `saveAsTextFile`). Las transformaciones son **perezosas** (*lazy evaluation*: Spark solo anota qué hacer y no ejecuta nada hasta que llega una acción) [SMR p.20, p.23].
4. **Linaje** (*lineage*, la cadena de transformaciones que produjo un RDD a partir de datos estables): es el mecanismo de tolerancia a fallos. Si se pierde una partición (trozo del RDD que vive en un nodo), se recalcula solo esa [SMR p.26].
5. **Dependencia *narrow*** (estrecha: cada partición del padre alimenta como máximo a una del hijo, p. ej. `map`, `filter`) frente a **dependencia *wide*** (ancha: una partición del padre alimenta a varias del hijo, p. ej. `groupByKey`) [RDD p.27-28]. Las *wide* obligan a un **shuffle** (redistribución de los datos por clave entre nodos, con escritura a disco y tráfico de red) y separan las **stages** (etapas: tramos del plan que se ejecutan encadenados sin shuffle). El **DAG** (Directed Acyclic Graph, grafo dirigido acíclico de operaciones) se parte en stages, y cada stage en **tasks** (tareas), una por partición [SMR p.48, p.54].
6. **`cache()`/`persist()`** marcan un RDD para guardarlo y reutilizarlo. También son perezosos. `cache()` equivale a `persist(MEMORY_ONLY)`, el nivel por defecto. `MEMORY_AND_DISK` guarda en disco lo que no cabe en memoria [SMR p.30-31].
7. **DataFrame** (colección distribuida de filas con esquema, es decir, con columnas de nombre y tipo conocidos) y **Spark SQL** (módulo para consultas relacionales y SQL, Structured Query Language): le dan al motor la estructura que un RDD le oculta. Con ella el optimizador **Catalyst** puede reescribir el plan [SQL p.2, p.15]. En Scala, `DataFrame` = `Dataset[Row]` [SQL p.14].
8. **Spark Streaming** con **DStream** (Discretized Stream, un flujo cortado en micro-lotes de pocos segundos, cada uno tratado como un RDD): usa el mismo motor y casi el mismo código que el *batch* (procesamiento por lotes de datos ya almacenados) [STR p.16-18].
9. **spark.ml**: ML (Machine Learning, aprendizaje automático) sobre DataFrames con **pipelines** (cadenas de etapas de preparación y modelado). Un **Transformer** convierte un DataFrame en otro (`transform`). Un **Estimator** se ajusta a un DataFrame y produce un modelo (`fit`). El propio Pipeline es un Estimator [ML p.14, p.29-32].
10. **Caso Uber**: a gran escala, el cuello de botella es el shuffle. Uber propone RSS (Remote Shuffle Service, servicio de shuffle remoto): cada partición se escribe en un único servidor remoto y el *reducer* (tarea que agrega los datos de una clave) la lee de un solo sitio [UBER p.26-32].
11. **Lakehouse** *(reforzamiento: ya entraba en el parcial)*: un *data lake* (almacén barato de archivos en formatos abiertos) más una **capa de metadatos** que aporta transacciones ACID (Atomicidad, Consistencia, Aislamiento, Durabilidad), *data skipping* (no leer archivos que no pueden contener lo buscado), evolución de esquema (cambiar columnas sin reescribir datos) y viaje en el tiempo (consultar versiones anteriores) [LH p.9-11].
12. **Despliegue del final**: Spark sobre YARN (Yet Another Resource Negotiator, el gestor de recursos de Hadoop) que lee de HDFS [GUÍA p.4], y Hive Metastore (catálogo persistente de bases de datos, tablas, esquemas y ubicaciones) para crear bases de datos lógicas con Spark SQL [FINAL p.1].

---

## 1. Tesis y mapa del campo

**Tesis.** Todo lo que se vio después del parcial desarrolla una sola idea: guardar los datos intermedios en memoria distribuida y protegerlos con el linaje en vez de replicarlos. De esa idea sale un motor general. Sobre él se apilan capas que reutilizan la misma abstracción: SQL (darle esquema al motor para optimizar), Streaming (tratar el flujo como una serie de lotes pequeños) y ML (algoritmos iterativos que se benefician de la caché). El mismo diseño tiene límites que aparecen a escala. Uno es el shuffle, que sigue pasando por disco y red (caso Uber). Otro es la gestión del almacenamiento: archivos sin transacciones ni catálogo, que resuelven el Lakehouse y el Hive Metastore. El examen final cierra el arco con un clúster real, donde Spark corre sobre YARN, lee de HDFS y registra sus tablas en un catálogo [FINAL].

**Taxonomía por capas** (sirve para ubicar cualquier pregunta). Va desde donde se guardan los datos (fila 1) hasta donde los usa una persona (fila 7):

| Capa | Para qué sirve | Ejemplos |
|---|---|---|
| 1. Almacenamiento | Guardar los datos | HDFS; S3 y GCS (almacenes de objetos en la nube); archivos de texto, JSON, CSV, Parquet |
| 2. Recursos | Repartir CPU y memoria del clúster | YARN; Mesos y Peloton; Standalone (gestor propio de Spark) |
| 3. Catálogo | Saber qué tablas existen y dónde están sus archivos | Hive Metastore; capa de metadatos (Delta Lake, Iceberg, Hudi) |
| 4. Motor | Ejecutar el programa repartido entre máquinas | Spark Core: DAG, stages, tasks, caché, shuffle |
| 5. APIs | La forma en que escribe el programador | RDD; DataFrame, Dataset y SQL; DStream; spark.ml |
| 6. Cargas | El tipo de trabajo que se hace | Lote, consultas interactivas, streaming, ML, grafos |
| 7. Consumo | Ver y usar los resultados | BI (Power BI, Tableau), spark-shell, notebooks |

BI (Business Intelligence, inteligencia de negocios) son herramientas de tableros e informes; `spark-shell` es el intérprete interactivo de Spark; *streaming* es procesar datos que llegan en flujo continuo; una API (Application Programming Interface) es la interfaz de programación que usa el desarrollador. JSON (JavaScript Object Notation) y CSV (Comma-Separated Values) son formatos de texto. Parquet es un formato binario **columnar**: guarda juntos los valores de cada columna, lo que acelera leer pocas columnas [fuera de las diapositivas]. Spark ocupa la capa "Motor" y las APIs. No es un sistema de almacenamiento: "solo usa Hadoop con fines de almacenamiento" [SMR p.11].

**Evolución** [SMR p.10; SQL p.7; ML p.2; LH p.8]: 2004, artículo de MapReduce de Google; 2006, Hadoop en Yahoo!; 2009, Spark nace en el AMPLab (laboratorio de Berkeley); 2010, artículo de Spark y liberación del código; 2013, MLlib entra en Spark 0.8; febrero de 2014, Spark es proyecto principal de Apache; abril de 2014, Spark SQL entra en Spark 1.0; 2015, spark.ml (según la diapositiva); 2020, Lakehouse.

---

## 2. El problema de partida: compartir datos entre pasos

MapReduce fue un gran avance para analizar datos en clústeres grandes y poco fiables. Su modelo de flujo de datos deja que el sistema decida dónde ejecutar cada tarea y se recupere solo de los fallos [SMR p.3]. Sirve bien para **cálculos de una sola pasada**. Sus límites [SMR p.2-5]:

- **Como modelo de programación**, cuesta componer y anidar operaciones y no expresa la iteración. Un algoritmo iterativo se convierte en una cadena de trabajos (*jobs*) independientes.
- **Como implementación en Hadoop**, cada trabajo lee su entrada de HDFS y escribe su salida en HDFS, con los datos replicados normalmente 3 veces. Compartir datos entre trabajos es lento por "replicación, serialización (convertir objetos en bytes para guardarlos o enviarlos) y E/S de disco" (E/S: entrada y salida) [SMR p.4].
- **Iterativos** (ML, grafos): cada iteración vuelve a leer y escribir en disco. En PageRank (algoritmo que puntúa páginas web según quién las enlaza) se vuelve a agrupar el mismo archivo de vecinos en cada iteración [SMR p.6].
- **Interactivos**: cada consulta *ad hoc* (no planificada, lanzada en el momento) vuelve a leer la entrada desde HDFS [SMR p.4-5].

La primera reacción fueron sistemas especializados: Pregel para grafos y Storm para flujos [SMR p.2]. El precio fue la fragmentación: un sistema por tipo de carga. Spark buscó lo contrario: generalizar MapReduce, mantener más datos en memoria y servir a la vez a los algoritmos iterativos y a la minería de datos interactiva, con un lenguaje integrado (Scala) y un intérprete interactivo [SMR p.8].

---

## 3. RDD: memoria distribuida que tolera fallos sin replicar

### 3.1 El dilema de diseño

La pregunta que abre la diapositiva [SMR p.16] es: *¿cómo diseñar una abstracción de memoria distribuida que sea a la vez tolerante a fallos y eficiente?* Los sistemas en memoria de entonces (bases de datos, almacenes clave-valor, DSM: Distributed Shared Memory, memoria compartida distribuida) ofrecían **actualizaciones de grano fino** (*fine-grained*: leer o escribir celdas sueltas). Para tolerar fallos tenían que replicar los datos o registrar cada actualización, algo de 10 a 100 veces más lento que escribir en memoria [SMR p.16; RDD p.4].

La respuesta del RDD son las **transformaciones de grano grueso** (*coarse-grained*: la misma operación aplicada a todos los elementos). Como la operación es la misma para todos, basta con **registrar la transformación** (el linaje) y no los datos [RDD p.3]. Frente a DSM [RDD p.12-13]: la consistencia es trivial porque los RDD son inmutables (no cambian una vez creados); la recuperación usa el linaje, sin *checkpoints* (copias de seguridad del estado) ni volver atrás el programa; los *stragglers* (tareas rezagadas) se mitigan con copias de respaldo de la tarea, algo difícil en DSM porque dos copias escribirían en la misma memoria; las tareas se ubican según la **localidad de datos** (ejecutar la tarea en el nodo que ya tiene el bloque); y si falta RAM, lo que no cabe va a disco y el rendimiento baja de forma gradual.

**Compromiso.** Los RDD sirven para aplicaciones por lotes que aplican la misma operación a todo el conjunto. No sirven para actualizaciones asíncronas de grano fino sobre un estado compartido [RDD p.14].

### 3.2 Propiedades

Según [SMR p.19], un RDD está en memoria tanto como se pueda; es inmutable; se evalúa de forma perezosa; se puede cachear (memoria por defecto, disco como opción); se procesa en paralelo; tiene tipo (`RDD[Long]`, `RDD[(Int, String)]`); y está particionado entre los nodos.

### 3.3 Linaje con un ejemplo de código (pregunta tipo PC3)

La PC3 preguntó: "Describir con un ejemplo de un código básico el proceso de linaje y cómo participan los RDDs" [PC3]. El ejemplo canónico es la minería de logs (archivos de registro de eventos de una aplicación) [RDD p.7-11; SMR p.25-28]:

```scala
val lines  = sc.textFile("hdfs:///logs/app.log")      // RDD base: aún no lee nada
val errors = lines.filter(_.startsWith("ERROR"))       // transformación (narrow)
errors.persist()                                       // marca para caché: perezoso
errors.count()                                         // ACCIÓN: lee, filtra, cuenta y llena la caché
errors.filter(_.contains("HDFS"))                      // reutiliza errors desde RAM
      .map(_.split('\t')(3))                           // campo 3 = hora
      .collect()                                       // ACCIÓN: devuelve un Array al driver
```

```
 lines ──filter(startsWith "ERROR")──► errors ──filter(contains "HDFS")──► hdfsErrors ──map(split(3))──► times
 (HDFS)                                 (en caché)
```

Cómo participan los RDD: `lines` está respaldado por el archivo de HDFS y no se carga en memoria [SMR p.25]; `errors` se calcula en la primera acción y queda en RAM; los demás solo existen como pasos del linaje. `count()` lee, suma dentro de cada partición y combina las sumas en el driver [SMR p.28]. Si un nodo pierde una partición de `errors`, Spark vuelve a aplicar el `filter` **solo** a la partición correspondiente de `lines`, en paralelo en otros nodos [SMR p.26]. Sin `persist`, un segundo `count()` releería y refiltraría el archivo [SMR p.31].

### 3.4 Persistencia, desalojo y checkpoint

Hay tres formas de guardar un RDD persistente [RDD p.32]: en memoria como objetos Java deserializados (la más rápida: la JVM, Java Virtual Machine o máquina virtual donde corren Java y Scala, accede a cada objeto directamente); en memoria serializada, en bytes (ocupa menos, pero cuesta CPU, unidad central de proceso, al leer) [lo de la CPU: fuera de las diapositivas]; y en disco, para RDD demasiado grandes para la RAM pero caros de recalcular. Cuando falta espacio se desaloja con **LRU** (Least Recently Used: sale lo que lleva más tiempo sin usarse) a nivel de RDD [RDD p.33]. El **checkpointing** (guardar un RDD en almacenamiento estable para cortar el linaje) compensa cuando el linaje es largo y tiene dependencias *wide*, como los *ranks* de PageRank: un fallo obligaría a recalcular casi todo. No hace falta con dependencias *narrow* sobre datos estables, como los `points` de la regresión logística (clasificador que estima la probabilidad de una clase) [RDD p.34].

**Compromiso.** Cachear cambia memoria por tiempo. Solo conviene si el RDD se reutiliza.

### 3.5 Del programa al DAG: dependencias, stages y shuffle

El usuario crea RDD, los transforma y lanza acciones. Eso produce un DAG de operadores que se compila en stages, y cada stage se ejecuta como tareas, una por partición [SMR p.48]. Las stages son secuencias de RDD **sin shuffle** entre ellas; los shuffles marcan sus límites [SMR p.54]. Dentro de una stage, las transformaciones *narrow* se encadenan en *pipeline* (cada registro pasa por todas sin materializar resultados intermedios) [RDD p.31].

```scala
val file   = sc.textFile("hdfs://...", 4)            // RDD[String], al menos 4 particiones
val words  = file.flatMap(_.split(" "))              // RDD[String]
val pairs  = words.map(w => (w, 1))                  // RDD[(String, Int)]
val counts = pairs.reduceByKey(_ + _)                // shuffle
counts.collect()                                     // acción
```

```
 Stage 1: textFile → flatMap → map   ══ shuffle ══►   Stage 2: reduceByKey → collect
```

Con "to be or" y "not to be", el resultado es (be,2), (not,1), (or,1), (to,2) [SMR p.56]. El planificador sabe qué particiones ya están en memoria. En el ejemplo de [RDD p.31], el RDD B está en caché y por eso la stage 1 no se ejecuta: solo corren las stages 2 y 3. Detalles de clasificación que se suelen preguntar [RDD p.28]: `union` y un `join` con entradas **co-particionadas** (las dos particionadas con el mismo criterio) son *narrow*; `groupByKey` y un `join` sin co-particionar son *wide*. `mapValues` conserva el particionado [RDD p.17].

### 3.6 Pares clave-valor: `reduceByKey` frente a `groupByKey`

Como en MapReduce, Spark trabaja con RDD de pares (K, V) [SMR p.32]. El ejemplo de clase [SMR p.58; NB ClaSp10_V01]:

```scala
val pairs = sc.parallelize(List(("This",2), ("is",3), ("Spark",5), ("is",3)))
pairs.reduceByKey(_ + _)      // (This,2) (is,6) (Spark,5)
pairs.mapValues(x => x - 1)   // (This,1) (is,2) (Spark,4) (is,2)   -- no agrupa, solo cambia valores
pairs.groupByKey()            // (This,[2]) (is,[3,3]) (Spark,[5])
```

La diapositiva solo pregunta "Output?". Las salidas de arriba son mías: el orden de las claves tras un shuffle no está garantizado, y en la consola `groupByKey` muestra los valores como `CompactBuffer(3, 3)` [fuera de las diapositivas]. La diferencia clave: `reduceByKey` hace **agregaciones parciales en el lado del map**, como los *combiners* de MapReduce (pre-agregadores locales), y envía menos datos por la red. `groupByKey` envía todos los valores [RDD p.22]. El número de particiones de salida es un segundo parámetro: `reduceByKey(f, 5)`, `groupByKey(5)` [SMR p.59]. MapReduce completo se escribe `data.flatMap(myMap).groupByKey().map(myReduce)` [RDD p.22]. La práctica de ventas [H] aplicó el patrón de *word count* a una columna (sección 4.3).

### 3.7 Arquitectura de ejecución

El programa driver crea un **SparkContext** (punto de entrada que sabe cómo conectarse al clúster; en `spark-shell` ya existe como `sc`). Con él se crean RDD, **acumuladores** (variables a las que las tareas solo suman y que el driver lee) y **variables broadcast** (copias de solo lectura enviadas una vez a cada nodo) [SMR p.29]. El SparkContext se conecta a un **cluster manager** (gestor que reparte recursos entre aplicaciones: YARN o el gestor propio de Spark), que lanza **executors** (procesos de larga duración en los nodos *worker* que ejecutan tareas y conservan particiones en RAM) [SMR p.15; RDD p.15-16]. La interfaz web del puerto 4040 muestra stages, tareas y shuffle [SMR p.61]. `collect()` trae todo al driver: el resultado tiene que caber ahí [SMR p.24].

### 3.8 Evidencia

- Hasta 100 veces más rápido (de 2 a 10 veces en disco) y a menudo 5 veces menos código, según la diapositiva [SMR p.11].
- Regresión logística, segundos por iteración con 25/50/100 máquinas: Hadoop 184/111/76; Spark 15/6/3. K-Means (agrupamiento en k grupos alrededor de centroides): Hadoop 274/157/106; Spark 143/61/33 [RDD p.37].
- Con RAM insuficiente se degrada sin romperse: 68,8 s por iteración con 0 % del conjunto en memoria y 11,5 s con 100 % [RDD p.36].
- Ordenar 100 TB: Hadoop (2013) 2100 máquinas y 72 min; Spark (2014) 207 máquinas y 23 min [SQL p.5].

**Tabla 1. Hadoop MapReduce frente a Spark (RDD)**

| Aspecto | Hadoop MapReduce | Spark (RDD) |
|---|---|---|
| Datos intermedios | En HDFS, replicados ×3 [SMR p.3] | En memoria o en disco [SMR p.63] |
| Operaciones | Map y Reduce | Map, Reduce, Join, Sample, etc. [SMR p.63] |
| Modelo de ejecución | Lotes | Lotes, interactivo y streaming [SMR p.63] |
| Lenguajes | Java | Scala, Java, R y Python [SMR p.63] |
| Tolerancia a fallos | Replicación en disco | Linaje y recálculo [SMR p.14] |
| Iteración | Cadena de trabajos con E/S en cada paso | RDD cacheado y reutilizado [RDD p.20] |
| Punto débil | E/S de disco, poca expresividad | Presión sobre la memoria; el shuffle sigue tocando disco [UBER p.21] |

---

## 4. De RDD a DataFrame y Spark SQL: darle esquema al motor

### 4.1 El problema

Con RDD, "el motor no comprende la estructura de los datos ni la semántica de las funciones del usuario", y eso limita la optimización [SQL p.9]. Un `RDD[Person]` es, para Spark, una caja opaca [SQL p.15]. El intento anterior, **Shark** (SQL sobre Spark basado en Hive), tenía tres defectos: solo consultaba tablas del catálogo de Hive (Hive: sistema de *data warehouse*, almacén de datos para análisis, sobre Hadoop, con un lenguaje tipo SQL, HiveQL); se invocaba con cadenas SQL, lo que es propenso a errores; y usaba el optimizador de Hive, pensado para MapReduce y difícil de extender [SQL p.9]. Los retos eran hacer ETL (Extract, Transform, Load: extraer, transformar y cargar) entre fuentes semiestructuradas y combinar SQL con análisis avanzados como ML o grafos [SQL p.2].

### 4.2 La solución: DataFrame + Catalyst

Un **DataFrame** es una colección distribuida de filas con el mismo esquema. Se construye desde fuentes externas o desde RDD, admite operadores relacionales y operaciones de Spark, y se evalúa de forma perezosa como un **plan lógico** (descripción de qué calcular, todavía sin ejecutar) [SQL p.11]. Sus operadores (`select`, `where`, `join`, `groupBy`) forman un DSL (Domain-Specific Language, mini-lenguaje embebido en Scala) que construye un AST (Abstract Syntax Tree, árbol que representa la consulta). Ese árbol lo optimiza **Catalyst**, un optimizador extensible basado en reglas que también controla la generación de código [SQL p.2, p.13]. El modelo de datos admite tipos anidados (estructuras, arreglos, mapas) y tipos definidos por el usuario [SQL p.12].

Un **Dataset** es una colección distribuida **tipada**. Se construye desde objetos de la JVM, se manipula con `map` y `flatMap`, solo existe en Scala y Java, y combina las ventajas del RDD con el motor optimizado [SQL p.14]. Las operaciones de DataFrame son "transformaciones sin tipo" y las de Dataset son "transformaciones tipificadas" [SQL p.19].

El punto de entrada es **SparkSession** (desde Spark 2.0), que trae soporte para HiveQL, para las UDF (User-Defined Functions, funciones definidas por el usuario) de Hive y para leer tablas de Hive [SQL p.17]. Por debajo sigue existiendo un SparkContext (`spark.sparkContext`) [fuera de las diapositivas]. Lee y escribe JSON, CSV, Parquet, tablas de Hive y bases externas por JDBC (Java Database Connectivity, API para conectarse a bases relacionales) [SQL p.16]. En clase se leyó JSON con vistas temporales y PostgreSQL por JDBC [NB ClaSp11_V01-V03].

### 4.3 La misma consulta en tres estilos

```scala
// 1) RDD, como en la práctica (sales1spark.txt, semana 9): Spark solo ve Arrays de String
val rdd = sc.textFile("SalesJan2009.csv")
  .mapPartitionsWithIndex((i, it) => if (i == 0) it.drop(1) else it)
  .map(_.split(",")(7)).map((_, 1)).reduceByKey(_ + _)

// 2) DataFrame: Spark conoce columnas y tipos, y Catalyst optimiza el plan
val df = spark.read.option("header", "true").csv("SalesJan2009.csv")
df.groupBy("Country").count().show()

// 3) SQL sobre una vista temporal (devuelve un DataFrame)
df.createOrReplaceTempView("ventas")
spark.sql("SELECT Country, COUNT(*) FROM ventas GROUP BY Country").show()
```

Las versiones 2 y 3 producen el mismo plan optimizado [fuera de las diapositivas]. Ventajas del enfoque integrado: optimización conjunta de código y SQL, estructuras de control (`if`, `for`) del lenguaje anfitrión y detección temprana de errores de esquema [SQL p.22]; inferencia del esquema por reflexión (inspeccionar la clase en tiempo de ejecución) desde una `case class` (clase de datos de Scala) y caché en memoria por columnas [SQL p.23]. Por dentro, Catalyst resuelve nombres con el catálogo, aplica reglas como *predicate pushdown* (aplicar los filtros lo antes posible, incluso en la fuente) y poda de columnas, elige un plan físico (cómo ejecutar cada operador) y genera código [fuera de las diapositivas].

**Tabla 2. RDD, DataFrame, Dataset y SQL**

| Criterio | RDD | DataFrame (`Dataset[Row]`) | Dataset[T] | SQL sobre vista |
|---|---|---|---|---|
| Qué sabe el motor | Nada: objetos opacos | Esquema (columnas y tipos) | Esquema y clase T | Esquema |
| Optimización | Ninguna automática | Catalyst | Catalyst (parcial con lambdas: funciones anónimas) | Catalyst |
| Errores de tipo o columna | Al compilar (tipos de Scala) | Al analizar el plan, en ejecución | Al compilar [fuera de las diapositivas] | Al analizar la cadena |
| Estilo | Funcional (`map`, `reduceByKey`) | Relacional (`select`, `groupBy`) | Funcional y relacional | Declarativo |
| Cuándo usarlo | Datos no estructurados, control fino del particionado | Datos tabulares, ETL, entrada a spark.ml | Tipado fuerte en Scala/Java | Analistas, vistas, Hive |

**Compromiso.** Al pasar de RDD a DataFrame se pierde algo de libertad: objetos arbitrarios y, en DataFrame, la comprobación de tipos al compilar. A cambio se gana optimización automática, menos código y acceso uniforme a muchas fuentes. Para datos con estructura, la recomendación práctica es DataFrame o SQL; RDD queda para casos que no encajan en tablas.

---

## 5. Streaming sobre el mismo motor: flujos discretizados

### 5.1 Requisitos y el problema de las dos pilas

Tendencias en redes sociales, estadísticas web o detección de intrusos piden resultados casi en tiempo real [STR p.6]. Los requisitos crecen a lo largo de las diapositivas [STR p.8, p.11, p.14]: escalar a clústeres grandes, latencias (tiempo entre la llegada de un dato y su resultado) de segundos, un modelo simple, integración con lotes e interactivo, y tolerancia a fallos eficiente con estado. Conviva (monitoreo de video en línea) tenía **dos pilas** con cálculos parecidos, un streaming propio y un *backend* (sistema de fondo) Hadoop para informes: el doble de esfuerzo y de errores [STR p.9-10].

### 5.2 Por qué el streaming clásico sufre con el estado

Los sistemas tradicionales procesan registro a registro, y cada nodo guarda un **estado mutable**: si el nodo muere, el estado se pierde [STR p.12]. **Storm** reenvía los registros no procesados. Eso garantiza "al menos una vez" (*at-least-once*), pero puede actualizar el estado dos veces o perderlo. **Trident** (capa transaccional sobre Storm) usa transacciones para lograr "exactamente una vez" (*exactly-once*), pero es lento [STR p.13].

### 5.3 La idea de Spark: el flujo como una serie de lotes pequeños

Spark Streaming **corta el flujo en lotes de X segundos**, trata cada lote como un RDD y lo procesa con operaciones de RDD. Los resultados también salen por lotes [STR p.16-18]. Un **DStream** es una secuencia de RDD [STR p.17]. Lotes de apenas medio segundo dan una latencia de alrededor de 1 segundo [STR p.19]. Las fuentes de datos son Kafka, Flume y ZeroMQ (sistemas de mensajería y recolección de eventos), además de HDFS, Twitter y sockets TCP (Transmission Control Protocol) [STR p.2, p.24].

```scala
val tweets    = ssc.twitterStream(user, pass)                    // DStream de entrada
val hashTags  = tweets.flatMap(status => getTags(status))         // transformación
val tagCounts = hashTags.window(Minutes(10), Seconds(1)).countByValue()  // ventana deslizante
hashTags.saveAsHadoopFiles("hdfs://...")                          // operación de salida
```

[STR p.20-26]. `ssc` es el StreamingContext (punto de entrada de Spark Streaming). La **ventana deslizante** (*sliding window*) tiene una longitud (10 min) y un intervalo de deslizamiento (1 s). `countByValueAndWindow(Minutes(10), Seconds(1))` lo hace de forma incremental: suma los recuentos del lote que entra y resta los del lote que sale [STR p.28]. Hay tres tipos de operación: transformaciones normales (`map`, `countByValue`, `reduce`, `join`), transformaciones con estado (`window`, `countByValueAndWindow`) y operaciones de salida (`saveAsHadoopFiles`, `foreach`) [STR p.24].

### 5.4 Tolerancia a fallos

Como todo dato intermedio es un RDD, se puede recalcular con su linaje. Los lotes de **entrada se replican en la memoria** de varios *workers* porque un flujo en vivo no se puede volver a leer de una fuente estable [STR p.23]. Resultado: el estado no se pierde, el resultado no cambia y hay semántica de exactamente una vez para todas las transformaciones, "sin doble conteo" [STR p.30-31]. Esto matiza la idea general de "reejecución en lugar de replicación" [SMR p.14]: en streaming, la entrada sí se replica.

### 5.5 Evidencia y compromisos

Según las diapositivas: 6 GB/s (60 millones de registros/s) en 100 nodos con latencia menor a un segundo [STR p.32]; 670 mil registros/s/nodo frente a 115 mil de Storm y 7,5 mil de Apache S4 (otro motor de streaming) [STR p.33]; recuperación en alrededor de 1 s [STR p.34]. La visión es **"una pila para gobernarlos a todos"**: el mismo código en el shell, en un programa por lotes y en streaming [STR p.37-39].

**Compromiso.** El micro-lote da tolerancia a fallos y unificación con el batch, pero la latencia nunca baja del tamaño del lote. Para milisegundos se usan motores registro a registro: Uber usa **Flink** (motor de streaming distribuido) para flujos y Spark para lotes [UBER p.11]. Además [fuera de las diapositivas]: DStream es la API clásica y la actual es Structured Streaming (el flujo como una tabla que crece, sobre DataFrames); y en las salidas a sistemas externos el "exactamente una vez" depende de que la escritura sea idempotente (repetirla no cambia el resultado) o transaccional.

---

## 6. Aprendizaje automático distribuido: MLlib y spark.ml

### 6.1 Por qué el ML distribuido es otro problema

Los datos de ML suelen ser una tabla de N ejemplos por F características (*features*: variables de entrada). El ML distribuido estudia los casos de N grande, F grande o ambos [ML p.6]. Se diferencia del ML no distribuido en tres cosas [ML p.7]: necesita almacenamiento y acceso distribuidos (HDFS y Spark); **el cuello de botella suele ser la comunicación de red**, no la CPU ni la E/S; y abre más decisiones de diseño (qué enviar por broadcast, qué resultados intermedios cachear, qué parte del algoritmo paralelizar). Su rendimiento se mide de dos formas [ML p.8]: **aceleración** (*speedup*: con los mismos datos, cuánto baja el tiempo al añadir máquinas; lo ideal es una recta) y **escalamiento** (*scaleout*: si datos y máquinas crecen en la misma proporción, el tiempo debería mantenerse; lo ideal es una horizontal).

Los algoritmos iterativos son el caso ideal para Spark. La regresión logística de [RDD p.19-21] parsea y **persiste** `points` una sola vez. Después, en cada iteración, hace `map` (gradiente por punto: la dirección en que hay que ajustar los pesos `w` para reducir el error) y `reduce` (suma) y actualiza `w` en el driver. Solo viajan por la red los gradientes parciales.

### 6.2 De los RDD al pipeline

La misión de MLlib es que el ML práctico sea **escalable y sencillo**. Lo escalable se logra con algoritmos distribuidos sobre Spark; lo sencillo, con la API de pipelines [ML p.3, p.9]. Un flujo real (cargar, extraer características, entrenar) tiene tres puntos críticos [ML p.12-16]:

1. **Demasiados RDD que manejar.** Solución: usar DataFrame, que trae esquema y operaciones relacionales (`df.filter("age > 30")` en lugar de funciones anónimas sobre tuplas).
2. **Un script es difícil de reutilizar.** Solución: abstraer cada etapa como **Transformer** (DataFrame → DataFrame, añade columnas sin modificar la entrada) o **Estimator** (DataFrame → Model) y encadenarlas en un **Pipeline**.
3. **Ajustar muchos hiperparámetros (valores que se fijan antes de entrenar) es pesado.** Solución: **grid search** (búsqueda en cuadrícula: probar todas las combinaciones de parámetros) más **validación cruzada** (*cross validation*: dividir los datos en k pliegues, entrenar con k-1, evaluar con el que queda y promediar la métrica). En el ejemplo, numFeatures ∈ {10, 100, 1000} y regParam ∈ {0,1; 0,01} dan 6 combinaciones [ML p.15]. Con 3 pliegues [ML p.16] son 6 × 3 = 18 entrenamientos, más uno final con la mejor combinación [cálculo propio].

Funcionamiento del Pipeline [ML p.29-33]: sus etapas forman un DAG ordenado por las columnas de entrada y salida. En `fit`, cada Transformer llama a `transform` y cada Estimator llama a `fit` y se convierte en un Transformer. El resultado es un **PipelineModel**, que en prueba solo aplica `transform`, hasta producir la columna `prediction`.

```scala
val tokenizer = new Tokenizer().setInputCol("texto").setOutputCol("palabras")
val hashingTF = new HashingTF().setInputCol("palabras").setOutputCol("features").setNumFeatures(1000)
val lr        = new LogisticRegression().setMaxIter(10).setRegParam(0.01)
val model     = new Pipeline().setStages(Array(tokenizer, hashingTF, lr)).fit(training)
model.transform(test).select("id", "texto", "probability", "prediction").show()
```

[ML p.35-36]. HashingTF convierte palabras en un vector de frecuencias de tamaño fijo; Tokenizer separa el texto en palabras; `regParam` es la fuerza de la regularización (penalización que evita el sobreajuste, es decir, que el modelo memorice el entrenamiento y generalice mal).

**spark.mllib frente a spark.ml** [ML p.17, p.28]: spark.mllib es la API original basada en RDD, centrada solo en la escalabilidad y en modo de mantenimiento desde Spark 2.0. spark.ml es la API basada en DataFrames, inspirada en scikit-learn (biblioteca de ML de Python), y la recomendada. La diapositiva dice que spark.ml tiene menos algoritmos.

### 6.3 Lo que se practicó en clase

Los notebooks [NB ClaSp11_V06 a ClaSp12_V12] repiten un patrón. **Preparación**: `VectorAssembler` junta columnas en un vector `features`; `StringIndexer` convierte etiquetas de texto en índices; `VectorIndexer` marca como categóricas las variables con pocos valores; `IndexToString` devuelve las etiquetas originales. **División**: `randomSplit(Array(0.7, 0.3))`. **Modelos**: regresión logística (binomial y multinomial), árbol de decisión, *random forest* (bosque de árboles entrenados con muestras distintas que votan), GBT (Gradient-Boosted Trees, árboles añadidos en secuencia para corregir el error de los anteriores), MLP (Multilayer Perceptron, perceptrón multicapa: red neuronal con capas intermedias; en código, `MultilayerPerceptronClassifier`), `LinearSVC` (SVM, Support Vector Machine lineal: frontera lineal de margen máximo entre clases), Naive Bayes (clasificador probabilístico que supone características independientes) y regresión lineal y generalizada. **Evaluación**: `MulticlassClassificationEvaluator` (accuracy), `BinaryClassificationEvaluator` (AUC, Area Under the Curve: área bajo la curva ROC, Receiver Operating Characteristic), RMSE y R² (definidas abajo), umbral de decisión elegido por F-measure (= F1) con `setThreshold`, y `objectiveHistory` (la pérdida en cada iteración: lo que se grafica como "curva de pérdida") [NB ClaSp11_V06, ClaSp12_V11].

Métricas que exigen la P4 y el final [P4; FINAL p.2] [definiciones: fuera de las diapositivas], con TP, FP y FN (verdaderos positivos, falsos positivos, falsos negativos): Accuracy = aciertos / total; Precisión = TP/(TP+FP); Recall = TP/(TP+FN); F1 = 2·P·R/(P+R); MSE (Mean Squared Error) = promedio de (y − ŷ)²; RMSE = √MSE, en las unidades de y; MAE (Mean Absolute Error) = promedio de |y − ŷ|; R² = 1 − SS_residuos/SS_total (SS: suma de cuadrados).

### 6.4 Del modelo a producción

La diapositiva propone separar tres capas [ML p.19]: un flujo de Kafka (productor → tópico, canal con nombre donde se publican mensajes → consumidor) que serializa los datos a protobuf (Protocol Buffers, formato binario compacto); un servicio que deserializa e invoca al modelo; y el modelo de Spark ML entrenado con DataFrames. Es la misma separación entre entrenamiento por lotes e inferencia en línea de Michelangelo en Uber [UBER p.13].

---

## 7. Caso Uber: cuando el cuello de botella es el shuffle

### 7.1 Contexto

En Uber, datos y ML son "la columna vertebral": ETA (Estimated Time of Arrival, tiempo estimado de llegada), Uber Eats, autos autónomos [UBER p.2-7]. Su **pila de datos**, de abajo arriba [UBER p.8-12]: eventos que entran por **Kafka**; un *data lake* en niveles (en memoria con Pinot y AresDB, caliente y templado en HDFS, archivo en la nube); una capa de recursos con YARN, Mesos y Peloton (gestores de recursos de clúster); motores de proceso (Flink para flujos; Spark, Tez y MapReduce para lotes); motores de consulta (AthenaX en tiempo real, Presto y Vertica interactivos, Hive para lotes); y BI encima. **Michelangelo**, su plataforma de ML, encadena preparación, prototipo (Jupyter: cuadernos interactivos), entrenamiento (TensorFlow, PyTorch, XGBoost, SparkML: bibliotecas de ML) e inferencia en línea o por lotes, con almacenes de características, modelos y métricas [UBER p.13-15]. Más del **95 % de las cargas por lotes y de ML corren en Spark** [UBER p.16].

**Pila de datos de Uber**, de abajo arriba [UBER p.8-12]:

```mermaid
flowchart BT
    F["Fuentes de eventos: apps móviles, telemetría, microservicios, bases de datos, terceros y cargas masivas"]
    K["Kafka: entrada de todos los eventos"]
    subgraph DL["Data lake en niveles (ingesta incremental desde Kafka)"]
        DL1["En memoria: Pinot y AresDB"]
        DL2["Caliente (hot): HDFS"]
        DL3["Templado (warm): HDFS"]
        DL4["Archivo: nube"]
    end
    CF["Capa de recursos (Compute Fabric): YARN, Mesos y Peloton, gestores de recursos del clúster"]
    subgraph PR["Motores de proceso"]
        PR1["Flujos (streaming): Flink"]
        PR2["Lotes (batch): Spark, Tez y MapReduce"]
    end
    subgraph QE["Motores de consulta"]
        QE1["Tiempo real, preagregado: AthenaX"]
        QE2["Interactivo, ad hoc: Presto y Vertica"]
        QE3["Complejo, por lotes: Hive"]
    end
    BI["Herramientas de análisis y BI: preparación de datos, dashboards, consultas ad hoc y BI"]
    F --> K --> DL --> CF --> PR --> QE --> BI
```

**Michelangelo, la plataforma de ML**, de izquierda a derecha [UBER p.13-15]:

```mermaid
flowchart LR
    K["Kafka"] --> P
    HD[("Data lake en HDFS")] --> P
    subgraph P["1. Preparación de datos"]
        P1["Flujos: Flink"]
        P2["Lotes: Hive, Spark y Tez"]
    end
    P --> PT["2. Prototipo: Jupyter Notebook y Spark Magic"]
    PT --> T["3. Entrenamiento: TensorFlow, PyTorch, XGBoost y SparkML"]
    T --> I["4. Inferencia: servicio de predicción en tiempo real y trabajos de predicción por lotes"]
    S[("Almacenes: de características (Feature Store), de modelos (Model Store) y de métricas (Metrics Store)")]
    P -.-> S
    T -.-> S
    I -.-> S
```

Las flechas punteadas indican que cada etapa lee o guarda en los almacenes; la fuente dibuja los almacenes debajo del flujo, sin precisar qué etapa usa cada uno.

### 7.2 El shuffle nativo y sus problemas

**Escritura** [UBER p.20-22]: cada *map task* (tarea de la fase map) llena un búfer (zona temporal) de memoria. Cuando se llena hace *spill* (vuelca a archivos temporales en el SSD local; SSD = Solid-State Drive, disco de estado sólido). Al final fusiona los *spills* en un **archivo de datos** y un **archivo de índice**. Los mismos datos se escriben y leen varias veces.

**Lectura** [UBER p.23-25]: cada *reduce task* pide su partición al servicio de shuffle de **cada** host mapper (máquina que ejecutó tareas map). Ese servicio lee el desplazamiento en el índice, busca en el archivo de datos y devuelve el trozo. El reducer lo guarda en un búfer, lo ordena si hace falta y lo itera. El problema es que, para una sola partición, el reducer habla con muchos hosts.

**Problemas a escala de Uber** [UBER p.26-28]: miles de terabytes de shuffle al día; SSD que se desgastan antes de lo previsto; fallos de shuffle en horas pico; el **vecino ruidoso** (*noisy neighbor*: un trabajo que satura el disco compartido y frena a los demás); y poca fiabilidad y escalabilidad del servicio en YARN y Mesos.

### 7.3 La propuesta: RSS (Zeus)

La presentación se titula "Zeus: Uber's Highly Scalable and Distributed Shuffle as a Service" (Zeus es el nombre del servicio; en el texto se le llama RSS) [UBER p.1, p.28]. Uber "invierte el paradigma map-reduce" [UBER p.29-30]: los mappers **empujan** sus datos a servidores remotos, y todos los registros de una misma partición van a **un único servidor RSS**. El reducer lee su partición de un solo servidor. Componentes [UBER p.31-32]: un **cliente** en cada executor (el Shuffle Manager), los **servidores** (con un Partitioner que asigna cada registro a su partición, un servidor que recibe los datos en flujo y SSD local) y un **registro de servicios** sobre **Zookeeper** (servicio de coordinación distribuida), del que el driver obtiene qué servidor atiende cada partición. Resultado: todo el tráfico por lotes pasa por RSS, el servicio escala horizontalmente (añadiendo servidores), baja costos y mejora la fiabilidad [UBER p.33]. Queda pendiente llevarlo a Kubernetes (orquestador de contenedores) y a la nube pública [UBER p.34].

**Relación con la teoría.** El shuffle aparece en cada dependencia *wide* y en cada límite de stage (sección 3.5). El diseño RDD resolvió el problema de compartir datos *entre* trabajos, pero el shuffle *dentro* de un trabajo sigue escribiendo en disco y cruzando la red. Por eso `reduceByKey` (que pre-agrega) es mejor que `groupByKey`, y por eso Uber externaliza el shuffle. **Compromiso de RSS**: los mappers pagan un salto de red al escribir y hay que operar un servicio más. A cambio, la lectura es más simple, el disco de cómputo sufre menos y se separa el almacenamiento del shuffle del cómputo.

---

## 8. (REFORZAMIENTO: ya entraba en el parcial) Del Data Lake al Lakehouse

### 8.1 Dos antecedentes con defectos opuestos

El **data warehouse** (almacén de datos corporativo) es la fuente única de verdad: muy estructurado, con *schema-on-write* (el dato tiene que cumplir el esquema antes de guardarse), optimizado para SQL, con ACID y con viaje en el tiempo [LH p.3]. Sus límites: solo datos estructurados, esquema rígido, escalar es caro y hay *engine lock-in* (dependencia de un motor propietario) [LH p.4].

El **data lake** guarda todo en formato nativo, escala barato sobre almacenamiento de objetos (S3, GCS), separa almacenamiento y cómputo, usa *schema-on-read* (el esquema se aplica al leer) y formatos abiertos [LH p.5]. Sus límites: no tiene ACID, es "muy flexible" (fácil que se desordene), no está optimizado para SQL y modificar datos es complejo [LH p.6].

### 8.2 La síntesis: capa de metadatos

El **Lakehouse** (2020) añade sobre el lago una **capa de metadatos** [LH p.8-9]: almacena todos los formatos, con ACID, optimizado para SQL, con viaje en el tiempo (consultar la tabla tal como estaba en una versión anterior) y esquema híbrido. Tiene 4 capas [LH p.10]: almacenamiento de objetos (archivos crudos); metadatos (historial de esquema, logs ACID, manifiestos: listas de los archivos que forman la tabla); motor de consulta (Spark, Trino); y consumo (Power BI, Tableau). Qué hace la capa de metadatos [LH p.11]:

- **File tracking**: los archivos se registran en la metadata, no se deducen de los directorios (`/year=2026/month=06/`).
- **Data skipping**: guarda estadísticas por archivo (mínimo y máximo) para no leer los que no pueden contener el dato buscado.
- **ACID con snapshots** (instantáneas versionadas): cada escritura crea un snapshot que solo se confirma si todo se insertó bien.
- **Evolución de esquema**: el esquema vive en la metadata, así que cambiarlo no exige reescribir los datos.

**Delta Lake** (formato de tabla creado por Databricks, la empresa que da soporte comercial a Spark [SMR p.10]) por dentro [LH p.12-14]:

```
users_table/
  _delta_log/000000.json   metaData: id, formato parquet, schemaString(id:int, name:string)
  _delta_log/000001.json   add part-0001.parquet  stats {min id:1, max id:100}
  _delta_log/000002.json   remove part-0001.parquet ; add part-0002.parquet   ← modificación
  part-0001.parquet, part-0002.parquet
```

El log solo crece: modificar es añadir un JSON que quita el archivo viejo y agrega el nuevo. Leer la tabla en la versión 1 es viaje en el tiempo [esta última inferencia: fuera de las diapositivas].

**Aplicaciones** [LH p.16-17]. Netflix tenía petabytes en Hive, que rastreaba los datos por directorio y hacía lentas las consultas. Creó **Apache Iceberg**: un árbol de manifiestos que separa la ubicación física de la partición lógica, con **control de concurrencia optimista** (cada escritor trabaja sin bloquear y solo se verifica el conflicto al confirmar). Uber necesitaba millones de *upserts* (insertar o actualizar según exista la clave) y borrados sobre archivos inmutables. Creó **Apache Hudi**, que registra los cambios en un *delta log* (registro de cambios) y los fusiona con los datos base al leer.

**Tabla 3. Data Warehouse, Data Lake y Lakehouse** [LH p.3-11]

| Aspecto | Data Warehouse | Data Lake | Lakehouse |
|---|---|---|---|
| Tipos de datos | Solo estructurados | Todos | Todos |
| Esquema | On-write | On-read | Híbrido |
| ACID / viaje en el tiempo | Sí / sí | No / no aparece | Sí / sí |
| SQL | Optimizado | No optimizado | Optimizado |
| Costo y apertura | Caro, *lock-in* | Barato, formatos abiertos | Barato, formatos abiertos + metadatos |
| Integración típica | ETL antes de cargar | Sin ETL obligatorio | ELT: cargar crudo y transformar dentro |

**Relación con el resto.** Spark es el motor de la capa 3 y Parquet ya es fuente nativa de Spark SQL [SQL p.16]. El final pide un flujo **ELT** (Extract, Load, Transform: cargar el dato crudo y transformarlo dentro del motor) con Parquet en HDFS [FINAL p.2]: *schema-on-read* ordenado con un catálogo, que en el examen es el Hive Metastore. El problema de Netflix (Hive rastrea por directorio) es justo el límite de ese catálogo que los formatos de tabla abiertos superan [relación: fuera de las diapositivas].

---

## 9. Despliegue: Spark sobre YARN y HDFS, con Hive Metastore

### 9.1 Qué hace cada pieza

La guía instala Spark 3.5.8 sobre un clúster Hadoop 3.3.6 ya existente [GUÍA p.1] y lo configura para usar YARN como gestor de recursos [GUÍA p.4]:

| Pieza | Master (1 máquina virtual) | Workers (1 o más máquinas virtuales) |
|---|---|---|
| HDFS | NameNode: guarda los metadatos (qué bloques forman cada archivo y dónde están) | DataNode: guarda los bloques |
| YARN | ResourceManager: reparte los recursos | NodeManager: lanza los contenedores |
| Spark | `spark-shell`, donde corre el driver (modo client) | Executors, dentro de contenedores YARN |

[Nombres de roles de HDFS y YARN y explicación de cada opción: fuera de las diapositivas; la guía asume el clúster Hadoop previo.] Cada VM (Virtual Machine, máquina virtual) cumple un papel. Un contenedor YARN es un paquete de CPU y memoria reservado en un nodo. Lo que significa la configuración [GUÍA p.2-4]:

- `HADOOP_CONF_DIR`/`YARN_CONF_DIR`: dónde están los XML (eXtensible Markup Language, archivos de configuración como `core-site.xml`) de Hadoop; así Spark encuentra el NameNode y el ResourceManager.
- `spark.master yarn` + `deployMode client`: el driver corre donde se lanza `spark-shell`. En modo *cluster* correría dentro de un contenedor.
- `spark.eventLog.*` en `hdfs:///spark-logs`: historial de aplicaciones terminadas, visible con el History Server (servidor de historial).
- `spark.yarn.jars local:/opt/spark/jars/*`: los contenedores usan el Spark instalado en cada nodo; por eso los pasos 6 y 7 lo copian a los *workers*.
- `spark.local.dir`/`SPARK_LOCAL_DIRS`: espacio temporal donde van *spills* y archivos de shuffle (sección 7). Con YARN, los executors usan los directorios que asigna el NodeManager.
- `spark.hadoop.validateOutputSpecs false`: permite escribir sobre una carpeta de salida que ya existe (si no, `saveAsTextFile` falla).

La **localidad de datos** une HDFS y Spark: un RDD leído de HDFS tiene una partición por bloque, y `preferredLocations` indica los nodos que tienen ese bloque [RDD p.26, p.29]. Las demos de la guía (contar `ERROR` en un log en HDFS y K-Means desde un `.scala`) reproducen el ejemplo de minería de logs y el de ML iterativo [GUÍA p.4-5].

### 9.2 Hive Metastore y bases de datos lógicas [fuera de las diapositivas]

El final pide configurar Hive Metastore "a modo de investigación" para crear bases de datos lógicas con Spark SQL, con almacenamiento físico en HDFS [FINAL p.1-2]. Las diapositivas solo mencionan el soporte de Hive en SparkSession [SQL p.17] y HiveQL [SQL p.8]. Lo esencial:

- El **metastore** guarda *metadatos*, no datos: bases, tablas, columnas y tipos, particiones y la ruta de cada tabla. Los datos viven en el **warehouse** (`spark.sql.warehouse.dir`, p. ej. `hdfs:///user/hive/warehouse`).
- Por defecto el metastore usa **Derby** (base de datos embebida en Java que crea la carpeta `metastore_db` y admite una sola sesión a la vez). Para un clúster compartido se usa una base externa, como MySQL o PostgreSQL.
- `CREATE DATABASE salud` crea el directorio `salud.db` en el warehouse. Esa es la "base de datos lógica (.db)" del enunciado.
- Una **tabla gestionada** (*managed*, `saveAsTable`) pertenece al catálogo: borrarla borra los datos. Una **tabla externa** solo apunta a una ruta. Una **vista temporal** (`createOrReplaceTempView`, la que se usó en clase) vive solo en la sesión y desaparece al cerrarla.

```scala
val spark = SparkSession.builder().appName("ELT salud")
  .config("spark.sql.warehouse.dir", "hdfs:///user/hive/warehouse")
  .enableHiveSupport().getOrCreate()
spark.sql("CREATE DATABASE IF NOT EXISTS salud")
crudo.write.mode("overwrite").format("parquet").saveAsTable("salud.atenciones")   // Load
spark.sql("CREATE TABLE salud.resumen AS SELECT ... FROM salud.atenciones")      // Transform
```

### 9.3 Un nodo frente al clúster

El final pide tiempos, *speedup*, CPU y memoria, y "explicar la razón de las salidas" [FINAL p.2]. *Speedup* = T(1 nodo) / T(clúster); eficiencia = speedup / número de nodos [fuera de las diapositivas]. Con datos pequeños el clúster puede salir **más lento**: arrancar contenedores, planificar tareas y hacer shuffles por la red cuesta más que el cálculo [fuera de las diapositivas], coherente con "la red suele ser el cuello de botella" [ML p.7]. Gana cuando hay suficiente trabajo por partición y las iteraciones reutilizan la caché.

**Inconsistencia que conviene conocer.** El enunciado pide en el master "el NameNode de HDFS y el Máster Spark" y en los nodos "Data Nodes y Spark Workers" [FINAL p.1]. Eso es vocabulario del modo **Standalone** (gestor propio de Spark, con demonios, es decir, procesos de servicio en segundo plano, Master y Worker). La guía configura **YARN** (`spark.master yarn`), donde no corren demonios Master ni Worker de Spark: el ResourceManager y los NodeManagers hacen ese papel [fuera de las diapositivas]. Las dos arquitecturas son válidas; en el examen conviene nombrar ambas y decir cuál se usó.

---

## 10. Síntesis: compromisos y cuándo usar cada cosa

**El hilo**: memoria + linaje da generalidad (3); esquema, optimización (4); micro-lotes, unificación (5); pipelines, reutilización (6); el shuffle es el límite físico (7); los metadatos dan fiabilidad (8); el clúster lo junta todo (9).

- **RDD o DataFrame**: DataFrame o SQL para datos tabulares, porque Catalyst optimiza y spark.ml lo exige. RDD para texto libre, estructuras arbitrarias o control fino del particionado.
- **Cachear o no**: solo si el RDD o DataFrame se reutiliza (iteraciones, varias consultas). Si no cabe, `MEMORY_AND_DISK`. Con linaje largo y dependencias *wide*, hacer checkpoint.
- **`reduceByKey` o `groupByKey`**: `reduceByKey` si la agregación es asociativa y conmutativa (como `+`). `groupByKey` solo si de verdad se necesitan todos los valores juntos.
- **`collect` o `take`/`saveAsTextFile`**: `collect` solo con resultados pequeños, porque todo va al driver.
- **Batch o streaming**: streaming si el valor del dato cae con el tiempo (fraude, tendencias). El micro-lote basta para latencias de segundos; para milisegundos, un motor registro a registro.
- **spark.mllib o spark.ml**: spark.ml para trabajo nuevo con pipelines y grid search; spark.mllib solo si un algoritmo existe únicamente allí.
- **Lake o Lakehouse**: Lakehouse cuando hay actualizaciones, concurrencia o necesidad de ACID y SQL rápido sobre archivos abiertos.
- **Clúster o un nodo**: clúster cuando el volumen o el cómputo superan el costo de coordinación.

---

## 11. Limitaciones y problemas abiertos

- **La memoria no es gratis.** La caché compite con la ejecución. Los objetos deserializados ocupan mucho y presionan al recolector de basura de la JVM [esto último: fuera de las diapositivas]. La política LRU puede expulsar justo lo que se va a reutilizar [RDD p.33].
- **El shuffle sigue tocando disco y red.** Es el cuello de botella a escala; las soluciones remotas como RSS aún maduran fuera de Uber [UBER p.34].
- **Unificación parcial.** El micro-lote tiene un piso de latencia, y las empresas siguen usando motores separados (Uber: Flink para flujos, Presto o Vertica para consultas interactivas [UBER p.8-12]). "Una pila para todo" [STR p.37] se cumple solo en parte.
- **ML distribuido limitado por la red** [ML p.7] y por el catálogo de algoritmos [ML p.17]. Por ejemplo, spark.ml no trae KNN (k vecinos más cercanos, que clasifica según los k ejemplos más parecidos), y su MLP y su `LinearSVC` son clasificadores, no regresores [fuera de las diapositivas]. El final pide "regresión" con MLP y SVM y "clasificación" con KNN [FINAL p.2], así que hay que derivar o implementar a mano.
- **Lakehouse**: depende de una capa de metadatos bien gestionada. La concurrencia entre escritores y la acumulación de muchos archivos pequeños siguen siendo problemas prácticos [concurrencia: LH p.16; archivos pequeños: fuera de las diapositivas].

---

## 12. Lo que dice la diapositiva y la precisión técnica

El docente puede calificar con la versión de la diapositiva: conviene conocerla y saber matizarla.

1. **Tipo de `flatMap`** [SMR p.50]: la diapositiva pone `RDD[List[String]]`; lo correcto es `RDD[String]`, porque `flatMap` aplana. `RDD[Array[String]]` sería el de `map(_.split(...))` (el notebook ClaSp10_V01 compara ambos).
2. **"Una partición por JVM"** [SMR p.19]: un executor (una JVM) suele tener muchas particiones. Lo que vale es **una tarea por partición** [SMR p.48].
3. **"Spark no depende de Hadoop porque tiene su propio sistema"** [SMR p.11]: tiene motor y gestor de clúster propios (Standalone), pero no sistema de archivos distribuido; usa HDFS, S3, etc. ("solo usa Hadoop con fines de almacenamiento", dice la misma diapositiva).
4. **"collect hace que se ejecuten parallelize, filter y map"** [SMR p.21]: `parallelize` crea un RDD; no es una transformación.
5. **"Error" frente a "ERROR"; "starsWith"** [SMR p.25-26; RDD p.7]: el filtro distingue mayúsculas, así que el resultado cambia (ClaSp01_V05 lo muestra con "They"/"they"). "starsWith" es errata de `startsWith`.
6. **"Dos tipos de aplicaciones"** [RDD p.2] nombra solo los iterativos; la otra es la minería de datos interactiva [SMR p.8].
7. **"5× menos código"** [SMR p.11] frente a **"2-5×"** [SQL p.3]: cifras promocionales distintas para la misma idea.
8. **"Los RDD sufren de borrado de tipos"** [SQL p.11]: el sentido es que el motor no ve la estructura interna de los objetos; el "borrado de tipos" de la JVM (los genéricos se pierden al ejecutar) es otra cosa [fuera de las diapositivas].
9. **"Reejecución en lugar de replicación"** [SMR p.14] frente a Streaming, que **replica la entrada en memoria** [STR p.23]: no se contradicen, una entrada en vivo no se puede releer.
10. **"Exactamente una vez para todas las transformaciones"** [STR p.31]: no se extiende automáticamente a las salidas externas. En [STR p.39] el código usa `file` en vez de `stream` (errata).
11. **spark.mllib "eliminación prevista para 3.0"** [ML p.28]: no ocurrió en las 3.x; sigue en mantenimiento [fuera de las diapositivas]. "spark.ml tiene menos algoritmos" [ML p.17] es la afirmación de la diapositiva; hoy spark.ml es la API principal.
12. **"Dos o más clases (clasificación binaria)"** [ML p.24]: binaria es con dos; con más es multiclase.
13. **Notebook del crédito alemán** [NB ClaSp12_V02]: imprime "accuracy" con `BinaryClassificationEvaluator`, cuya métrica por defecto es areaUnderROC (AUC), no la exactitud [fuera de las diapositivas].
14. **"Servicio externo de shuffle"** [UBER p.16, p.24]: "externo" al proceso executor, pero en el **mismo host**; RSS es *remoto*, en otras máquinas.
15. **Data Warehouse con "viaje en el tiempo"** [LH p.3]: lo tienen algunos productos, no todo *data warehouse* [fuera de las diapositivas].
16. **Final frente a guía**: "NodeName" (errata de NameNode), "Máster Spark" y "Spark Workers" (modo Standalone) frente a YARN en la guía (sección 9.3).

---

## 13. Glosario

- **Acción**: operación que dispara el cálculo y devuelve un valor o escribe datos (`count`, `collect`, `save`).
- **ACID**: Atomicidad, Consistencia, Aislamiento, Durabilidad; garantías de una transacción.
- **Broadcast**: copia de solo lectura enviada una vez a cada nodo.
- **Catalyst**: optimizador de Spark SQL basado en reglas sobre árboles de consulta.
- **Checkpoint**: guardar un RDD en almacenamiento estable para cortar su linaje.
- **DAG**: grafo dirigido acíclico de operaciones; Spark lo parte en stages.
- **DataFrame / Dataset**: colección distribuida con esquema; DataFrame = `Dataset[Row]`, sin tipo de objeto.
- **Dependencia narrow / wide**: estrecha (1 a 1 entre particiones, sin shuffle) / ancha (1 a muchos, con shuffle).
- **Driver / executor**: proceso que coordina y guarda el linaje / proceso en un *worker* que ejecuta tareas y cachea.
- **DStream**: flujo discretizado, una secuencia de RDD, uno por micro-lote.
- **ELT / ETL**: cargar y luego transformar dentro del motor / transformar antes de cargar.
- **Estimator / Transformer**: etapa con `fit` que produce un modelo / etapa con `transform` de DataFrame a DataFrame.
- **HDFS**: sistema de archivos distribuido de Hadoop (NameNode guarda los metadatos, DataNodes guardan los bloques).
- **Hive Metastore**: catálogo de bases, tablas, esquemas y rutas, usado por Spark SQL.
- **Lakehouse**: data lake con capa de metadatos (ACID, *data skipping*, evolución de esquema, viaje en el tiempo).
- **Linaje**: grafo de transformaciones que permite recalcular particiones perdidas.
- **Partición**: fragmento de un RDD; se procesa con una tarea.
- **Pipeline (spark.ml)**: secuencia de Transformers y Estimators; también es un Estimator.
- **RDD**: colección distribuida, inmutable, particionada y tolerante a fallos.
- **RSS**: Remote Shuffle Service de Uber (Zeus); cada partición va a un único servidor remoto.
- **Shuffle**: redistribución de los datos por clave entre nodos.
- **Speedup / scaleout**: aceleración con más máquinas para los mismos datos / mantener el tiempo al crecer datos y máquinas a la vez.
- **Stage / task**: tramo del DAG sin shuffle / unidad de trabajo sobre una partición.
- **YARN**: gestor de recursos de Hadoop (ResourceManager y NodeManagers).

---

## Apéndice: preguntas probables y respuestas modelo

> **Aviso.** Estas preguntas son una **predicción mía** a partir del énfasis de las diapositivas, de las prácticas y del estilo de la PC3. **No son preguntas conocidas del examen.** Las respuestas están pensadas para escribirse a mano en pocos minutos.

**1. Describa con un ejemplo de código básico el proceso de linaje y cómo participan los RDD.**
`lines = sc.textFile("hdfs://log")`; `errors = lines.filter(_.startsWith("ERROR"))`; `errors.persist()`; `errors.count()`. Cada transformación crea un RDD nuevo que recuerda su padre y la función aplicada (lines →filter→ errors). Nada corre hasta la acción `count`. Si se pierde una partición de `errors`, Spark vuelve a aplicar el `filter` solo a la partición correspondiente de `lines` (leída de HDFS), sin réplicas ni reiniciar el programa.

**2. Explique con un ejemplo la diferencia en el uso de memoria entre Hadoop y Spark.**
Regresión logística de 10 iteraciones. Hadoop: cada iteración es un trabajo MapReduce que lee los puntos de HDFS y escribe el resultado en HDFS (replicado ×3), con mucha E/S de disco. Spark: lee y parsea una vez, hace `persist()` en la RAM de los executors y cada iteración es un `map` y un `reduce` en memoria. Las diapositivas dan 184 s frente a 15 s por iteración con 25 máquinas [RDD p.37].

**3. Diferencie transformación y acción. ¿Qué hace `rdd.persist()`?**
Una transformación (`map`, `filter`, `reduceByKey`) devuelve otro RDD y es perezosa. Una acción (`count`, `collect`, `saveAsTextFile`) ejecuta el DAG y devuelve un valor al driver o escribe datos. `persist()` también es perezoso: marca el RDD, la primera acción lo calcula y lo deja en caché (MEMORY_ONLY por defecto) y las siguientes lo reutilizan.

**4. ¿Qué son las dependencias narrow y wide y cómo determinan las stages?**
Narrow: cada partición del padre alimenta a una sola del hijo (`map`, `filter`, `union`); se encadenan dentro de una stage. Wide: una partición alimenta a varias (`groupByKey`, `join` sin co-particionar); exigen shuffle y cortan la stage. *Word count*: stage 1 = textFile→flatMap→map; shuffle; stage 2 = reduceByKey→collect.

**5. ¿Por qué se prefiere `reduceByKey` a `groupByKey`? Salida para `("This",2),("is",3),("Spark",5),("is",3)`.**
`reduceByKey` combina dentro de cada partición antes del shuffle, como un *combiner*, y envía menos datos por la red; `groupByKey` envía todos los valores. `reduceByKey(_+_)`: (This,2), (is,6), (Spark,5). `groupByKey`: (This,[2]), (is,[3,3]), (Spark,[5]). El orden puede variar.

**6. ¿Cómo tolera fallos un RDD sin replicar? ¿Cuándo conviene el checkpoint?**
Sus transformaciones son de grano grueso y deterministas: basta guardar el linaje para recalcular una partición perdida desde los datos estables, en paralelo en otros nodos. La DSM, con escrituras de grano fino, debe replicar o registrar cada actualización. El checkpoint conviene con linajes largos con dependencias wide (los ranks de PageRank).

**7. Diferencie RDD, DataFrame y Dataset. ¿Por qué un DataFrame es más eficiente?**
RDD: objetos opacos para el motor, sin optimización automática. DataFrame: filas con esquema (`Dataset[Row]`), operaciones relacionales o SQL, plan lógico perezoso. Dataset: igual, pero tipado con una clase de Scala o Java. Al conocer columnas y tipos, Catalyst reordena el plan (filtros antes, solo las columnas necesarias) y genera código.

**8. ¿Qué es SparkSession? ¿En qué se diferencia una vista temporal de una tabla del Hive Metastore?**
SparkSession es el punto de entrada unificado desde Spark 2.0 (DataFrames, `spark.sql`, Hive) y contiene un SparkContext. La vista temporal (`createOrReplaceTempView`) vive solo en la sesión. La tabla del metastore (`saveAsTable`; `CREATE DATABASE x` crea `x.db`) persiste: esquema y ruta en el catálogo, datos en el warehouse de HDFS.

**9. ¿Cómo funciona Spark Streaming y cómo tolera fallos?**
Corta el flujo en lotes de X segundos; cada lote es un RDD y la secuencia es un DStream. Se procesa con operaciones de RDD y con ventanas (`window(Minutes(10), Seconds(1))`). La entrada se replica en memoria de varios workers y lo demás se recalcula por linaje: el estado no se pierde y hay exactamente una vez, sin el doble conteo de Storm.

**10. Explique Transformer, Estimator y Pipeline en spark.ml.**
Transformer: `transform(DataFrame) → DataFrame`, añade columnas (Tokenizer, un modelo entrenado). Estimator: `fit(DataFrame) → Model`, que a su vez es un Transformer (LogisticRegression). Pipeline: secuencia de etapas; es un Estimator, y su `fit` devuelve un PipelineModel que aplica todo con `transform`. Vuelve reutilizable el flujo.

**11. Con numFeatures ∈ {10,100,1000}, regParam ∈ {0,1; 0,01} y validación cruzada de 3 pliegues, ¿cuántos entrenamientos hay y para qué?**
6 combinaciones × 3 pliegues = 18 entrenamientos (cada uno con 2 pliegues; se evalúa en el tercero). Se promedia la métrica por combinación, se elige la mejor y se reentrena con todos los datos. Sirve para ajustar hiperparámetros sin depender de una sola partición de prueba.

**12. ¿En qué se diferencia el ML distribuido del no distribuido? Defina speedup y scaleout.**
Necesita almacenamiento distribuido y su cuello de botella es la red, no la CPU ni el disco; hay que decidir qué difundir por broadcast, qué cachear y qué paralelizar. Speedup: mismos datos, más máquinas, cuánto baja el tiempo (T1/Tp; ideal lineal). Scaleout: datos y máquinas crecen juntos y el tiempo debería mantenerse.

**13. Describa el shuffle nativo de Spark y la solución RSS de Uber.**
Nativo: cada map task llena un búfer, hace spill al SSD local y fusiona en un archivo de datos y uno de índice; cada reducer pide su partición a todos los hosts mapper. Problemas: mucha E/S, SSD gastados, vecino ruidoso, fallos en horas pico. RSS: cada partición va a un único servidor remoto (asignado por el driver con Zookeeper) y el reducer lee de uno solo. Escala horizontalmente, a cambio de un salto de red y un servicio más que operar.

**14. *(Reforzamiento: ya entraba en el parcial)* Compare Data Warehouse, Data Lake y Lakehouse. ¿Qué aporta la capa de metadatos?**
DW: estructurado, schema-on-write, ACID, SQL rápido; caro, rígido, con lock-in. Lake: todo tipo de datos, barato, formatos abiertos, schema-on-read; sin ACID y difícil de modificar. Lakehouse: el lago más metadatos (Delta, Iceberg, Hudi) que registran archivos, guardan estadísticas para data skipping, versionan cada escritura como snapshot ACID (`_delta_log` con add/remove) y permiten evolucionar el esquema y viajar en el tiempo.

**15. Describa la arquitectura del clúster del examen final.**
Master: NameNode (HDFS) y ResourceManager (YARN); el driver corre ahí en modo client (`spark-shell --master yarn --deploy-mode client`). Workers: DataNode y NodeManager; los executors corren en contenedores YARN cerca de los bloques (localidad de datos). Logs de eventos en `hdfs:///spark-logs`. Con `enableHiveSupport` y el warehouse en HDFS, Spark SQL crea bases `.db` registradas en el Hive Metastore. En modo Standalone habría un Spark Master y Spark Workers en lugar de YARN.
