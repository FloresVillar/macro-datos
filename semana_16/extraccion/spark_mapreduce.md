# Extracción: 09 SparkMapReduce_es.pdf (63 págs.)

Fuente: `semana_9/09 SparkMapReduce_es.pdf`. Se leyeron las páginas 1 a 63 como imagen y se compararon con `semana_9/09 SparkMapReduce_es.pdf.md`. Texto en español salvo que se indique. [IMAGEN] marca contenido que solo aparece en la figura o captura.

## Pág. 1
Título: "Spark MapReduce".

## Pág. 2 — Motivación de Spark
- MapReduce simplificó mucho el análisis de big data en clústeres grandes y poco fiables. Es excelente para cálculos de una sola pasada.
- Al hacerse popular, los usuarios quisieron más: análisis más complejos y de varias pasadas (ML, gráficos), consultas ad hoc más interactivas, procesamiento de flujos en tiempo real.
- Los tres casos necesitan un intercambio de datos más rápido entre trabajos paralelos.
- Reacción: modelos especializados, p. ej. Pregel (grafos) y Storm (flujos).

## Pág. 3 — Limitaciones de MapReduce
- [IMAGEN] Diagrama Map → Reduce entre datos de entrada y salida. Recuadro: "Ventajas del flujo de datos: el tiempo de ejecución puede decidir dónde ejecutar las tareas y recuperarse automáticamente de los fallos."
- Como modelo de programación general:
  - Es más adecuado para cálculos de una sola pasada sobre un gran conjunto de datos.
  - Es difícil componer y anidar operaciones múltiples.
  - No permite expresar operaciones iterativas.
- Cómo se implementa en Hadoop:
  - Todos los conjuntos de datos se leen del disco y se vuelven a escribir en él.
  - Los datos se replican (normalmente) tres veces para mayor fiabilidad.
  - No es fácil escribir programas MapReduce en Java.

## Pág. 4 — Compartimiento de datos en MapReduce
- [IMAGEN] Flujo iterativo: Input → HDFS read → iter. 1 → HDFS write → HDFS read → iter. 2 → HDFS write → …
- [IMAGEN] Flujo de consultas: Input → HDFS read → query 1, 2, 3, … → result 1, 2, 3.
- Caption: "Lento debido a: replication, serialization, and disk IO".
- Las aplicaciones complejas, el streaming y las consultas interactivas necesitan **primitivas eficaces para compartir datos**, que MapReduce no tiene.

## Pág. 5 — Compartición de datos en MapReduce (cont.)
- Los trabajos iterativos implican mucha E/S de disco en cada repetición.
- Las consultas interactivas y el procesamiento en línea implican mucha E/S de disco.
- [IMAGEN] Ciclo de etapas (Stage 1, 2, 3) con lectura/escritura a disco; cuadro "Disk I/O is very slow!". Abajo: "Interactive mining" (Query 1, 2, 3 sobre un mismo input) y "Stream processing" (Job 1, Job 2).

## Pág. 6 — Ejemplo: PageRank
- Multiplicación repetida de matrices y vectores dispersos.
- Requiere unir repetidamente las listas de adyacencia de páginas y el vector de rango.
- [IMAGEN] Neighbors (id, edges) y Ranks (id, rank) por iteración 1, 2, 3. Anotación: "Same file grouped over and over" (el mismo archivo de vecinos se agrupa en cada iteración).

## Pág. 7 — Hardware para Big Data
- Muchos discos duros, muchos CPUs y "un montón de memory!" (imágenes sin texto adicional).

## Pág. 8 — Objetivos de Spark
- Mantener más datos en memoria para mejorar el rendimiento.
- Ampliar el modelo MapReduce para admitir mejor dos clases de aplicaciones analíticas: algoritmos iterativos (aprendizaje automático, gráficos) y minería de datos interactiva.
- Mejorar la programabilidad: integración en el lenguaje Scala, con uso interactivo desde el intérprete Scala.

## Pág. 9 — Compartición de datos en Spark usando RDD
- [IMAGEN] Iterativo: Input → iter. 1 → memoria distribuida → iter. 2 → …
- [IMAGEN] Consultas: Input → one-time processing → memoria distribuida → query 1, 2, 3, …
- Texto de la figura: "10-100× rápido que red y disco".

