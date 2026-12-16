# Extracción: 11 Uber_v07_.pdf (35 páginas)

Fuente: `semana_14/11 Uber_v07_.pdf`. Título: "Zeus: Uber's Highly Scalable and Distributed Shuffle as a Service". Autores de la presentación (pág. 35): Mayank Bansal y Junior Castillo Flores.

Todas las páginas se revisaron como imagen. El `.md` existente (`semana_14/11 Uber_v07_.pdf.md`) coincide con el texto; lo que aporta este archivo son los diagramas, descritos con palabras. Todo el texto está en español salvo los nombres propios y términos técnicos.

---

## Bloque 1. Uber y casos de uso de datos (págs. 1-7)

**Pág. 1. Portada.** "Zeus: Uber's Highly Scalable and Distributed Shuffle as a Service".

**Pág. 2. Uber (dato clave).**
- Empresa global: 6 continentes, 69 países, 10 000 ciudades.
- 103 millones de usuarios activos al mes y 5 millones de conductores activos.
- Más de 18 millones de viajes por día.
- Idea central: datos y aprendizaje automático son "la columna vertebral de la compañía".

**Págs. 3-5. Estimated Time of Arrival (ETA).**
- ETA es la funcionalidad que muestra cuántos minutos faltan para que llegue el auto, con la ruta.
- Se genera con algoritmos basados en rutas y modelos de ML que analizan muchos datos.
- Se calcula en tiempo de ejecución, durante la oferta y demanda de un viaje.
- Los modelos de ML también predicen qué autos están cerca del usuario.

**Pág. 6. Uber Eats.** Datos y ML para clasificación de restaurantes, tiempos de entrega y clasificación de búsqueda. Cientos de modelos alimentan la página de inicio (por ejemplo, qué platos podrían gustar).

**Pág. 7. Autos autónomos y agenda.**
- Uber tiene una unidad de autos sin conductor. Necesita enormes cantidades de datos y modelos de ML para predecir rutas, señales y patrones.
- Agenda declarada: arquitectura de datos de Uber con Spark y Hive, estructura de **Zeus** (servicio de shuffle para Spark) y comparación con el shuffle nativo (integrado) de Spark.

---

## Bloque 2. Uber Data Stack (págs. 8-12)

**Pág. 8. Diagrama "Uber Data Stack" (solo en imagen).** Se lee de abajo arriba:
1. **Fuentes de eventos** (columna izquierda, flechas amarillas): Mobile App Events, Device Telemetry, Micro-Service Events, Database Events, 3rd Party Feeds, Bulk Uploads.
2. **Kafka**: todos los eventos entran aquí. Desde Kafka pasa la "ingesta incremental" hacia el data lake.
3. **Tiered Data Lake** (abajo a la derecha), en niveles:
   - In-memory: Pinot, AresDB.
   - Hot: HDFS.
   - Warm: HDFS.
   - Archival: Cloud.
4. **Compute Fabric** (barra naranja): YARN / Mesos + Peloton. Es el gestor de recursos del clúster.
5. **Data Processing Engines**:
   - Stream Processing: Flink.
   - Batch Processing: Spark, Tez, MapReduce.
6. **Query Engines**:
   - Realtime, pre-agregado: AthenaX.
   - Ad hoc, interactivo: Presto, Vertica.
   - Complejo, batch: Hive.
7. **Data Analytics Tools** (arriba): Data Preparation (Piper, uWorc); Dashboards (Summary, Dashbuilder); Ad hoc Query (QueryBuilder); BI Tools (Tableau, DSW).

**Pág. 9. Texto del stack.** Data Lake en niveles: bases en memoria (Pinot, AresDB) con HDFS para almacenamiento. Los eventos provienen de apps móviles, telemetría, microservicios, bases de datos, terceros y cargas masivas. Todos pasan por Kafka y luego al data lake en niveles.

**Pág. 10.** Gestor de recursos que engloba YARN, Mesos y Peloton.

**Pág. 11.** Dos tipos de procesamiento:
- Stream: Flink, sobre YARN (procesamiento de flujos distribuido y de alta disponibilidad).
- Batch: Spark, Tez, MapReduce.

**Pág. 12.** Query engines: AthenaX, Presto, Vertica y Hive (batch). Encima de todo, herramientas de analytics y BI para dashboards.

---

## Bloque 3. Michelangelo, la plataforma de ML (págs. 13-15)

