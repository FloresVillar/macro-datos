# Extracción: 09 RDD_v02.pdf (39 págs.)

Fuente: `semana_9/09 RDD_v02.pdf`. Se leyeron las páginas 1 a 39 como imagen y se compararon con `semana_9/09 RDD_v02.pdf.md`. Texto en español salvo que se indique. [IMAGEN] marca contenido que solo aparece en la figura o captura.

## Pág. 1
Título: "RDD Resilient Distributed Datasets: A Fault-Tolerant Abstraction for In-Memory Cluster Computing".

## Pág. 2 — RDD
- Los RDDs surgen porque los frameworks de cómputo en clúster existentes manejaban mal dos tipos de aplicaciones. La diapositiva solo nombra uno: algoritmos iterativos, comunes en grafos y minería de datos. El segundo tipo no aparece escrito en la diapositiva.
- Mantener los datos en memoria mejora mucho el rendimiento en ambos casos.
- Para tolerancia a fallos eficiente, los RDDs ofrecen una API de transformaciones coarse-grained que permite recuperar datos usando el **lineage** (linaje).

## Pág. 3 — RDD Abstraction
- Un RDD es una colección de registros particionada y de solo lectura (read-only).
- Solo se crea mediante operaciones deterministic sobre (1) almacenamiento estable o (2) otros RDDs.
- Esas operaciones se llaman **transformaciones**. Ejemplos: map, filter, groupBy, join.
- Usa transformaciones coarse-grained en vez de actualizaciones fine-grained del estado compartido. Como una misma operación se aplica a muchos elementos, la tolerancia a fallos se logra registrando las transformaciones (el lineage) en lugar de los datos reales.

## Pág. 4 — RDD Abstraction (cont.)
- Si se pierde una partición, el RDD sabe cómo se derivó de otros RDDs y la recalcula desde el almacenamiento estable, a menudo rápido y sin replicación costosa.
- Con interfaces fine-grained (otras abstracciones de memoria en clúster), la tolerancia a fallos solo se logra replicando datos o registrando actualizaciones. Ambas opciones son costosas.

## Pág. 5 — Spark Programming Interface
- Spark ofrece RDDs mediante una API de lenguaje integrado: cada dataset es un objeto y las transformaciones son métodos de esos objetos.
- El programador define RDDs con transformaciones sobre datos en almacenamiento estable. Después usa **acciones**, que devuelven un valor a la aplicación o exportan datos a un sistema de almacenamiento.
- Acciones de ejemplo: `count` (número de elementos), `collect` (devuelve los elementos), `save` (genera el dataset en almacenamiento).
- Las transformaciones se evalúan de forma **perezosa** (lazy). El trabajo real ocurre cuando se ejecuta una acción.

## Pág. 6 — Persistencia
- `persist` indica qué RDDs se reutilizarán en operaciones futuras.
- Por defecto, los RDDs persistentes se mantienen en memoria. Si no hay RAM suficiente, se "derraman" (spill) a disco.
- Hay otras estrategias mediante flags de persistencia: solo en disco, o replicado en las máquinas.
- Se puede fijar una prioridad de persistencia por RDD, que indica qué datos en memoria se derraman primero al disco.

## Pág. 7 — Ejemplo: Console Log Mining (1)
- Escenario: un servicio web tiene errores; hay que buscar terabytes de registros en HDFS. Con Spark se cargan solo los mensajes de error en la RAM de varios nodos y se consultan de forma interactiva.
- Código Scala de la diapositiva:
  1. `lines = spark.textFile("hdfs://...")`
  2. `errors = lines.filter(_.starsWith("ERROR"))` (así aparece escrito en la diapositiva; en la pág. 11 aparece `startsWith`)
  3. `errors.persist()`
  4. `errors.count()`
- Script 1: cuenta los mensajes de error de un archivo. La consulta devuelve un entero.