## Pág. 10 — Qué es Spark (historia)
- Respuesta popular a "¿Qué hay más allá de MapReduce?".
- Motor de procesamiento de datos a gran escala, de código abierto. Soporta flujos de datos generalizados.
- Escrito en Scala, con enlaces en Java y Python.
- Historia: desarrollado en AMPLab de la Universidad de Berkeley en 2009; liberado como código abierto en 2010; proyecto de alto nivel de Apache en febrero de 2014; soporte comercial por Databricks.
- [IMAGEN] Línea de tiempo: 2002 MapReduce @ Google; 2004 MapReduce paper; 2006 Hadoop @ Yahoo!; 2008 Hadoop Summit; 2010 Spark paper; 2014 Apache Spark top-level.

## Pág. 11 — Qué es Spark (eficiencia y usabilidad)
- Sistema de cálculo en clúster rápido y expresivo, interoperable con Apache Hadoop.
- Eficiencia mediante: primitivas de cómputo en memoria y grafos de cálculo generales.
- Cifras de la diapositiva: "Up to 100× faster (2-10× on disk)"; "Often 5× less code".
- Usabilidad mediante: API enriquecidas en Scala, Java y Python; shell interactivo.
- Spark NO es: una versión modificada de Hadoop; dependiente de Hadoop (tiene su propio sistema); solo usa Hadoop con fines de almacenamiento.

## Pág. 12 — Qué es Spark (ecosistema BDAS)
- Spark es la base de un amplio conjunto de proyectos del Berkeley Data Analytics Stack (BDAS).
- [IMAGEN] Sobre la base Spark: Shark (SQL), Spark Streaming (real-time), GraphX (graph), MLlib (machine learning), "…".
- Lista: Spark Streaming (flujos), GraphX (gráficos), MLlib (aprendizaje automático), Spark SQL (SQL en Spark).

## Pág. 13 — Fuentes de datos
- Archivos locales (ej. `file:///opt/httpd/logs/access_log`), S3, Hadoop Distributed Filesystem.
- HDFS: ficheros regulares, ficheros de secuencia, cualquier otro InputFormat de Hadoop.
- HBase, Cassandra, etc.

## Pág. 14 — Spark Ideas
- Sistema informático expresivo, no limitado al modelo map-reduce.
- Facilitar la memoria del sistema para evitar guardar resultados intermedios en disco y almacenar datos en caché para consultas repetitivas (ej. aprendizaje automático).
- Superponer un sistema en memoria a Hadoop.
- Lograr tolerancia a fallos mediante reejecución en lugar de replicación.

## Pág. 15 — Componentes de Spark
- Un programa Spark crea primero un objeto **SparkContext**: indica a Spark cómo y dónde acceder a un clúster; puede conectarse a varios gestores de clúster (ej. YARN o su propio gestor).
- **Cluster manager**: asignación de recursos entre aplicaciones.
- **Spark executor**: ejecuta aplicaciones y accede a los datos almacenados.
- [IMAGEN] Your application (driver program) con SparkContext → Cluster manager y Local threads → Workers con Spark executor → Amazon S3, HDFS or other storage.

## Pág. 16 — Desafío
- Sistemas existentes: los sistemas de almacenamiento en memoria tienen interfaces basadas en actualizaciones "finas" (leer y escribir celdas de una tabla; ej. bases de datos, almacenes clave-valor, memoria distribuida).
- Requieren replicar datos o registros entre nodos para tolerancia a fallos: "expensive!", 10-100× más lenta que la escritura en memoria.
- **Pregunta de la diapositiva:** "¿Cómo diseñar una abstracción de memoria distribuida que sea a la vez tolerante a fallos y eficiente?"

## Pág. 17 — Solución: Conjuntos de datos distribuidos resilientes
- Datasets Distribuidos Resilientes (RDDs): colecciones distribuidas de objetos que pueden almacenarse en caché en todo el clúster; se manipulan con operadores paralelos; se recalculan automáticamente en caso de fallo, basándose en el linaje.
- Los RDDs pueden expresar muchos algoritmos paralelos y capturar muchos modelos de programación: data flow models (MapReduce, SQL) y modelos especializados para apps iterativas (Pregel).

## Pág. 18 — Qué es RDD
- **Resilient Distributed Datasets**: abstracción tolerante a fallos para la computación en clúster en memoria. Es una abstracción de memoria distribuida que permite cálculos en memoria en grandes clústeres de forma tolerante a fallos.
- **Resiliente**: tolerante a fallos; puede recomputar particiones perdidas o dañadas por fallos de nodo.
- **Distribuido**: datos que residen en varios nodos del clúster.
- **Dataset**: colección de elementos particionados (ej. tuplas u otros objetos que representan registros).
- RDD es la principal abstracción de datos en Apache Spark y el núcleo de Spark. Permite operaciones sobre una colección de elementos en paralelo.

