# 01 Hadoop A_v12.pdf

Big Data Hadoop

![](01 Hadoop A_v12_files/img-001-001.png)

![](01 Hadoop A_v12_files/img-001-002.png)

![](01 Hadoop A_v12_files/img-001-003.png)

Doug Cutting

![](01 Hadoop A_v12_files/img-002-001.png)

![](01 Hadoop A_v12_files/img-002-002.png)

![](01 Hadoop A_v12_files/img-003-001.png)

![](01 Hadoop A_v12_files/img-003-002.png)

![](01 Hadoop A_v12_files/img-004-001.png)

![](01 Hadoop A_v12_files/img-004-002.png)

![](01 Hadoop A_v12_files/img-005-001.png)

![](01 Hadoop A_v12_files/img-005-002.png)

Data Warehouse y BigData

• • Fuentes datos actuales Nuevas fuentes datos (estructuradas). (estructuradas y no). • • Las capacidades analíticas te las Nuevas capacidades analíticas. dan los orígenes de datos. • Nuevas opciones de disponer de • La velocidad y el volumen tienen velocidad y volumen a costes costes altos. reducidos.

![](01 Hadoop A_v12_files/img-006-001.png)

Arquitectura de Hadoop

![](01 Hadoop A_v12_files/img-007-001.png)

Evolución de Hadoop

![](01 Hadoop A_v12_files/img-008-001.png)

![](01 Hadoop A_v12_files/img-008-002.png)

Hadoop 3.0

![](01 Hadoop A_v12_files/img-009-001.png)

![](01 Hadoop A_v12_files/img-009-002.png)

Hadoop 3.0

![](01 Hadoop A_v12_files/img-010-001.png)

![](01 Hadoop A_v12_files/img-010-002.png)

![](01 Hadoop A_v12_files/img-010-003.png)

Hadoop 3.0

![](01 Hadoop A_v12_files/img-011-001.png)

![](01 Hadoop A_v12_files/img-011-002.png)

![](01 Hadoop A_v12_files/img-011-003.png)

Hadoop 3.0

![](01 Hadoop A_v12_files/img-012-001.png)

![](01 Hadoop A_v12_files/img-012-002.png)

![](01 Hadoop A_v12_files/img-012-003.png)

Ecosistema Hadoop

• HDFS y MapReduce son los dos componentes principales del Ecosistema Hadoop y están en el corazón del framework Hadoop. A continuación listo algunos de los otros proyectos de Apache que se construyen alrededor del framework de Hadoop que son parte de su ecosistema.

![](01 Hadoop A_v12_files/img-013-001.png)

Ecosistema Hadoop

•

### Pig Apache

Es un framework que ofrece un ambiente para la ejecución de trabajos de MapReduce en un Clúster Hadoop a través de un lenguaje de scripting de alto nivel llamado Pig Latin. Las consultas o comandos de Pig Latin se compilan en uno o más jobs de MapReduce y luego se ejecutan en un clúster de Hadoop. Apache Pig puede operar con casi cualquier tipo de datos. •

### Apache Hive

Facilita la consulta y administración de grandes conjuntos de datos que residen en un sistema de archivos distribuidos como Hadoop Distributed File System (HDFS), con un lenguaje llamado HiveQL, similar al SQL.

![](01 Hadoop A_v12_files/img-014-001.png)

![](01 Hadoop A_v12_files/img-014-002.png)

![](01 Hadoop A_v12_files/img-014-003.png)

Ecosistema Hadoop

•

### Apache Mahout

Apache Mahout es una biblioteca escalable de Machine Learning y Data Mining . Implementa los algoritmos machine learning y minería de datos usando MapReduce. Mahout tiene 4 categorías principales de algoritmos: filtrado colaborativo, clasificación, agrupación y reducción dimensional; también contiene dos tipos de algoritmos: los que se pueden ejecutar en modo local y los otros que pueden ejecutarse de forma distribuida.

![](01 Hadoop A_v12_files/img-015-001.png)

![](01 Hadoop A_v12_files/img-015-002.png)

Ecosistema Hadoop

•

### Apache Hbase