**Pág. 13. Diagrama "Uber's ML stacks - Michelangelo" (solo en imagen).** Flujo de izquierda a derecha:
1. **Kafka** alimenta **Data Preparation**:
   - Stream Processing (Flink).
   - Batch Processing (Hive, Spark, Tez), que lee del **DataLake (HDFS)**.
2. **Prototype**: Jupyter Notebook y Spark Magic.
3. **Training**: TensorFlow, PyTorch, XGBoost, SparkML.
4. **Inference**: Realtime Prediction Service y Batch Prediction Jobs.
5. Almacenes abajo: **Feature Store**, **Model Store**, **Metrics Store**.

**Págs. 14-15. Texto.** Tras la preparación con Kafka, Stream o Batch, se hacen prototipos en Jupyter o Spark Magic y se entrenan modelos con TensorFlow, PyTorch, XGBoost y SparkML. La inferencia usa un servicio de predicción en tiempo real y predicción por lotes. Métricas y modelos se guardan en un store. Todo forma parte de Michelangelo, la plataforma de ML de Uber.

---

## Bloque 4. Apache Spark en Uber (págs. 16-18)

**Pág. 16. Spark@Uber.**
- Más del 95 % de las cargas batch y de ML corren sobre Spark.
- Spark funciona con YARN (gestor de recursos) y con Peloton/Mesos. Peloton está diseñado para empresas a escala web: millones de contenedores y decenas de miles de nodos.
- Para el shuffle se usa un servicio externo.

**Pág. 17. Diagrama "Reproducción aleatoria actual de Apache Spark en Uber" (solo en imagen).**
- Stage-1: 2 filas de tareas (4 tareas cada una). La fila de abajo recibe datos de la de arriba.
- Stage-2: 2 filas (3 tareas cada una).
- Entre stages hay flechas cruzadas de **todos con todos**: cada tarea de Stage-1 envía datos a varias tareas de Stage-2. Ese es el shuffle.

**Pág. 18. Texto.** Cada Map Task escribe en disco local. Los Reduce Task piden datos remotos. Como el shuffle es "todos a todos", cualquier Map Task puede tener registros para cualquier Reduce Task. El lado escritor agrupa los registros del mismo Reduce Task para facilitar la búsqueda. En Uber, Spark corre sobre YARN y Peloton.

---

## Bloque 5. Shuffle nativo de Spark: escritura y lectura (págs. 19-25)

**Pág. 19. Operaciones básicas de shuffle.** Dos operaciones: escribir archivo aleatorio y leer archivo aleatorio.

**Pág. 20. Diagrama "Escritura Aleatoria" (solo en imagen).**
- Dentro de un **Host** hay un **Executor** con un **Map Task**. El Map Task contiene: Sort Shuffle Writer -> External Sorter -> Memory Buffer.
- A la derecha, en el **Local SSD**: Spill File 1, Spill File 2, ..., Spill File n. Los spill files se fusionan (Merge) en un **Data File** y un **Index File**.

**Pág. 21. Texto de escritura.** La implementación actual escribe en el disco local del ejecutor. Un Map Task guarda datos en un búfer de memoria y, cuando se llena, los vuelca a archivos temporales (spill). Al final fusiona los spill y genera los archivos finales de shuffle.

**Pág. 22. Problemas de escritura.** El proceso no está optimizado. Se escriben y leen archivos de spill muchas veces, lo que añade latencia de lectura y escritura. Esto se oculta a menudo porque la escritura es local, pero sigue generando muchas escrituras en disco.

**Pág. 23. Diagrama "Lectura Aleatoria" (solo en imagen).**
- Arriba, dos **Mapper Host**. Cada uno tiene un **Index File** (un desplazamiento por partición: Partition-1, Partition-2, ...), un **Data File** con las particiones (Partition 1..n) y un **Local Shuffle Service** que sirve los datos.
- Abajo, un **Host** con un **Executor** y un **Reduce Task**: el **Shuffle Reader** pide datos a los Local Shuffle Service de los mappers. Luego pasan a un **Memory Buffer** y a un **Iterator**. Hay spill files en el Local SSD.

**Pág. 24. Texto de lectura.** Un Reduce Task lee datos de la salida de los map tasks. Cada reducer habla con el servicio externo de shuffle que corre en cada host mapper. Cada map task escribe un archivo de datos (con varias particiones) y un archivo de índice con el desplazamiento de cada partición.

**Pág. 25. Texto de lectura (continuación).** El reducer pide una partición: el servicio lee el índice, busca en el archivo de datos y devuelve esa parte. El reducer la pone en un búfer de memoria, la ordena si hace falta y produce el iterador para su proceso. Es ineficiente porque el reducer debe hablar con muchos hosts mapper para una sola partición.

