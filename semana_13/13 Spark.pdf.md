# 13 Spark.pdf

Spark Streaming

![](13 Spark_files/img-001-001.png)

![](13 Spark_files/img-001-002.png)

![](13 Spark_files/img-001-003.png)

![](13 Spark_files/img-001-004.png)

![](13 Spark_files/img-001-005.png)

![](13 Spark_files/img-001-006.png)

![](13 Spark_files/img-001-007.png)

![](13 Spark_files/img-001-008.png)

![](13 Spark_files/img-001-009.png)

![](13 Spark_files/img-001-010.png)

![](13 Spark_files/img-001-011.png)

![](13 Spark_files/img-001-012.png)

Que es Spark Streaming?

Framework para procesamiento de flujos a gran escala • Se escala a cientos de nodos • Puede lograr latencias del orden de segundos • Se integra con el procesamiento batch e interactivo de Spark • Proporciona una API simple tipo batch para implementar algoritmos complejos • Puede absorber flujos de datos en vivo desde Kafka, Flume, ZeroMQ, etc.

![](13 Spark_files/img-002-001.png)

![](13 Spark_files/img-003-001.png)

![](13 Spark_files/img-003-002.png)

![](13 Spark_files/img-004-001.png)

![](13 Spark_files/img-004-002.png)

![](13 Spark_files/img-005-001.png)

![](13 Spark_files/img-005-002.png)

Motivación

Muchas aplicaciones importantes deben procesar grandes flujos de datos en vivo y entregar resultados en tiempo casi real: • Tendencias en redes sociales • Estadísticas de sitios web • Sistemas de detección de intrusos • etc.

• Requieren clústeres grandes para manejar las cargas de trabajo

• Requieren latencias de pocos segundos

![](13 Spark_files/img-006-001.png)

![](13 Spark_files/img-006-002.png)

![](13 Spark_files/img-006-003.png)

![](13 Spark_files/img-006-004.png)

![](13 Spark_files/img-006-005.png)

![](13 Spark_files/img-006-006.png)

![](13 Spark_files/img-006-007.png)

Necesidad de un framework

…para construir aplicaciones de procesamiento de flujo tan complejas

Pero ¿cuáles son los requisitos

de dicho marco?

![](13 Spark_files/img-007-001.png)

Requerimientos

• Escalable a grandes clústeres

• Latencias de segunda escala

• Modelo de programación simple

![](13 Spark_files/img-008-001.png)

Caso de estudio: Conviva, Inc.

• Monitoreo en tiempo real de metadatos de videos en línea • Clientes como HBO, ESPN, ABC, SyFy, etc.

• Sistema distribuido de procesamiento de flujos personalizado • Miles de métricas complejas sobre millones de sesiones de video • Dos pilas de • Requiere muchas docenas de nodos para procesar procesamiento

Backend con Hadoop para análisis offline Genera reportes diarios y mensuales Computación similar a la del sistema de streaming

![](13 Spark_files/img-009-001.png)

Caso de estudio: XYZ, Inc. • Cualquier empresa que quiera procesar datos en vivo tiene este problema: • El doble del esfuerzo para implementar cualquier nueva función • El doble de bugs que resolver • El doble de dolor de cabeza

![](13 Spark_files/img-010-001.png)

![](13 Spark_files/img-010-002.png)

![](13 Spark_files/img-010-003.png)

![](13 Spark_files/img-010-004.png)

![](13 Spark_files/img-010-005.png)

Requirements

• Escalable a grandes clústeres

• Latencias de segunda escala

• Modelo de programación simple

•

## Integrado con procesamiento por lotes e interactivo

![](13 Spark_files/img-011-001.png)

Procesamiento de flujo con estado

• Los sistemas de streaming tradicionales tienen un mutable state modelo de procesamiento basado en eventos, registro por registro. input • Cada nodo tiene un estado mutable. records • Para cada registro, se actualiza el estado y se node 1 envían nuevos registros. • ¡El estado se pierde si el node 3 nodo muere! input node 2 • Lograr que el procesamiento de flujos con estado sea un registro tolerante a fallos es un desafío.

12

![](13 Spark_files/img-012-001.png)

![](13 Spark_files/img-012-002.png)

![](13 Spark_files/img-012-003.png)

![](13 Spark_files/img-012-004.png)

![](13 Spark_files/img-012-005.png)

![](13 Spark_files/img-012-006.png)

![](13 Spark_files/img-012-007.png)

![](13 Spark_files/img-012-008.png)

Sistemas existentes