## Pág. 19 — Características de RDD
- **In-Memory**: los datos se almacenan en memoria, en tamaño y tiempo tanto como sea posible.
- **Immutable / Read-Only**: no cambia una vez creado; solo se transforma en nuevos RDDs.
- **Lazy evaluated**: los datos no están disponibles ni transformados hasta que una acción desencadena la ejecución.
- **Cacheable**: se pueden guardar en almacenamiento persistente: memoria (por defecto y la más preferida) o disco (la menos preferida por la velocidad de acceso).
- **Parallel**: procesa los datos en paralelo.
- **Typed**: los valores tienen tipo, p. ej. RDD[Long] o RDD[(Int, String)].
- **Partitioned**: los datos se dividen en particiones y se distribuyen entre nodos (una partición por JVM, que puede o no corresponder a un único nodo).

## Pág. 20 — RDD Operaciones
- [IMAGEN] Diagrama: TRANSFORMATION → RDD → ACTION → VALUE.
- **Transformation**: retorna un nuevo RDD. No se evalúa nada al llamarla; toma un RDD y devuelve otro. Incluye map, filter, flatMap, groupByKey, reduceByKey, aggregateByKey, join, etc.
- **Action**: evalúa y retorna un nuevo valor. Al llamarla se calculan en ese momento todas las consultas de procesamiento y se devuelve el resultado. Incluye reduce, collect, count, first, take, countByKey, foreach, saveAsTextFile, etc.

## Pág. 21 — Trabajando con RDDs
- Crear un RDD desde una fuente: paralelizando colecciones existentes en Python, transformando RDDs existentes, o desde archivos en HDFS u otros almacenes.
- Aplicar transformaciones (ej. map, filter) y acciones (ej. collect, count).
- Los usuarios pueden controlar otros aspectos, como la persistencia y el particionado de datos.
- [IMAGEN] `<list>` → parallelize → RDD → filter → filtered RDD → map → mapped RDD → collect → Result. Recuadro: "collect action causes parallelize, filter, and map transforms to be executed".

## Pág. 22 — Creando RDDs
- Desde HDFS, archivos de texto, Amazon S3, Apache HBase, SequenceFiles u otro formato de entrada de Hadoop.
- Ejemplo: `val inputfile = sc.textFile("...", 4)`: RDD distribuido en 4 particiones; los elementos son líneas de entrada; la evaluación perezosa significa que todavía no hay ejecución.
- [IMAGEN] Salida de consola: `scala> val inputfile = sc.textFile("pg100.txt")` → `inputfile: org.apache.spark.rdd.RDD[String] = pg100.txt MapPartitionsRDD[17] at textFile at <console>:24`.
- Convertir una colección Python en RDD: `sc.parallelize([1, 2, 3])`.
- Desde un InputFormat de Hadoop existente: `sc.hadoopFile(keyClass, valClass, inputFmt, conf)`.

## Pág. 23 — Transformaciones en Spark
- Crean un nuevo dataset a partir de uno existente.
- Evaluación perezosa: Spark recuerda el conjunto de transformaciones aplicadas al dataset base; optimiza los cálculos y se recupera de fallos.
- [IMAGEN] Tabla "Transformation | Description":
  - `map(func)`: devuelve un nuevo dataset distribuido formado al pasar cada elemento de la fuente por la función func.
  - `filter(func)`: devuelve un nuevo dataset con los elementos de la fuente para los que func devuelve true.
  - `distinct([numTasks])`: devuelve un nuevo dataset con los elementos distintos de la fuente.
  - `flatMap(func)`: similar a map, pero cada elemento de entrada puede mapearse a 0 o más salidas (por eso func debe devolver una Seq y no un solo elemento).

## Pág. 24 — Acciones en Spark
- Hacen que Spark ejecute las transformaciones pendientes; son el mecanismo para obtener resultados de Spark.
- [IMAGEN] Tabla "Action | Description":
  - `reduce(func)`: agrega los elementos del dataset con func. func toma dos argumentos y devuelve uno; debe ser conmutativa y asociativa para poder calcularse bien en paralelo.
  - `take(n)`: devuelve un array con los primeros n elementos.
  - `collect()`: devuelve todos los elementos como un array. ADVERTENCIA (en rojo): asegurarse de que quepan en el programa driver.
  - `takeOrdered(n, key=func)`: devuelve n elementos en orden ascendente o según la función key opcional.