Apache HBase es una base de datos distribuida de Hadoop , escalable, útil para escrituras y lecturas en tiempo real y acceso aleatorio de los datos. HBase se basa en el concepto BigTable de Google . Soporta miles de millones de filas y millones de columnas. Se ejecuta en cluster y se escala de manera lineal. Ofrece APIs en Java fáciles de usar para el acceso de clientes.

![](01 Hadoop A_v12_files/img-016-001.png)

![](01 Hadoop A_v12_files/img-016-002.png)

Ecosistema Hadoop

•

### Apache Sqoop

Apache Sqoop es una herramienta diseñada para transferir eficientemente los datos entre Hadoop y Bases de Datos Relacionales (RDBMS). Sqoop utiliza MapReduce para importar y exportar datos de forma eficaz utilizando las características de paralelismo y tolerancia a fallos de Hadoop. •

### Apache Oozie

Apache Oozie es un gestor de programación y coordinación de workflow para gestionar los trabajos ejecutados en Hadoop; puede incluir trabajos MapReduce y Non-MapReduce. Oozie está integrado con Hadoop y es una parte integral del Ecosistema de Hadoop.

![](01 Hadoop A_v12_files/img-017-001.png)

![](01 Hadoop A_v12_files/img-017-002.png)

![](01 Hadoop A_v12_files/img-017-003.png)

Ecosistema Hadoop

•

### Apache ZooKeeper

Apache ZooKeeper es un servicio de coordinación de código abierto para aplicaciones distribuidas, está diseñado para ser un servicio centralizado; es responsable de mantener la información de configuración, ofrecer coordinación de manera distribuida; simplifica el desarrollo de aplicaciones distribuidas. ZooKeeper está siendo utilizado por algunos de los proyectos de Apache como HBase para ofrecer alta disponibilidad y alto grado de coordinación en un entorno distribuido.

![](01 Hadoop A_v12_files/img-018-001.png)

![](01 Hadoop A_v12_files/img-018-002.png)

Ecosistema Hadoop

•

### Apache Ambari

Apache Ambari es un framework de código abierto para el aprovisionamiento, la gestión y la supervisión de clústeres Hadoop . Ambari es útil para instalar servicios Hadoop a través de diferentes nodos del clúster y gestionar la configuración de Hadoop Services en el clúster. Ambari ofrece un panel de control para supervisar la salud general del clúster. Ambari ofrece alertas y mecanismo de correo electrónico para obtener la atención necesaria cuando sea necesario. Ambari ofrece las API REST a los desarrolladores para la integración de aplicaciones.

![](01 Hadoop A_v12_files/img-019-001.png)

![](01 Hadoop A_v12_files/img-019-002.png)

Ecosistema Hadoop

•

### Apache Spark

Es un sistema que procesa los datos a una velocidad superior a MapReduce en tiempo real y también puede implementarse de forma independiente. •

### Apache Avro

Es un sistema de serialización de datos para procesarlos y almacenarlos con el fin de leerlos fácilmente desde distintos lenguajes de programación. •

### Apache Cassandra

Es una base de datos para Big Data distribuida NoSQL.

![](01 Hadoop A_v12_files/img-020-001.png)

![](01 Hadoop A_v12_files/img-020-002.png)

![](01 Hadoop A_v12_files/img-020-003.png)

![](01 Hadoop A_v12_files/img-020-004.png)

Arquitectura de Hadoop

![](01 Hadoop A_v12_files/img-021-001.png)

![](01 Hadoop A_v12_files/img-021-002.png)

• Hadoop Common : Utilidades comunes en las que se apoyan los otros módulos. Proporciona abstracciones a nivel de sistema de archivos o sistema operativo. Contiene los archivos .jar (Java ARchive) y scripts necesarios para iniciar Hadoop.

![](01 Hadoop A_v12_files/img-022-001.png)

• Hadoop Distributed File System (HDFS) : Sistema de archivos distribuido que proporciona acceso de alto rendimiento a datos. • Hadoop YARN : Marco de trabajo para la planificación de tareas y gestión de recursos de clúster. • Hadoop MapReduce : Sistema basado en YARN para el procesamiento en paralelo de grandes conjuntos de datos.

![](01 Hadoop A_v12_files/img-023-001.png)

