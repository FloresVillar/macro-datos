# Laboratorio 03

**Escuela de Ciencia de la Computación**
**CC531 A Análisis en Macrodatos 2026-2**

> Transcripción a Markdown de `Laboratorio_3.pdf`.

Configurar el Spark, Spark SQL, Investigar, desarrollar un informe y exponer una presentación sobre un conjunto de datos seleccionado para análisis. Realizar las siguientes acciones:

## 1. Selección del dataset

Buscar una base de datos de la Plataforma Nacional de Datos Abiertos (PNDA) relacionado SEGURIDAD Y JUSTICIA, que además que no haya sido utilizado en evaluaciones anteriores ni por otro grupo. Está prohibido usar el mismo Dataset incluso si fuera otro periodo de tiempo o subconjuntos diferentes del mismo.

## 2. Descripción de la base de datos

Describir detalles de la base de datos, el rubro de la organización de la base de datos, describir la teoría que implica los datos (por ejemplo, si es de biología, acciones, objetos, etc.), que características tiene la base de datos, campos detalles, reglas de los datos, que información usted cree, que se podría obtener de la base de datos.

## 3. Scala – Spark con MapReduce

Utilizando el lenguaje Scala – spark y usando mapreduce:

- **a.** Agrupar un campo por tipos y de otro campo numérico encontrar los mayores y menores usando mapreduce.
- **b.** Encontrar el promedio, la media, la desviación, el mayor y el menor de un campo a selección usando mapreduce.
- **c.** Hacer 3 consultas con decimales que implique al menos 3 mapreduce. En cada consulta tripe map reduce.

## 4. Almacenamiento en PostgreSQL (ETL)

Almacenar dicho dataset en una base de datos Postgres donde el estudiante deberá definir la arquitectura de las tablas y los campos necesarios para ello. Implementa una sección en el informe denominado **"Proceso ETL para la base de datos"** donde se detalle los pasos ETL seguidos para extraer la información de dataset, definir la arquitectura de la DB con diagramas Entidad-Relación y finalmente el llenado de los datos. Incluir en el informe Capturas de Pantalla de su DB funcionando.

## 5. Spark SQL

**Utilizando el API de Scala – Spark SQL hacer consultas:**

- **a.** 4 consultas utilizando el comando `groupBy` y `filter` que involucre 2 o más columnas.
- **b.** 1 consulta que incluya el promedio de una columna y 1 de ordenamiento decreciente.
- **c.** 4 consultas que incluya el comando `Join` en sus diversos tipos. 1 de cada tipo en cada consulta.
- **d.** 4 consultas utilizando las funciones de `org.apache.spark.sql.functions._`

**Utilizando Vistas temporales y spark SQL hacer consultas de:**

- **e.** 3 selección utilizando join en sus diversos tipos (diferente a 5d).
- **f.** 3 OrderBy combinado con otros operadores de filtro.
- **g.** Guardar el resultado de las consultas e y f en un archivo Excel usando Spark.

## 6. Requisitos generales

Según las preguntas antes solicitadas realizar:

- Las consultas de scala, scala-spark-SQL y vistas temporales las cuales deben ser diferentes o estar referidas a diferentes objetivos.
- Usar las mismas versiones de spark y postgresql usados en clases.
- Elaborar un informe y una presentación.

## 7. Organización del informe y la presentación

En el informe y presentación para mantener la organización por cada consulta se debe mencionar (**muy importante en la puntuación de su informe**):

- Especificar el tipo de pregunta o grupo de pregunta.
- Mencionar la consulta en el Dataset a la cual responde. Ejem: *"Cual es el promedio de marcas usadas…"*
- Explicar la solución e interpretación de los resultados de cada consulta y como dan acceso a la respuesta, indicando las columnas, filas o características que se usan para ello y las partes importantes del código.

## 8. Entregables

- Códigos spark con la extensión `.scala` y sus salidas **(Obligatorio)**
- Sentencias o Códigos de creación y llenado de la base de datos Postgres **(Obligatorio)**
- Archivo de exportación de la base de datos postgres (`.sql`) **(Obligatorio)**
- Informe y presentación **(Obligatorio)**
- El dataset utilizado.
- Archivos Excel generados.
- Cada miembro del grupo deberá entrega lo antes mencionado en un zip por el aula virtual.

## 9. Observaciones importantes

- Esta prohibido que dos o más grupos utilicen el mismo dataset incluso con rango de fechas o sub partes diferentes, de presentarse el caso no se evaluará a ningún de los grupos involucrados.
- El tiempo limite de exposición es de 10 minutos, de pasarse ese tiempo o hacer bulla o distracción en el aula se aplicarán descuento de puntos.
- Todos los entregables deben presentarse como máximo hasta la fecha establecida en el aula virtual. No se darán plazo adicional de entrega.
- De no presentarse todo entregable calificado como obligatorio, dado que son componentes básicos para demostrar el trabajo realizado, no se evaluará dicho trabajo o se colocará un puntaje en base a lo que pueda ser verificado.