Storm • Reproduce el registro si no es procesado por un nodo • Procesa cada registro al menos una vez • ¡Puede actualizar el estado mutable dos veces! • ¡El estado mutable puede perderse debido a un fallo!

Trident • Usa transacciones para actualizar el estado • Procesa cada registro exactamente una vez • Las actualizaciones por transacción de estado son lentas 13

![](13 Spark_files/img-013-001.png)

Requerimientos

• Escalable a grandes clústeres

• Latencias de segunda escala

• Modelo de programación simple

•

## Integrado con procesamiento por lotes e interactivo

•

## Tolerancia a fallos eficiente en cálculos con estado

![](13 Spark_files/img-014-001.png)

Spark Streaming

15

![](13 Spark_files/img-015-001.png)

![](13 Spark_files/img-016-001.png)

![](13 Spark_files/img-016-002.png)

![](13 Spark_files/img-017-001.png)

![](13 Spark_files/img-017-002.png)

Procesamiento de flujo discretizado

Ejecutar un cálculo de transmisión como una serie de trabajos por lotes muy pequeños y deterministas. live data stream

### Spark

▪ Streaming Divida la transmisión en vivo en lotes de X segundos. batches of X seconds ▪ Spark trata cada lote de datos como RDD y los procesa mediante operaciones RDD.

### Spark

▪ Finalmente, los resultados procesados ​​de las processed operaciones RDD se devuelven en lotes. results

19

![](13 Spark_files/img-018-001.png)

![](13 Spark_files/img-018-002.png)

![](13 Spark_files/img-018-003.png)

![](13 Spark_files/img-018-004.png)

![](13 Spark_files/img-018-005.png)

![](13 Spark_files/img-018-006.png)

![](13 Spark_files/img-018-007.png)

![](13 Spark_files/img-018-008.png)

![](13 Spark_files/img-018-009.png)

![](13 Spark_files/img-018-010.png)

![](13 Spark_files/img-018-011.png)

![](13 Spark_files/img-018-012.png)

![](13 Spark_files/img-018-013.png)

![](13 Spark_files/img-018-014.png)

![](13 Spark_files/img-018-015.png)

![](13 Spark_files/img-018-016.png)

![](13 Spark_files/img-018-017.png)

![](13 Spark_files/img-018-018.png)

Procesamiento de flujo discretizado

Ejecutar un cálculo de transmisión como una serie de trabajos por lotes muy pequeños y deterministas. live data stream

### Spark

▪ Tamaños de lote de tan solo ½ segundo, latencia

### Streaming

de aproximadamente 1 segundo.

▪ batches of X seconds Potencial para combinar el procesamiento por lotes y el procesamiento en streaming en el mismo sistema.

### Spark

processed results

20

![](13 Spark_files/img-019-001.png)

![](13 Spark_files/img-019-002.png)

![](13 Spark_files/img-019-003.png)

![](13 Spark_files/img-019-004.png)

![](13 Spark_files/img-019-005.png)

![](13 Spark_files/img-019-006.png)

![](13 Spark_files/img-019-007.png)

![](13 Spark_files/img-019-008.png)

![](13 Spark_files/img-019-009.png)

![](13 Spark_files/img-019-010.png)

![](13 Spark_files/img-019-011.png)

![](13 Spark_files/img-019-012.png)

![](13 Spark_files/img-019-013.png)

![](13 Spark_files/img-019-014.png)

![](13 Spark_files/img-019-015.png)

Ejemplo 1 – Hashtags from Twitter

val tweets = ssc.twitterStream(<Twitter username>, <Twitter password>)

DStream : una secuencia de RDD que representa un flujo de datos

Twitter Streaming API batch @ t batch @ t+1 batch @ t+2

tweets DStream

almacenado en memoria como un RDD (inmutable, distribuido)

![](13 Spark_files/img-020-001.png)

![](13 Spark_files/img-020-002.png)

![](13 Spark_files/img-020-003.png)

![](13 Spark_files/img-020-004.png)

![](13 Spark_files/img-020-005.png)

![](13 Spark_files/img-020-006.png)

![](13 Spark_files/img-020-007.png)

![](13 Spark_files/img-020-008.png)

![](13 Spark_files/img-020-009.png)

![](13 Spark_files/img-020-010.png)

![](13 Spark_files/img-020-011.png)

![](13 Spark_files/img-020-012.png)

![](13 Spark_files/img-020-013.png)

![](13 Spark_files/img-020-014.png)

![](13 Spark_files/img-020-015.png)