En primer lugar, Hadoop se ejecuta sobre la máquina virtual de Java (necesario JRE 1.6 o superior). Las secuencias de scripts de start y stop se ejecutan mediante SSH (Secure Shell) en los nodos clúster. La comunicación se establece mediante protocolo TCP/IP. Gran parte de las aplicaciones de hoy en día tienen estos mismos requerimientos.

![](01 Hadoop A_v12_files/img-024-001.png)

Debemos tener en cuenta que un sistema Hadoop debe correr en varias máquinas conectadas entre sí que almacenan grandes archivos de datos. Así, los sistemas de archivos deben proporcionar su ubicación (la del rack y, principalmente, la del switch) donde se encuentra un nodo esclavo o trabajador.

![](01 Hadoop A_v12_files/img-025-001.png)

Las aplicaciones Hadoop pueden utilizar esta información para ejecutar trabajo en el nodo donde se encuentran los datos reduciendo el tráfico de red troncal. El HDFS replica los datos para tratar de mantener diferentes copias en diferentes racks aumentando la tolerancia a fallos.

![](01 Hadoop A_v12_files/img-026-001.png)

![](01 Hadoop A_v12_files/img-027-001.png)

![](01 Hadoop A_v12_files/img-027-002.png)

• un nodo maestro. En el nodo maestro encontramos un JobTracker (rastreador de trabajos), un TaskTracker (rastreador de tareas) un NameNode (nodo de nombres) y un DataNode (nodo de datos). • varios nodos esclavos. Un nodo esclavo actúa tanto de DataNode como de TaskTracker normalmente.

![](01 Hadoop A_v12_files/img-028-001.png)

El HDFS se gestiona a través de un servidor NameNode dedicado para alojar el índice de sistema de archivos y un NameNode secundario destinado a generar instantáneas de estructuras de memoria del NameNode principal. De esta manera, se evita la corrupción del sistema de archivos y la reducción de pérdida de datos. independiente puede gestionar la planificación de tareas.

![](01 Hadoop A_v12_files/img-029-001.png)

![](01 Hadoop A_v12_files/img-030-001.png)

![](01 Hadoop A_v12_files/img-030-002.png)

En los clústers de Hadoop encontramos un solo NameNode (con opciones de redundancia por su criticidad) y un grupo de DataNodes, que sirven bloques de datos. Consigue fiabilidad mediante la réplica de datos a través de múltiples hosts.

![](01 Hadoop A_v12_files/img-031-001.png)

Los nodos de datos pueden hablar entre sí para balancear los datos, mover copias y mantener una réplica alta de datos. Por otro lado, existe comunicación entre JobTracker y TaskTracker de manera que el primero establece un map o un reduce al segundo como tarea mediante el conocimiento de la ubicación de los datos. Éste es el motor MapReduce: el JobTracker envía las tareas a los nodos TaskTracker intentando mantener el trabajo tan cerca de los nodos como sea posible.

![](01 Hadoop A_v12_files/img-032-001.png)

El JobTracker conoce en todo momento qué nodos contienen información y cuáles están cerca, por lo que, si es preciso, puede enviar la información a los nodos adyacentes en el mismo rack, si el nodo actual no puede almacenar los datos. El TaskTracker envía la tarea a una JVM y cada poco tiempo informa al JobTracker de su estado. En caso de fallo de un TaskTracker, el JobTracker asigna la tarea desde donde se dejó. Cada TaskTracker contiene un número de espacios disponibles llamados ranuras o slots que es ocupado por un map o un reduce.

![](01 Hadoop A_v12_files/img-033-001.png)

![](01 Hadoop A_v12_files/img-034-001.png)

![](01 Hadoop A_v12_files/img-034-002.png)

• hadoop namenode • hadoop datanode • yarn resourcemanager • Yarn nodemanager

![](01 Hadoop A_v12_files/img-035-001.png)

Links

• https://elentornodehadoop.wordpress.com/tag/arquitectura- hadoop/ • https://www.uv.es/capgeminiuv/documents/Introduccion_a_Hadoop _UV_ES.pdf • https://medium.com/activewizards-machine-learning- company/hadoop-3-comparison-with-hadoop-2-and-spark- 67efd0e78f81

![](01 Hadoop A_v12_files/img-036-001.png)