## Pág. 8 — Console Log Mining (explicación del Script 1)
- Línea 1: define el RDD `lines` a partir de un archivo en HDFS. Spark acepta, pero todavía no lee el archivo.
- Línea 2: define `errors` filtrando las líneas que empiezan con "ERROR".
- Línea 3: pide persistir `errors` en memoria para compartirlo entre consultas. Hasta aquí no se ha hecho trabajo en el clúster.
- Línea 4: la acción `count` obliga a Spark a ejecutar la operación; devuelve el número de mensajes de error.

## Pág. 9 — Console Log Mining (2)
- Transformación adicional. Script 2: `errors.filter(_.contains("MySQL")).count()` devuelve cuántos mensajes de error mencionan "MySQL" (un entero).
- Bloque de código sin número de script en la diapositiva: `errors.filter(_.contains("HDFS")).map(_.split('\t')(3)).collect()`.

## Pág. 10 — Console Log Mining (Script 3)
- Script 3: consulta los campos de tiempo de los mensajes de error que mencionan "HDFS". Supone que el tiempo es el campo 3 y que los campos están separados por tabuladores. Devuelve un **array**.
- Después de la primera acción sobre `errors`, Spark guarda sus particiones en memoria y acelera los cálculos posteriores.

## Pág. 11 — Grafo de lineage del Script 3
- [IMAGEN] Cadena de RDDs: `lines` --filter(_.startsWith("ERROR"))--> `errors` --filter(_.contains("HDFS"))--> `HDFS errors` --map(_.split('\t')(3))--> `time fields`.

## Pág. 12 — Tabla: RDDs vs memoria compartida distribuida (DSM)
- [IMAGEN] Tabla, columnas Aspecto | RDDs | Distr. Shared Mem.:
  - Reads: Bulk or fine-grained | Fine-grained
  - Writes: Bulk transformations | Fine-grained
  - Consistency: Trivial (immutable) (*) | Up to app / runtime
  - Fault recovery: Fine-grained and low-overhead using lineage | Requires checkpoints and program rollback
  - Straggler mitigation: Possible using backup tasks | Difficult (**)
  - Work placement: Automatic based on data locality | Up to app (runtimes aim for transparency)
  - Behavior if not enough RAM: Similar to existing data flow systems (***) | Poor performance (swapping?)

## Pág. 13 — Ventajas de RDD sobre DSM (explica los asteriscos)
- (*) Los RDDs son inmutables: cada transformación genera un RDD nuevo. Eso permite mitigar nodos lentos con backups de las tareas lentas.
- (**) En DSM esto es difícil: dos copias de una tarea accederían a las mismas ubicaciones de memoria e interferirían al actualizar.
- (***) Si no hay RAM suficiente, las particiones que no caben pueden almacenarse en disco.

## Pág. 14 — Aplicaciones no adecuadas para RDDs
- Los RDDs son más adecuados para aplicaciones por lotes (batch) que aplican la misma operación a todos los elementos de un dataset.
- Son menos adecuados para aplicaciones que hacen actualizaciones fine-grained asíncronas sobre un estado compartido.

## Pág. 15 — Driver y workers
- Texto: para usar Spark, el desarrollador escribe un programa **driver** que se conecta a un clúster de **workers**.
- [IMAGEN] Un driver conectado a tres workers. Cada worker tiene RAM e "Input Data". Flechas "tasks" (driver a worker) y "results" (worker a driver). Pie: "Conexión entre el driver y los workers".

## Pág. 16 — Driver y workers (cont.)
- El driver define uno o más RDDs e invoca acciones sobre ellos. El código de Spark en el driver también rastrea el lineage.
- Los workers son procesos de larga duración que pueden guardar particiones de RDD en RAM entre operaciones.