![](13 Spark_files/img-020-016.png)

![](13 Spark_files/img-020-017.png)

![](13 Spark_files/img-020-018.png)

Ejemplo 1 – Hashtags from Twitter

val tweets = ssc.twitterStream(<Twitter username>, <Twitter password>) val hashTags = tweets.flatMap (status => getTags(status))

new DStream transformation : modificar datos en un Dstream para crear otro DStream

batch @ t batch @ t+1 batch @ t+2

tweets DStream

flatMap flatMap flatMap hashTags Dstream new RDDs created for … [#cat, #dog, … ] every batch

![](13 Spark_files/img-021-001.png)

![](13 Spark_files/img-021-002.png)

![](13 Spark_files/img-021-003.png)

![](13 Spark_files/img-021-004.png)

![](13 Spark_files/img-021-005.png)

![](13 Spark_files/img-021-006.png)

![](13 Spark_files/img-021-007.png)

![](13 Spark_files/img-021-008.png)

![](13 Spark_files/img-021-009.png)

![](13 Spark_files/img-021-010.png)

![](13 Spark_files/img-021-011.png)

![](13 Spark_files/img-021-012.png)

![](13 Spark_files/img-021-013.png)

![](13 Spark_files/img-021-014.png)

![](13 Spark_files/img-021-015.png)

![](13 Spark_files/img-021-016.png)

![](13 Spark_files/img-021-017.png)

![](13 Spark_files/img-021-018.png)

![](13 Spark_files/img-021-019.png)

Ejemplo 1 – Hashtags from Twitter

val tweets = ssc.twitterStream(<Twitter username>, <Twitter password>) val hashTags = tweets.flatMap (status => getTags(status)) hashTags.saveAsHadoopFiles("hdfs://...") output operation : Colocar data en almacenamiento externo batch @ t+1 batch @ t batch @ t+2 tweets DStream flatMa flatMa flatMa p p p hashTags DStream save save save Cada batch se guarda en un HDFS

![](13 Spark_files/img-022-001.png)

![](13 Spark_files/img-022-002.png)

![](13 Spark_files/img-022-003.png)

![](13 Spark_files/img-022-004.png)

![](13 Spark_files/img-022-005.png)

![](13 Spark_files/img-022-006.png)

![](13 Spark_files/img-022-007.png)

Tolerancia a fallos

tweets Data de • Los RDD recuerdan la secuencia de RDD entrada operaciones que los crearon a partir replicada en de los datos de entrada originales memoria tolerantes a fallas. flatMap • Los lotes de datos de entrada se replican en la memoria de varios hashTags nodos de trabajo, por lo tanto, son RDD Particiones tolerantes a fallas. perdidas recalculadas • Los datos perdidos debido a una falla sobre otros del trabajador se pueden volver a workers calcular a partir de los datos de entrada

![](13 Spark_files/img-023-001.png)

![](13 Spark_files/img-023-002.png)

![](13 Spark_files/img-023-003.png)

![](13 Spark_files/img-023-004.png)

![](13 Spark_files/img-023-005.png)

![](13 Spark_files/img-023-006.png)

![](13 Spark_files/img-023-007.png)

![](13 Spark_files/img-023-008.png)

![](13 Spark_files/img-023-009.png)

![](13 Spark_files/img-023-010.png)

![](13 Spark_files/img-023-011.png)

![](13 Spark_files/img-023-012.png)

Conceptos clave

DStream: secuencia de RDD que representa un flujo de datos • Twitter, HDFS, Kafka, Flume, ZeroMQ, Akka Actor, sockets TCP

Transformaciones: modifica datos de un DStream a otro • Operaciones RDD estándar: map, countByValue, reduce, join, etc. • Operaciones con estado: window, countByValueAndWindow, etc.

Operaciones de salida: envía datos a una entidad externa • saveAsHadoopFiles: guarda en HDFS • foreach: realiza cualquier acción con cada lote de resultados

![](13 Spark_files/img-024-001.png)

Ejemplo 2 – Count the hashtags

val tweets = ssc.twitterStream(<Twitter username>, <Twitter password>) val hashTags = tweets.flatMap (status => getTags(status)) val tagCounts = hashTags.countByValue()

batch @ t batch @ t+1 batch @ t+2 tweets flatMa flatMa flatMa p p p hashTags map map map …

reduceByKey reduceByKey reduceByKey tagCounts [(#cat, 10), (#dog, 25), ... ]

![](13 Spark_files/img-025-001.png)

![](13 Spark_files/img-025-002.png)

![](13 Spark_files/img-025-003.png)

![](13 Spark_files/img-025-004.png)

![](13 Spark_files/img-025-005.png)

![](13 Spark_files/img-025-006.png)

![](13 Spark_files/img-025-007.png)

![](13 Spark_files/img-025-008.png)

![](13 Spark_files/img-025-009.png)

![](13 Spark_files/img-025-010.png)

![](13 Spark_files/img-025-011.png)

![](13 Spark_files/img-025-012.png)

Ejemplo 3 – Count the hashtags over last 10 mins val tweets = ssc.twitterStream(<Twitter username>, <Twitter password>) val hashTags = tweets.flatMap (status => getTags(status)) val tagCounts = hashTags.window(Minutes(10), Seconds(1)).countByValue()

Operación de longitud de la intervalo ventana ventana deslizante corrediza

![](13 Spark_files/img-026-001.png)

Ejemplo 3 – Counting the hashtags over last 10 mins val tagCounts = hashTags.window(Minutes(10), Seconds(1)).countByValue()

t-1 t t+1 t+2 t+3 hashTags

sliding window

countByValue contar todos tagCounts los datos en la ventana

![](13 Spark_files/img-027-001.png)

![](13 Spark_files/img-027-002.png)

![](13 Spark_files/img-027-003.png)

![](13 Spark_files/img-027-004.png)

![](13 Spark_files/img-027-005.png)

![](13 Spark_files/img-027-006.png)

![](13 Spark_files/img-027-007.png)

![](13 Spark_files/img-027-008.png)

![](13 Spark_files/img-027-009.png)

![](13 Spark_files/img-027-010.png)

![](13 Spark_files/img-027-011.png)

Smart window-based countByValue

val tagCounts = hashtags.countByValueAndWindow(Minutes(10), Seconds(1))

t-1 t t+1 t+2 t+3 hashTags countByValue Añade los recuentos del nuevo lote en

## +

Restar los

## –

la ventana recuentos del tagCounts lote antes de + ? la ventana

![](13 Spark_files/img-028-001.png)

![](13 Spark_files/img-028-002.png)

![](13 Spark_files/img-028-003.png)

![](13 Spark_files/img-028-004.png)

![](13 Spark_files/img-028-005.png)

![](13 Spark_files/img-028-006.png)

![](13 Spark_files/img-028-007.png)

![](13 Spark_files/img-028-008.png)

![](13 Spark_files/img-028-009.png)

![](13 Spark_files/img-028-010.png)

![](13 Spark_files/img-028-011.png)

![](13 Spark_files/img-028-012.png)

![](13 Spark_files/img-028-013.png)

![](13 Spark_files/img-028-014.png)

![](13 Spark_files/img-028-015.png)

![](13 Spark_files/img-028-016.png)

![](13 Spark_files/img-028-017.png)

![](13 Spark_files/img-028-018.png)

![](13 Spark_files/img-028-019.png)

![](13 Spark_files/img-028-020.png)

Demo

![](13 Spark_files/img-029-001.png)

Procesamiento con estado tolerante a fallos

Todos los datos intermedios son RDD, por lo tanto, se pueden volver a calcular si se pierden. t-1 t t+1 t+2 t+3 hashTags

tagCounts

![](13 Spark_files/img-030-001.png)

![](13 Spark_files/img-030-002.png)

![](13 Spark_files/img-030-003.png)

![](13 Spark_files/img-030-004.png)

![](13 Spark_files/img-030-005.png)

![](13 Spark_files/img-030-006.png)

![](13 Spark_files/img-030-007.png)

![](13 Spark_files/img-030-008.png)

![](13 Spark_files/img-030-009.png)

![](13 Spark_files/img-030-010.png)

![](13 Spark_files/img-030-011.png)

![](13 Spark_files/img-030-012.png)

![](13 Spark_files/img-030-013.png)

![](13 Spark_files/img-030-014.png)

![](13 Spark_files/img-030-015.png)

Procesamiento con estado tolerante a fallos

• Los datos de estado no se pierden incluso si un nodo de trabajo falla. • No cambia el valor del resultado.

• Semántica de "exactamente una vez" para todas las transformaciones. • ¡Sin doble conteo!

34

![](13 Spark_files/img-031-001.png)

Performance

Puede procesar 6 GB/seg (60 millones de registros/seg) de datos en 100 nodos con una latencia inferior a un segundo. Probado con 100 flujos de datos en 100 instancias EC2 con 4 núcleos cada una

3.5 7 WordCount ) Grep ) s s / / 3 6 B B G G ( 2.5 5 ( t t u u p p 4 2 h h g g u u 3 1.5 o o r r h h 2 1 h T 1 sec T 1 sec r e r 1 0.5 e t 2 sec s t 2 sec s u u 0 l 0 C l C 0 50 100 0 50 100 # Nodes in Cluster # Nodes in Cluster 36

![](13 Spark_files/img-032-001.png)

![](13 Spark_files/img-032-002.png)

![](13 Spark_files/img-032-003.png)

![](13 Spark_files/img-032-004.png)

![](13 Spark_files/img-032-005.png)

![](13 Spark_files/img-032-006.png)

Comparando con otros

Grep e 120 d o Higher throughput than Storm n Spark r 80 e ) p s / ▪ Spark Streaming: 670k records/second/node t B u 40 M p h Storm ( g ▪ Storm: 115k records/second/node u 0 o r h 100 1000 T ▪ Apache S4: 7.5k records/second/node Record Size (bytes)

WordCount e d 30 o n Spark r e 20 ) p s / t B u M p 10 Storm h ( g u o 0 r h T 100 1000 Record Size (bytes) 37

![](13 Spark_files/img-033-001.png)

Recuperación de fallos

rápido Se recupera de fallas/rezagos en 1 segundo

38

![](13 Spark_files/img-034-001.png)

![](13 Spark_files/img-034-002.png)

Aplicaciones reales: Conviva

Monitoreo en tiempo real de metadatos de video 4 ) s n 3.5 • Se logró una latencia de 1 a 2 o i l l 3 i segundos. m ( 2.5 s • Millones de sesiones de video n o i 2 s procesadas. s e s 1.5 • e Escalabilidad lineal con el tamaño v i 1 t c del clúster. A 0.5 0 0 20 40 60 80 # Nodes in Cluster

39

![](13 Spark_files/img-035-001.png)

Aplicación real: Mobile Millennium Project

Estimación del tiempo de tránsito del tráfico mediante aprendizaje automático en línea con observaciones GPS. • Simulaciones de Monte Carlo con cadenas de Markov con observaciones GPS. • Consume muchos recursos de CPU; requiere docenas de máquinas para un cálculo útil. • Se escala linealmente con el tamaño del clúster.

40

![](13 Spark_files/img-036-001.png)

![](13 Spark_files/img-036-002.png)

Visión: una pila para gobernarlos

a todos

Stream Ad-hoc Spark Processing Queries + Shark + Spark Streaming

Batch Processing

![](13 Spark_files/img-037-001.png)

![](13 Spark_files/img-037-002.png)

![](13 Spark_files/img-037-003.png)

![](13 Spark_files/img-037-004.png)

Spark program vs Spark Streaming program

### Spark Streaming program on Twitter stream

val tweets = ssc.twitterStream(<Twitter username>, <Twitter password>) val hashTags = tweets.flatMap (status => getTags(status)) hashTags.saveAsHadoopFiles("hdfs://...")

### Spark program on Twitter log file

val tweets = sc.hadoopFile("hdfs://...") val hashTags = tweets.flatMap (status => getTags(status)) hashTags.saveAsHadoopFile("hdfs://...")

![](13 Spark_files/img-038-001.png)

Visión: una pila para gobernarlos $ ./spark-shell a todos scala> val file = sc.hadoopFile(“smallLogs”) ... scala> val filtered = file.filter(_.contains(“ERROR”)) ... • Explora datos de forma interactiva con scala> val mapped = file.map(...) object ProcessProductionData

{ ... def main(args: Array[String]) { Spark Shell/PySpark para identificar val sc = new SparkContext(...) problemas. val file = sc.hadoopFile( “productionLogs” ) val filtered = file.filter(_.contains(“ERROR”)) val mapped = file.map(...) ... • Usa el mismo código en programas object ProcessLiveStream { } def main(args: Array[String]) { independientes de Spark para } val sc = new StreamingContext(...) identificar problemas en los registros val stream = sc.kafkaStream(...) val filtered = file.filter(_.contains(“ERROR”)) de producción. val mapped = file.map(...) ... } • Usa código similar en Spark Streaming }

para identificar problemas en transmisiones de registros en vivo.

![](13 Spark_files/img-039-001.png)

![](13 Spark_files/img-039-002.png)

![](13 Spark_files/img-039-003.png)

![](13 Spark_files/img-039-004.png)

![](13 Spark_files/img-039-005.png)

![](13 Spark_files/img-039-006.png)
