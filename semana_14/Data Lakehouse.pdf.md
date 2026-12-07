# Data Lakehouse.pdf

Data

Lakehouse

![](Data Lakehouse_files/img-001-001.png)

01

Antecedentes

![](Data Lakehouse_files/img-002-001.png)

## DATA WAREHOUSE

### CARACTERÍSTICAS

## ●

Fuente única de verdad. Repositorio centralizado de datos.

## ●

Altamente estructurado. Basado en data relacional, con columnas y filas estrictas.

## ●

Schema-on-write. Los datos deben seguir un patrón específico para ser almacenados.

## ●

Optimizado para consultas SQL.

## ●

Conformidad ACID. (Atomicidad, Consistencia, Aislamiento, Durabilidad)

## ●

Viaje en el tiempo. Se almacena el historial de transacciones. Se puede recuperar un punto en el pasado.

![](Data Lakehouse_files/img-003-001.png)

![](Data Lakehouse_files/img-003-002.png)

## DATA WAREHOUSE

## 4

Limitaciones

## 3

## 2

## 1

Engine Lock-In Costos de escalabilidad Rigidez de esquema Solo datos estructurados

![](Data Lakehouse_files/img-004-001.png)

## DATA LAKE

### CARACTERÍSTICAS

## ●

Almacena de todo. Guarda datos en formato nativo, sea estructurado, semi estructurado o no estructurado.

## ●

Escala masiva, costos bajos. Se basa en almacenamiento de objetos en la nube. (AWS S3, GCS, etc.)

## ●

Mejor escalabilidad. El almacenamiento es independiente a la capacidad de cómputo.

## ●

Schema-on-read. No hay proceso ETL obligatorio.

## ●

Formato abierto de almacenamiento. CSV, JSON, Parquet, etc.

![](Data Lakehouse_files/img-005-001.png)

![](Data Lakehouse_files/img-005-002.png)

![](Data Lakehouse_files/img-005-003.png)

## DATA LAKES

Limitaciones

Modificaciones complejas Muy flexible

No ACID No optimizado para SQL

![](Data Lakehouse_files/img-006-001.png)

## 02

Data

Lakehouse

![](Data Lakehouse_files/img-007-001.png)

![](Data Lakehouse_files/img-008-001.png)

![](Data Lakehouse_files/img-008-002.png)

DATA LAKEHOUSE

CARACTERÍSTICAS

● APORTE: Capa de metadatos para dar orden. ● Almacena diferentes formatos. Data estructurada, semi estructurada o no estructurada. ● Formatos abiertos de almacenamiento. CSV, JSON, Parquet, etc. ● Conformidad ACID. ● Optimizado para SQL. ● Viaje en el tiempo. Se almacena el historial de transacciones. Se puede recuperar un punto en el pasado. ● Schema Híbrido. Permite Schema-on-write para data estructurada, y Schema-on-read para no estructurada.

![](Data Lakehouse_files/img-009-001.png)

![](Data Lakehouse_files/img-009-002.png)

ARQUITECTURA

Almacenamiento Historial de Motores de Capa de 1 2 3 4 de objetos Schema consulta Presentación

Archivos RAW Logs ACID Spark, Trino, etc PowerBI, Tableau, etc Manifiestos

Almacenamiento Metadatos Query Consumo Engine

![](Data Lakehouse_files/img-010-001.png)

## CAPA DE METADATOS

## File Tracking Permite transacciones ACID

Ya no se rastrean los archivos a Cada operación de escritura crea nivel de directorio ( / year=2026 / un snapshot. El snapshot solo month=06 / … ). Se rastrean los finaliza si se logran insertar los archivos directamente anotándolos cambios satisfactoriamente. en la metadata.

## Data Skipping Schema Evolution

La metadata guarda estadísticas Se separa la definición de sobre la data almacenada en cada esquema de los mismos datos. Se archivo. Esto permite “saltarse” la puede cambiar el esquema solo lectura de datos innecesarios. modificando la metadata.

![](Data Lakehouse_files/img-011-001.png)

DELTA LAKE

1. Creación de una tabla

![](Data Lakehouse_files/img-012-001.png)

![](Data Lakehouse_files/img-012-002.png)

![](Data Lakehouse_files/img-012-003.png)

DELTA LAKE

2. Insertar datos en la tabla

![](Data Lakehouse_files/img-013-001.png)

![](Data Lakehouse_files/img-013-002.png)

![](Data Lakehouse_files/img-013-003.png)

DELTA LAKE

3. Modificar datos

![](Data Lakehouse_files/img-014-001.png)

![](Data Lakehouse_files/img-014-002.png)

![](Data Lakehouse_files/img-014-003.png)

03

Aplicaciones

![](Data Lakehouse_files/img-015-001.png)

## Netflix

### PROBLEMAS

## ●

Volumen masivo de data lakes. Para el 2017, Netflix ya manejaba petabytes de datos, entre el contenido multimedia, datos del usuario, tracking, etc.

## ●

Tracking por directorio lento. Netflix usaba Apache Hive, que daba seguimiento a los datos a nivel de directorio, causando consultas super lentas.

### SOLUCIÓN

## ●

Crearon Apache Iceberg, una capa de metadatos que trackea directamente los archivos mediante un árbol de manifestos. ● La data ya no es particionada a nivel de directorio. Se separa la ubicación física del archivo de la partición a la que pertenece. ● Control de concurrencia optimista. Permite varias consultas sin bloquear la data.

![](Data Lakehouse_files/img-016-001.png)

![](Data Lakehouse_files/img-016-002.png)

## Uber

### PROBLEMAS

## ●

Requerían análisis en tiempo real. Se necesita coordinar la disponibilidad de conductores, tarifas, rutas, coordenadas, etc., en tiempo real.

## ●

Requerían transacciones rápidas. Los datos en un data lake son inmutables. Necesitaban procesar millones de upserts y deletes de archivos por cada parte del proceso del negocio.

### SOLUCIÓN

## ●

Crearon Apache Hudi, una capa de metadatos que trackea cambios en la data de manera localizada con un delta log. ● Las búsquedas fusionan los datos con sus respectivo delta logs, ahorrando recursos computacionales.

![](Data Lakehouse_files/img-017-001.png)

![](Data Lakehouse_files/img-017-002.png)

¡GRACIAS!

![](Data Lakehouse_files/img-018-001.png)