- Ejemplo: `words.collect().foreach(println)`.

## Pág. 25 — Ejemplo (código con operaciones)
- Un servicio web tiene errores y los operadores quieren buscar la causa en terabytes de registros en HDFS.
- Código (texto de la diapositiva):
  - `//base RDD`, `val lines = sc.textFile("hdfs://...")`
  - `//Transformed RDD`, `val errors = lines.filter(_.startsWith("Error"))`
  - `errors.persist()`
  - `errors.count()`
  - `errors.filter(_.contains("HDFS")).map(_.split('\t')(3)).collect()`
- [IMAGEN] Lineage: lines → filter(_.startsWith("ERROR")) → errors → filter(_.contains("HDFS")) → HDFS errors → map(_.split('\t')(3)) → time fields.
- Notas: Line 1: RDD respaldado por un archivo HDFS (el RDD base `lines` no se carga en memoria). Line 3: pide que `errors` persista en memoria (los errores están en RAM).

## Pág. 26 — Gráfico de linaje
- Los RDD llevan la cuenta de su linaje: el RDD tiene suficiente información sobre su origen para calcular sus particiones a partir de datos almacenados de forma estable.
- [IMAGEN] RDD1 (lines) → RDD2 (errors) → RDD3 (HDFS errors) → RDD4 (time fields), con las mismas transformaciones que en la pág. 25.
- Ejemplo: si se pierde una partición de `errors`, Spark la reconstruye aplicando el filtro solo a la partición correspondiente de `lines`. Las particiones pueden recalcularse en paralelo en distintos nodos, sin deshacer todo el programa.

## Pág. 27 — "De construir"
- [IMAGEN] Ciclo: transformations → RDD (varias copias) → action → value. Código: el mismo de la pág. 25.

## Pág. 28 — "De construido"
- [IMAGEN] Dos vistas: la transformación de `errors` (con `errors.persist()`) y, luego, `errors.count()` como action que produce value.
- `count()` hace que Spark: 1) lea los datos; 2) sume dentro de las particiones; 3) combine las sumas en el driver.
- Texto: "Put transform and action together: `errors.filter(_.contains("HDFS")).map(_.split('\t')(3)).collect()`".

## Pág. 29 — SparkContext
- Punto de entrada a Spark para una aplicación. Una vez creado, permite: crear RDDs, crear acumuladores, crear variables de broadcast, acceder a los servicios de Spark y ejecutar jobs.
- Es esencialmente un cliente del entorno de ejecución de Spark y actúa como maestro de la aplicación.
- Lo primero que debe hacer un programa Spark es crear un objeto SparkContext, que indica cómo acceder a un clúster.
- En el shell de Spark ya existe un SparkContext especial para el intérprete, en la variable `sc`.

## Pág. 30 — RDD Persistence: Cache/Persist
- La persistencia (caché) de un dataset en memoria a lo largo de las operaciones es una de las capacidades más importantes de Spark. Cada nodo guarda las particiones que le tocan y el RDD puede reutilizarse en otras acciones.
- Cada RDD persistente puede tener un nivel de almacenamiento distinto:
  - **MEMORY_ONLY**: guarda el RDD como objetos Java deserializados en la JVM. Si no cabe, algunas particiones no se guardan y se recalculan cuando se necesitan. Es el nivel por defecto.
  - **MEMORY_AND_DISK**: si no cabe en memoria, guarda en disco las particiones que no caben y las lee de ahí cuando se necesitan.
  - `cache()` = `persist(StorageLevel.MEMORY_ONLY)`.

## Pág. 31 — ¿Por qué persistir RDD?
- Sin persistir: si se vuelve a hacer `errors.count()`, el archivo se vuelve a cargar y a calcular.
- `persist` le indica a Spark que guarde los datos en caché en memoria para reducir el costo de carga en acciones posteriores.
- `errors.persist()` no hace nada por sí mismo: es una operación perezosa. La acción siguiente desencadena el cálculo y el almacenamiento en caché.