## Pág. 17 — Tabla de transformaciones y acciones
- [IMAGEN] Caption: "Principales transformaciones y acciones. Seq[T] denota una secuencia de elementos de tipo T."
- Transformaciones (firma):
  - `map(f: T⇒U)`: RDD[T]⇒RDD[U]
  - `filter(f: T⇒Bool)`: RDD[T]⇒RDD[T]
  - `flatMap(f: T⇒Seq[U])`: RDD[T]⇒RDD[U]
  - `sample(fraction: Float)`: RDD[T]⇒RDD[T] (Deterministic sampling)
  - `groupByKey()`: RDD[(K,V)]⇒RDD[(K,Seq[V])]
  - `reduceByKey(f: (V,V)⇒V)`: RDD[(K,V)]⇒RDD[(K,V)]
  - `union()`: (RDD[T],RDD[T])⇒RDD[T]
  - `join()`: (RDD[(K,V)],RDD[(K,W)])⇒RDD[(K,(V,W))]
  - `cogroup()`: (RDD[(K,V)],RDD[(K,W)])⇒RDD[(K,(Seq[V],Seq[W]))]
  - `crossProduct()`: (RDD[T],RDD[U])⇒RDD[(T,U)]
  - `mapValues(f: V⇒W)`: RDD[(K,V)]⇒RDD[(K,W)] (Preserves partitioning)
  - `sort(c: Comparator[K])`: RDD[(K,V)]⇒RDD[(K,V)]
  - `partitionBy(p: Partitioner[K])`: RDD[(K,V)]⇒RDD[(K,V)]
- Acciones:
  - `count()`: RDD[T]⇒Long
  - `collect()`: RDD[T]⇒Seq[T]
  - `reduce(f: (T,T)⇒T)`: RDD[T]⇒T
  - `lookup(k: K)`: RDD[(K,V)]⇒Seq[V] (en RDDs hash/range particionados)
  - `save(path: String)`: escribe el RDD en un sistema de almacenamiento, p. ej. HDFS

## Pág. 18 — Notas sobre la tabla de operaciones
- Los tipos de parámetros van entre corchetes.
- `join` solo está disponible en RDDs de pares clave-valor.
- `map` es uno a uno. `flatMap` lleva cada entrada a una o más salidas (similar al map de MapReduce).
- Un RDD tiene un orden de partición representado por la clase `Partitioner`, y se puede particionar otro dataset según ese orden.
- `groupByKey`, `reduceByKey` y `sort` producen automáticamente un RDD hashpartitioned o rangepartitioned.

## Pág. 19 — Aplicación de ejemplo: regresión logística
- Algoritmo de clasificación que busca un hiperplano w que separe dos conjuntos de puntos (ej. correos spam y no spam).
- Usa descenso de gradiente: w empieza con un valor aleatorio y, en cada iteración, se suma una función de w sobre los datos para moverlo en la dirección que lo mejora.

## Pág. 20 — Código del descenso de gradiente
- Código (imagen):
  1. `val points = spark.textFile(...)`
  2. `.map(parsePoint).persist()`
  3. `var w = // inicializar con valor aleatorio`
  4. `for (i <- 1 to ITERATIONS) {`
  5. `val gradient = points.map{ p =>`
  6. `p.x*(1/(1+exp(-p.y*(w dot p.x)))-1)*p.y`
  7. `}.reduce((a,b) => a+b)`
  8. `w -= gradient`
  9. `}`

## Pág. 21 — Script 4 (texto)
- `points` es un RDD persistente, resultado de un map sobre un archivo de texto que analiza cada línea.
- Se inicializa `w` con un valor aleatorio. Después se ejecutan de forma iterativa las operaciones map y reduce sobre `points` para calcular el gradiente en cada paso.

## Pág. 22 — MapReduce expresado con RDDs
- Dado un dataset de elementos T y las funciones `myMap: T ⇒ List[(Ki,Vi)]` y `myReduce: (Ki, List[Vi]) ⇒ List[R]`:
  1. `data.flatMap(myMap)`
  2. `.groupByKey()`
  3. `.map((k, vs) => myReduce(k, vs))`
- `reduceByKey` hace agregaciones parciales en los nodos mapper, como los combiners de MapReduce.

