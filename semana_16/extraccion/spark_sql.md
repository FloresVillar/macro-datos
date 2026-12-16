# Spark SQL - extraccion de la presentacion `semana_9/09 SparkSqlDataframees.pdf`

Numeracion: "pag. N" = numero de pagina del PDF (no el numero impreso en la diapositiva, que a veces difiere).
Las cifras de graficos son lecturas visuales aproximadas.

## Pag. 1
- Titulo: "Spark SQL".

## Pag. 2 - Desafios y soluciones
- Desafios:
  - Realizar ETL hacia y desde varias fuentes de datos (semiestructurados o no estructurados).
  - Realizar analisis avanzados (por ejemplo, aprendizaje automatico, procesamiento de grafos) que son dificiles de expresar en sistemas relacionales.
- Soluciones:
  - Una API de DataFrame que puede realizar operaciones relacionales tanto en fuentes de datos externas como en los RDD integrados de Spark.
  - Un optimizador altamente extensible, **Catalyst**, que usa caracteristicas de Scala para agregar reglas componibles, controlar la generacion de codigo y definir extensiones.

## Pag. 3 - Que es Apache Spark
- Sistema de computacion en cluster rapido y general, interoperable con Hadoop, incluido en todas las distribuciones principales.
- Mejora la eficiencia mediante: primitivas de computacion en memoria; graficos de computacion general.
- Mejora la usabilidad mediante: API avanzadas en Scala, Java y Python; shell interactivo.
- Cifras destacadas: "Up to 100x faster (2-10x on disk)"; "2-5x less code".

## Pag. 4 - Modelo Spark
- Escribir programas en terminos de transformaciones en conjuntos de datos distribuidos.
- **RDD (Resilient Distributed Datasets)**:
  - Colecciones de objetos que pueden almacenarse en memoria o disco en un cluster.
  - Transformaciones funcionales paralelas (mapa, filtro, etc.).
  - Reconstruccion automatica en caso de fallo.

## Pag. 5 - On-Disk Sort Record: tiempo para ordenar 100 TB
- 2013, record Hadoop: 2100 maquinas, 72 minutos.
- 2014, record Spark: 207 maquinas, 23 minutos.
- Tambien ordeno 1 PB en 4 horas.
- Fuente indicada: Daytona GraySort benchmark, sortbenchmark.org.

## Pag. 6 - Powerful Stack - Agile Development (grafico de barras)
- Eje: "non-test, non-example source lines" (lineas de codigo fuente, sin pruebas ni ejemplos).
- Barras aproximadas: Hadoop MapReduce ~120.000; Storm (streaming) ~68.000; Impala (SQL) ~87.000; Giraph (graph) ~74.000; Spark ~50.000, desglosado en Streaming, SparkSQL y GraphX.
- Anotacion: "Your fancy SIGMOD technique here" (broma sobre que una nueva tecnica anadiria codigo).

## Pag. 7 - Acerca de Spark SQL (graficos)
- Parte de la distribucion principal desde Spark 1.0 (abril de 2014).
- Grafico izquierdo "#Of Commits Per Month": de 2014-03 a 2015-05, de ~20 a ~195 commits mensuales (con crecimiento).
- Grafico derecho "#of Contributors": de 0 a ~170 contribuidores, creciente.

## Pag. 8 - Acerca de Spark SQL
- Parte de la distribucion principal desde Spark 1.0 (abril de 2014).
- Ejecuta consultas SQL/HiveQL, opcionalmente junto con implementaciones de Hive existentes o reemplazandolas.
- Ejemplo de codigo (captura):
  ```
  SELECT COUNT(*)
  FROM hiveTable
  WHERE hive_udf(data)
  ```
  (con el logo de Hive)

## Pag. 9 - Mejora del arte existente (comparacion Spark vs Shark)
- **Spark (RDD)**: el motor no comprende la estructura de los datos en RDD ni la semantica de las funciones del usuario, lo que limita la optimizacion.
- **Shark**:
  - Solo se puede usar para consultar datos externos en el catalogo de Hive -> fuentes de datos limitadas.
  - Solo se puede invocar mediante una cadena SQL desde Spark -> propenso a errores.
  - Optimizador de Hive adaptado a MapReduce -> dificil de ampliar.