## Pág. 32 — Spark Key-Value RDDs
- Como MapReduce, Spark admite pares clave-valor. Cada elemento de un RDD de pares es una tupla.
- [IMAGEN] Tabla "Key-Value Transformation | Description":
  - `reduceByKey(func)`: devuelve un dataset de pares (K,V) en el que los valores de cada clave se agregan con la función de reducción func, de tipo (V,V) → V.
  - `sortByKey()`: devuelve un dataset de pares (K,V) ordenados por clave en orden ascendente.
  - `groupByKey()`: devuelve un dataset de pares (K, Iterable<V>).

## Pág. 33 — Título: "Scala".

## Pág. 34 — Scala (Scalable language)
- Lenguaje de programación de propósito general, diseñado para expresar patrones comunes de forma concisa, elegante y segura.
- Soporta programación orientada a objetos y programación funcional.
- Es práctico: puede usarse como reemplazo de Java; proyectos mixtos Scala/Java; usa librerías y herramientas Java (Ant, Maven, JUnit); soporte de IDE (NetBeans, IntelliJ, Eclipse).
- [IMAGEN] Logo de Scala.

## Pág. 35 — ¿Por qué Scala?
- Lenguaje orientado a objetos puro: cada valor es un objeto y cada operación es una llamada a un método. Soporta arquitecturas de componentes avanzadas con clases y rasgos (traits).
- Lenguaje funcional: soporta funciones, estructuras de datos inmutables y prefiere la inmutabilidad frente a la mutación.
- Se integra perfectamente con Java.
- Se usa mucho en big data, p. ej. Spark y Akka.

## Pág. 36 — Scala: sintaxis básica
- Un programa Scala es una colección de objetos que se comunican invocando métodos entre sí.
- Object, Class y Methods: iguales a Java.
- Fields: cada objeto tiene su propio conjunto de variables de instancia, llamadas campos.
- Traits: como una interfaz de Java; encapsula definiciones de métodos y campos.
- Closure: función cuyo valor de retorno depende de una o más variables declaradas fuera de ella. Fórmula de la diapositiva: closure = function + environment.

## Pág. 37 — Scala está tipado estáticamente
- Sin tipo explícito: `val sum = 1 + 2 + 3`; `val nums = List(1, 2, 3)`; `val map = Map("abc" -> List(1,2,3))`.
- Con tipo explícito: `val sum: Int = 1 + 2 + 3`; `val nums: List[Int] = List(1, 2, 3)`; `val map: Map[String, List[Int]] = ...`.

## Pág. 38 — Scala es de alto nivel
- Java: bucle `for` con `Character.isUpperCase(name.charAt(i))`, bandera `hasUpperCase` y `break`.
- Scala: `val hasUpperCase = name.exists(_.isUpperCase)`.

## Pág. 39 — Scala es conciso
- Código Scala (imagen): `class Person(var name: String, private var _age: Int) { def age = _age; def age_=(newAge: Int) { println("Changing age to: " + newAge); _age = newAge } }`.
- Java equivalente: clase Person con campos `name` y `age`, constructor, y getters/setters explícitos (getName, getAge, setName, setAge).
- Nota: en el md original, el código de Scala y el de Java aparecen mezclados en un solo bloque; la imagen separa ambos.

## Pág. 40 — Variables y Values
- `var`: el valor puede cambiarse (`var foo = "foo"`; `foo = "bar"` es válido).
- `val`: variable inmutable (`val foo = "foo"`; `foo = "bar"` no es válido).

## Pág. 41 — Scala es orientado a objetos
- Todo valor es un objeto (`1.toString`). Toda operación es una llamada a método (`1 + 2 + 3` equivale a `(1).+(2).+(3)`). Se pueden omitir `.` y `( )` (`"abc" charAt 1` equivale a `"abc".charAt(1)`).
- Clases y clases abstractas como en Java; ejemplos: `class Scala extends Language("Scala")` y una clase anónima `new Language("Scala") { }`.

## Pág. 42 — Scala Traits
- Como interfaces de Java, pero permiten implementación. Los traits son apilables: `class Scala extends Language with JVM with Static`.
- Resultado: `println(new Scala)` → "Scala runs on JVM is Static".

## Pág. 43 — Scala es funcional
- Funciones de primera clase: se pasan como argumentos, se devuelven como valores, se asignan a variables o se guardan en estructuras de datos.
- Función anónima: `(x: Int) => x + 1`; `val plusOne = (x: Int) => x + 1`; `plusOne(5)` → 6.

