# 11 Uber_v07_.pdf

Zeus: Uber’s Highly Scalable and Distributed Shuffle as a Service

![](11 Uber_v07__files/img-001-001.png)

Uber

• Uber es una empresa global que se encuentra en 6 continentes, 69 países y 10 000 ciudades, cuenta con 103 millones de usuarios activos al mes y 5 millones de conductores activos, además se realizan más de 18 millones de viajes por día. Por esta razón los datos y el aprendizaje automático son la columna vertebral de la compañía

![](11 Uber_v07__files/img-002-001.png)

Estimated Time of Arrival

• Existen muchos casos de uso para el análisis de datos y ML en Uber, dado que cuenta con diferentes servicios como Uber Eats, ETA (estimated time of arrival), vehículos autónomos, pronósticos, mapas, etc.

![](11 Uber_v07__files/img-003-001.png)

Estimated Time of Arrival

• Comencemos hablando sobre ETA, cuando abrimos la aplicación de Uber se puede observar que tu auto se encuentra a una cierta cantidad de minutos y al hacer click sobre el te muestra una ruta con el tiempo estimado, todas esos datos provienen de la funcionalidad ETA. Las ETA se generan mediante algoritmos basados en rutas. Existen muchos modelos de ML que analizan muchos datos y producen las ETA.

![](11 Uber_v07__files/img-004-001.png)

Estimated Time of Arrival

• Todo esto se realiza en tiempo de ejecución ya que se da en el periodo de oferta y demanda de un viaje. Los modelos de ML predicen cuales son los autos que están cerca de ti.

![](11 Uber_v07__files/img-005-001.png)

Uber

• Por otro lado Uber Eats también esta impulsado por los datos y los modelos de ML. Se utilizan para clasificación de restaurantes, tiempos de entrega, clasificación de búsqueda, etc. Existen cientos y cientos de modelos que predicen y se muestran en tu pagina de inicio, como: ¿Cuales son los diferentes platos que quieres que te gusten?, etc.

![](11 Uber_v07__files/img-006-001.png)

Uber

• Otro caso de uso interesante son los autos autónomos. Uber tiene una unidad de autos sin conductor, donde se esta tratando de construir software para dicha tarea, para esto se requiere de una enorme cantidad de datos y modelos de ML para predecir rutas, señales, patrones, etc. • Por todo lo mencionado anteriormente se hablara sobre la arquitectura de Uber para el tratamiento de los datos utilizando algunos frameworks para Big Data como Spark y Hive , ademas se detallará la estructura de Zeus utilizada en Uber para Shuffle service de Spark y se hará una comparación con el Shuffle service nativo de Spark (integrada).

![](11 Uber_v07__files/img-007-001.png)

Uber Data Stack

![](11 Uber_v07__files/img-008-001.png)

![](11 Uber_v07__files/img-008-002.png)

Uber Data Stack

• El Data Lake en niveles, se tienen bases de datos en memoria como Pinot y AresDB donde se utiliza HDFS para su almacenamiento. • Luego encontramos eventos provenientes de aplicaciones móviles, dispositivos de telemetría, eventos de microservicios, eventos de bases de datos, fuentes de terceros, y eventos de cargas masivas , todo esto es emitido en el Uber Stack. Todos estos eventos se canalizan a traves de Kafka y luego van al Data Lake en niveles

![](11 Uber_v07__files/img-009-001.png)

Uber Data Stack

• Luego existe un gestor de recursos que engloba YARN, Mesos y Peloton para el mejor manejo de recursos de los clusters de Uber.

![](11 Uber_v07__files/img-010-001.png)

Uber Data Stack

• Existen 2 tipos de procesamientos de datos, Stream Processing y Batch Processing, el primero utiliza Flink (orientado al procesamiento de flujos de datos en streaming de forma distribuida con alta disponibilidad), que corre sobre YARN, y el segundo para procesamiento por lotes donde se ejecuta Spark, Tez, MapReduce.

![](11 Uber_v07__files/img-011-001.png)

Uber Data Stack

• Por encima existen Query Engines (motores de consulta) como AthenaX, Presto, Vertica y Hive (batch). • Por ultimo se utilizan herramientas de analytics y BI para mostrar dashboards

![](11 Uber_v07__files/img-012-001.png)

Uber’s ML stacks - Michaelangelo

![](11 Uber_v07__files/img-013-001.png)

![](11 Uber_v07__files/img-013-002.png)

Uber’s ML stacks - Michaelangelo

