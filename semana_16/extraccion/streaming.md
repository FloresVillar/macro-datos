# Spark Streaming - extraccion de la presentacion `semana_13/13 Spark.pdf`

Numeracion: "pag. N" = numero de pagina del PDF.
Nota: el PDF tiene 39 paginas; esta parte cubre las paginas 1-20.

## Pag. 1
- Titulo: "Spark Streaming".

## Pag. 2 - Que es Spark Streaming?
- Framework para procesamiento de flujos a gran escala.
- Se escala a cientos de nodos.
- Puede lograr latencias del orden de segundos.
- Se integra con el procesamiento batch e interactivo de Spark.
- Proporciona una API simple tipo batch para implementar algoritmos complejos.
- Puede absorber flujos de datos en vivo desde Kafka, Flume, ZeroMQ, etc.

## Pag. 3
- Divisor de seccion: "Big Streaming Data".

## Pag. 4 - Big Streaming Data Processing (ejemplos, captura)
- Deteccion de fraude en transacciones bancarias (secuencia de billetes; uno aparece marcado como anomalo).
- Anomalias en datos de sensores (senal digital; un tramo en rojo indica la anomalia).
- Videos de gatos en tweets (secuencia de tweets con algunos videos de gatos).

## Pag. 5 - How to Process Big Streaming Data (captura)
- Diagrama: Raw Data Streams (tweets) -> Distributed Processing System (varios servidores) -> Processed Data (videos de gatos).
- Propiedades listadas:
  - Scales to hundreds of nodes (escala a cientos de nodos).
  - Achieves low latency (logra baja latencia).
  - Efficiently recover from failures (recuperacion eficiente de fallos).
  - Integrates with batch and interactive processing (se integra con procesamiento por lotes e interactivo).

## Pag. 6 - Motivacion
- Muchas aplicaciones importantes deben procesar grandes flujos de datos en vivo y entregar resultados en tiempo casi real:
  - Tendencias en redes sociales.
  - Estadisticas de sitios web.
  - Sistemas de deteccion de intrusos.
  - Etc.
- Requieren clusteres grandes para manejar las cargas de trabajo.
- Requieren latencias de pocos segundos.
- Capturas de ejemplo: tendencias de Twitter, panel de estadisticas web y diagrama de red con firewall e IDS (snort).

## Pag. 7 - Necesidad de un framework
- "...para construir aplicaciones de procesamiento de flujo tan complejas."
- Pregunta de la diapositiva: "Pero cuales son los requisitos de dicho marco?"

## Pag. 8 - Requerimientos
- Escalable a grandes clusteres.
- Latencias de segunda escala.
- Modelo de programacion **simple**.

## Pag. 9 - Caso de estudio: Conviva, Inc.
- Monitoreo en tiempo real de metadatos de videos en linea.
- Clientes como HBO, ESPN, ABC, SyFy, etc.
- "Dos pilas de procesamiento" (diagrama en llave):
  - Sistema distribuido de procesamiento de flujos personalizado: miles de metricas complejas sobre millones de sesiones de video; requiere muchas docenas de nodos para procesar.
  - Backend con Hadoop para analisis offline: genera reportes diarios y mensuales; computacion similar a la del sistema de streaming.

## Pag. 10 - Caso de estudio: XYZ, Inc. (version con problemas)
- "Cualquier empresa que quiera procesar datos en vivo tiene este problema:"
  - El doble del esfuerzo para implementar cualquier nueva funcion.
  - El doble de bugs que resolver.
  - El doble de dolor de cabeza.
- Mismo diagrama de "Dos pilas de procesamiento", ilustrado con insectos (bugs) y caras de frustracion (captura).

## Pag. 11 - Requirements (en ingles)
- Escalable a grandes clusteres.
- Latencias de segunda escala.
- Modelo de programacion simple.
- **Integrado con procesamiento por lotes e interactivo.**