---

## Bloque 6. Desafíos y propuesta de Uber: RSS (págs. 26-32)

**Pág. 26. Desafíos (1).**
- El shuffle a gran escala es un cuello de botella de escalamiento y rendimiento.
- El 95 % del cómputo de Uber corre en Spark. Esto genera miles de terabytes de datos de shuffle por día.
- Los SSD se desgastan más rápido de lo previsto por el tipo de disco y el número de servidores.

**Pág. 27. Desafíos (2).** Problemas de disponibilidad del shuffle service en horas pico:
- Fallos de shuffle.
- Problema de **vecino ruidoso** (noisy neighbor).
- Falta de confiabilidad en YARN y Mesos.
- Escalabilidad del shuffle service.

**Pág. 28. Propuesta.**
- El shuffle se hace localmente en cada máquina, lo que da problemas de confiabilidad, estabilidad de hardware, administración de recursos y productividad.
- Propuesta: **RSS (Remote Shuffle Service)**, servicio de shuffle remoto. Fuerza todas las escrituras de disco local a un clúster de shuffle remoto.

**Pág. 29. Visión general de RSS (1).** En Spark actual, los Map Tasks escriben localmente y los Reducers consultan a todas las máquinas mapper para una sola partición, y luego combinan. Para reducir la latencia remota, se "invierte el paradigma Map-Reduce".

**Pág. 30. Visión general de RSS (2).** Con RSS, los mappers escriben en servidores remotos. Escriben en un único servidor RSS para cada partición, de modo que el reducer obtiene datos de un solo servidor RSS.

**Pág. 31. Diagrama "Remote Shuffle Service" (solo en imagen).** Tres componentes: Cliente, Servidor y Registro de Servicios.
- Arriba, dos hosts con Executor, Map Tasks y **Shuffle Manager**.
- En el medio, dos bloques **Remote Shuffle Service**, cada uno con **Partitioner** y **Streaming server**, y un **Local SSD** con Partition-1..n.
- A la izquierda, **Zookeeper** (Service Registry) y **udeploy**.
- Abajo, dos hosts con Executor, **Reduce Tasks** y Shuffle Manager.

**Pág. 32. Texto RSS.** Todos los ejecutores usan clientes para hablar con el registro de servicios y los servidores RSS. El driver de Spark identifica, con ayuda de **Zookeeper**, la instancia única de servidor para cada partición, y la pasa a mappers y reducers.

---

## Bloque 7. Conclusiones (págs. 33-35)

**Pág. 33.** Con RSS en producción, todo el tráfico batch de análisis pasa por RSS. El servicio escala horizontalmente, corre de forma confiable, atiende una de las mayores cargas de Spark en la industria, reduce costos y mejora la confiabilidad de aplicaciones y hardware.

**Pág. 34.** Pocas personas usan RSS en la nube pública. La comunidad trabaja para que RSS corra en **Kubernetes** y en la nube pública, para añadir múltiples opciones de almacenamiento y para mejorar la confiabilidad.

**Pág. 35.** Autores: Mayank Bansal y Junior Castillo Flores.

---

## Resumen rápido para el examen

| Concepto | Qué es (según la presentación) |
|---|---|
| Shuffle nativo de Spark | Map Tasks escriben en disco local del ejecutor (spill, merge, data file + index file). Reducers leen de muchos hosts. |
| Problema principal | Ineficiencia por muchos spill y lecturas remotas; SSD desgastados; fallos y vecino ruidoso en horas pico. |
| Zeus / RSS | Servicio de shuffle remoto. Cada partición se escribe en un único servidor RSS; el reducer lee de uno solo. |
| Componentes RSS | Cliente, Servidor (Partitioner + Streaming server + Local SSD) y Registro de Servicios (Zookeeper). |
| Stream vs batch en Uber | Stream: Flink sobre YARN. Batch: Spark, Tez, MapReduce. |
| ML | Michelangelo: Kafka -> preparación -> prototipo -> entrenamiento -> inferencia, con Feature, Model y Metrics Store. |

## Legibilidad

Todas las páginas son legibles. Los diagramas de las págs. 8, 13, 17, 20, 23 y 31 son los que solo existen como imagen; sus textos (nombres de cajas) se leen bien. Algunas erratas vienen de la fuente y se conservan: "Suffle", "ARN", "Michaelangelo" (en el título de la pág. 13), "eiecuta" (pág. 18), "Tez, MapReduce".