## Pag. 10 - Interfaz de programacion
- Diagrama (Figura 1 del paper "Interfaces to Spark SQL, and interaction with Spark"):
  - Arriba: JDBC, Console y User Programs (Java, Scala, Python).
  - Capa intermedia "Spark SQL" que contiene "DataFrame API" y "Catalyst Optimizer".
  - Capa inferior "Spark" con "Resilient Distributed Datasets".
  - Flechas: JDBC, Console y User Programs entran a Spark SQL; Catalyst baja a Spark; los User Programs tambien pueden ir directamente a Spark (RDD).

## Pag. 11 - DataFrame
- Una coleccion distribuida de filas con el mismo esquema (los RDD sufren de borrado de tipos).
- Puede construirse a partir de fuentes de datos externas o de RDD, formando esencialmente un RDD de objetos fila.
- Admite operadores relacionales (p. ej., where, groupby), asi como operaciones de Spark.
- **Evaluacion perezosa (lazy)** -> plan logico no materializado.
- Codigo (captura, Scala/Hive):
  ```
  ctx = new HiveContext()
  users = ctx.table("users")
  young = users.where(users("age") < 21)
  println(young.count())
  ```

## Pag. 12 - Modelo de datos
- Modelo de datos anidado.
- Admite tipos SQL primitivos (booleano, entero, doble, decimal, cadena, fecha, marca de tiempo) y tipos complejos (estructuras, matrices, mapas y uniones).
- Tambien admite tipos definidos por el usuario.
- Compatibilidad de primera clase con tipos de datos complejos.

## Pag. 13 - Operaciones en el DataFrame
- Operaciones relacionales (seleccionar, donde, unir, agrupar) mediante un DSL (lenguaje especifico de dominio).
- Los operadores toman objetos de expresion.
- Los operadores construyen un **arbol de sintaxis abstracta (AST)**, que luego es optimizado por Catalyst.
- Codigo (captura, ejemplo de DSL):
  ```
  employees
    .join(dept, employees("deptId") === dept("id"))
    .where(employees("gender") === "female")
    .groupBy(dept("id"), dept("name"))
    .agg(count("name"))
  ```
- Alternativa: registrar como tabla SQL temporal y realizar cadenas de consulta SQL tradicionales:
  ```
  users.where(users("age") < 21).registerTempTable("young")
  ctx.sql("SELECT count(*), avg(age) FROM young")
  ```

## Pag. 14 - Datasets y DataFrames
- Un **Dataset** es una coleccion distribuida de datos.
  - Ofrece las ventajas de los RDD junto con las del motor de ejecucion optimizado de Spark SQL.
  - Puede construirse a partir de objetos JVM y manipularse mediante transformaciones funcionales (map, flatMap, etc.).
  - La API de Datasets esta disponible en Scala y Java.
- Un **DataFrame** es un Dataset organizado en columnas con nombre.
  - Conceptualmente, equivalente a una tabla en una base de datos relacional o a un DataFrame en R/Python, pero con optimizaciones mas avanzadas.
  - Una abstraccion para seleccionar, filtrar, agregar y graficar datos estructurados.
  - En Scala y Java, un DataFrame se representa mediante un conjunto de filas.
  - Scala: DataFrame es simplemente un alias de tipo de `Dataset[Row]`.
  - Java: usar `Dataset<Row>` para representar un DataFrame.

## Pag. 15 - Diferencias entre DataFrame y RDD
- DataFrame se parece mas a una base de datos tradicional en formato bidimensional: ademas de contener datos, capta la informacion estructural, es decir, el **esquema**.
- Diagrama (captura): a la izquierda, RDD[Person] son bloques de "Person" opacos; a la derecha, DataFrame tiene columnas Name (String), Age (Int) y Height (Double).
- RDD[Person]: aunque se use Person como parametro de tipo, el marco Spark no entiende la estructura interna de la clase Persona.
- DataFrame proporciona informacion estructural detallada (columnas, nombre y tipo), lo que permite a Spark SQL identificarlas y que su optimizador de consultas las optimice.

## Pag. 16 - Fuente de datos para un DataFrame
- La API de origen de datos de Spark SQL puede leer y escribir DataFrames en una variedad de formatos:
  - Por ejemplo, archivos de datos estructurados, tablas en Hive, bases de datos externas o RDD existentes.
  - En la API de Scala, DataFrame es simplemente un alias de tipo de `Dataset[Row]`.