## Pag. 12 - Procesamiento de flujo con estado (diagrama de 3 nodos, captura)
- Los sistemas de streaming tradicionales tienen un modelo de procesamiento basado en eventos, registro por registro.
- Cada nodo tiene un estado mutable.
- Para cada registro, se actualiza el estado y se envian nuevos registros.
- **El estado se pierde si el nodo muere.**
- Lograr que el procesamiento de flujos con estado sea tolerante a fallos es un desafio.

## Pag. 13 - Sistemas existentes
- **Storm**:
  - Reproduce el registro si no es procesado por un nodo.
  - Procesa cada registro al menos una vez.
  - Puede actualizar el estado mutable dos veces.
  - El estado mutable puede perderse debido a un fallo.
- **Trident**:
  - Usa transacciones para actualizar el estado.
  - Procesa cada registro exactamente una vez.
  - Las actualizaciones por transaccion de estado son lentas.

## Pag. 14 - Requerimientos (lista ampliada)
- Escalable a grandes clusteres.
- Latencias de segunda escala.
- Modelo de programacion simple.
- Integrado con procesamiento por lotes e interactivo.
- **Tolerancia a fallos eficiente en calculos con estado.**

## Pag. 15
- Divisor de seccion: "Spark Streaming".

## Pag. 16 - How does Spark Streaming work? (captura)
- Chop up data streams into batches of few secs (divide el flujo en lotes de pocos segundos).
- Spark treats each batch of data as RDDs and processes them using RDD operations.
- Processed results are pushed out in batches.
- Diagrama: data streams -> Receivers -> batches as RDDs -> Spark (Spark Streaming) -> results as RDDs.

## Pag. 17 - Spark Streaming Programming Model (captura)
- **Discretized Stream (DStream)**:
  - Representa un flujo de datos.
  - Implementado como una secuencia de RDD.
- La API de DStreams es muy similar a la API de RDD:
  - APIs funcionales en Scala y Java.
  - Crear DStreams de entrada desde distintas fuentes.
  - Aplicar operaciones paralelas.

## Pag. 18 - Procesamiento de flujo discretizado
- Ejecutar un calculo de transmision como una serie de trabajos por lotes muy pequenos y deterministas.
- Divide la transmision en vivo en lotes de X segundos.
- Spark trata cada lote de datos como RDD y los procesa mediante operaciones RDD.
- Finalmente, los resultados procesados de las operaciones RDD se devuelven en lotes.
- Diagrama: live data stream -> Spark Streaming (batches of X seconds) -> Spark -> processed results.

## Pag. 19 - Procesamiento de flujo discretizado (continuacion)
- Tamanos de lote de tan solo 1/2 segundo, con latencia de aproximadamente 1 segundo.
- Potencial para combinar el procesamiento por lotes y el procesamiento en streaming en el mismo sistema.

## Pag. 20 - Ejemplo 1: Hashtags from Twitter (captura)
- Codigo: `val tweets = ssc.twitterStream(<Twitter username>, <Twitter password>)`
- Anotacion: **DStream** = una secuencia de RDD que representa un flujo de datos.
- Diagrama: Twitter Streaming API produce batch @ t, batch @ t+1, batch @ t+2; el DStream "tweets" tiene en cada batch sus datos almacenados en memoria como un RDD (inmutable, distribuido).