## Pág. 23 — PageRank
- Actualiza iterativamente el rank de cada documento sumando las contribuciones de los documentos que lo enlazan (vecinos).
- En cada iteración, cada documento envía una contribución `ri/ni` a sus vecinos (links), donde `ri` es el rank del documento i y `ni` el número de vecinos del documento i.

## Pág. 24 — Código de PageRank con cogroup
- Código (imagen):
  1. `val vertices = // RDD de pares (ID, State)`
  2. `val messages = // RDD de pares (ID, Message)`
  3. `val grouped = vertices.cogroup(messages)`
  4. `val newData = grouped.mapValues`
  5. `{ (vert, msgs) => userFunc(vert, msgs) // devuelve (newState, outgoingMsgs)`
  6. `}.cache()`
  7. `val newVerts = newData.mapValues((v,ms) => v)`
  8. `val newMsgs = newData.flatMap((id,(v,ms)) => ms)`

## Pág. 25 — Variante con combiner (flujo)
- Texto: "Alternatively, if the job has a combiner, one can write:".
- [IMAGEN] Flujo por iteración: `vertices_i` y `messages_i` → `cogroup` → `(id, (state, messages))` → `mapValues` → `(id, (newState, outMsgs))` → de ahí, `mapValues` produce `vertices_i+1` y `flatMap` produce `messages_i+1` → "next iteration".

## Pág. 26 — Interfaz para representar RDDs
- La frase de la diapositiva termina en "en" (cortada).
- [IMAGEN] Tabla Operation | Meaning:
  - `partitions()`: Return a list of Partition objects
  - `preferredLocations(p)`: List nodes where partition p can be accessed faster due to data locality
  - `dependencies()`: Return a list of dependencies
  - `iterator(p, parentIters)`: Compute the elements of partition p given iterators for its parent partitions
  - `partitioner()`: Return metadata specifying whether the RDD is hash/range partitioned

## Pág. 27 — Dependencias entre RDDs
- **Narrow dependencies**: cada partición del RDD padre es usada como máximo por una partición del RDD hijo.
- **Wide dependencies**: varias particiones hijo pueden depender de la misma partición del RDD padre.

## Pág. 28 — Ejemplos de dependencias narrow y wide
- [IMAGEN] Narrow: `map, filter`; `union`; `join with inputs co-partitioned`. Wide: `groupByKey`; `join with inputs not co-partitioned`.
- Caption: "Examples of narrow and wide dependencies. Each box is an RDD, with partitions shown as shaded rectangles."

## Pág. 29 — Implementaciones de RDD
- **HDFS files**: `partitions` devuelve una partición por bloque del archivo; `preferredLocations` da los nodos donde está el bloque; `iterator` lee el bloque.
- **map**: devuelve un MappedRDD con las mismas particiones y ubicaciones preferidas que el padre. Aplica la función a los registros del padre en `iterator`.
- **union**: sus particiones son la unión de las de los padres. Cada partición hija se calcula mediante una dependencia narrow del padre correspondiente.

## Pág. 30 — Planificador de trabajos
- El planificador considera qué particiones de RDDs persistentes están en memoria.
- Al ejecutar una acción, examina el grafo de lineage y construye un **DAG** (grafo acíclico dirigido) de etapas (stages).

## Pág. 31 — Ejemplo de job stages
- [IMAGEN] RDDs A a G. A → (groupBy) → B; C → (map) → D; D → F y E → F (las etiquetas 'map' y 'union' están junto a C→D y E→F); A → B y B → G; F → (join) → G. Según la figura, las particiones de B y una de E están en cache (en negro).
- Los límites punteados de la figura: Stage 1 encierra A, Stage 2 encierra C, D, E y F, y Stage 3 engloba G.
- Texto: los rectángulos con contorno sólido son RDDs; las particiones en negro ya están en cache. Para ejecutar una acción sobre G se construyen etapas a partir de las dependencias wide, y las transformaciones narrow se encadenan (pipeline) dentro de cada etapa. Como B está en cache, no hace falta el stage 1; se ejecutan los stages 2 y 3.