• Después de la preparación de datos realizada a través de Kafka, por Stream Processing o Batch Processing, se generan prototipos en jupyter notebook o spark magic para los cluster de Spark, y se entrenan modelos utilizando herramientas como TensorFlow, Pytorch, XGBoost y SparkML.

![](11 Uber_v07__files/img-014-001.png)

Uber’s ML stacks - Michaelangelo

• Por ultimo para la inferencia se utiliza un servicio de predicción en tiempo real, y también la predicción por lotes (batch). Luego las métricas y modelos generados son almacenados en una tienda (store) y todo esto forma parte de Michelangelo, la plataforma de Machine Learning de Uber.

![](11 Uber_v07__files/img-015-001.png)

APACHE SPARK@UBER

• En Uber, mas del 95 % de las cargas de trabajo por lotes y Machine Learning corren sobre Spark. Apache Spark funciona con YARN (como gestor de recursos en clusters) y Peloton/Mesos (Peloton esta diseñado para empresas a escala web con millones de contenedores y decenas de miles de nodos). Para el proceso de Shuffle, se utiliza un servicio externo.

![](11 Uber_v07__files/img-016-001.png)

Reproducción aleatoria actual de Apache Spark en Uber

![](11 Uber_v07__files/img-017-001.png)

![](11 Uber_v07__files/img-017-002.png)

Reproducción aleatoria actual de Apache Spark en Uber

• Cada Map Task escribe datos en el disco local y luego los Reduce Task realizan solicitudes remotas para obtener esos datos. Como las operaciones aleatorias (Shuffle) se encuentran debajo de las operaciones de todos a todos, cualquier Map Task puede tener algunos registros destinados a cualquier Reduce Task. El trabajo del lado del Mapper de reproducción aleatoria (Suffle) es escribir registros para que todos los registros dirigidos al mismo Reduce Task se agrupen uno al lado del otro para facilitar la búsqueda. • En Uber se eiecuta Spark sobre Apache YARN y Peloton

![](11 Uber_v07__files/img-018-001.png)

Operaciones básicas para Shuffle

Hay dos operaciones básicas para Shuffle, que son las siguientes: • Escribir archivo aleatorio • Leer archivo aleatorio

![](11 Uber_v07__files/img-019-001.png)

Escritura Aleatoria

![](11 Uber_v07__files/img-020-001.png)

![](11 Uber_v07__files/img-020-002.png)

Escritura Aleatoria

• La implementación aleatoria actual de Spark, escribe datos aleatorios en el disco local del ejecutor. • Un Spark Map Task escribe datos aleatorios a un nivel muy alto. Map Task escribe datos en un búfer de memoria y los derrama en archivos temporales cuando el búfer está lleno. • Luego fusiona todos los archivos de derrame y genera archivos aleatorios finales.

![](11 Uber_v07__files/img-021-001.png)

Escritura Aleatoria

• Este proceso de reproducción aleatoria no está optimizado y tiene muchas ineficiencias. • Escribimos y leemos archivos de derrame varias veces en muchos casos, lo que genera muchas latencias de lectura y escritura. Estas ineficiencias a menudo se ocultan en las escrituras aleatorias locales debido a que los datos se escriben localmente, pero esto aún genera muchas escrituras en disco.

![](11 Uber_v07__files/img-022-001.png)

Lectura Aleatoria

![](11 Uber_v07__files/img-023-001.png)

![](11 Uber_v07__files/img-023-002.png)

Lectura Aleatoria

• Un Reduce Task de Spark lee datos aleatorios de la salida de una tarea de mapa. • Cada tarea de reducción se comunica con el servicio de reproducción aleatoria externo que se ejecuta en cada host del Mapper para que la salida de la partición de la tarea del mapa se almacene en ese host. • Las tareas de asignación generan archivos de datos que contienen datos de varias particiones diferentes y un archivo de índice que mantiene el desplazamiento de la partición.

![](11 Uber_v07__files/img-024-001.png)

Lectura Aleatoria

• Cuando una tarea de reducción solicita datos de una partición al servicio de reproducción aleatoria externa, lee el desplazamiento del archivo de índice y busca dentro del archivo de datos para obtener los datos específicos de reducción y luego los devuelve. • Luego, el Reduce Task coloca estos datos en un búfer de memoria, los ordena (si es necesario) y luego genera el iterador para que el proceso reducer los consuma. Este proceso es ineficiente porque el proceso reducer tiene que hablar con muchos hosts mapeadores para obtener los datos de una partición.

