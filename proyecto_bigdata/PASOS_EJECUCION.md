# Guía de ejecución y resultados: Trata de personas en el Perú (2017–2025)

Esta guía documenta la ejecución local del proyecto del **Laboratorio 03, CC531 A Análisis en Macrodatos** (ver `Laboratorio_3.md`). Para cada paso indica qué se hace, por qué, el código que se ejecuta y la salida real obtenida el 18/11/2026.

| Punto del laboratorio | Dónde está en esta guía | Script |
|---|---|---|
| 3. MapReduce con Scala/Spark | [Sección 5](#5-mapreduce-con-rdds-punto-3) | `02_MapReduce_RDD.scala` |
| 4. Base de datos PostgreSQL y ETL | [Secciones 3 y 4](#3-preparación-pasos-0-a-2) | `01_crear_tablas.sql`, `01_ETL_Postgres.scala` |
| 5a–5d. API Spark SQL (DataFrames) | [Sección 6](#6-spark-sql-con-dataframes-punto-5a-a-5d) | `03_SparkSQL_Consultas.scala` |
| 5e–5g. Vistas temporales y Excel | [Sección 7](#7-vistas-temporales-y-excel-punto-5e-a-5g) | `03_SparkSQL_Consultas.scala` |
| 8. Exportación de la base (`.sql`) | [Sección 8](#8-respaldo-de-la-base-punto-8) | `pg_dump` |

## Índice

0. [Estado actual](#0-estado-actual)
1. [Teoría ligera](#1-teoría-ligera)
2. [El dataset](#2-el-dataset)
3. [Preparación (Pasos 0 a 2)](#3-preparación-pasos-0-a-2)
4. [ETL CSV → PostgreSQL (Punto 4)](#4-etl-csv--postgresql-punto-4)
5. [MapReduce con RDDs (Punto 3)](#5-mapreduce-con-rdds-punto-3)
6. [Spark SQL con DataFrames (Punto 5a a 5d)](#6-spark-sql-con-dataframes-punto-5a-a-5d)
7. [Vistas temporales y Excel (Punto 5e a 5g)](#7-vistas-temporales-y-excel-punto-5e-a-5g)
8. [Respaldo de la base (Punto 8)](#8-respaldo-de-la-base-punto-8)
9. [Observaciones sobre los resultados](#9-observaciones-sobre-los-resultados)
10. [Correcciones aplicadas al proyecto](#10-correcciones-aplicadas-al-proyecto)
11. [Notas y problemas comunes](#11-notas-y-problemas-comunes)

---

## 0. Estado actual

| Componente | Estado |
|---|---|
| Java 8 (JDK 1.8) | ✅ Instalado |
| Apache Spark 3.3.2 (`C:\spark`), Scala 2.12.15 | ✅ Instalado |
| Hadoop `winutils` (`HADOOP_HOME=C:\Hadoop3`) | ✅ Configurado |
| Driver JDBC `postgresql-42.7.6.jar` en `C:\spark\jars\` | ✅ Copiado |
| PostgreSQL 15.20 (servicio `postgresql-x64-15`) | ✅ Instalado y corriendo |
| Contraseña de PostgreSQL en los scripts `.scala` | ✅ Hecho (Paso 1) |
| Base `bd_trata_personas` y tablas | ✅ Hecho (Paso 2) |
| ETL, MapReduce y Spark SQL | ✅ Ejecutados (Paso 3) |
| Respaldo con `pg_dump` | ✅ `backup_trata_personas_local.sql` |
| Re-ejecutar 02 y 03 para ver las correcciones 3 y 4 | ⏳ Pendiente (ver [sección 10](#10-correcciones-aplicadas-al-proyecto)) |
| Guardar las salidas de 02 y 03 en archivos `.txt` (Punto 8, obligatorio) | ⏳ Pendiente (ver [sección 11](#11-notas-y-problemas-comunes)) |

---

## 1. Teoría ligera

**Apache Spark.** Es un motor de procesamiento distribuido que reparte los datos en *particiones* y las procesa en paralelo, ya sea en varios núcleos (`local[*]`) o en un clúster. Es *perezoso* (lazy): las **transformaciones** (`map`, `filter`, `join`…) solo arman un plan, y el cálculo se ejecuta recién cuando llega una **acción** (`count`, `collect`, `show`, `write`). Las barras `[Stage N: ===>]` que aparecen en consola son esas etapas ejecutándose.

**RDD y MapReduce.** Un RDD (*Resilient Distributed Dataset*) es una colección distribuida de bajo nivel. El patrón MapReduce tiene dos fases:
- **Map:** transforma cada elemento en un par `(clave, valor)`. Ejemplo: `(departamento, denuncias)`.
- **Reduce:** combina todos los valores que tienen la misma clave con una función asociativa. Ejemplo: `reduceByKey(_ + _)` suma por departamento.

Encadenar varios map → reduce, donde la salida de uno es la entrada del siguiente, es lo que el laboratorio llama *triple MapReduce*.

**Spark SQL y DataFrames.** Un DataFrame es un RDD con esquema, es decir, columnas con nombre y tipo. Se puede consultar de dos formas:
1. Con la **API de Scala**: `.filter()`, `.groupBy()`, `.agg()`, `.join()`, usando funciones de `org.apache.spark.sql.functions._`.
2. Con **SQL puro**, registrando el DataFrame como **vista temporal** (`createOrReplaceTempView`) y consultándolo con `spark.sql("SELECT …")`. La vista existe solo mientras dura la sesión de Spark.

En los dos casos, el optimizador *Catalyst* genera el mismo plan de ejecución.

**Tipos de JOIN.**

| JOIN | Devuelve |
|---|---|
| `INNER` | Solo las filas que coinciden en ambas tablas |
| `LEFT OUTER` | Todas las de la izquierda; si no hay coincidencia a la derecha, rellena con `NULL` |
| `RIGHT OUTER` | Todas las de la derecha; si no hay coincidencia a la izquierda, rellena con `NULL` |
| `FULL OUTER` | Todas las de ambas tablas, coincidan o no |

**ETL.** Es el proceso de llevar datos de una fuente a una base analítica:
- **E**xtract: leer el CSV.
- **T**ransform: limpiar, normalizar y quitar duplicados.
- **L**oad: insertar en PostgreSQL.

**Modelo estrella.** Es un diseño de base de datos para análisis con dos tipos de tablas:
- Una **tabla de hechos**, con los valores numéricos (aquí, `valor` = número de denuncias).
- Varias **dimensiones**, con el contexto de cada hecho: cuándo, dónde, qué comisaría y qué tipo de delito.

Los hechos apuntan a las dimensiones mediante **claves foráneas**. Así se evita repetir textos largos en cada una de las 66 674 filas.

**JDBC.** Es la interfaz estándar de Java para conectarse a bases de datos. Spark lo usa con `spark.read.jdbc(...)` y `df.write.jdbc(...)` para leer y escribir en PostgreSQL a través del driver `postgresql-42.7.6.jar`.

---

## 2. El dataset

**Fuente:** Policía Nacional del Perú (PNP), *"Denuncias por el delito de trata de personas (2017–2025)"*, publicado en la Plataforma Nacional de Datos Abiertos. Archivo: `trata_personas.csv`, 77 486 filas, codificado en ISO-8859-1.

| # | Columna del CSV | Nombre en el ETL | Descripción |
|---|---|---|---|
| 0 | `AÑO` | `anio` | Año de la denuncia (2017–2025) |
| 1 | `MES` | `mes` | Mes (1–12) |
| 2 | `CCDD` | `ccdd` | Código del departamento |
| 3 | `lugar` | `departamento` | Departamento |
| 4 | `PROVINCIA` | `provincia` | Provincia (puede venir vacía) |
| 5 | `DISTRITO` | `distrito` | Distrito (puede venir vacío; hasta 174 caracteres) |
| 6 | `COMISARÍA` | `nombre_comisaria` | Dependencia policial (vacía desde 2023) |
| 7 | `categoría` | `categoria` | Dimensión que se describe (ver la tabla de abajo) |
| 8 | `Denuncias por comisión` | `codigo_comision` | Código con prefijo, por ejemplo `F1_EXPLOTACION SEXUAL` |
| 9 | `Valor` | `valor` | Número de denuncias o víctimas |

**Regla clave de los datos:** cada denuncia se desglosa en varias filas, **una por categoría**: finalidad, medio empleado, captación, etc. El prefijo del código indica la categoría:

| Prefijo | Categoría | Códigos |
|---|---|---|
| `F1_` | Finalidad del tipo de delito | 7 |
| `F2_` | Explotación | 19 |
| `C_` | Captación | 6 |
| `M_` | Medio empleado por el tratante | 8 |
| `P3_` | Instrucción de la víctima | 4 |
| `P4_` | Vínculo con el tratante | 5 |
| `P5_` | Persona que denuncia | 4 |
| `T_` | Tipo de reclutamiento | 2 |
| `D_` | Destino del hecho | 7 |
| `EF_` / `EM_` | Grupo de edad, femenino / masculino | 6 / 6 |

El CSV también trae filas resumen (`_TOTAL`, `_SUB TOTAL`), que el ETL elimina para no contar dos veces.

---

## 3. Preparación (Pasos 0 a 2)

### Paso 0: Verificar `psql`

```powershell
psql --version
```

Salida: `psql (PostgreSQL) 15.20`. Si no se reconoce, recarga el PATH:

```powershell
$env:Path = [Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [Environment]::GetEnvironmentVariable("Path","User")
```

### Paso 1: Contraseña de PostgreSQL en los scripts

Es la contraseña del usuario `postgres` que se definió al instalar PostgreSQL. Va en `01_ETL_Postgres.scala` (línea 16) y en `03_SparkSQL_Consultas.scala` (línea 20):

```scala
dbProps.setProperty("password", "TU_CLAVE_POSTGRES")
```

### Paso 2: Crear la base de datos y las tablas

```powershell
psql -U postgres -c "CREATE DATABASE bd_trata_personas;"
psql -U postgres -d bd_trata_personas -f 01_crear_tablas.sql
```

Contenido de `01_crear_tablas.sql`, con los tipos de columna ya corregidos (ver [Corrección 2](#2-tamaño-de-columnas-en-01_crear_tablassql)):

```sql
-- Dimensión Tiempo: un registro por (año, mes)
CREATE TABLE dim_tiempo (
    id_tiempo SERIAL PRIMARY KEY,
    anio INT NOT NULL,
    mes INT NOT NULL,
    nombre_mes VARCHAR(20) NOT NULL,
    trimestre VARCHAR(10) NOT NULL,
    CONSTRAINT uq_tiempo UNIQUE (anio, mes)
);

-- Dimensión Ubicación: departamento > provincia > distrito
CREATE TABLE dim_ubicacion (
    id_ubicacion SERIAL PRIMARY KEY,
    ccdd INT NOT NULL,
    departamento VARCHAR(150) NOT NULL,
    provincia VARCHAR(200) NOT NULL,
    distrito TEXT NOT NULL,
    CONSTRAINT uq_ubicacion UNIQUE (ccdd, departamento, provincia, distrito)
);

-- Dimensión Comisaría / dependencia policial
CREATE TABLE dim_comisaria (
    id_comisaria SERIAL PRIMARY KEY,
    nombre_comisaria TEXT NOT NULL UNIQUE
);

-- Dimensión Tipificación: categoría + código de comisión
CREATE TABLE dim_tipificacion (
    id_tipificacion SERIAL PRIMARY KEY,
    categoria VARCHAR(150) NOT NULL,
    codigo_comision VARCHAR(200) NOT NULL,
    descripcion_detalle TEXT NOT NULL,
    CONSTRAINT uq_tipificacion UNIQUE (categoria, codigo_comision)
);

-- Tabla de hechos: cada fila es una cantidad de denuncias en un contexto
CREATE TABLE hechos_denuncias (
    id_hecho SERIAL PRIMARY KEY,
    id_tiempo INT NOT NULL REFERENCES dim_tiempo(id_tiempo),
    id_ubicacion INT NOT NULL REFERENCES dim_ubicacion(id_ubicacion),
    id_comisaria INT NOT NULL REFERENCES dim_comisaria(id_comisaria),
    id_tipificacion INT NOT NULL REFERENCES dim_tipificacion(id_tipificacion),
    valor INT NOT NULL DEFAULT 0
);

-- Índices sobre las claves foráneas para acelerar los JOIN
CREATE INDEX idx_hechos_tiempo ON hechos_denuncias(id_tiempo);
CREATE INDEX idx_hechos_ubicacion ON hechos_denuncias(id_ubicacion);
CREATE INDEX idx_hechos_comisaria ON hechos_denuncias(id_comisaria);
CREATE INDEX idx_hechos_tipificacion ON hechos_denuncias(id_tipificacion);
```

Salida:

```
CREATE TABLE   (x5)
CREATE INDEX   (x4)
```

**Diagrama del modelo estrella:**

```
                    ┌──────────────┐
                    │  dim_tiempo  │
                    │ id_tiempo PK │
                    └──────┬───────┘
                           │
┌────────────────┐  ┌──────┴───────────┐  ┌──────────────────┐
│ dim_ubicacion  ├──┤ hechos_denuncias ├──┤ dim_tipificacion │
│ id_ubicacion PK│  │ id_hecho PK      │  │ id_tipificacion PK│
└────────────────┘  │ id_tiempo FK     │  └──────────────────┘
                    │ id_ubicacion FK  │
                    │ id_comisaria FK  │
                    │ id_tipificacion FK
                    │ valor            │
                    └──────┬───────────┘
                           │
                    ┌──────┴────────┐
                    │ dim_comisaria │
                    │id_comisaria PK│
                    └───────────────┘
```

Mismo modelo en notación entidad-relación (cada hecho pertenece a una fila de cada dimensión):

```mermaid
erDiagram
  dim_tiempo ||--o{ hechos_denuncias : "id_tiempo"
  dim_ubicacion ||--o{ hechos_denuncias : "id_ubicacion"
  dim_comisaria ||--o{ hechos_denuncias : "id_comisaria"
  dim_tipificacion ||--o{ hechos_denuncias : "id_tipificacion"

  dim_tiempo {
    int id_tiempo PK
    int anio
    int mes
    varchar nombre_mes
    varchar trimestre
  }
  dim_ubicacion {
    int id_ubicacion PK
    int ccdd
    varchar departamento
    varchar provincia
    text distrito
  }
  dim_comisaria {
    int id_comisaria PK
    text nombre_comisaria
  }
  dim_tipificacion {
    int id_tipificacion PK
    varchar categoria
    varchar codigo_comision
    text descripcion_detalle
  }
  hechos_denuncias {
    int id_hecho PK
    int id_tiempo FK
    int id_ubicacion FK
    int id_comisaria FK
    int id_tipificacion FK
    int valor
  }
```

> **Alternativa sin ETL:** restaurar un respaldo sobre una base vacía, **sin** ejecutar `01_crear_tablas.sql`:
> `psql -U postgres -d bd_trata_personas -f backup_trata_personas_local.sql`

---

## 4. ETL CSV → PostgreSQL (Punto 4)

### Cómo se ejecuta

```powershell
cd C:\proyecto_bigdata                  # entra a la carpeta del proyecto (donde están los .scala y el CSV)
spark-shell --packages com.crealytics:spark-excel_2.12:3.3.1_0.18.7   # abre la consola interactiva de Spark (scala>) y carga el conector de Excel
```

Cuando aparezca `scala>`, escribe **un comando por línea**, pulsa Enter y espera a que vuelva `scala>`:

**Paso 1: cargar el script.** Compila el archivo y define el objeto `ETL_TrataPersonas`. Todavía no procesa datos.

```scala
:load 01_ETL_Postgres.scala
```

Salida esperada: `defined object ETL_TrataPersonas`

**Paso 2: ejecutar el ETL.** Lee el CSV, limpia los datos y carga las 4 dimensiones y la tabla de hechos en PostgreSQL. `Array()` significa "sin argumentos".

```scala
ETL_TrataPersonas.main(Array())
```

Salida esperada: `>>> EXITO! Registros insertados…`

`:load` solo compila y define el objeto; `.main(Array())` es lo que lo ejecuta.

### Flujo del ETL

```mermaid
flowchart TD
  A["trata_personas.csv<br/>77 486 filas · ISO-8859-1"] --> B["E · Extract<br/>spark.read.csv<br/>(header, inferSchema, encoding)"]
  B --> C["T · Transform<br/>renombrar columnas por posición<br/>quitar filas TOTAL → 66 674 filas<br/>normalizar textos (CUZCO → CUSCO) · nulos → 0"]
  C --> D["L · Load de dimensiones<br/>distinct() → dim_tiempo, dim_ubicacion,<br/>dim_comisaria, dim_tipificacion"]
  D --> E[("PostgreSQL<br/>bd_trata_personas")]
  E --> F["Releer las dimensiones<br/>para obtener los ID (SERIAL)"]
  C --> G["JOIN del CSV limpio<br/>con las 4 dimensiones"]
  F --> G
  G --> H["L · Load de hechos<br/>hechos_denuncias (66 674 filas)"]
  H --> E
```

### Qué hace el script, paso a paso

**E: Extract.** Lee el CSV respetando su codificación:

```scala
val rawDF = spark.read
  .option("header", "true")
  .option("inferSchema", "true")
  .option("encoding", "ISO-8859-1")
  .csv("C:/proyecto_bigdata/trata_personas.csv")
```

**T: Transform.** Renombra las columnas por posición, porque los nombres originales tienen tildes y Ñ. Luego quita las filas resumen y normaliza los textos:

```scala
val cleanDF = renamedDF
  .filter(!upper(col("codigo_comision")).contains("TOTAL"))           // quita _TOTAL y _SUB TOTAL
  .withColumn("departamento", trim(upper(col("departamento"))))
  .withColumn("provincia", coalesce(trim(upper(col("provincia"))), lit("NO ESPECIFICADO")))
  .withColumn("distrito", when(trim(upper(col("distrito"))) === "CUZCO", lit("CUSCO"))
                            .otherwise(coalesce(trim(upper(col("distrito"))), lit("NO ESPECIFICADO"))))
  .withColumn("nombre_comisaria",
      regexp_replace(coalesce(trim(upper(col("nombre_comisaria"))), lit("NO ESPECIFICADO")), "\\s+", " "))
  .withColumn("valor", coalesce(col("valor_raw").cast("int"), lit(0)))  // nulos → 0
```

**L: Load.** Primero carga las dimensiones, usando `distinct()` para que cada valor aparezca una sola vez. Después las vuelve a leer desde PostgreSQL para obtener los ID que generó `SERIAL`. Por último, une el CSV limpio con esas dimensiones para armar la tabla de hechos:

```scala
dimUbicacionDF.write.mode(SaveMode.Append).jdbc(jdbcUrl, "dim_ubicacion", dbProps)
// ... lo mismo para dim_tiempo, dim_comisaria y dim_tipificacion

val hechosDF = cleanDF
  .join(pgTiempo, Seq("anio", "mes"))
  .join(pgUbicacion, Seq("ccdd", "departamento", "provincia", "distrito"))
  .join(pgComisaria, Seq("nombre_comisaria"))
  .join(pgTipificacion, Seq("categoria", "codigo_comision"))
  .select("id_tiempo", "id_ubicacion", "id_comisaria", "id_tipificacion", "valor")
hechosDF.write.mode(SaveMode.Append).jdbc(jdbcUrl, "hechos_denuncias", dbProps)
```

### Salida obtenida

```
scala> :load 01_ETL_Postgres.scala
Loading 01_ETL_Postgres.scala...
import org.apache.spark.sql.{SparkSession, SaveMode}
import org.apache.spark.sql.functions._
import java.util.Properties
defined object ETL_TrataPersonas

scala> ETL_TrataPersonas.main(Array())
>>> Registros crudos leidos: 77486
>>> Registros limpios (sin TOTALES): 66674
>>> EXITO! Registros insertados en hechos_denuncias: 66674
```

De las 77 486 filas, 10 812 eran filas resumen y se eliminaron. Las 66 674 filas restantes entraron todas a la tabla de hechos.

### Verificación en PostgreSQL

Abrir la base con `psql -U postgres -d bd_trata_personas` y ejecutar:

```sql
SELECT 'dim_tiempo' AS tabla, count(*) AS filas FROM dim_tiempo
UNION ALL SELECT 'dim_ubicacion', count(*) FROM dim_ubicacion
UNION ALL SELECT 'dim_comisaria', count(*) FROM dim_comisaria
UNION ALL SELECT 'dim_tipificacion', count(*) FROM dim_tipificacion
UNION ALL SELECT 'hechos_denuncias', count(*) FROM hechos_denuncias;
```

```
      tabla       | filas
------------------+-------
 dim_tiempo       |    97
 dim_ubicacion    |   317
 dim_comisaria    |   320
 dim_tipificacion |    74
 hechos_denuncias | 66674
```

`dim_tiempo` tiene 97 combinaciones distintas de año y mes (2017 a 2025).

```sql
SELECT * FROM dim_tiempo ORDER BY id_tiempo LIMIT 5;
```

```
 id_tiempo | anio | mes | nombre_mes | trimestre
-----------+------+-----+------------+-----------
         1 | 2017 |   1 | Enero      | T1
         2 | 2017 |   2 | Febrero    | T1
         3 | 2017 |   3 | Marzo      | T1
         4 | 2017 |   4 | Abril      | T2
         5 | 2017 |   5 | Mayo       | T2
```

```sql
SELECT * FROM dim_ubicacion ORDER BY id_ubicacion LIMIT 5;
```

```
 id_ubicacion | ccdd | departamento |    provincia    |       distrito
--------------+------+--------------+-----------------+----------------------
            1 |    1 | AMAZONAS     | BAGUA           | BAGUA
            2 |    1 | AMAZONAS     | BAGUA           | IMAZA
            3 |    1 | AMAZONAS     | NO ESPECIFICADO | NO ESPECIFICADO
            4 |    1 | AMAZONAS     | UTCUBAMBA       | B GRANDE
            5 |    1 | AMAZONAS     | UTCUBAMBA       | BAGUA G. BAGUA CHICA
```

```sql
SELECT categoria, count(*) AS codigos, min(codigo_comision) AS ejemplo
FROM dim_tipificacion GROUP BY categoria ORDER BY categoria;
```

```
           categoria            | codigos |          ejemplo
--------------------------------+---------+---------------------------
 CAPTACIÓN                      |       6 | C_INTERNET
 DESTINO DEL HECHO              |       7 | D_COMISARIA
 EXPLOTACIÓN                    |      19 | F2_ACTIVIDAD AGROPECUARIA
 FEMENINO GRUPO EDAD            |       6 | EF_DE 0 A 5 AÑOS
 FINALIDAD DEL TIPO DE DELITO   |       7 | F1_EXPLOTACION LABORAL
 INSTRUCCIÓN DE LA VÍCTIMA      |       4 | P3_NO ESPECIFICA
 MASCULINO GRUPO DE EDAD        |       6 | EM_DE 0 A 5 AÑOS
 MEDIO EMPLEADO POR EL TRATANTE |       8 | M_ABUSO DE PODER
 PERSONA QUE DENUNCIA           |       4 | P5_HERMANA
 TIPO RECLUTAMIENTO             |       2 | T_INTERNACIONAL
 VÍNCULO CON EL TRATANTE        |       5 | P4_CONOCIDO
```

Tabla de hechos unida a sus 4 dimensiones:

```sql
SELECT h.id_hecho, t.anio, t.nombre_mes, u.departamento, c.nombre_comisaria, ti.codigo_comision, h.valor
FROM hechos_denuncias h
JOIN dim_tiempo t        USING (id_tiempo)
JOIN dim_ubicacion u     USING (id_ubicacion)
JOIN dim_comisaria c     USING (id_comisaria)
JOIN dim_tipificacion ti USING (id_tipificacion)
WHERE h.valor > 0
ORDER BY h.id_hecho LIMIT 5;
```

```
 id_hecho | anio | nombre_mes | departamento | nombre_comisaria |   codigo_comision    | valor
----------+------+------------+--------------+------------------+----------------------+-------
        1 | 2017 | Enero      | UCAYALI      | SAN ALEJANDRO    | T_NACIONAL           |     1
        6 | 2017 | Enero      | UCAYALI      | SAN ALEJANDRO    | P5_OTRO              |     1
       11 | 2017 | Enero      | UCAYALI      | SAN ALEJANDRO    | P4_CONOCIDO          |     1
       14 | 2017 | Enero      | UCAYALI      | SAN ALEJANDRO    | P3_PRIMARIA          |     1
       18 | 2017 | Enero      | UCAYALI      | SAN ALEJANDRO    | M_OTRO (ESPECIFICAR) |     1
```

Se ve la regla del dataset: **una misma denuncia** (Ucayali, enero de 2017, comisaría San Alejandro) aparece en varias filas, una por categoría (`T_`, `P5_`, `P4_`, `P3_`, `M_`…).

Integridad referencial y totales:

```sql
SELECT count(*) AS hechos_sin_dimension
FROM hechos_denuncias h
LEFT JOIN dim_tiempo t        USING (id_tiempo)
LEFT JOIN dim_ubicacion u     USING (id_ubicacion)
LEFT JOIN dim_comisaria c     USING (id_comisaria)
LEFT JOIN dim_tipificacion ti USING (id_tipificacion)
WHERE t.id_tiempo IS NULL OR u.id_ubicacion IS NULL
   OR c.id_comisaria IS NULL OR ti.id_tipificacion IS NULL;

SELECT sum(valor) AS total_denuncias,
       count(*) FILTER (WHERE valor > 0) AS registros_positivos,
       max(valor) AS maximo
FROM hechos_denuncias;
```

```
 hechos_sin_dimension
----------------------
                    0

 total_denuncias | registros_positivos | maximo
-----------------+---------------------+--------
           49387 |               11865 |    249
```

Ningún hecho quedó sin su dimensión. De las 66 674 filas, 11 865 tienen al menos una denuncia; el resto tiene `valor = 0`.

---

## 5. MapReduce con RDDs (Punto 3)

### Fundamento teórico (Semana 9: *Spark MapReduce* y *RDD v02*)

**Por qué existe Spark.** MapReduce (Hadoop) funciona bien para un cálculo de **una sola pasada**, pero cada job lee sus datos del disco y vuelve a escribir el resultado en él, y además los datos se replican (normalmente 3 veces). Eso lo vuelve lento para algoritmos iterativos (aprendizaje automático, grafos como PageRank) y para consultas interactivas, y es difícil componer varios jobs encadenados. Spark mantiene los datos intermedios **en memoria** (según las diapositivas, hasta 100× más rápido en memoria y 2–10× en disco) y permite expresar el flujo completo como una cadena de operaciones.

**RDD (*Resilient Distributed Dataset*).** Es la abstracción central de Spark: una colección de elementos **particionada** y distribuida en los nodos del clúster, sobre la que se opera en paralelo.
- **Resiliente:** si un nodo falla, las particiones perdidas se recalculan.
- **Distribuido:** sus particiones viven en varios nodos.
- **Inmutable (solo lectura):** una transformación no modifica el RDD, genera uno nuevo.
- **Evaluación perezosa:** no se calcula nada hasta que se ejecuta una acción.
- **Cacheable y tipado:** puede persistirse en memoria o disco, y sus elementos tienen tipo (por ejemplo, `RDD[(String, Int)]`).

**Tolerancia a fallos por linaje (*lineage*).** Los RDD ofrecen transformaciones *coarse-grained* (la misma operación aplicada a muchos elementos a la vez), no actualizaciones *fine-grained* de celdas individuales. Por eso, en lugar de replicar los datos, Spark solo **registra las transformaciones** que produjeron cada RDD (el linaje). Si se pierde una partición, se reconstruye aplicando de nuevo esas transformaciones sobre los datos estables, sin rehacer todo el programa y en paralelo en distintos nodos.

**Transformaciones y acciones.**

| | Qué hace | Ejemplos |
|---|---|---|
| **Transformación** | Devuelve un RDD nuevo. No ejecuta nada, solo amplía el plan | `map`, `filter`, `flatMap`, `reduceByKey`, `groupByKey`, `join`, `sortBy` |
| **Acción** | Dispara el cálculo y devuelve un valor al *driver* o escribe a un almacenamiento | `reduce`, `collect`, `count`, `take`, `saveAsTextFile` |

**Dependencias, DAG y etapas.** Al ejecutar una acción, Spark examina el grafo de linaje y arma un **DAG** (grafo acíclico dirigido) de operaciones, que divide en **etapas** (*stages*); cada etapa se ejecuta como una **tarea por partición**.
- **Dependencia estrecha (*narrow*):** cada partición del RDD padre la usa como máximo una partición del hijo (`map`, `filter`). Se encadena dentro de la misma etapa, sin mover datos entre nodos.
- **Dependencia amplia (*wide*):** varias particiones hijas dependen de una misma partición padre (`reduceByKey`, `groupByKey`, `join`, `sortBy`). Exige un ***shuffle***: reorganizar los datos por clave a través de la red. **Los límites de etapa son los shuffles.**

Esto explica las barras `[Stage N: ===>]` de la consola: cada `reduceByKey` o `sortBy` de este punto abre una etapa nueva.

**Por qué `reduceByKey` y no `groupByKey`.** `reduceByKey` hace una **agregación parcial dentro de cada partición** antes del shuffle (equivale al *combiner* de MapReduce), así que viaja una sola tupla por clave y partición. `groupByKey` mueve todos los valores y recién después se agrupan. Por eso la función de reducción debe ser **asociativa y conmutativa**: los resultados parciales se combinan en cualquier orden.

**Persistencia.** `persist()` y `cache()` son perezosos: solo marcan el RDD, y el contenido se guarda al ejecutarse la primera acción. `cache()` equivale a `persist(MEMORY_ONLY)` (nivel por defecto: si no cabe, las particiones sobrantes se recalculan al necesitarlas); `MEMORY_AND_DISK` derrama a disco lo que no cabe. Sin persistir, cada acción vuelve a leer y a calcular desde el origen.

**Cómo se aplica en este punto.**
- **3a:** un único `reduceByKey` sobre pares `(depto, (max, min))`, con una función asociativa que compara los dos extremos a la vez.
- **3b:** `reduce` (acción) calcula en una sola pasada conteo, suma, suma de cuadrados, máximo y mínimo. La varianza sale de `Var = E[x²] − (E[x])²`, que es la **varianza poblacional** (divide entre *n*). La mediana requiere `sortBy` (shuffle global) y `zipWithIndex` para ubicar la posición central.
- **3c (triple MapReduce):** cada `reduceByKey` o `join` es una dependencia amplia, es decir, un shuffle y una etapa nueva. La salida de cada fase alimenta a la siguiente.

### Cómo se ejecuta

Esta sección se puede seguir **sola**. Solo necesita `C:\proyecto_bigdata\trata_personas.csv` y Spark; **no usa PostgreSQL**.

Abre `spark-shell` (el mismo comando de la [sección 4](#4-etl-csv--postgresql-punto-4), para poder reutilizar la sesión en las secciones 6 y 7):

```powershell
cd C:\proyecto_bigdata                  # entra a la carpeta del proyecto
spark-shell --packages com.crealytics:spark-excel_2.12:3.3.1_0.18.7   # abre la consola de Spark (scala>); el paquete no se usa aquí, pero así la misma sesión sirve para las secciones 6 y 7
```

Cuando aparezca `scala>`, escribe **un comando por línea**, pulsa Enter y espera a que vuelva `scala>`:

**Paso 1: cargar el script.** Compila el archivo y define el objeto `MapReduce_TrataPersonas`. Todavía no procesa datos.

```scala
:load 02_MapReduce_RDD.scala
```

Salida esperada: `defined object MapReduce_TrataPersonas`

**Paso 2: ejecutar el programa.** Lee el CSV como RDD y corre los MapReduce de 3a, 3b y 3c. `Array()` significa "sin argumentos".

```scala
MapReduce_TrataPersonas.main(Array())
```

Salida esperada: los resultados de 3a, 3b, 3c-1, 3c-2 y 3c-3.

> Si ya tienes `spark-shell` abierto desde la sección 4, ejecuta solo los comandos de la tabla.

Este script **no usa PostgreSQL**: lee el CSV como texto y lo convierte a un RDD de tuplas `(anio, mes, depto, comisaria, categoria, comision, valor)`, sin las filas `TOTAL`.

> En la consola de Windows las tildes y la Ñ aparecen como `?`, por ejemplo `HU?NUCO`. Aquí se escriben correctamente; los datos están bien.

### 3a: Mayor y menor valor por departamento

**Pregunta:** ¿Cuál es el valor individual más alto y el más bajo de cada departamento?

```scala
datosRDD
  .map { case (_, _, depto, _, _, _, valor) => (depto, (valor, valor)) }   // MAP: (depto, (max, min))
  .reduceByKey { case ((max1, min1), (max2, min2)) =>                        // REDUCE
    (math.max(max1, max2), math.min(min1, min2)) }
  .sortBy(_._2._1, ascending = false)
```

El *map* emite el mismo valor dos veces, como candidato a máximo y a mínimo. El *reduce* compara los pares y se queda con el mayor y el menor de cada departamento.

```
Departamento: LIMA                      | Mayor registro:  249 | Menor registro:    0
Departamento: CALLAO                    | Mayor registro:   55 | Menor registro:    0
Departamento: PUNO                      | Mayor registro:   36 | Menor registro:    0
Departamento: HUÁNUCO                   | Mayor registro:   31 | Menor registro:    0
Departamento: CUSCO                     | Mayor registro:   23 | Menor registro:    0
Departamento: LAMBAYEQUE                | Mayor registro:   22 | Menor registro:    0
Departamento: AYACUCHO                  | Mayor registro:   22 | Menor registro:    0
Departamento: MADRE DE DIOS             | Mayor registro:   22 | Menor registro:    0
Departamento: CAJAMARCA                 | Mayor registro:   21 | Menor registro:    0
Departamento: SAN MARTÍN                | Mayor registro:   20 | Menor registro:    0
Departamento: AREQUIPA                  | Mayor registro:   18 | Menor registro:    0
Departamento: TUMBES                    | Mayor registro:   15 | Menor registro:    0
Departamento: TACNA                     | Mayor registro:   15 | Menor registro:    0
Departamento: APURÍMAC                  | Mayor registro:    9 | Menor registro:    0
Departamento: ICA                       | Mayor registro:    9 | Menor registro:    0
Departamento: PIURA                     | Mayor registro:    8 | Menor registro:    0
Departamento: JUNÍN                     | Mayor registro:    7 | Menor registro:    0
Departamento: PASCO                     | Mayor registro:    7 | Menor registro:    0
Departamento: LORETO                    | Mayor registro:    7 | Menor registro:    0
Departamento: ÁNCASH                    | Mayor registro:    6 | Menor registro:    0
Departamento: LA LIBERTAD               | Mayor registro:    6 | Menor registro:    0
Departamento: UCAYALI                   | Mayor registro:    5 | Menor registro:    0
Departamento: AMAZONAS                  | Mayor registro:    3 | Menor registro:    0
Departamento: HUANCAVELICA              | Mayor registro:    3 | Menor registro:    0
Departamento: MOQUEGUA                  | Mayor registro:    1 | Menor registro:    0
```

**Interpretación:** Lima tiene el valor individual más alto del país: 249 denuncias en una sola fila, muy por encima de Callao (55). El mínimo es 0 en todos los departamentos porque el dataset incluye las combinaciones sin denuncias.

### 3b: Estadísticos descriptivos

**Pregunta:** ¿Cuáles son el promedio, la mediana, la desviación estándar, el máximo y el mínimo de las denuncias positivas (> 0)?

```scala
// MapReduce 1: una sola pasada para conteo, suma, suma de cuadrados, máximo y mínimo
val (n, suma, sumaCuad, mayor, menor) = valoresPositivosRDD
  .map(v => (1L, v, v * v, v, v))
  .reduce { case ((c1, s1, sq1, max1, min1), (c2, s2, sq2, max2, min2)) =>
    (c1 + c2, s1 + s2, sq1 + sq2, math.max(max1, max2), math.min(min1, min2)) }

val promedio   = suma / n
val desviacion = math.sqrt(sumaCuad / n - promedio * promedio)   // Var = E[x²] − (E[x])²

// MapReduce 2: ordenar, numerar e ir a la posición central para la mediana
val ordenados = valoresPositivosRDD.sortBy(v => v).zipWithIndex().map { case (v, i) => (i, v) }
```

```
Total registros positivos (N) : 11865
Promedio (Media aritmetica)   : 4,1624
Mediana (Valor central)       : 2,0000
Desviacion Estandar           : 9,4671
Valor Mayor                   : 249,00
Valor Menor                   : 1,00
```

**Interpretación:** la media (4,16) duplica a la mediana (2), y la desviación (9,47) es más del doble de la media. La distribución está muy **sesgada a la derecha**: la mayoría de las filas tienen 1 o 2 denuncias, y unos pocos valores muy altos (hasta 249) suben el promedio. En datos así, la mediana representa mejor el caso típico.

### 3c-1: Participación porcentual por departamento (triple MapReduce)

**Pregunta:** ¿Qué porcentaje de las denuncias del país corresponde a cada departamento?

```scala
// MR1: total por departamento
val totalPorDepto = datosRDD.map { case (_, _, d, _, _, _, v) => (d, v.toDouble) }.reduceByKey(_ + _)
// MR2: gran total nacional
val granTotal = totalPorDepto.map(_._2).reduce(_ + _)
// MR3: porcentaje decimal de cada departamento
totalPorDepto.map { case (d, s) => (d, (s, s / granTotal * 100.0)) }
             .reduceByKey { case ((s1, p1), (s2, p2)) => (s1 + s2, p1 + p2) }
```

```
Depto: LIMA                      | Total: 25717 | Participacion:  52,07%
Depto: LAMBAYEQUE                | Total:  2451 | Participacion:   4,96%
Depto: CUSCO                     | Total:  2050 | Participacion:   4,15%
Depto: AREQUIPA                  | Total:  1986 | Participacion:   4,02%
Depto: HUÁNUCO                   | Total:  1680 | Participacion:   3,40%
Depto: MADRE DE DIOS             | Total:  1618 | Participacion:   3,28%
Depto: SAN MARTÍN                | Total:  1483 | Participacion:   3,00%
Depto: PUNO                      | Total:  1431 | Participacion:   2,90%
Depto: AYACUCHO                  | Total:  1417 | Participacion:   2,87%
Depto: LORETO                    | Total:  1294 | Participacion:   2,62%
Depto: CALLAO                    | Total:  1242 | Participacion:   2,51%
Depto: CAJAMARCA                 | Total:  1151 | Participacion:   2,33%
Depto: JUNÍN                     | Total:  1061 | Participacion:   2,15%
Depto: TACNA                     | Total:  1020 | Participacion:   2,07%
Depto: PIURA                     | Total:   691 | Participacion:   1,40%
Depto: TUMBES                    | Total:   618 | Participacion:   1,25%
Depto: LA LIBERTAD               | Total:   567 | Participacion:   1,15%
Depto: UCAYALI                   | Total:   357 | Participacion:   0,72%
Depto: PASCO                     | Total:   336 | Participacion:   0,68%
Depto: ICA                       | Total:   327 | Participacion:   0,66%
Depto: ÁNCASH                    | Total:   293 | Participacion:   0,59%
Depto: APURÍMAC                  | Total:   248 | Participacion:   0,50%
Depto: AMAZONAS                  | Total:   172 | Participacion:   0,35%
Depto: MOQUEGUA                  | Total:    91 | Participacion:   0,18%
Depto: HUANCAVELICA              | Total:    86 | Participacion:   0,17%
```

**Interpretación:** Lima concentra **más de la mitad** de las denuncias (52,07 %). Ningún otro departamento llega al 5 %. Entre los siguientes aparecen zonas mineras o de frontera, como Madre de Dios (3,28 %) y Puno (2,90 %).

### 3c-2: Promedio de denuncias por comisaría y año (triple MapReduce)

**Pregunta:** ¿Cuántas denuncias atiende en promedio cada comisaría activa por año?

```scala
// MR1: denuncias por (año, comisaría). Ver Corrección 3: se excluye NO ESPECIFICADO
val porAnioCom = datosRDD
  .filter { case (_, _, _, com, _, _, v) => v > 0 && com != "NO ESPECIFICADO" }
  .map { case (anio, _, _, com, _, _, v) => ((anio, com), v.toDouble) }
  .reduceByKey(_ + _)
// MR2: (año → (suma, nº de comisarías))
val resumen = porAnioCom.map { case ((anio, _), s) => (anio, (s, 1)) }
  .reduceByKey { case ((s1, c1), (s2, c2)) => (s1 + s2, c1 + c2) }
// MR3: promedio decimal por año
resumen.map { case (anio, (t, n)) => (anio, t / n) }.reduceByKey((a, _) => a).sortByKey()
```

Salida de la ejecución del 18/11, **antes de la corrección**:

```
Anio: 2017 | Promedio denuncias por comisaria/dependencia: 81,436
Anio: 2018 | Promedio denuncias por comisaria/dependencia: 104,239
Anio: 2019 | Promedio denuncias por comisaria/dependencia: 78,419
Anio: 2020 | Promedio denuncias por comisaria/dependencia: 74,347
Anio: 2021 | Promedio denuncias por comisaria/dependencia: 107,000
Anio: 2022 | Promedio denuncias por comisaria/dependencia: 97,914
Anio: 2023 | Promedio denuncias por comisaria/dependencia: 5247,000   ← distorsionado
Anio: 2024 | Promedio denuncias por comisaria/dependencia: 6690,000   ← distorsionado
Anio: 2025 | Promedio denuncias por comisaria/dependencia: 4580,000   ← distorsionado
```

Valores esperados **con la corrección**, calculados con la consulta SQL equivalente sobre la base. Los años 2018, 2019, 2020 y 2022 coinciden exactamente con la salida anterior, lo que confirma que el cálculo es equivalente:

```sql
SELECT t.anio, count(DISTINCT c.nombre_comisaria) AS comisarias, sum(h.valor) AS denuncias,
       round(sum(h.valor)::numeric / count(DISTINCT c.nombre_comisaria), 3) AS promedio
FROM hechos_denuncias h
JOIN dim_tiempo t USING (id_tiempo)
JOIN dim_comisaria c USING (id_comisaria)
WHERE h.valor > 0 AND c.nombre_comisaria <> 'NO ESPECIFICADO'
GROUP BY t.anio ORDER BY t.anio;
```

```
 anio | comisarias | denuncias | promedio
------+------------+-----------+----------
 2017 |         75 |      6311 |   84.147
 2018 |         67 |      6984 |  104.239
 2019 |         62 |      4862 |   78.419
 2020 |         49 |      3643 |   74.347
 2021 |         49 |      4960 |  101.224
 2022 |         58 |      5679 |   97.914
```

**Interpretación:** entre 2017 y 2022, cada comisaría registró en promedio entre 74 y 104 denuncias por año. El punto más bajo es 2020 (74,3), con menos comisarías activas (49). Desde 2023 el dataset no informa la comisaría, así que esos años no se pueden calcular (ver [Observación 2](#9-observaciones-sobre-los-resultados)).

> ⏳ Falta volver a ejecutar el script 02 para confirmar estos valores con MapReduce.

### 3c-3: Peso porcentual de cada finalidad de explotación (triple MapReduce)

**Pregunta:** ¿Qué porcentaje representa cada finalidad (`F1_`) sobre el total de finalidades?

```scala
// MR1: total por finalidad, con clave compuesta (grupo, finalidad)
val totalPorFin = finesRDD.map { case (..., comision, v) => (("FINALIDAD", comision), v.toDouble) }.reduceByKey(_ + _)
// MR2: total del grupo
val totalGrupo = totalPorFin.map { case ((g, _), s) => (g, s) }.reduceByKey(_ + _)
// MR3: join distribuido para calcular el porcentaje
totalPorFin.map { case ((g, c), s) => (g, (c, s)) }.join(totalGrupo)
           .map { case (_, ((c, s), t)) => (c, (s, s / t * 100.0)) }
```

```
Finalidad: F1_EXPLOTACION SEXUAL                  | Casos:  2859 | Peso:  54,81%
Finalidad: F1_EXPLOTACION LABORAL                 | Casos:  1099 | Peso:  21,07%
Finalidad: F1_NO IDENTIFICADO                     | Casos:  1005 | Peso:  19,27%
Finalidad: F1_TRABAJOS Y SERVICIOS FORZADOS       | Casos:   112 | Peso:   2,15%
Finalidad: F1_MENDICIDAD                          | Casos:   100 | Peso:   1,92%
Finalidad: F1_VENTA DE NIÑOS                      | Casos:    36 | Peso:   0,69%
Finalidad: F1_TRAFICO DE ORGANOS TEJIDO HUMANO    | Casos:     5 | Peso:   0,10%
```

**Interpretación:** la **explotación sexual** es la finalidad principal (54,81 %), seguida de la laboral (21,07 %). Casi 1 de cada 5 casos (19,27 %) no tiene finalidad identificada, lo que muestra un vacío en los datos. El total, 5 216 casos, coincide con el de las demás categorías completas (ver 5d-4).

---

## 6. Spark SQL con DataFrames (Punto 5a a 5d)

### Fundamento teórico (Semana 9: *Spark SQL y DataFrames*)

La teoría se presenta en cinco partes. La fuente de cada una es el PDF `09 SparkSqlDataframees.pdf` de la carpeta `semana_9` (los números de página son los del PDF, no el número impreso en la esquina de la diapositiva).

**1. El problema de RDD** *(PDF p. 9, "Mejora del arte existente", y p. 15)*

Un RDD es una colección de objetos de la JVM dividida en particiones. Se opera sobre él con transformaciones (`filter`, `map`, `reduceByKey`), y a cada una el programador (quien escribe el programa en Scala) le pasa una función que indica qué hacer con cada elemento. Por ejemplo, `rdd.filter(x => x.valor > 0)` conserva los elementos cuyo `valor` es mayor que 0; la parte `x => x.valor > 0` es esa función, escrita en Scala y ya compilada. Spark la ejecuta sobre cada partición (una tarea por partición) y devuelve un RDD nuevo, también particionado, pero no puede ver qué hace la función por dentro ni conoce los campos y tipos de los objetos. Sin esa información no puede optimizar: reordenar filtros, descartar columnas que no se usan o elegir la estrategia de un join.

**Detalle técnico**
- **"El motor" es el motor de ejecución de Spark (Spark Core)**, el que corre las operaciones sobre RDD. No es Catalyst: Catalyst aparece como la solución.
- Las funciones que se pasan a `map`, `filter` o `reduceByKey` (por ejemplo `x => x.valor > 0` o `_ + _`) son **código Scala compilado**. Spark las serializa y las envía a los nodos. Para el motor son una **caja negra**: solo sabe programarlas y ejecutarlas partición por partición.
- Un `RDD[Persona]` es, para Spark, una colección de **objetos de la JVM**: no ve los campos de `Persona` ni sus tipos (sin esquema).
- **Lo opaco son las funciones y la estructura interna de los objetos, no el RDD.** El RDD son datos repartidos en particiones más su linaje (sección 5).
- Por eso el motor no puede **reordenar filtros**, **descartar columnas** que no se usan ni **elegir cómo ejecutar un join**.

**2. DataFrame** *(PDF p. 11, "DataFrame", y p. 15, "Diferencias entre DataFrame y RDD", donde está el diagrama de `RDD[Person]` frente a `DataFrame`)*

Un DataFrame (`Dataset[Row]`) es un **plan lógico** más un **esquema**. El esquema es la lista de columnas con su nombre y su tipo; por ejemplo, el de `hechos_denuncias` incluye `valor: integer`, y Spark lo toma de PostgreSQL al leer la tabla con `spark.read.jdbc(...)`. Se consulta con la API (`filter`, `groupBy`) o con SQL (`createOrReplaceTempView` + `spark.sql`), y ambas devuelven un DataFrame. Estas operaciones no calculan: añaden nodos al plan, y solo una acción (`show`, `count`, `write`) lo ejecuta.

Diagrama de la p. 15 del PDF, redibujado. Los dos grupos de tres filas son **particiones**: en ambos casos los datos están repartidos, y lo que cambia es lo que Spark sabe de ellos.

```mermaid
flowchart LR
  subgraph RDD["RDD[Person]  ·  Spark ve objetos sin estructura"]
    direction TB
    subgraph R1["Partición 1"]
      direction TB
      a1["Person"] ~~~ a2["Person"] ~~~ a3["Person"]
    end
    subgraph R2["Partición 2"]
      direction TB
      a4["Person"] ~~~ a5["Person"] ~~~ a6["Person"]
    end
  end

  subgraph DF["DataFrame  ·  Spark ve columnas con nombre y tipo (esquema)"]
    direction TB
    h["Name | Age | Height"]
    subgraph D1["Partición 1"]
      direction TB
      b1["String | Int | Double"] ~~~ b2["String | Int | Double"] ~~~ b3["String | Int | Double"]
    end
    subgraph D2["Partición 2"]
      direction TB
      b4["String | Int | Double"] ~~~ b5["String | Int | Double"] ~~~ b6["String | Int | Double"]
    end
    h ~~~ D1
    D1 ~~~ D2
  end

  RDD ~~~ DF

  classDef opaco fill:#dbe6fb,stroke:#6b8fd6,color:#1a2b4a;
  classDef tipado fill:#fbe9d6,stroke:#d6996b,color:#4a2e1a;
  classDef cabecera fill:#f4c9bd,stroke:#c0614a,color:#4a1a10,font-weight:bold;
  class a1,a2,a3,a4,a5,a6 opaco;
  class b1,b2,b3,b4,b5,b6 tipado;
  class h cabecera;
```

**Detalle técnico**
- **Qué es un DataFrame por dentro.** No es una colección de objetos con funciones encima: es un **plan lógico** (un árbol de operadores: lectura de la fuente, `Filter`, `Project`, `Aggregate`, `Join`) más un **esquema**. En Scala, `DataFrame` es un alias de `Dataset[Row]`, y un `Row` es una fila genérica cuyos campos se leen por nombre o posición, sin definir una clase por tabla (PDF p. 11 y p. 14).
- **Por qué esto permite optimizar** (PDF p. 13: "los operadores toman objetos de expresión y construyen un AST"). Las operaciones del DataFrame no son funciones opacas sino **expresiones**: `col("valor") > 0` se guarda como un nodo "mayor que" con la columna `valor` y el literal `0`. Eso es un dato que Catalyst puede recorrer. Con él puede:
  1. **Resolver** cada nombre de columna contra el esquema y asignarle su tipo. Si la columna no existe, falla **antes** de ejecutar.
  2. **Razonar** sobre el plan: qué columnas usa cada operación y cuáles no hacen falta.
  3. **Reescribir** el árbol por reglas (reordenar filtros, descartar columnas), sin que cambie el resultado.

  Con RDD, `x => x.valor > 0` es código compilado, no un árbol. Spark puede ejecutarlo, pero no puede inspeccionarlo ni reescribirlo.
- **El esquema** es una lista de campos: nombre, tipo y si admite nulos. `df.printSchema()` lo muestra, por ejemplo `age: long (nullable = true)` (PDF p. 19). Admite tipos primitivos (booleano, entero, doble, decimal, cadena, fecha, marca de tiempo) y **tipos complejos** (estructuras, arreglos, mapas).
- **De dónde sale el esquema**, según la fuente:
  - **JDBC (script 03):** Spark lee los metadatos de la tabla en PostgreSQL y convierte cada tipo SQL a un tipo de Spark (por ejemplo `INT` → entero, `VARCHAR` → cadena). No lee los datos para saberlo.
  - **CSV (script 01, el ETL):** con `header = true` toma los nombres de la primera fila, y con `inferSchema = true` hace una **pasada extra por los datos** para deducir los tipos. Sin `inferSchema`, todas las columnas serían cadenas.
  - **JSON:** infiere nombres y tipos a partir de los datos (PDF p. 18).
  - **RDD de objetos:** los infiere de la clase por **reflexión** en Scala y Java (en Python, por muestreo de datos) (PDF p. 23).
- **Evaluación perezosa.** Es consecuencia de lo anterior: cada operación solo agrega un nodo al plan, y nada se calcula hasta una acción (`show`, `count`, `write`).
- **Almacenamiento (conocimiento general de Spark, no de las diapositivas).** Como los tipos son conocidos, Spark SQL puede guardar las filas en un formato binario interno compacto (proyecto *Tungsten*) en lugar de un objeto de la JVM por fila, y `cache()` de un DataFrame las guarda en formato columnar. Con un `RDD[Person]` esto no es posible, porque Spark no conoce la estructura de cada objeto.

**3. Catalyst** *(PDF p. 13, "Operaciones en el DataFrame", y p. 22, "Ventajas sobre los lenguajes de consulta relacionales")*

Los métodos del DataFrame (`select`, `where`, `join`, `groupBy`) no calculan nada: construyen un árbol con las operaciones, el **AST**. Por ejemplo, `col("valor") > 0` queda guardado en el árbol como una condición que se puede inspeccionar y reescribir, mientras que la función `x => x.valor > 0` de un RDD solo puede ejecutarse. Al ejecutar una acción (`show`, `count`, `write`), el optimizador **Catalyst** analiza ese árbol contra el esquema, detecta errores como una columna inexistente, lo reescribe con reglas y produce el plan que Spark ejecuta.

**Detalle técnico**
- Los operadores del DataFrame (`select`, `where`, `join`, `groupBy`) reciben **objetos de expresión** y construyen un **árbol de sintaxis abstracta (AST)**. Ese árbol es el que optimiza Catalyst.
- Catalyst aplica **reglas componibles escritas en Scala**, y por eso es extensible: se pueden definir reglas nuevas.
- Recorrido general (conocimiento general de Spark, no de la diapositiva): **plan lógico analizado** (se resuelven nombres y tipos contra el esquema) → **plan lógico optimizado** → **plan físico**. Con `df.explain(true)` se imprimen todos los planes.
- Ventajas frente a escribir solo SQL, según la clase (PDF p. 22): **optimización holística** de funciones compuestas, uso de **estructuras de control** del lenguaje (`if`, `for`) y un plan analizado que **detecta errores de esquema** antes de ejecutar.
- **API de DataFrame y SQL sobre vistas temporales dan el mismo plan.** Las consultas 5a–5d usan la API y 5e–5g usan SQL, pero ambas pasan por Catalyst (ver sección 7).

**4. Cómo lo usamos en el proyecto** *(PDF p. 17, "SparkSession"; el resto sale de `03_SparkSQL_Consultas.scala`)*

Las cinco tablas se cargan desde PostgreSQL con `spark.read.jdbc(...)` y se persisten con `cache()`. Cada tabla se lee una sola vez, en la primera acción, y las consultas posteriores operan sobre los datos en memoria. La lectura JDBC sin parámetros de particionado genera una única partición, suficiente para el volumen de este proyecto (66 674 filas en la tabla de hechos).

**Detalle técnico**
- **`SparkSession`** es el punto de entrada de toda la funcionalidad de Spark SQL. Desde ella se leen datos (`spark.read`) y se ejecuta SQL (`spark.sql`, que **devuelve un DataFrame**). La API de fuentes de datos lee y escribe archivos estructurados, tablas Hive, bases de datos externas o RDD existentes.
- Las cinco tablas se leen con `spark.read.jdbc(url, tabla, props).cache()`. Sin indicar `partitionColumn`, `lowerBound`, `upperBound` y `numPartitions`, la lectura JDBC usa **una sola partición** (una conexión). Con tablas muy grandes se particionaría la lectura para paralelizarla.
- En un DataFrame, `cache()` usa por defecto el nivel `MEMORY_AND_DISK`. En un RDD, `cache()` es `MEMORY_ONLY`.
- El `cache()` es **perezoso**: las tablas se cargan en memoria en la primera acción y, desde ahí, todas las consultas reutilizan los datos sin volver a consultar PostgreSQL. Esto significa también que los filtros posteriores se aplican sobre datos en memoria y **no se envían a la base**.
- `baseDF` (hechos + 4 dimensiones) también se cachea, porque las consultas 5a, 5b y 5d parten de él.

**5. Shuffle** *(no está en este PDF: ver la sección 5 de esta guía, "dependencias amplias", y la documentación de Spark)*

`groupBy` + `agg`, `join` y `orderBy` introducen un ***shuffle***: redistribuyen las filas entre particiones según la clave, con el costo de transferir datos entre nodos. `filter`, `select` y `withColumn` se evalúan partición por partición, sin redistribución.

**Detalle técnico**
- `groupBy` + `agg`, `join` y `orderBy` son **dependencias amplias**: las filas de salida dependen de varias particiones de entrada, así que hace falta reorganizar los datos por la red. Los límites de etapa (*stage*) son los shuffles (sección 5).
- `filter`, `select` y `withColumn` son **dependencias estrechas**: se evalúan partición por partición, sin mover datos.
- Spark reparte las filas por **hash** de la clave en agrupaciones y joins, y por **rangos** en el ordenamiento global (`orderBy`).
- En `groupBy` + `agg`, Spark primero **agrega parcialmente en cada partición** y recién después hace el shuffle de esos resultados parciales. Es el mismo principio que `reduceByKey` frente a `groupByKey`.
- Por defecto el resultado de un shuffle en Spark SQL usa **200 particiones** (`spark.sql.shuffle.partitions`), más de lo necesario para un volumen pequeño como este.

**Precisiones**
- **De dónde sale cada idea.** RDD, DataFrame, AST y Catalyst están en las diapositivas. El shuffle por *hash* y por *rangos*, las 200 particiones por defecto (`spark.sql.shuffle.partitions`) y el recorrido plan lógico → plan físico son conocimiento general de Spark, no de clase.
- **`cache()` y los filtros.** Como las tablas están en memoria, los filtros se aplican sobre datos cacheados y no se envían a PostgreSQL. En un DataFrame, `cache()` usa `MEMORY_AND_DISK` por defecto; en un RDD usa `MEMORY_ONLY`.
- **"Spark solo ejecuta las funciones".** El RDD en sí son datos (objetos de la JVM repartidos en particiones) más su linaje. Las funciones que escribes quedan registradas en ese linaje, y Spark solo las ejecuta. No sabe qué hacen ni qué estructura tienen los datos.
- **Qué era Shark.** Hive sobre Spark. Solo consultaba datos del catálogo de Hive, se invocaba con cadenas SQL y usaba el optimizador de Hive, pensado para MapReduce (PDF p. 9).

### Cómo se ejecuta

Esta sección se puede seguir **sola**, sin haber hecho antes la sección 4 en la misma sesión.

**Requisitos previos** (comprueba cada uno):

1. **PostgreSQL corriendo y con datos.** Debe estar activo el servicio y la tabla de hechos debe tener 66 674 filas (si no, ejecuta antes el ETL de la [sección 4](#4-etl-csv--postgresql-punto-4) o restaura el respaldo de la [sección 8](#8-respaldo-de-la-base-punto-8)):
   ```powershell
   Get-Service postgresql-x64-15      # muestra si el servicio de PostgreSQL está "Running" (encendido)
   psql -U postgres -d bd_trata_personas -c "SELECT count(*) FROM hechos_denuncias;"   # cuenta las filas de la tabla de hechos; pedirá la contraseña
   ```
   Resultado esperado: servicio `Running` y `count = 66674`.
2. **Contraseña de PostgreSQL** escrita en `03_SparkSQL_Consultas.scala` (línea 20), como en el [Paso 1](#paso-1-contraseña-de-postgresql-en-los-scripts).
3. **Sin un Excel anterior.** El script escribe en modo `append`. Si ya existe `Resultados_Consultas_5e_5f.xlsx` en `C:\proyecto_bigdata`, bórralo o renómbralo antes de ejecutar (ver [sección 11](#11-notas-y-problemas-comunes)).

**Abrir `spark-shell` con el conector de Excel.** El paso 5g escribe un `.xlsx` con el conector `spark-excel`, que no viene con Spark y **solo se carga si `spark-shell` se abre con `--packages`**. Sin él, 5a a 5f funcionan pero 5g falla con `ClassNotFoundException: com.crealytics.spark.excel`:

```powershell
cd C:\proyecto_bigdata                  # entra a la carpeta del proyecto (donde están los .scala)
spark-shell --packages com.crealytics:spark-excel_2.12:3.3.1_0.18.7   # abre la consola de Spark (scala>) y descarga/carga el conector que escribe Excel
```

La primera vez descarga el paquete desde Maven, así que necesita internet y puede tardar un poco.

**Ejecutar el script.** Cuando aparezca `scala>`, escribe **un comando por línea**, pulsa Enter y espera a que vuelva `scala>`:

**Paso 1: cargar el script.** Compila el archivo y define el objeto `SparkSQL_TrataPersonas`. Todavía no ejecuta consultas.

```scala
:load 03_SparkSQL_Consultas.scala
```

Salida esperada: `defined object SparkSQL_TrataPersonas`

**Paso 2: ejecutar el programa.** Lee las 5 tablas de PostgreSQL por JDBC, corre las consultas 5a a 5f y exporta los resultados a Excel (5g). `Array()` significa "sin argumentos".

```scala
SparkSQL_TrataPersonas.main(Array())
```

Salida esperada: un bloque por consulta (5a-1 … 5f-3) y, al final, `>>> EXITO! Archivo Excel generado correctamente…`

> Si ya tienes una sesión abierta con `--packages` (por ejemplo, de la sección 4 o 5), no hace falta abrirla otra vez: ejecuta solo los comandos de la tabla. Si la abriste **sin** `--packages`, ciérrala con `:quit` y ábrela de nuevo con el comando de arriba.
>
> Para guardar la salida en un archivo (el Punto 8 la pide), usa el procedimiento de la [sección 11](#11-notas-y-problemas-comunes).

El script lee las 5 tablas desde PostgreSQL por JDBC y las une en un solo DataFrame, `baseDF`. Sobre él se hacen las consultas 5a, 5b y 5d:

```scala
val baseDF = dfHechos
  .join(dfTiempo, "id_tiempo")
  .join(dfUbicacion, "id_ubicacion")
  .join(dfComisaria, "id_comisaria")
  .join(dfTipificacion, "id_tipificacion")
  .cache()   // se guarda en memoria porque lo usan muchas consultas
```

### 5a: `groupBy` + `filter` sobre 2 o más columnas

**Teoría.** `filter` (equivale a `where`) recibe una expresión booleana de columnas y es una transformación **estrecha**: se evalúa partición por partición, sin shuffle. Se combinan condiciones con `&&` (Y) y `||` (O), y las columnas se referencian con `col("nombre")`. Los operadores usados aquí son `startsWith` (prefijo de texto), `isin` (pertenencia a una lista, equivale a `IN`) y `between` (rango cerrado, `>= a AND <= b`).

`groupBy(...)` no calcula nada por sí solo: devuelve un objeto agrupado y es `agg(...)` (con `sum`, `avg`, `count`…) el que define el resultado. Es una dependencia **amplia**: Spark primero agrega **parcialmente en cada partición**, luego hace el *shuffle* de esos resultados parciales por clave y finalmente combina. Es el mismo principio que `reduceByKey` en la sección 5.

**Criterios usados en estas consultas.**
- `valor > 0` descarta las combinaciones sin denuncias. El dataset las incluye con 0 (por eso el mínimo de la sección 5, 3a, es 0 en todos los departamentos).
- El **prefijo del código** (`C_`, `P3_`, `M_`, `D_`) selecciona la categoría. Como cada denuncia se desglosa en una fila por categoría (sección 2), filtrar por un prefijo evita mezclar dimensiones distintas.
- Agrupar por varias columnas (`departamento`, `anio`, `descripcion_detalle`) produce una fila por cada combinación distinta.

#### 5a-1: Modalidades de captación en Lima y Cusco desde 2021

**Pregunta:** ¿Cuántas denuncias hubo por modalidad de captación (`C_`) en Lima y Cusco desde 2021?

```scala
baseDF.filter(col("codigo_comision").startsWith("C_") &&
              col("departamento").isin("LIMA", "CUSCO") &&
              col("anio") >= 2021 && col("valor") > 0)
      .groupBy("departamento", "anio", "descripcion_detalle")
      .agg(sum("valor").as("total_denuncias"))
      .orderBy(col("departamento"), col("anio"), desc("total_denuncias"))
```

```
+------------+----+-------------------+---------------+
|departamento|anio|descripcion_detalle|total_denuncias|
+------------+----+-------------------+---------------+
|CUSCO       |2021|OFERTA DE TRABAJO  |25             |
|CUSCO       |2021|OTRO (ESPECIFICAR) |6              |
|CUSCO       |2021|INTERNET           |1              |
|CUSCO       |2022|OFERTA DE TRABAJO  |32             |
|CUSCO       |2022|OTRO (ESPECIFICAR) |3              |
|CUSCO       |2022|OFERTA DE ESTUDIO  |1              |
|CUSCO       |2023|OFERTA DE TRABAJO  |20             |
|CUSCO       |2023|INTERNET           |1              |
|CUSCO       |2023|SEDUCCION          |1              |
|CUSCO       |2023|OTRO (ESPECIFICAR) |1              |
|CUSCO       |2023|PADRINAZGO         |1              |
|CUSCO       |2024|OTRO (ESPECIFICAR) |11             |
|CUSCO       |2024|OFERTA DE TRABAJO  |2              |
|CUSCO       |2024|PADRINAZGO         |1              |
|CUSCO       |2025|OFERTA DE TRABAJO  |9              |
|CUSCO       |2025|OTRO (ESPECIFICAR) |7              |
|CUSCO       |2025|PADRINAZGO         |1              |
|CUSCO       |2025|INTERNET           |1              |
|LIMA        |2021|OFERTA DE TRABAJO  |245            |
|LIMA        |2021|OTRO (ESPECIFICAR) |43             |
+------------+----+-------------------+---------------+
only showing top 20 rows
```

**Interpretación:** la **oferta de trabajo** es la modalidad de captación dominante en ambos departamentos y en casi todos los años. En Lima llega a 245 casos solo en 2021.

#### 5a-2: Evolución trimestral por nivel de instrucción de la víctima

**Pregunta:** ¿Cómo evolucionan por trimestre las denuncias según el nivel de instrucción de la víctima (`P3_`) entre 2020 y 2024?

```scala
baseDF.filter(col("codigo_comision").startsWith("P3_") &&
              col("anio").between(2020, 2024) && col("valor") > 0)
      .groupBy("anio", "trimestre", "descripcion_detalle")
      .agg(sum("valor").as("cantidad_victimas"))
      .orderBy(col("anio"), col("trimestre"), desc("cantidad_victimas"))
```

`filter` (equivalente a `where`) recibe expresiones booleanas como argumento y conserva solo las filas que las cumplen, evaluándolas en cada partición. `groupBy` agrupa esas filas filtradas según los valores de las columnas indicadas, de modo que las filas con el mismo valor quedan en un mismo grupo. Luego `agg` aplica la función de agregación, por ejemplo `sum("valor")`, a las filas de cada grupo y devuelve una fila por grupo.

```
+----+---------+-------------------+-----------------+
|anio|trimestre|descripcion_detalle|cantidad_victimas|
+----+---------+-------------------+-----------------+
|2020|T1       |SECUNDARIA         |91               |
|2020|T1       |PRIMARIA           |47               |
|2020|T1       |SUPERIOR           |1                |
|2020|T1       |NO ESPECIFICA      |1                |
|2020|T2       |SECUNDARIA         |21               |
|2020|T2       |PRIMARIA           |16               |
|2020|T2       |SUPERIOR           |2                |
|2020|T2       |NO ESPECIFICA      |2                |
|2020|T3       |SECUNDARIA         |71               |
|2020|T3       |PRIMARIA           |11               |
|2020|T3       |NO ESPECIFICA      |3                |
|2020|T4       |SECUNDARIA         |91               |
|2020|T4       |PRIMARIA           |12               |
|2020|T4       |NO ESPECIFICA      |3                |
|2021|T1       |SECUNDARIA         |99               |
|2021|T1       |PRIMARIA           |10               |
|2021|T1       |SUPERIOR           |4                |
|2021|T1       |NO ESPECIFICA      |2                |
|2021|T2       |SECUNDARIA         |99               |
|2021|T2       |PRIMARIA           |46               |
+----+---------+-------------------+-----------------+
only showing top 20 rows
```

**Interpretación:** en todos los trimestres predominan las víctimas con **educación secundaria**, seguidas de las de primaria. Las víctimas con educación superior son muy pocas. La caída de 2020-T2 (21 casos en secundaria, frente a 91 en T1) coincide con el confinamiento por COVID-19.

#### 5a-3: Medios empleados en departamentos de frontera

**Pregunta:** ¿Cuáles son los medios empleados por el tratante (`M_`) más frecuentes en los departamentos de frontera (Tumbes, Piura, Tacna, Puno, Madre de Dios y Loreto)?

```scala
baseDF.filter(col("codigo_comision").startsWith("M_") &&
              col("departamento").isin("TUMBES", "PIURA", "TACNA", "PUNO", "MADRE DE DIOS", "LORETO") &&
              col("valor") > 0)
      .groupBy("departamento", "descripcion_detalle")
      .agg(sum("valor").as("total_casos"))
      .orderBy(col("departamento"), desc("total_casos"))
```

```
+-------------+------------------------------+-----------+
|departamento |descripcion_detalle           |total_casos|
+-------------+------------------------------+-----------+
|LORETO       |ENGAÑO                        |99         |
|LORETO       |OTRO (ESPECIFICAR)            |28         |
|LORETO       |AMENAZA                       |5          |
|LORETO       |PRIVACION DE LA LIBERTAD      |2          |
|LORETO       |VIOLENCIA                     |1          |
|LORETO       |ABUSO DE PODER                |1          |
|MADRE DE DIOS|ENGAÑO                        |100        |
|MADRE DE DIOS|OTRO (ESPECIFICAR)            |52         |
|MADRE DE DIOS|CONCESION O RECEPCION DE PAGOS|7          |
|MADRE DE DIOS|AMENAZA                       |5          |
|MADRE DE DIOS|PRIVACION DE LA LIBERTAD      |5          |
|MADRE DE DIOS|ABUSO DE PODER                |2          |
|PIURA        |OTRO (ESPECIFICAR)            |28         |
|PIURA        |ENGAÑO                        |24         |
|PIURA        |CONCESION O RECEPCION DE PAGOS|10         |
|PIURA        |AMENAZA                       |5          |
|PIURA        |ABUSO DE PODER                |3          |
|PIURA        |PRIVACION DE LA LIBERTAD      |2          |
|PIURA        |VIOLENCIA                     |1          |
|PIURA        |FRAUDE                        |1          |
+-------------+------------------------------+-----------+
only showing top 20 rows
```

**Interpretación:** el **engaño** es el medio más usado en las zonas de frontera: 100 casos en Madre de Dios y 99 en Loreto. La violencia física directa es poco frecuente. Esto sugiere que la captación se apoya más en falsas promesas que en la fuerza.

#### 5a-4: Destino de las denuncias por provincia en la región Lima

**Pregunta:** ¿A dónde se derivan las denuncias (`D_`) en cada provincia de Lima?

```scala
baseDF.filter(col("codigo_comision").startsWith("D_") &&
              col("departamento") === "LIMA" && col("valor") > 0)
      .groupBy("provincia", "descripcion_detalle")
      .agg(sum("valor").as("total_derivaciones"))
      .orderBy(desc("total_derivaciones"))
```

```
+---------------+--------------------------+------------------+
|provincia      |descripcion_detalle       |total_derivaciones|
+---------------+--------------------------+------------------+
|LIMA           |FISCALIA                  |998               |
|NO ESPECIFICADO|FISCALIA                  |330               |
|LIMA           |PENDIENTE DE INVESTIGACION|240               |
|LIMA           |COMISARIA                 |108               |
|LIMA           |OTRAS AUTORIDADES         |83                |
|NO ESPECIFICADO|OTRO                      |57                |
|NO ESPECIFICADO|PENDIENTE DE INVESTIGACION|52                |
|LIMA           |JUEZ                      |33                |
|NO ESPECIFICADO|OTRAS AUTORIDADES         |29                |
|LIMA           |OTRO                      |20                |
|HUAROCHIRI     |FISCALIA                  |19                |
|NO ESPECIFICADO|COMISARIA                 |12                |
|NO ESPECIFICADO|JUEZ                      |7                 |
|HUAROCHIRI     |OTRO                      |1                 |
|LIMA           |DESISTIMIENTO             |1                 |
+---------------+--------------------------+------------------+
```

**Interpretación:** la **Fiscalía** recibe la mayoría de las denuncias, con 998 en la provincia de Lima. El segundo destino es "pendiente de investigación" (240). Solo una denuncia terminó en desistimiento.

### 5b: Promedio y ordenamiento decreciente

**Teoría.** `avg` es una agregación **algebraica**: no se puede promediar los promedios de cada partición, así que Spark guarda por partición la **suma y el conteo** y los combina al final (`promedio = suma total / conteo total`). Ignora los `NULL`. `round(col, 2)` redondea a 2 decimales.

`orderBy(desc(...))` ordena todo el resultado, aunque esté repartido en varias particiones. Para lograrlo, Spark reparte las filas por rangos de valores, y esa redistribución es un shuffle. Spark toma una muestra de los datos para decidir dónde cortar los rangos. Es lo más costoso de la consulta, así que conviene ordenar después de agregar, cuando ya quedan pocas filas, como en 5b-2.

**Qué se muestra.** 5b-1 usa `count` y `avg` juntos en el mismo `agg`, en una sola pasada. 5b-2 combina `groupBy` + `sum` + `orderBy desc` para obtener un ranking.

#### 5b-1: Promedio de una columna (`avg`)

**Pregunta:** ¿Cuántas denuncias de explotación sexual contiene, en promedio, cada fila de `hechos_denuncias` que tiene al menos una?

```scala
baseDF.filter(col("valor") > 0 && col("codigo_comision").contains("SEXUAL"))
      .groupBy("codigo_comision", "descripcion_detalle")
      .agg(count("id_hecho").as("registros_con_denuncia"),
           round(avg("valor"), 2).as("promedio_denuncias_por_registro"))
```

```
+---------------------+-------------------+----------------------+-------------------------------+
|codigo_comision      |descripcion_detalle|registros_con_denuncia|promedio_denuncias_por_registro|
+---------------------+-------------------+----------------------+-------------------------------+
|F1_EXPLOTACION SEXUAL|EXPLOTACION SEXUAL |530                   |5.39                           |
+---------------------+-------------------+----------------------+-------------------------------+
```

En la ejecución del 18/11 la segunda columna se llamaba `meses_con_registro` (ver [Corrección 4](#4-textos-y-etiquetas-en-03_sparksql_consultasscala)).

**Interpretación:** hay 530 filas con al menos una denuncia de explotación sexual, con un promedio de **5,39 denuncias por fila**. Es mayor que el promedio general de todas las categorías (4,16 en 3b: 49 387 denuncias / 11 865 registros), alrededor de un 30 % más.

#### 5b-2: Ordenamiento decreciente (`orderBy desc`)

**Pregunta:** ¿Cuáles son los 15 distritos con más denuncias acumuladas en todo el país?

```scala
baseDF.filter(col("distrito") =!= "NO ESPECIFICADO")
      .groupBy("departamento", "provincia", "distrito")
      .agg(sum("valor").as("acumulado_historico"))
      .orderBy(desc("acumulado_historico"))
```

```
+------------+---------+-----------------------------------------------------------+-------------------+
|departamento|provincia|distrito                                                   |acumulado_historico|
+------------+---------+-----------------------------------------------------------+-------------------+
|LIMA        |LIMA     |LIMA CERCADO                                               |4129               |
|LIMA        |LIMA     |LIMA                                                       |1913               |
|LAMBAYEQUE  |CHICLAYO |CHICLAYO                                                   |1473               |
|LORETO      |MAYNAS   |IQUITOS                                                    |1058               |
|LIMA        |LIMA     |LIMA-COMAS                                                 |1053               |
|AREQUIPA    |AREQUIPA |AREQUIPA                                                   |1032               |
|LIMA        |LIMA     |LIMA CERCADO-CHORRILLOS-SJ LURIGANCHO                      |1020               |
|LIMA        |LIMA     |LIMA CERCADO-HUACHO                                        |823                |
|PUNO        |SAN ROMÁN|JULIACA                                                    |776                |
|LIMA        |LIMA     |LIMA-CENTRO                                                |756                |
|LIMA        |LIMA     |LOS OLIVOS-CARABAYLLO-…-CHACLACAYO (174 caracteres)        |754                |
|LIMA        |LIMA     |CHORRILLOS                                                 |750                |
|AYACUCHO    |HUAMANGA |JESUS NAZARENO                                             |744                |
|LIMA        |LIMA     |LIMA  CERCADO                                              |675                |
|LIMA        |LIMA     |LIMA CERCADO-S MPORRES                                     |557                |
+------------+---------+-----------------------------------------------------------+-------------------+
only showing top 15 rows
```

**Interpretación:** **Lima Cercado** encabeza el ranking con 4 129 denuncias. Fuera de Lima destacan Chiclayo, Iquitos, Arequipa, Juliaca y Huamanga (Jesús Nazareno). El ranking se ve afectado por nombres escritos de varias formas: `LIMA CERCADO` y `LIMA  CERCADO` (con doble espacio) aparecen por separado (ver [Observación 3](#9-observaciones-sobre-los-resultados)).

### 5c: Los cuatro tipos de JOIN (API DataFrame)

**Teoría.** Un *join* combina dos DataFrames según una condición de igualdad entre claves. En la API, `join(otro, Seq("columna"), "tipo")` une por columnas de igual nombre y **no duplica** la columna clave en el resultado (con la forma `a("x") === b("x")` sí queda duplicada). Los tipos (`inner`, `left_outer`, `right_outer`, `full_outer`) están en la tabla de la sección 1; la diferencia práctica es **qué pasa con las filas sin pareja**:

| Tipo | Filas sin pareja | Dónde se usa aquí |
|---|---|---|
| `inner` | Se descartan | 5c-1: solo hechos con un periodo válido |
| `left_outer` | Se conservan las de la izquierda, con `NULL` a la derecha | 5c-2: todo el catálogo de tipificaciones |
| `right_outer` | Se conservan las de la derecha, con `NULL` a la izquierda | 5c-3: todas las ubicaciones |
| `full_outer` | Se conservan las de ambos lados | 5c-4: comisarías de 2018 o de 2022 |

**Dos puntos técnicos importantes.**
1. **El `NULL` se trata explícitamente.** Una fila sin pareja trae `NULL` en las columnas del otro lado, y `sum(NULL)` es `NULL`. Por eso se usa `coalesce(sum("valor"), lit(0))` o `na.fill(0)`, para que el resultado diga 0 y no vacío.
2. **El filtro debe ir *antes* del join, no después.** En 5c-2 y 5c-3 el filtro (`anio === 2025`, `valor > 10`) se aplica al DataFrame de hechos antes de unirlo. Si se filtrara el resultado ya unido, las filas con `NULL` no cumplirían la condición y se eliminarían, y el `OUTER JOIN` se comportaría como un `INNER JOIN`.

**Cómo ejecuta Spark un join.** Es una dependencia amplia (*shuffle*). Spark elige la estrategia según el tamaño de las tablas: si un lado es pequeño (por debajo de `spark.sql.autoBroadcastJoinThreshold`, 10 MB por defecto), lo envía completo a todos los nodos (***broadcast hash join***) y evita mover la tabla grande; si no, reparte ambas por la clave y las ordena (***sort-merge join***). En el modelo estrella, las dimensiones (74 a 320 filas) son las candidatas naturales a *broadcast*, y la tabla de hechos (66 674 filas) es la grande. Con `df.explain()` se ve cuál se eligió.

#### 5c-1: `INNER JOIN`, denuncias por trimestre

**Pregunta:** ¿Cuántas denuncias hubo en cada trimestre?

```scala
dfHechos.join(dfTiempo, Seq("id_tiempo"), "inner")
        .groupBy("anio", "trimestre").agg(sum("valor").as("denuncias_trimestrales"))
        .orderBy("anio", "trimestre")
```

```
+----+---------+----------------------+
|anio|trimestre|denuncias_trimestrales|
+----+---------+----------------------+
|2017|T1       |1766                  |
|2017|T2       |2036                  |
|2017|T3       |1251                  |
|2017|T4       |1299                  |
|2018|T1       |1791                  |
|2018|T2       |2254                  |
|2018|T3       |1437                  |
|2018|T4       |1502                  |
|2019|T1       |1359                  |
|2019|T2       |961                   |
|2019|T3       |1171                  |
|2019|T4       |1371                  |
|2020|T1       |1348                  |
|2020|T2       |414                   |
|2020|T3       |841                   |
+----+---------+----------------------+
only showing top 15 rows
```

**Interpretación:** el `INNER JOIN` solo cruza los hechos que tienen un periodo válido. El mínimo de la serie es **2020-T2 (414)**: una caída del 69 % respecto a 2020-T1, en pleno confinamiento.

#### 5c-2: `LEFT OUTER JOIN`, cobertura del catálogo en 2025

**Pregunta:** ¿Cuántas denuncias tuvo en 2025 cada tipificación del catálogo, incluidas las que no tuvieron ninguna?

```scala
val hechos2025 = dfHechos.join(dfTiempo.filter(col("anio") === 2025), "id_tiempo")
dfTipificacion.join(hechos2025, Seq("id_tipificacion"), "left_outer")   // conserva todo el catálogo
  .groupBy("categoria", "descripcion_detalle")
  .agg(coalesce(sum("valor"), lit(0)).as("denuncias_2025"))             // NULL → 0
  .orderBy(desc("denuncias_2025"))
```

```
+------------------------------+-------------------+--------------+
|categoria                     |descripcion_detalle|denuncias_2025|
+------------------------------+-------------------+--------------+
|TIPO RECLUTAMIENTO            |NACIONAL           |412           |
|PERSONA QUE DENUNCIA          |OTRO               |342           |
|VÍNCULO CON EL TRATANTE       |OTRO (ESPECIFICAR) |332           |
|DESTINO DEL HECHO             |FISCALIA           |321           |
|INSTRUCCIÓN DE LA VÍCTIMA     |SECUNDARIA         |313           |
|EXPLOTACIÓN                   |OTRO/ESPECIFICAR   |309           |
|FINALIDAD DEL TIPO DE DELITO  |NO IDENTIFICADO    |204           |
|CAPTACIÓN                     |OTRO (ESPECIFICAR) |203           |
|MEDIO EMPLEADO POR EL TRATANTE|ENGAÑO             |199           |
|CAPTACIÓN                     |OFERTA DE TRABAJO  |193           |
|MEDIO EMPLEADO POR EL TRATANTE|OTRO (ESPECIFICAR) |166           |
|FINALIDAD DEL TIPO DE DELITO  |EXPLOTACION SEXUAL |151           |
|FEMENINO GRUPO EDAD           |DE 12 A 17 AÑOS    |121           |
|FEMENINO GRUPO EDAD           |DE 18 A 29 AÑOS    |121           |
|VÍNCULO CON EL TRATANTE       |CONOCIDO           |99            |
+------------------------------+-------------------+--------------+
only showing top 15 rows
```

**Interpretación:** el `LEFT JOIN` deja en el resultado **las 74 tipificaciones** del catálogo. Las que no tuvieron denuncias en 2025 aparecen con 0 gracias a `coalesce`. En 2025 el reclutamiento fue mayoritariamente **nacional** (412), y muchas categorías se registraron como "OTRO" o "NO IDENTIFICADO", lo que indica poca precisión en los datos.

#### 5c-3: `RIGHT OUTER JOIN`, ubicaciones frente a hechos críticos

**Pregunta:** en todas las ubicaciones registradas, ¿cuántos hechos críticos (valor > 10) hubo?

```scala
dfHechos.filter(col("valor") > 10)
  .join(dfUbicacion, Seq("id_ubicacion"), "right_outer")   // conserva todas las ubicaciones
  .groupBy("departamento", "provincia")
  .agg(count("id_hecho").as("eventos_criticos"),
       coalesce(sum("valor"), lit(0)).as("suma_eventos_criticos"))
  .orderBy(desc("suma_eventos_criticos"))
```

```
+-------------+---------------+----------------+---------------------+
|departamento |provincia      |eventos_criticos|suma_eventos_criticos|
+-------------+---------------+----------------+---------------------+
|LIMA         |LIMA           |563             |15397                |
|LIMA         |NO ESPECIFICADO|166             |5811                 |
|LAMBAYEQUE   |CHICLAYO       |60              |943                  |
|CALLAO       |NO ESPECIFICADO|32              |785                  |
|PUNO         |SAN ROMÁN      |18              |648                  |
|PUNO         |NO ESPECIFICADO|12              |272                  |
|MADRE DE DIOS|NO ESPECIFICADO|17              |270                  |
|AYACUCHO     |HUAMANGA       |15              |267                  |
|HUÁNUCO      |NO ESPECIFICADO|12              |215                  |
|CUSCO        |CUSCO          |10              |185                  |
|CAJAMARCA    |CAJAMARCA      |9               |166                  |
|LIMA         |HUAROCHIRI     |9               |146                  |
|SAN MARTÍN   |NO ESPECIFICADO|8               |121                  |
|TUMBES       |NO ESPECIFICADO|9               |119                  |
|AREQUIPA     |NO ESPECIFICADO|8               |115                  |
+-------------+---------------+----------------+---------------------+
only showing top 15 rows
```

**Interpretación:** el `RIGHT JOIN` mantiene todas las ubicaciones, incluso las que tienen 0 hechos críticos. La provincia de Lima tiene 563 filas críticas que suman 15 397 denuncias, es decir, el 31 % de todas las denuncias del país.

#### 5c-4: `FULL OUTER JOIN`, comisarías activas en 2018 frente a 2022

**Pregunta:** ¿Qué dependencias policiales registraron casos en 2018, cuáles en 2022 y cuáles en ambos años?

```scala
val com2018 = baseDF.filter(col("anio") === 2018 && col("valor") > 0)
                    .groupBy("nombre_comisaria").agg(sum("valor").as("casos_2018"))
val com2022 = baseDF.filter(col("anio") === 2022 && col("valor") > 0)
                    .groupBy("nombre_comisaria").agg(sum("valor").as("casos_2022"))
com2018.join(com2022, Seq("nombre_comisaria"), "full_outer")   // conserva las de ambos lados
       .na.fill(0, Seq("casos_2018", "casos_2022"))
       .orderBy(desc("casos_2022"))
```

```
+--------------------------------------+----------+----------+
|nombre_comisaria                      |casos_2018|casos_2022|
+--------------------------------------+----------+----------+
|LIMA-COMAS-DIRCTPTIM                  |0         |981       |
|LIMA-DIRCTPTIM                        |0         |738       |
|DEPINCRI                              |812       |576       |
|LA VICTORIA-DIRCTPTIM                 |0         |504       |
|HUAROCHIRI-DIRCTPTIM                  |0         |459       |
|DIRCTPTIM                             |0         |360       |
|DEPINTRAP                             |2342      |261       |
|ESPINAR-DEPINTRAP                     |0         |261       |
|BREÑA-STGO SURCO-PTE. PIEDRA-DIRCTPTIM|0         |243       |
|DEPINCRI-PTO. INCA-DIVINCRI           |0         |108       |
|LA VICTORIA-DEPINCRI                  |0         |81        |
|LA PASCANA-DIRCTPTM                   |0         |72        |
|LOS OLIVOS-DIRCTPTIM                  |0         |72        |
|PTO.BERMUDES                          |0         |63        |
|SAN BORJA-DIRCTPTIM                   |0         |54        |
+--------------------------------------+----------+----------+
only showing top 15 rows
```

**Interpretación:** el `FULL OUTER JOIN` muestra un **cambio en la organización policial**. En 2018 los casos se concentraban en DEPINTRAP (2 342). En 2022 aparecen unidades nuevas, las `…-DIRCTPTIM`, que no existían en 2018 (por eso tienen 0 ese año), y DEPINTRAP cae a 261.

### 5d: Funciones de `org.apache.spark.sql.functions._`

**Teoría.** `org.apache.spark.sql.functions._` reúne las funciones **integradas** de Spark SQL (texto, fechas, matemática, agregación, condicionales). Se prefieren a una UDF (*user-defined function*: una función escrita por el programador) porque Catalyst **entiende su semántica**: puede optimizarlas y generar código para ejecutarlas. Una UDF es una caja negra para el optimizador. Las funciones usadas:

| Función | Qué hace | Detalle técnico |
|---|---|---|
| `concat_ws(sep, c1, c2, …)` | Une columnas con un separador | **Omite los `NULL`**, mientras que `concat` devolvería `NULL` si alguna columna lo es |
| `when(cond, v).otherwise(x)` | Equivale a `CASE WHEN … ELSE … END` | Las condiciones se evalúan **en orden** y gana la primera que se cumple (por eso `between(3, 10)` va después de `<= 2`) |
| `stddev(c)` | Desviación estándar | Es la **muestral** (`stddev_samp`, divide entre *n − 1*). La de 3b es **poblacional** (divide entre *n*). Con *n* = 11 865 la diferencia es mínima (factor √(n/(n−1)) ≈ 1,00004), pero son fórmulas distintas |
| `round`, `max`, `min`, `avg` | Redondeo y agregaciones | `max` y `min` son agregaciones algebraicas, igual que `sum` |
| `substring_index(str, delim, n)` | Devuelve la parte del texto antes de la n-ésima aparición del delimitador | Con `n = 1` y `"_"`, `F1_EXPLOTACION SEXUAL` → `F1` |
| `countDistinct(c)` | Cuenta valores distintos | Exacto, y por eso más costoso que un conteo simple (requiere *shuffle*) |

**`withColumn`.** Añade (o reemplaza) una columna calculada sin modificar el DataFrame original, porque los DataFrame son **inmutables**. Es una transformación estrecha.

#### 5d-1: `concat_ws`, ruta geográfica unificada

**Pregunta:** ¿Qué combinación departamento > provincia > distrito acumula más casos?

```scala
baseDF.filter(col("valor") > 0)
      .withColumn("ruta_geografica", concat_ws(" > ", col("departamento"), col("provincia"), col("distrito")))
      .groupBy("ruta_geografica").agg(sum("valor").as("total_casos"))
      .orderBy(desc("total_casos"))
```

```
+-----------------------------------------------------------+-----------+
|ruta_geografica                                            |total_casos|
+-----------------------------------------------------------+-----------+
|LIMA > NO ESPECIFICADO > NO ESPECIFICADO                   |7777       |
|LIMA > LIMA > LIMA CERCADO                                 |4129       |
|LIMA > LIMA > LIMA                                         |1913       |
|LAMBAYEQUE > CHICLAYO > CHICLAYO                           |1473       |
|CALLAO > NO ESPECIFICADO > NO ESPECIFICADO                 |1099       |
|LORETO > MAYNAS > IQUITOS                                  |1058       |
|LIMA > LIMA > LIMA-COMAS                                   |1053       |
|AREQUIPA > AREQUIPA > AREQUIPA                             |1032       |
|LIMA > LIMA > LIMA CERCADO-CHORRILLOS-SJ LURIGANCHO        |1020       |
|MADRE DE DIOS > NO ESPECIFICADO > NO ESPECIFICADO          |988        |
|AREQUIPA > NO ESPECIFICADO > NO ESPECIFICADO               |851        |
|LIMA > LIMA > LIMA CERCADO-HUACHO                          |823        |
|PUNO > SAN ROMÁN > JULIACA                                 |776        |
|LIMA > LIMA > LIMA-CENTRO                                  |756        |
|LIMA > LIMA > LOS OLIVOS-CARABAYLLO-…-CHACLACAYO           |754        |
+-----------------------------------------------------------+-----------+
only showing top 15 rows
```

**Interpretación:** `concat_ws` une las tres columnas en una sola etiqueta. La ubicación con más casos es **Lima sin provincia ni distrito especificados** (7 777). Esto muestra cuántas denuncias no tienen una ubicación precisa (ver [Observación 4](#9-observaciones-sobre-los-resultados)).

#### 5d-2: `when` / `otherwise`, nivel de severidad

**Pregunta:** ¿Cómo se reparten las filas según su severidad: bajo (1–2 casos), medio (3–10) o crítico (más de 10)?

```scala
baseDF.filter(col("valor") > 0)
      .withColumn("nivel_severidad",
        when(col("valor") <= 2, "1. BAJO (1-2 casos)")
          .when(col("valor").between(3, 10), "2. MEDIO (3-10 casos)")
          .otherwise("3. CRITICO (>10 casos)"))
      .groupBy("nivel_severidad")
      .agg(count("id_hecho").as("frecuencia_registros"), sum("valor").as("total_denuncias"))
```

```
+----------------------+--------------------+---------------+
|nivel_severidad       |frecuencia_registros|total_denuncias|
+----------------------+--------------------+---------------+
|1. BAJO (1-2 casos)   |8049                |10289          |
|2. MEDIO (3-10 casos) |2846                |13333          |
|3. CRITICO (>10 casos)|970                 |25765          |
+----------------------+--------------------+---------------+
```

**Interpretación:** las filas críticas son solo el **8 %** (970 de 11 865), pero concentran el **52 %** de las denuncias (25 765 de 49 387). Esto confirma el sesgo que se vio en 3b.

#### 5d-3: `round`, `stddev`, `max` y `min` por año

**Pregunta:** ¿Cómo varían la media, la dispersión y los extremos de las denuncias en cada año?

```scala
baseDF.filter(col("valor") > 0).groupBy("anio")
      .agg(round(avg("valor"), 2).as("promedio"), round(stddev("valor"), 2).as("desv_estandar"),
           max("valor").as("maximo"), min("valor").as("minimo"))
      .orderBy("anio")
```

```
+----+--------+-------------+------+------+
|anio|promedio|desv_estandar|maximo|minimo|
+----+--------+-------------+------+------+
|2017|4.19    |9.09         |90    |1     |
|2018|4.2     |7.37         |42    |1     |
|2019|3.73    |5.95         |36    |1     |
|2020|3.37    |5.73         |38    |1     |
|2021|4.07    |7.75         |65    |1     |
|2022|4.32    |10.21        |109   |1     |
|2023|11.14   |30.44        |249   |1     |
|2024|4.09    |5.73         |54    |1     |
|2025|2.92    |4.74         |55    |1     |
+----+--------+-------------+------+------+
```

**Interpretación:** casi todos los años tienen un promedio de entre 3 y 4,3 denuncias por fila. **2023 es atípico**: promedio de 11,14 y desviación de 30,44, causados por una fila de 249 denuncias en Lima (ver [Observación 6](#9-observaciones-sobre-los-resultados)). 2025 tiene el promedio más bajo (2,92), pero ese año aún no está completo.

#### 5d-4: `substring_index`, prefijo del código

**Pregunta:** ¿Cuántas subcategorías y cuántas denuncias tiene cada grupo de variables, según el prefijo del código?

```scala
baseDF.filter(col("valor") > 0)
      .withColumn("prefijo_variable", substring_index(col("codigo_comision"), "_", 1))  // "F1_EXPLOTACION…" → "F1"
      .groupBy("prefijo_variable", "categoria")
      .agg(countDistinct("codigo_comision").as("subcategorias"), sum("valor").as("total_denuncias"))
      .orderBy(desc("total_denuncias"))
```

```
+----------------+------------------------------+-------------+---------------+
|prefijo_variable|categoria                     |subcategorias|total_denuncias|
+----------------+------------------------------+-------------+---------------+
|P4              |VÍNCULO CON EL TRATANTE       |5            |5216           |
|P5              |PERSONA QUE DENUNCIA          |4            |5216           |
|F1              |FINALIDAD DEL TIPO DE DELITO  |7            |5216           |
|C               |CAPTACIÓN                     |6            |5216           |
|M               |MEDIO EMPLEADO POR EL TRATANTE|8            |5216           |
|P3              |INSTRUCCIÓN DE LA VÍCTIMA     |4            |5216           |
|T               |TIPO RECLUTAMIENTO            |2            |5139           |
|F2              |EXPLOTACIÓN                   |17           |4459           |
|D               |DESTINO DEL HECHO             |7            |4002           |
|EF              |FEMENINO GRUPO EDAD           |6            |3904           |
|EM              |MASCULINO GRUPO DE EDAD       |6            |587            |
+----------------+------------------------------+-------------+---------------+
```

**Interpretación:** seis categorías suman exactamente **5 216**. Eso confirma la regla del dataset: cada caso se clasifica una vez en cada una de esas categorías, así que 5 216 es el total real de casos. Las categorías que suman menos (`T`, `F2`, `D`) tienen casos sin registrar. Por edad, las víctimas **femeninas** (3 904) son casi 7 veces más que las masculinas (587).

---

## 7. Vistas temporales y Excel (Punto 5e a 5g)

### Fundamento teórico (Semana 9: *Spark SQL y DataFrames*)

**Vista temporal.** `df.createOrReplaceTempView("nombre")` registra el DataFrame en el catálogo de la `SparkSession` bajo un nombre, y desde ahí se consulta con `spark.sql("SELECT …")`. Conviene tener claro qué **no** es:
- **No copia datos ni los materializa:** es solo un nombre asociado al plan lógico del DataFrame.
- **Vive solo mientras dura la sesión** de Spark. Existe también `createGlobalTempView`, visible desde otras sesiones de la misma aplicación a través del esquema `global_temp`.
- `spark.sql(...)` **devuelve un DataFrame**, así que su resultado se puede seguir transformando con la API (`.show()`, `.filter()`, `.write`).

**API de DataFrame y SQL son equivalentes.** Ambas construyen el mismo plan lógico, que Catalyst optimiza igual. La elección es de estilo: SQL es más cercano a quien conoce bases de datos relacionales, y la API permite componer pasos y usar estructuras de control del lenguaje. Puede comprobarse comparando `df.explain()` de una consulta escrita de ambas formas.

**Qué cambia en 5e y 5f.** **5e** repite la idea de los JOIN de 5c, pero escrita en SQL (`INNER JOIN … ON`, `LEFT JOIN`, `RIGHT JOIN`). Aplica los mismos criterios: el `NULL` de los `OUTER` se trata con `COALESCE`, y el filtro de un lado va **dentro de una subconsulta** antes del join para no convertirlo en `INNER` (5e-2 y 5e-3). **5f** son consultas con `ORDER BY`, es decir, ordenamiento global con *shuffle* por rangos (ver 5b).

**Exportación a Excel (5g).** Spark no escribe `.xlsx` de forma nativa: se usa una fuente de datos externa, `com.crealytics.spark.excel` (por eso `spark-shell` se inicia con `--packages com.crealytics:spark-excel_2.12:…`). El script define `guardarHojaExcel(df, nombreHoja)`, que escribe un DataFrame con `format("com.crealytics.spark.excel")`, la opción `dataAddress` (`'NombreHoja'!A1`, que fija la hoja y la celda inicial) y `mode("append")`, de modo que cada llamada **agrega una hoja** al mismo libro en lugar de sobrescribirlo. Se llama 6 veces (3 consultas de 5e y 3 de 5f), de ahí las 6 hojas. Un archivo `.xlsx` admite como máximo 1 048 576 filas por hoja, más que suficiente para estos resultados agregados.

### Cómo se ejecuta

Las consultas 5e a 5g están dentro del **mismo script** que la sección 6 (`03_SparkSQL_Consultas.scala`), así que se ejecutan con los mismos dos comandos y los mismos requisitos: PostgreSQL con datos, contraseña en el script, y `spark-shell` abierto **con `--packages`**.

```powershell
cd C:\proyecto_bigdata                  # entra a la carpeta del proyecto
spark-shell --packages com.crealytics:spark-excel_2.12:3.3.1_0.18.7   # abre la consola de Spark (scala>) y carga el conector que escribe Excel
```

Cuando aparezca `scala>`, escribe estos dos comandos, uno por vez:

**Paso 1: cargar el script.** Compila el archivo y define el objeto `SparkSQL_TrataPersonas`. Todavía no ejecuta nada.

```scala
:load 03_SparkSQL_Consultas.scala
```

**Paso 2: ejecutar el programa.** Corre las consultas 5a a 5f y la exportación a Excel (5g).

```scala
SparkSQL_TrataPersonas.main(Array())
```

Si el Excel `Resultados_Consultas_5e_5f.xlsx` ya existe, bórralo o renómbralo antes (modo `append`). Los detalles completos y los errores comunes están en la [sección 6](#6-spark-sql-con-dataframes-punto-5a-a-5d) y la [sección 11](#11-notas-y-problemas-comunes).

### Vistas temporales

Para esta parte, cada DataFrame se registra como vista temporal y se consulta con **SQL puro**:

```scala
dfTiempo.createOrReplaceTempView("v_tiempo")
dfUbicacion.createOrReplaceTempView("v_ubicacion")
dfComisaria.createOrReplaceTempView("v_comisaria")
dfTipificacion.createOrReplaceTempView("v_tipificacion")
dfHechos.createOrReplaceTempView("v_hechos")
```

### 5e: Selección con distintos JOIN (en SQL, distintos de 5c)

#### 5e-1: `INNER JOIN`, comisarías con más casos de explotación laboral

**Pregunta:** ¿Cuáles son las 15 comisarías o dependencias con más denuncias de explotación laboral?

```sql
SELECT c.nombre_comisaria,
       t.descripcion_detalle AS tipo_explotacion,
       SUM(h.valor) AS total_denuncias
FROM v_hechos h
INNER JOIN v_comisaria c    ON h.id_comisaria = c.id_comisaria
INNER JOIN v_tipificacion t ON h.id_tipificacion = t.id_tipificacion
WHERE t.codigo_comision LIKE '%LABORAL%'
  AND c.nombre_comisaria <> 'NO ESPECIFICADO'
GROUP BY c.nombre_comisaria, t.descripcion_detalle
ORDER BY total_denuncias DESC
LIMIT 15
```

```
+-----------------------------------------------------------+-------------------+---------------+
|nombre_comisaria                                           |tipo_explotacion   |total_denuncias|
+-----------------------------------------------------------+-------------------+---------------+
|DEPINTRAP                                                  |EXPLOTACION LABORAL|133            |
|LIMA-COMAS-DIRCTPTIM                                       |EXPLOTACION LABORAL|61             |
|DEPINCRI                                                   |EXPLOTACION LABORAL|58             |
|HUAROCHIRI-DIRCTPTIM                                       |EXPLOTACION LABORAL|44             |
|PRO-CARABAYLLO-INDEPENDENCIA-…-CHACLACAYO                  |EXPLOTACION LABORAL|36             |
|DPTO TRATA                                                 |EXPLOTACION LABORAL|25             |
|DIRCTPTIM-CHORRILLOS-STA ELIZABETH                         |EXPLOTACION LABORAL|23             |
|S SEBASTIAN-DEPINCRI                                       |EXPLOTACION LABORAL|20             |
|DIVICAJ                                                    |EXPLOTACION LABORAL|19             |
|PRO-PTE PIEDRA-S MIGUEL-DEPINTRAP-BREÑA-SJ LURIGANCHO      |EXPLOTACION LABORAL|12             |
|ALF.UGARTE-DIRCTPTIM                                       |EXPLOTACION LABORAL|12             |
|DIRINTRAP                                                  |EXPLOTACION LABORAL|12             |
|DIVISIONES                                                 |EXPLOTACION LABORAL|11             |
|DPTO.TRATA                                                 |EXPLOTACION LABORAL|10             |
|INDEPENDENCIA-S M PORRES-ATE VITARTE-PUCUSANA-DEPINTRAP-…  |EXPLOTACION LABORAL|9              |
+-----------------------------------------------------------+-------------------+---------------+
```

**Interpretación:** **DEPINTRAP**, una unidad especializada en trata, lidera con 133 casos, más del doble que la segunda. La lista tiene nombres duplicados que se refieren a la misma unidad (`DPTO TRATA` y `DPTO.TRATA`) (ver [Observación 3](#9-observaciones-sobre-los-resultados)).

#### 5e-2: `LEFT JOIN`, calendario completo de Madre de Dios

**Pregunta:** ¿Cuántas denuncias hubo en Madre de Dios cada mes, incluidos los meses sin denuncias?

```sql
SELECT ti.anio, ti.nombre_mes, COALESCE(SUM(h.valor), 0) AS denuncias_madre_de_dios
FROM v_tiempo ti
LEFT JOIN (
    SELECT h1.id_tiempo, h1.valor
    FROM v_hechos h1
    INNER JOIN v_ubicacion u1 ON h1.id_ubicacion = u1.id_ubicacion
    WHERE u1.departamento = 'MADRE DE DIOS'
) h ON ti.id_tiempo = h.id_tiempo
GROUP BY ti.anio, ti.mes, ti.nombre_mes
ORDER BY ti.anio ASC, ti.mes ASC
```

```
+----+----------+-----------------------+
|anio|nombre_mes|denuncias_madre_de_dios|
+----+----------+-----------------------+
|2017|Enero     |34                     |
|2017|Febrero   |26                     |
|2017|Marzo     |9                      |
|2017|Abril     |17                     |
|2017|Mayo      |33                     |
|2017|Junio     |0                      |
|2017|Julio     |0                      |
|2017|Agosto    |9                      |
|2017|Setiembre |40                     |
|2017|Octubre   |8                      |
|2017|Noviembre |8                      |
|2017|Diciembre |8                      |
|2018|Enero     |18                     |
|2018|Febrero   |19                     |
|2018|Marzo     |9                      |
|2018|Abril     |9                      |
|2018|Mayo      |10                     |
|2018|Junio     |0                      |
|2018|Julio     |0                      |
|2018|Agosto    |10                     |
+----+----------+-----------------------+
only showing top 20 rows
```

**Interpretación:** el `LEFT JOIN` desde `v_tiempo` hace que aparezcan **todos** los meses. Así se ven los meses sin denuncias: junio y julio tienen 0 tanto en 2017 como en 2018. Con un `INNER JOIN` esos meses no habrían aparecido. El pico es setiembre de 2017, con 40 denuncias.

#### 5e-3: `RIGHT JOIN`, departamentos frente a mendicidad o venta de niños

**Pregunta:** en todos los departamentos, ¿cuántos casos de mendicidad o venta de niños hubo?

```sql
SELECT u.departamento, COALESCE(SUM(h.valor), 0) AS casos_mendicidad_venta
FROM (
    SELECT h1.id_ubicacion, h1.valor
    FROM v_hechos h1
    INNER JOIN v_tipificacion t1 ON h1.id_tipificacion = t1.id_tipificacion
    WHERE t1.codigo_comision LIKE '%MENDICIDAD%' OR t1.codigo_comision LIKE '%VENTA%'
) h
RIGHT JOIN v_ubicacion u ON h.id_ubicacion = u.id_ubicacion
GROUP BY u.departamento
ORDER BY casos_mendicidad_venta DESC
```

```
+-------------+----------------------+
|departamento |casos_mendicidad_venta|
+-------------+----------------------+
|LIMA         |137                   |
|CAJAMARCA    |40                    |
|APURÍMAC     |9                     |
|TUMBES       |6                     |
|PIURA        |6                     |
|SAN MARTÍN   |5                     |
|LAMBAYEQUE   |5                     |
|LA LIBERTAD  |4                     |
|AREQUIPA     |3                     |
|JUNÍN        |3                     |
|LORETO       |3                     |
|CUSCO        |3                     |
|CALLAO       |2                     |
|AYACUCHO     |1                     |
|HUÁNUCO      |1                     |
|TACNA        |1                     |
|PASCO        |0                     |
|AMAZONAS     |0                     |
|ÁNCASH       |0                     |
|UCAYALI      |0                     |
|PUNO         |0                     |
|ICA          |0                     |
|MADRE DE DIOS|0                     |
|HUANCAVELICA |0                     |
|MOQUEGUA     |0                     |
+-------------+----------------------+
```

**Interpretación:** el `RIGHT JOIN` sobre `v_ubicacion` lista **los 25 departamentos**, y 9 de ellos aparecen con 0 casos. Lima (137) y Cajamarca (40) concentran cerca del 77 % de los casos (177 de 229) de mendicidad y venta de niños. Lo de Cajamarca destaca porque su volumen total de denuncias es bajo (2,33 % del país, según 3c-1).

### 5f: `ORDER BY` combinado con filtros

#### 5f-1: `BETWEEN` + `IN`, evolución en la macrorregión sur

**Pregunta:** ¿Cómo evolucionaron las denuncias entre 2019 y 2025 en Arequipa, Cusco, Puno, Tacna y Moquegua?

```sql
SELECT u.departamento, ti.anio, SUM(h.valor) AS total_denuncias
FROM v_hechos h
INNER JOIN v_ubicacion u ON h.id_ubicacion = u.id_ubicacion
INNER JOIN v_tiempo ti   ON h.id_tiempo = ti.id_tiempo
WHERE u.departamento IN ('AREQUIPA', 'CUSCO', 'PUNO', 'TACNA', 'MOQUEGUA')
  AND ti.anio BETWEEN 2019 AND 2025
GROUP BY u.departamento, ti.anio
ORDER BY u.departamento ASC, ti.anio DESC
```

```
+------------+----+---------------+
|departamento|anio|total_denuncias|
+------------+----+---------------+
|AREQUIPA    |2025|300            |
|AREQUIPA    |2024|380            |
|AREQUIPA    |2023|171            |
|AREQUIPA    |2022|288            |
|AREQUIPA    |2021|190            |
|AREQUIPA    |2020|136            |
|AREQUIPA    |2019|172            |
|CUSCO       |2025|180            |
|CUSCO       |2024|140            |
|CUSCO       |2023|216            |
|CUSCO       |2022|324            |
|CUSCO       |2021|320            |
|CUSCO       |2020|189            |
|MOQUEGUA    |2025|10             |
|MOQUEGUA    |2020|9              |
|MOQUEGUA    |2019|36             |
|PUNO        |2025|170            |
|PUNO        |2024|40             |
|PUNO        |2023|315            |
|PUNO        |2022|27             |
|PUNO        |2020|9              |
|PUNO        |2019|351            |
|TACNA       |2025|90             |
|TACNA       |2024|190            |
|TACNA       |2023|72             |
|TACNA       |2022|135            |
|TACNA       |2021|50             |
|TACNA       |2020|72             |
|TACNA       |2019|108            |
+------------+----+---------------+
```

**Interpretación:** Arequipa crece de forma sostenida y llega a su máximo en 2024 (380). **Puno es muy irregular**: pasa de 351 en 2019 a 27 en 2022 y vuelve a 315 en 2023, lo que sugiere cambios en cómo se registran las denuncias más que cambios reales en el delito. Algunos años no aparecen, como Moquegua en 2021–2024, porque el `INNER JOIN` omite los años sin registros.

#### 5f-2: `LIKE` + `HAVING`, captación por ofertas o internet

**Pregunta:** ¿Qué modalidades de captación por ofertas (trabajo o estudio) o por internet acumulan más de 50 denuncias?

```sql
SELECT t.categoria, t.codigo_comision, t.descripcion_detalle, SUM(h.valor) AS acumulado_casos
FROM v_hechos h
INNER JOIN v_tipificacion t ON h.id_tipificacion = t.id_tipificacion
WHERE t.codigo_comision LIKE 'C_%'
  AND (t.descripcion_detalle LIKE '%OFERTA%' OR t.descripcion_detalle LIKE '%INTERNET%')
GROUP BY t.categoria, t.codigo_comision, t.descripcion_detalle
HAVING SUM(h.valor) > 50
ORDER BY acumulado_casos DESC
```

```
+---------+-------------------+-------------------+---------------+
|categoria|codigo_comision    |descripcion_detalle|acumulado_casos|
+---------+-------------------+-------------------+---------------+
|CAPTACIÓN|C_OFERTA DE TRABAJO|OFERTA DE TRABAJO  |3485           |
|CAPTACIÓN|C_INTERNET         |INTERNET           |240            |
|CAPTACIÓN|C_OFERTA DE ESTUDIO|OFERTA DE ESTUDIO  |86             |
+---------+-------------------+-------------------+---------------+
```

**Interpretación:** `WHERE` filtra filas antes de agrupar y `HAVING` filtra grupos después de agrupar. La **oferta de trabajo** (3 485) es 14 veces más frecuente que la captación por internet (240): de los 5 216 casos, 2 de cada 3 empezaron con una falsa oferta de empleo.

#### 5f-3: Operadores relacionales, meses pico en Lima Metropolitana

**Pregunta:** ¿Qué meses tuvieron más de 100 denuncias en la provincia de Lima, ordenados de mayor a menor?

```sql
SELECT ti.anio, ti.nombre_mes, u.provincia, SUM(h.valor) AS denuncias_mes
FROM v_hechos h
INNER JOIN v_tiempo ti   ON h.id_tiempo = ti.id_tiempo
INNER JOIN v_ubicacion u ON h.id_ubicacion = u.id_ubicacion
WHERE u.departamento = 'LIMA' AND u.provincia = 'LIMA'
GROUP BY ti.anio, ti.nombre_mes, u.provincia
HAVING SUM(h.valor) > 100
ORDER BY denuncias_mes DESC, ti.anio DESC
```

```
+----+----------+---------+-------------+
|anio|nombre_mes|provincia|denuncias_mes|
+----+----------+---------+-------------+
|2022|Agosto    |LIMA     |981          |
|2017|Abril     |LIMA     |754          |
|2021|Diciembre |LIMA     |650          |
|2022|Junio     |LIMA     |504          |
|2017|Marzo     |LIMA     |475          |
|2022|Mayo      |LIMA     |459          |
|2018|Enero     |LIMA     |408          |
|2017|Junio     |LIMA     |407          |
|2022|Diciembre |LIMA     |378          |
|2021|Agosto    |LIMA     |370          |
|2022|Abril     |LIMA     |360          |
|2020|Febrero   |LIMA     |358          |
|2018|Diciembre |LIMA     |346          |
|2022|Octubre   |LIMA     |342          |
|2019|Noviembre |LIMA     |340          |
|2018|Marzo     |LIMA     |333          |
|2021|Junio     |LIMA     |330          |
|2021|Julio     |LIMA     |320          |
|2018|Abril     |LIMA     |318          |
|2020|Setiembre |LIMA     |309          |
|2020|Octubre   |LIMA     |308          |
|2019|Setiembre |LIMA     |301          |
|2018|Junio     |LIMA     |300          |
|2017|Agosto    |LIMA     |300          |
|2018|Febrero   |LIMA     |295          |
+----+----------+---------+-------------+
only showing top 25 rows
```

**Interpretación:** el pico es **agosto de 2022 (981)**. Coincide con los 981 casos de `LIMA-COMAS-DIRCTPTIM` en 2022 (5c-4), así que probablemente se trata de una sola unidad que registró un gran volumen ese mes. 2022 aparece 6 veces entre los 25 meses con más denuncias.

### 5g: Exportación a Excel con Spark

Los resultados de 5e y 5f se guardan en un `.xlsx` usando el conector `spark-excel`. Por eso se abre `spark-shell` con `--packages com.crealytics:spark-excel_2.12:3.3.1_0.18.7`:

```scala
def guardarHojaExcel(df: DataFrame, nombreHoja: String): Unit = {
  df.write
    .format("com.crealytics.spark.excel")
    .option("header", "true")
    .option("dataAddress", s"'$nombreHoja'!A1")   // hoja y celda de inicio
    .mode("append")                               // agrega hojas al mismo archivo
    .save("C:/proyecto_bigdata/Resultados_Consultas_5e_5f.xlsx")
}
```

```
>>> EXITO! Archivo Excel generado correctamente en: C:/proyecto_bigdata/Resultados_Consultas_5e_5f.xlsx
```

Archivo generado: `Resultados_Consultas_5e_5f.xlsx` (10 KB), con 6 hojas:

| Hoja | Consulta |
|---|---|
| `5e_1_InnerJoin_Laboral` | 5e-1 |
| `5e_2_LeftJoin_MadreDios` | 5e-2 |
| `5e_3_RightJoin_Mendicidad` | 5e-3 |
| `5f_1_OrderBy_MacroSur` | 5f-1 |
| `5f_2_OrderBy_Captacion` | 5f-2 |
| `5f_3_OrderBy_PicosLima` | 5f-3 |

---

## 8. Respaldo de la base (Punto 8)

```powershell
pg_dump -U postgres -d bd_trata_personas -f C:\proyecto_bigdata\backup_trata_personas_local.sql
```

`pg_dump` genera un script SQL con la estructura (`CREATE TABLE`, claves, índices) y los datos (`COPY … FROM stdin`) de toda la base.

Resultado: `backup_trata_personas_local.sql` (1,4 MB), con las 5 tablas y sus datos, y los tipos de columna ya corregidos:

```
COPY public.dim_comisaria (id_comisaria, nombre_comisaria) FROM stdin;
COPY public.dim_tiempo (id_tiempo, anio, mes, nombre_mes, trimestre) FROM stdin;
COPY public.dim_tipificacion (id_tipificacion, categoria, codigo_comision, descripcion_detalle) FROM stdin;
COPY public.dim_ubicacion (id_ubicacion, ccdd, departamento, provincia, distrito) FROM stdin;
COPY public.hechos_denuncias (id_hecho, id_tiempo, id_ubicacion, id_comisaria, id_tipificacion, valor) FROM stdin;
```

Se usó otro nombre para **no sobrescribir** `backup_trata_personas.sql`, el respaldo original del autor. Si el entregable debe llamarse así, renombra el archivo.

Para restaurarlo en una base vacía:

```powershell
psql -U postgres -c "CREATE DATABASE bd_trata_personas;"
psql -U postgres -d bd_trata_personas -f backup_trata_personas_local.sql
```

---

## 9. Observaciones sobre los resultados

**1. Tildes y Ñ que se ven como `?` o `Â¿` en la consola.** Es un problema de visualización de la consola de Windows. En PostgreSQL los datos están bien guardados (`HUÁNUCO`, `APURÍMAC`, `ÁNCASH`) y en las tablas de Spark SQL se ven correctamente.

**2. Consulta 3c-2: promedio por comisaría en 2023–2025.** ✅ *Corregida (Corrección 3).* Desde 2023 el CSV no trae la comisaría y todo queda como `NO ESPECIFICADO`, es decir, una sola "comisaría" por año. El promedio salía igual al total anual (5 247, 6 690 y 4 580).

**3. Nombres de distritos y comisarías sin normalizar.** ⚠️ *No corregida.* Un mismo lugar o unidad aparece escrito de varias formas: `LIMA CERCADO` y `LIMA  CERCADO` (doble espacio), o `DPTO TRATA` y `DPTO.TRATA`. Además hay valores que agrupan muchos distritos en uno. Esto reparte los totales en los rankings de 5b-2, 5d-1 y 5e-1. En 5c-4, muchas comisarías aparecen con 0 en 2018 porque cambiaron de nombre.

**4. Mucho peso de `NO ESPECIFICADO` en la ubicación.** ⚠️ *No corregida; es una limitación del dato.* `LIMA > NO ESPECIFICADO > NO ESPECIFICADO` es la ubicación con más casos (7 777).

**5. Preguntas que no coincidían con lo que calcula la consulta.** ✅ *Corregida (Corrección 4).* Afectaba a 5a-2, 5b-1 y 5f-2.

**6. Valor atípico en 2023.** ℹ️ *Es un dato real.* En 5d-3, 2023 tiene un promedio de 11,14 y una desviación de 30,44 por una fila de 249 denuncias en Lima, el máximo de todo el dataset.

---

## 10. Correcciones aplicadas al proyecto

### 1. Contraseña de PostgreSQL en los scripts

- **Archivos:** `01_ETL_Postgres.scala` (línea 16) y `03_SparkSQL_Consultas.scala` (línea 20).
- **Cambio:** la contraseña del autor original se reemplazó por la de la instalación local.
- **Motivo:** sin este cambio, la conexión JDBC falla con `password authentication failed`.

### 2. Tamaño de columnas en `01_crear_tablas.sql`

**Síntoma:** el ETL se detenía al cargar `dim_ubicacion`:

```
java.sql.BatchUpdateException: Batch entry 184 INSERT INTO dim_ubicacion (...) VALUES
  (15, 'LIMA', 'LIMA', 'LOS OLIVOS-CARABAYLLO-INDEPENDENCIA-RIMAC-SMP-...-CHACLACAYO') was aborted:
ERROR: el valor es demasiado largo para el tipo character varying(100)
```

**Causa:** algunos textos del CSV superan el largo de las columnas. El `.sql` del repo estaba desactualizado: el respaldo del autor (`backup_trata_personas.sql`) muestra que en su base estas columnas eran más grandes.

**Cambio:** se ajustaron los tipos a los de la base del autor. Las claves, las restricciones `UNIQUE` y los índices no cambiaron.

| Tabla | Columna | Antes | Ahora | Máx. en el CSV |
|---|---|---|---|---|
| `dim_ubicacion` | `departamento` | `VARCHAR(100)` | `VARCHAR(150)` | 13 |
| `dim_ubicacion` | `provincia` | `VARCHAR(100)` | `VARCHAR(200)` | 22 |
| `dim_ubicacion` | `distrito` | `VARCHAR(100)` | `TEXT` | **174** |
| `dim_comisaria` | `nombre_comisaria` | `VARCHAR(150)` | `TEXT` | **168** |
| `dim_tipificacion` | `categoria` | `VARCHAR(100)` | `VARCHAR(150)` | 30 |
| `dim_tipificacion` | `codigo_comision` | `VARCHAR(100)` | `VARCHAR(200)` | 38 |
| `dim_tipificacion` | `descripcion_detalle` | `VARCHAR(150)` | `TEXT` | — |

En negrita están los valores que superaban el límite anterior. En PostgreSQL, `TEXT` no tiene límite de largo y rinde igual que `VARCHAR`.

**Efecto secundario:** el ETL falló a mitad de la carga y dejó `dim_tiempo` con 97 filas, así que hubo que recrear la base antes de volver a ejecutarlo (ver la [sección 11](#11-notas-y-problemas-comunes)).

### 3. Promedio por comisaría en `02_MapReduce_RDD.scala` (consulta 3c-2)

**Problema:** el script contaba `NO ESPECIFICADO` como si fuera una comisaría más. En 2023–2025 es el único valor, así que el promedio salía igual al total anual. En 2017 (41 denuncias) y 2021 (390) también entraba como una comisaría extra.

**Cambio:** se agregó la condición `comisaria != "NO ESPECIFICADO"` al filtro del primer MapReduce, y se agregó una nota en la salida.

```diff
- .filter(_._7 > 0)
+ .filter { case (_, _, _, comisaria, _, _, valor) => valor > 0 && comisaria != "NO ESPECIFICADO" }
```

**Efecto:** 2023–2025 dejan de aparecer. 2017 pasa de 81,436 a 84,147 y 2021 de 107,000 a 101,224. Estos valores se verificaron con SQL (ver [3c-2](#3c-2-promedio-de-denuncias-por-comisaría-y-año-triple-mapreduce)); el resto de los años no cambia.

### 4. Textos y etiquetas en `03_SparkSQL_Consultas.scala`

Las consultas calculaban bien, pero la pregunta o la etiqueta describía otra cosa:

| Consulta | Antes | Ahora | ¿Cambia el resultado? |
|---|---|---|---|
| 5a-2 | Pregunta: "perfil de edad y sexo (P3_)" | "nivel de instrucción de la víctima (P3_)", que es la categoría que realmente filtra `P3_` | No |
| 5b-1 | "promedio mensual… (ES_ / …)", columna `meses_con_registro` | "promedio de denuncias por fila…", columna `registros_con_denuncia` | Solo el nombre de la columna |
| 5f-2 | "redes sociales o internet", filtro con `%REDES%`, `%INTERNET%` y `%OFERTA%` | "ofertas (trabajo o estudio) o internet", sin `%REDES%` (no coincide con ningún valor) | No |

**Para ver las correcciones 3 y 4** hay que volver a ejecutar los scripts 02 y 03. El ETL no se repite. Antes de ejecutar el 03, borra o renombra `Resultados_Consultas_5e_5f.xlsx`.

---

## 11. Notas y problemas comunes

- **No vuelvas a ejecutar el ETL sobre la misma base.** Escribe en modo `Append`, así que las restricciones `UNIQUE` fallarán con datos duplicados. Para repetirlo, recrea la base:
  ```powershell
  psql -U postgres -c "DROP DATABASE bd_trata_personas;"
  psql -U postgres -c "CREATE DATABASE bd_trata_personas;"
  psql -U postgres -d bd_trata_personas -f 01_crear_tablas.sql
  ```
  Si `DROP DATABASE` dice que la base está en uso, primero cierra `spark-shell` con `:quit`.
- **Volver a generar el Excel:** el script 03 escribe en modo `append`. Antes de ejecutarlo otra vez, borra o renombra `Resultados_Consultas_5e_5f.xlsx`.
- **`ClassNotFoundException: com.crealytics.spark.excel` / `Failed to find data source: com.crealytics.spark.excel`:** `spark-shell` se abrió **sin** el conector. Las consultas 5a a 5f salen bien y falla solo 5g (la exportación a Excel). Cierra con `:quit` y ábrelo de nuevo así:
  ```powershell
  cd C:\proyecto_bigdata
  spark-shell --packages com.crealytics:spark-excel_2.12:3.3.1_0.18.7
  ```
  Luego vuelve a ejecutar `:load 03_SparkSQL_Consultas.scala` y `SparkSQL_TrataPersonas.main(Array())`. Si el error trae un número de línea distinto al del script actual, también conviene volver a hacer `:load`, porque se estaba ejecutando una versión anterior del archivo.
- **Guardar la salida de los scripts en archivos** (el Punto 8 pide entregar los `.scala` **y sus salidas**). Al re-ejecutar los scripts 02 y 03, hazlo así en `scala>`, una línea a la vez. Mientras corre no se ve nada en pantalla; es normal. `UTF-8` evita que las tildes se pierdan:
  ```scala
  // Script 02: MapReduce
  val out2 = new java.io.PrintStream("C:/proyecto_bigdata/salida_02_mapreduce.txt", "UTF-8")
  Console.withOut(out2) { MapReduce_TrataPersonas.main(Array()) }
  out2.close()

  // Script 03: Spark SQL (borra o renombra antes el Excel)
  val out3 = new java.io.PrintStream("C:/proyecto_bigdata/salida_03_sparksql.txt", "UTF-8")
  Console.withOut(out3) { SparkSQL_TrataPersonas.main(Array()) }
  out3.close()
  ```
  Para el ETL (01) no hace falta: su salida son 3 líneas y ya están en la [sección 4](#4-etl-csv--postgresql-punto-4).
- **Rutas fijas:** los scripts 01 y 02 leen `C:/proyecto_bigdata/trata_personas.csv`, y el 03 escribe en `C:/proyecto_bigdata/`.
- **`password authentication failed`:** la contraseña de los scripts no coincide con la de PostgreSQL (Paso 1).
- **`No suitable driver` / `ClassNotFoundException: org.postgresql.Driver`:** falta `postgresql-42.7.6.jar` en `C:\spark\jars\`. Después de copiarlo, reinicia `spark-shell`.
- **`FileNotFoundException: C:\Users\...\.scala_history (Acceso denegado)`:** se puede ignorar. Solo falla el guardado del historial de comandos.
- **`WARN ProcfsMetricsGetter` / `WARN SparkSession: Using an existing Spark session`:** son advertencias normales en Windows y dentro de `spark-shell`. No afectan el resultado.