## Pág. 44 — Scala es funcional (cierres / closures)
- Un cierre es una función cuyo valor de retorno depende de una o más variables declaradas fuera de ella.
- `var foo = 1`; `val plusFoo = (x: Int) => x + foo`; `plusFoo(5)` → 6. Con `foo = 5`, `plusFoo(5)` → 10.

## Pág. 45 — Scala es funcional (orden superior)
- Función de orden superior: toma una o más funciones como argumentos, o devuelve una función como resultado.
- `nums.map(plusOne)`, `nums.map(x => x + 1)` y `nums.map(_ + 1)` devuelven `List(2,3,4)`.

## Pág. 46 — El uso de "_" en Scala
- En funciones anónimas, `_` es marcador de posición para los parámetros: `nums.map(x => x + 1)` equivale a `nums.map(_ + 1)`.
- `List(1,2,3,4,5).foreach(print(_))` equivale a `foreach(a => print(a))`.
- Se pueden usar dos o más guiones bajos para parámetros distintos: `reduceLeft(_+_)` equivale a `reduceLeft((a, b) => a + b)`.
- `reduceLeft` aplica la operación indicada a los elementos sucesivos de la colección.

## Pág. 47 — Título: "Spark Programming Model".

## Pág. 48 — Cómo funciona Spark
- Las aplicaciones de usuario crean RDDs, los transforman y ejecutan acciones.
- El resultado es un DAG (grafo acíclico dirigido) de operadores.
- El DAG se compila en etapas (stages).
- Cada etapa se ejecuta como una serie de tareas (Task), una por partición.

## Pág. 49 — Word Count en Spark (1)
- `val file = sc.textFile("hdfs://...", 4)` → RDD[String]. [IMAGEN] Partición textFile con 4 bloques.

## Pág. 50 — Word Count en Spark (2)
- `val words = file.flatMap(line => line.split("\t"))` → RDD[List[String]] (la diapositiva marca el tipo como RDD[String] → RDD[List[String]]). [IMAGEN] textFile → flatMap.

## Pág. 51 — Word Count en Spark (3)
- `val pairs = words.map(t => (t, 1))` → RDD[(String, Int)]. [IMAGEN] textFile → flatMap → map.

## Pág. 52 — Word Count en Spark (4)
- `val count = pairs.reduceByKey(_+_)` → RDD[(String, Int)]. [IMAGEN] textFile → flatMap → map → reduceByKey (3 particiones, con shuffle).

## Pág. 53 — Word Count en Spark (5)
- `count.collect()` → Array[(String, Int)]. [IMAGEN] Igual que la pág. 52 más una etapa "collect".

## Pág. 54 — Plan de ejecución
- El planificador examina el grafo lineal del RDD para construir un camino de etapas.
- Las etapas son secuencias de RDDs sin shuffle entre ellas. Los límites son las etapas shuffle.
- [IMAGEN] Stage 1: textFile, flatMap, map. Stage 2: reduceByKey, collect.

## Pág. 55 — Ejecución por etapas
- Crear una tarea por cada partición del nuevo RDD; serializar la tarea; programar y enviar las tareas a los esclavos. Todo esto ocurre internamente.
- [IMAGEN] Stage con Task 1 y Task 2 (varias).

## Pág. 56 — Word Count en Spark (vista detallada)
- Código (imagen): `val file = sc.textFile("hdfs://...")`; `val counts = file.flatMap(line => line.split(" ")).map(word => (word, 1)).reduceByKey(_ + _)` marcados como **Transformation**; `counts.saveAsTextFile("hdfs://...")` marcado como **Action**.
- Ejemplo de datos: "to be or" → (to,1), (be,1), (or,1); "not to be" → (not,1), (to,1), (be,1). Tras reduceByKey: (be,2), (not,1), (or,1), (to,2).

## Pág. 57 — RDD Operations
- [IMAGEN] Tabla de transformaciones y acciones. Es la misma tabla que `09 RDD_v02.pdf` pág. 17 (map, filter, flatMap, sample, groupByKey, reduceByKey, union, join, cogroup, crossProduct, mapValues, sort, partitionBy; count, collect, reduce, lookup, save), con las mismas firmas de tipo.