![](11 Uber_v07__files/img-025-001.png)

Desafíos de Uber

• Cuando operan con Spark Shuffle a gran escala, Uber se ha enfrentado a múltiples desafíos, lo que ha hecho que la operación de reproducción aleatoria (Shuffle) sea un cuello de botella de escalamiento y rendimiento en su infraestructura. • El 95 % del cómputo de datos de Uber se ejecuta a través de Spark; como resultado, estas máquinas base ejecutan todas las cargas de trabajo de Spark y generan miles de Terabytes de datos aleatorios por día. Sin embargo, la naturaleza de los discos que usan y la cantidad de servidores base en el clúster están causando que los SSD se desgasten más rápido de lo que están diseñados

![](11 Uber_v07__files/img-026-001.png)

Desafíos de Uber

• Debido a la cantidad de nodos de cómputo y la escala de la carga de trabajo aleatoria en los clústeres de producción, se han notado problemas de disponibilidad del servicio aleatorio (Suffle Service) durante horas pico del clúster. • Fallos en la reproducción aleatoria (Shuffle) • Problema de vecino ruidoso. • Servicio aleatorio Falta de confiabilidad en ARN y Mesos. • Escalabilidad en shuffle service.

![](11 Uber_v07__files/img-027-001.png)

Propuesta de Uber

• La reproducción aleatoria (Shuffle Service) se realiza localmente en cada máquina, lo que plantea problemas de confiabilidad y estabilidad, y otros desafíos, como la estabilidad del hardware, la administración de recursos informáticos y la productividad del usuario. • La propuesta es un nuevo Servicio de reproducción aleatoria remota, cuyo nombre código es RSS, que trasladará la reproducción aleatoria de las máquinas locales a las remota. • RSS (Remote Shuffle Service) forzará todas las escrituras del disco local a un clúster aleatorio remoto

![](11 Uber_v07__files/img-028-001.png)

Visión general de RSS

• En el marco actual de Spark, tenemos Map Tasks que escriben datos localmente en la máquia y luego los Reducer Tasks se comunican con todas las máquinas Mappers y obtienen datos para una sola partición. • Después de las operaciones secundarias de reducción, el Reducer combina la salida de todas Ias tareas del Mapper para producir resultados. • En este modelo, los Reducers pasaban mucho tiempo yendo a cada máquina de salida de mapas, obteniendo datos y luego combinándolos para producir datos para el Reducer. Para mejorar la latencias remotas, invertimos el paradigma Map-Reduce.

![](11 Uber_v07__files/img-029-001.png)

Visión general de RSS

• Para el Servicio Shuffle remota, los Mappers deben escribir en servidores remotos. En cambio, escriben aleatoriamente en cualquier lugar. Estamos coordinando en el lado del Mapper para escribir en el servidor RSS único para la misma partición, y el reductor tendrá que obtener dato solo de un servidor RSS.

![](11 Uber_v07__files/img-030-001.png)

Remote Shuffle Service

• La arquitectura general de RSS. A un alto nivel, tenemos tres componentes: Cliente, Servidor y Registro de Servicios.

![](11 Uber_v07__files/img-031-001.png)

![](11 Uber_v07__files/img-031-002.png)

Remote Shuffle Service

• Todos los ejecutores de Spark usarán clientes para comunicarse con el registro de servicios y los servidores aleatorios remotos. • El controlador Spark identificará las instancias únicas del servidor aleatorio para la misma partición con la ayuda de Zookeeper y pasará esa información a todos los mapeadores y tareas de reducción.

![](11 Uber_v07__files/img-032-001.png)

Conclusiones

• A medida que se implementó RSS en producción en Uber, todo el tráfico de lotes de análisis pasa por RSS. • El servicio RSS es escalable horizontalmente, se ejecuta de manera confiable y atiende una de las mayores cargas de trabajo de Spark en la industria al tiempo que reduce el costo y mejora la confiabilidad de las aplicaciones y el hardware.

![](11 Uber_v07__files/img-033-001.png)

Conclusiones

• Hay pocas personas que ya utilizan RSS en la nube pública, sin embargo, en el futuro, la comunidad de RSS está trabajando para que RSS se ejecute en Kubernetes y la nube pública de forma más fluida. La comunidad también está trabajando para adjuntar múltiples opciones de almacenamiento y mejorar la confiabilidad del servicio.

![](11 Uber_v07__files/img-034-001.png)

• Mayank Bansal • Junior Castillo Flores

![](11 Uber_v07__files/img-035-001.png)