## Pág. 32 — Cache management: tres opciones de almacenamiento
- Memoria como objetos Java deserializados: el rendimiento más rápido, porque la JVM accede a cada elemento de forma nativa.
- Memoria como datos serializados.
- Disco: útil para RDDs demasiado grandes para la RAM pero costosos de recalcular en cada uso.

## Pág. 33 — Cache management: desalojo
- Política de desalojo **LRU** (Least Recently Used) a nivel de RDDs.
- Si se calcula una partición nueva y no hay espacio, se desaloja la partición del RDD que lleva más tiempo sin accederse. Excepción: si es del mismo RDD que la partición nueva, se conserva la antigua.

## Pág. 34 — Soporte para checkpointing
- Es útil para RDDs con lineage largo que contienen dependencias wide (ej. los ranks de PageRank). Si falla un nodo, puede perderse parte de cada RDD padre y hay que recalcular todo.
- No es necesario para RDDs con dependencias narrow sobre almacenamiento estable (ej. `points` en regresión logística, las listas de links en PageRank). Si falla un nodo, sus particiones se recalculan en paralelo en otros nodos, a una fracción del costo de replicar el RDD.

## Pág. 35 — Evaluación
- Experimentos en Amazon EC2. Salvo indicación contraria: nodos m1.xlarge con 4 núcleos y 15 GB de RAM, y HDFS con bloques de 256 MB.

## Pág. 36 — Comportamiento con RAM insuficiente (gráfico)
- Eje Y: Iteration time (s). Eje X: Percent of working set in memory.
- 0%: 68.8 s; 25%: 58.1 s; 50%: 40.7 s; 75%: 29.7 s; 100%: 11.5 s. Barras de error pequeñas.

## Pág. 37 — Escalabilidad (gráficos)
- Logistic Regression (tiempo por iteración, s), según número de máquinas 25 / 50 / 100:
  - Hadoop: 184 / 111 / 76
  - HadoopBinMem: 116 / 80 / 62
  - Spark: 15 / 6 / 3
- K-Means:
  - Hadoop: 274 / 157 / 106
  - HadoopBinMem: 197 / 121 / 87
  - Spark: 143 / 61 / 33

## Pág. 38 — Desglose del speedup (gráfico)
- Iteration time (s), por fuente de entrada (Text Input / Binary Input):
  - In-mem HDFS: 15.4 / 8.4
  - In-mem local file: 13.1 / 6.9
  - Spark RDD: 2.9 / 2.9

## Pág. 39 — Tabla de operaciones de Spark (resumen)
- [IMAGEN] Transformations (define a new RDD): map, filter, sample, groupByKey, reduceByKey, sortByKey, flatMap, union, join, cogroup, cross, mapValues.
- Actions (return a result to driver program): collect, reduce, count, save, lookupKey.
- Nota: aquí los nombres son `sortByKey`, `cross` y `lookupKey`; en la pág. 17 aparecen como `sort`, `crossProduct` y `lookup`.

---

## Qué faltaba o estaba incompleto en `09 RDD_v02.pdf.md`
- Pág. 12 (tabla RDD vs DSM): solo aparecen los marcadores (*), (**), (***); el contenido de la tabla no está.
- Pág. 17, 26 y 39 (tablas de operaciones y de la interfaz RDD): solo hay referencias a imágenes. Se transcribieron aquí.
- Pág. 11, 15, 25, 28 y 31 (diagramas): solo referencias a imágenes, sin descripción de nodos ni flechas.
- Pág. 36, 37 y 38 (gráficos): sin los valores numéricos.
- Pág. 9 y 20 (código): el md tiene el código en texto, pero sin el número de script en el bloque de la pág. 9.
- El md no indica números de página, así que no se puede ubicar cada párrafo.
- Ilegible: ninguno. Las figuras son legibles; solo se anotan las etiquetas exactas.