- Logos (captura):
  - **Built-In**: JSON, JDBC, Parquet, Hive, MySQL, PostgreSQL, HDFS, Amazon S3, H2.
  - **External**: Avro, CSV, dBase, HBase, Elasticsearch, Cassandra, Amazon Redshift, "and more...".

## Pag. 17 - Punto de inicio: SparkSession
- El punto de entrada a toda la funcionalidad de Spark es la clase **SparkSession**.
- Codigo (captura, Scala):
  ```
  import org.apache.spark.sql.SparkSession

  val spark = SparkSession
    .builder()
    .appName("Spark SQL basic example")
    .config("spark.some.config.option", "some-value")
    .getOrCreate()

  // For implicit conversions like converting RDDs to DataFrames
  import spark.implicits._
  ```
- SparkSession en Spark 2.0 proporciona soporte integrado para funciones de Hive: escribir consultas en HiveQL, acceso a UDF de Hive y leer datos de tablas de Hive.

## Pag. 18 - Creando DataFrames
- Con una SparkSession, las aplicaciones pueden crear DataFrames desde un RDD existente, desde una tabla de Hive o desde fuentes de datos de Spark.
- Crear un DataFrame basado en el contenido de un archivo JSON (captura):
  ```
  val df = spark.read.json("examples/src/main/resources/people.json")
  // Displays the content of the DataFrame to stdout
  df.show()
  ```
  Salida mostrada:
  ```
  | age|   name|
  |null|Michael|
  |  30|   Andy|
  |  19| Justin|
  ```

## Pag. 19 - Operaciones del DataFrame (I)
- Los DataFrames son simplemente conjuntos de datos de filas en Scala y en la API de Java.
- Estas operaciones tambien se conocen como **"transformaciones sin tipo"**, en contraste con las **"transformaciones tipificadas"** que vienen con los conjuntos de datos de Scala/Java fuertemente tipados.
- Codigo y salida (captura):
  ```
  df.printSchema()
  // root
  // |-- age: long (nullable = true)
  // |-- name: string (nullable = true)

  // Select only the "name" column
  df.select("name").show()
  // Michael / Andy / Justin
  ```

## Pag. 20 - Operaciones del DataFrame (II)
- Codigo y salida (captura):
  ```
  // Select everybody, but increment the age by 1
  df.select($"name", $"age" + 1).show()
  //   Michael  null
  //   Andy     31
  //   Justin   20

  // Select people older than 21
  df.filter($"age" > 21).show()
  //  30 | Andy

  // Count people by age
  df.groupBy("age").count().show()
  //  19 -> 1 ; null -> 1 ; 30 -> 1
  ```
- Nota: la diapositiva no tiene texto explicativo; solo muestra el codigo y sus salidas.

## Pag. 21 - Ejecucion de consultas SQL mediante programacion
- La funcion `sql` en una SparkSession permite que las aplicaciones ejecuten consultas SQL mediante programacion y vistas temporales, y devuelve el resultado como un DataFrame.
- Codigo (captura):
  ```
  // Register the DataFrame as a SQL temporary view
  df.createOrReplaceTempView("people")

  val sqlDF = spark.sql("SELECT * FROM people")
  sqlDF.show()
  ```
  Salida: age/name -> null/Michael; 30/Andy; 19/Justin.
- Indica que el ejemplo completo esta en `examples/sql/SparkSQLExample.scala` del repositorio de Apache Spark (enlace en la diapositiva).

## Pag. 22 - Ventajas sobre los lenguajes de consulta relacionales
- Optimizacion holistica en funciones compuestas en diferentes lenguajes.
- Estructuras de control (p. ej., if, for).
- Plan logico analizado con atencion -> identifica errores de codigo asociados con problemas en el esquema de datos sobre la marcha.

## Pag. 23 - Consulta de conjuntos de datos nativos
- Inferir nombres y tipos de columnas directamente a partir de objetos de datos (a traves de la reflexion en Java y Scala, y el muestreo de datos en Python, que esta tipado dinamicamente).
- Codigo (captura): `case class User(name: String, age: Int)`
- Se accede a objetos nativos in situ para evitar costosas transformaciones de formato de datos.
- Ventajas:
  - Ejecuta operaciones relacionales en programas Spark existentes.
  - Combina RDD con datos estructurados externos.
- Anotacion lateral: "Almacenamiento en columnas almacenadas en cache en la memoria".