## Pag. 21 - Ejemplo 1: Hashtags from Twitter (transformacion)
- Codigo (captura): `val tweets = ssc.twitterStream(<Twitter username>, <Twitter password>)` y `val hashTags = tweets.flatMap(status => getTags(status))`
- Anotaciones: "new DStream" (hashTags); "transformation: modificar datos en un DStream para crear otro DStream".
- Diagrama: tweets DStream -> flatMap -> hashTags DStream ([#cat, #dog, ...]); se crean "new RDDs created for every batch" en cada batch (t, t+1, t+2).

## Pag. 22 - Ejemplo 1: output operation
- Codigo: `hashTags.saveAsHadoopFiles("hdfs://...")`
- Anotacion: "output operation: colocar data en almacenamiento externo".
- Diagrama: en cada batch, hashTags DStream -> save -> disco; anotacion "Cada batch se guarda en un HDFS".

## Pag. 23 - Tolerancia a fallos
- Los RDD recuerdan la secuencia de operaciones que los crearon a partir de los datos de entrada originales tolerantes a fallas.
- Los lotes de datos de entrada se replican en la memoria de varios nodos de trabajo; por lo tanto, son tolerantes a fallas.
- Los datos perdidos debido a una falla del trabajador se pueden volver a calcular a partir de los datos de entrada.
- Diagrama (captura): tweets RDD (data de entrada replicada en memoria) -flatMap-> hashTags RDD; particiones perdidas recalculadas sobre otros workers.

## Pag. 24 - Conceptos clave
- **DStream**: secuencia de RDD que representa un flujo de datos. Fuentes listadas: Twitter, HDFS, Kafka, Flume, ZeroMQ, Akka Actor, sockets TCP.
- **Transformaciones**: modifican datos de un DStream a otro.
  - Operaciones RDD estandar: map, countByValue, reduce, join, etc.
  - Operaciones con estado: window, countByValueAndWindow, etc.
- **Operaciones de salida**: envian datos a una entidad externa.
  - saveAsHadoopFiles: guarda en HDFS.
  - foreach: realiza cualquier accion con cada lote de resultados.

## Pag. 25 - Ejemplo 2: Count the hashtags
- Codigo: `val tagCounts = hashTags.countByValue()`
- Diagrama por batch: tweets -> flatMap -> hashTags -> map -> reduceByKey -> tagCounts ([(#cat, 10), (#dog, 25), ...]).

## Pag. 26 - Ejemplo 3: Count the hashtags over last 10 mins (codigo)
- Codigo: `val tagCounts = hashTags.window(Minutes(10), Seconds(1)).countByValue()`
- Anotaciones: "Operacion de ventana corrediza" (window); "longitud de la ventana" (Minutes(10)); "intervalo deslizante" (Seconds(1)).

## Pag. 27 - Ejemplo 3: Counting the hashtags over last 10 mins (diagrama)
- hashTags en los instantes t-1, t, t+1, t+2, t+3; una "sliding window" agrupa los lotes; countByValue sobre la ventana produce tagCounts.
- Anotacion: "contar todos los datos en la ventana".

## Pag. 28 - Smart window-based countByValue
- Codigo: `val tagCounts = hashtags.countByValueAndWindow(Minutes(10), Seconds(1))`
- Diagrama: al pasar de la ventana, se "restan los recuentos del lote antes de la ventana" (signo -) y se "anaden los recuentos del nuevo lote en la ventana" (signo +).

## Pag. 29 - Demo
- Solo titulo de la seccion "Demo".

## Pag. 30 - Procesamiento con estado tolerante a fallos (diagrama)
- Subtitulo: "Todos los datos intermedios son RDD, por lo tanto, se pueden volver a calcular si se pierden."
- Diagrama en instantes t-1 a t+3 de hashTags y tagCounts.

## Pag. 31 (diapositiva 34) - Procesamiento con estado tolerante a fallos
- Los datos de estado no se pierden incluso si un nodo de trabajo falla.
- No cambia el valor del resultado.
- Semantica de "exactamente una vez" para todas las transformaciones.
- "Sin doble conteo!"

## Pag. 32 (diapositiva 36) - Performance
- Puede procesar 6 GB/seg (60 millones de registros/seg) de datos en 100 nodos con una latencia inferior a un segundo.
- Probado con 100 flujos de datos en 100 instancias EC2 con 4 nucleos cada una.
- Graficos (lectura aproximada): Grep llega a ~6-6.6 GB/s con 100 nodos; WordCount a ~2.3-3 GB/s con 100 nodos. Curvas para intervalos de 1 s y 2 s.

## Pag. 33 (diapositiva 37) - Comparando con otros
- Mayor throughput que Storm.
- Spark Streaming: **670k** registros/segundo/nodo. Storm: **115k** registros/segundo/nodo. Apache S4: **7.5k** registros/segundo/nodo.
- Graficos: throughput por nodo (MB/s) para Grep y WordCount, con tamanos de registro de 100 y 1000 bytes; Spark por encima de Storm en ambos.

## Pag. 34 (diapositiva 38) - Recuperacion de fallos rapida
- "Se recupera de fallas/rezagos en 1 segundo."
- Grafico: tiempo de procesamiento por intervalo (s) frente al tiempo (s); "Failure Happens" en torno a t = 30 s; las barras rojas muestran el periodo de recuperacion. Titulo del experimento: "Sliding WordCount on 10 nodes with 30s checkpoint interval".

## Pag. 35 (diapositiva 39) - Aplicaciones reales: Conviva
- Monitoreo en tiempo real de metadatos de video.
- Se logro una latencia de 1 a 2 segundos.
- Millones de sesiones de video procesadas.
- Escalabilidad lineal con el tamano del cluster.
- Grafico (lectura aproximada): sesiones activas (millones) frente a nodos (8 a 64), de ~0.6 a ~3.8 millones.

## Pag. 36 (diapositiva 40) - Aplicacion real: Mobile Millennium Project
- Estimacion del tiempo de transito del trafico mediante aprendizaje automatico en linea con observaciones GPS.
- Simulaciones de Monte Carlo con cadenas de Markov con observaciones GPS.
- Consume muchos recursos de CPU; requiere docenas de maquinas para un calculo util.
- Se escala linealmente con el tamano del cluster.
- Grafico (lectura aproximada): observaciones GPS por segundo frente a nodos (5 a 80), de ~100 a ~1700.

## Pag. 37 - Vision: una pila para gobernarlos a todos (diagrama)
- Ciclo: Stream Processing -> Ad-hoc Queries -> Batch Processing -> (de nuevo a Stream Processing). Centro: "Spark + Shark + Spark Streaming".

## Pag. 38 - Spark program vs Spark Streaming program
- Programa Spark Streaming sobre flujo de Twitter: `tweets = ssc.twitterStream(...)`; `hashTags = tweets.flatMap(...)`; `hashTags.saveAsHadoopFiles("hdfs://...")`.
- Programa Spark sobre archivo de log de Twitter: `tweets = sc.hadoopFile("hdfs://...")`; `hashTags = tweets.flatMap(...)`; `hashTags.saveAsHadoopFile("hdfs://...")`.

## Pag. 39 - Vision: mismo codigo en batch y streaming (captura)
- Explora datos de forma interactiva con Spark Shell/PySpark para identificar problemas.
- Usa el mismo codigo en programas independientes de Spark para identificar problemas en los registros de produccion.
- Usa codigo similar en Spark Streaming para identificar problemas en transmisiones de registros en vivo.
- Codigo (captura, parcialmente tapado por otras ventanas):
  ```
  $ ./spark-shell
  scala> val file = sc.hadoopFile("smallLogs")
  scala> val filtered = file.filter(_.contains("ERROR"))

  object ProcessProductionData {
    val sc = new SparkContext(...)
    val file = sc.hadoopFile("productionLogs")
    val filtered = file.filter(_.contains("ERROR"))
    val mapped = file.map(...)
  }

  object ProcessLiveStream {
    val sc = new StreamingContext(...)
    val stream = sc.kafkaStream(...)
    val filtered = file.filter(_.contains("ERROR"))
    val mapped = file.map(...)
  }
  ```
- Nota: en el ultimo bloque de `ProcessLiveStream` la diapositiva usa `file` (no `stream`) en las lineas de filtro y map; se transcribe tal cual.