## Pág. 58 — Más ejemplos
- Código: `val pairs = sc.parallelize(List(("This",2), ("is",3), ("Spark",5), ("is",3)))`; `pairs.collect().foreach(println)`. **Pregunta de la diapositiva: "Output?"**
- `reduceByKey((x,y) => x + y)` → `pair1`. **"Output?"**
- `pairs.mapValues(x => x - 1)` → `pair2` (trabaja solo sobre los valores). **"Output?"**
- `pairs.groupByKey().collect().foreach(println)`: devuelve (K, Iterable<V>).

## Pág. 59 — Establecer el nivel de paralelismo
- Las operaciones de pares aceptan un segundo parámetro opcional con el número de tareas: `words.reduceByKey((x,y) => x + y, 5)` y `words.groupByKey(5)`.

## Pág. 60 — Aplicación autónoma (Scala)
- No es forma interactiva. Código completo de `object WordCount`: importa SparkContext, SparkContext._ y SparkConf; lee `args(0)` y `args(1)`; `new SparkConf().setAppName("wordCount").setMaster("local")`; `new SparkContext(conf)`; `sc.textFile(inputFile)`; `flatMap(line => line.split(" "))`; `map(word => (word, 1)).reduceByKey(_+_)`; `counts.saveAsTextFile(outputFolder)`.
- Primero hay que crear un objeto SparkContext.

## Pág. 61 — Spark Web Console
- [IMAGEN] Captura de la interfaz web en localhost:4040/stages/ (pestañas Stages, Storage, Environment, Executors). Muestra: Total Duration 1.3 min; Scheduling Mode FIFO; Active, Completed y Failed Stages = 0. Columnas: Stage Id, Description, Submitted, Duration, Tasks: Succeeded/Total, Input, Shuffle Read, Shuffle Write (y Failure Reason en fallidas).

## Pág. 62 — Spark Applications
- Minería de datos en memoria sobre datos Hive (Conviva).
- Análisis predictivo (Quantifind).
- Predicción del tráfico urbano (Mobile Millennium).
- Clasificación del spam en Twitter (Monarch).
- Filtrado colaborativo mediante factorización matricial.

## Pág. 63 — Spark y MapReduce: diferencias
- [IMAGEN] Tabla "Hadoop MapReduce | Spark":
  - Storage: Disk only | In-memory or on disk
  - Operations: Map and Reduce | Map, Reduce, Join, Sample, etc.
  - Execution model: Batch | Batch, interactive, streaming
  - Programming environments: Java | Scala, Java, R, and Python

---

## Qué faltaba o estaba incompleto en `09 SparkMapReduce_es.pdf.md`
- Pág. 4, 5, 9, 15, 21, 27, 28, 54: diagramas sin descripción en el md (solo referencias a imagen).
- Pág. 10: falta la línea de tiempo (2002 a 2014).
- Pág. 11: el md contiene las cifras, pero mezcladas con el texto ("× Up to 100 faster", "× (2-10 on disk)"). El texto correcto es "Up to 100× faster (2-10× on disk)" y "Often 5× less code".
- Pág. 22: falta la salida de consola de `sc.textFile`.
- Pág. 23 y 24: faltan las tablas de transformaciones (map, filter, distinct, flatMap) y de acciones (reduce, take, collect, takeOrdered) con sus descripciones.
- Pág. 26: falta el gráfico de linaje con RDD1 a RDD4.
- Pág. 32: falta la tabla de transformaciones clave-valor (reduceByKey, sortByKey, groupByKey) con descripciones.
- Pág. 39: el md mezcla el código Scala con el Java en un solo bloque.
- Pág. 49 a 53 y 56: el md tiene el código, pero no los tipos de cada paso ni el DAG de la palabra "to be or / not to be".
- Pág. 57: tabla de operaciones solo como imagen (ver 09 RDD_v02 pág. 17).
- Pág. 58: las salidas de los ejemplos no aparecen en ninguna de las dos fuentes (la diapositiva solo pone "Output?"). Esas preguntas sí están en el md.
- Pág. 63: tabla de diferencias Hadoop MapReduce vs Spark solo como referencia a imagen; el md no tiene sus celdas.
- Pág. 61: el md no tiene nada de la captura de la consola web.
- Pregunta de la pág. 16 ("¿Cómo diseñar una abstracción de memoria distribuida...?") presente en el md; OK.
- El md no indica números de página.
- Ilegible: ninguno. Hay diferencias de nombre entre diapositivas: "startsWith("Error")" en pág. 25 frente a "startsWith("ERROR")" en pág. 26 y "starsWith" en RDD_v02 pág. 7; se transcribe tal como aparecen.
