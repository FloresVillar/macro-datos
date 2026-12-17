# Proyecto final CC531: explicación detallada para exponerlo y defenderlo

Curso: CC531 Análisis en Macrodatos, UNI, ciclo 2026-2. Exposición: 16 de diciembre de 2026 (la entrega cierra a las 20:00).

**Fuentes revisadas.** Todo el submódulo `proyecto_final/`: README, `step1_scraper_covid.py`, `src/main/scala/Step2_ELT_Covid.scala`, `src/main/scala/Step3_ML_Covid.scala`, `sql/consultas_analiticas.sql`, `build.sbt`, `project/build.properties`, `plot_losses.py`, todo `outputs/` (3 logs, `training_losses.csv`, 3 JSON y 4 PNG) y las 16 capturas de pantalla. También las 13 diapositivas exportadas a PDF, el enunciado del final (`semana_16/Finalcc531_262.pdf.md`), la guía del clúster (`semana_15/GuiaSpark.pdf.md`) y los apuntes de `semana_16/extraccion/`.

**Cómo leerlo.** Cada cifra se contrastó con el código y los logs. Si algo no se puede comprobar con lo que hay en el repositorio, se indica. Las secciones 1 a 6 explican el proyecto, la 7 es la tabla de cumplimiento del enunciado y la 8 reúne los riesgos y las preguntas probables con respuestas veraces. La 9 resume las cifras clave.

---

## Índice

**Atajo:** [8. Riesgos](#8-riesgos) · [8.5 Preguntas probables](#85-preguntas-probables-del-docente-y-respuestas-veraces) · [9. Cifras clave](#9-cifras-clave-para-tener-a-mano)

- [0. Resumen en un minuto](#0-resumen-en-un-minuto)
- [1. Problema y datos](#1-problema-y-datos)
  - [1.1 Qué problema resuelve](#11-qué-problema-resuelve)
  - [1.2 El dataset](#12-el-dataset)
  - [1.3 Columnas del CSV crudo](#13-columnas-del-csv-crudo)
- [2. Arquitectura y flujo de punta a punta](#2-arquitectura-y-flujo-de-punta-a-punta)
  - [2.1 Infraestructura física](#21-infraestructura-física)
  - [2.2 Flujo de datos](#22-flujo-de-datos)
- [3. Explicación de cada script, bloque por bloque](#3-explicación-de-cada-script-bloque-por-bloque)
  - [3.1 `step1_scraper_covid.py`: extracción](#31-step1_scraper_covidpy-extracción)
  - [3.2 Carga del CSV a HDFS: paso manual que falta](#32-carga-del-csv-a-hdfs-paso-manual-que-falta)
  - [3.3 `build.sbt`: compilación](#33-buildsbt-compilación)
  - [3.4 `Step2_ELT_Covid.scala`: carga, base lógica, limpieza y consultas](#34-step2_elt_covidscala-carga-base-lógica-limpieza-y-consultas)
  - [3.5 `sql/consultas_analiticas.sql`](#35-sqlconsultas_analiticassql)
  - [3.6 `Step3_ML_Covid.scala`: modelos](#36-step3_ml_covidscala-modelos)
  - [3.7 `plot_losses.py`](#37-plot_lossespy)
- [4. Consultas SQL: interpretación y salidas](#4-consultas-sql-interpretación-y-salidas)
  - [Q1. Mortalidad por departamento y sexo](#q1-mortalidad-por-departamento-y-sexo-q1_departamento_sexojson-53-filas)
  - [Q2. Evolución mensual y olas](#q2-evolución-mensual-y-olas-q2_evolucion_temporaljson-49-meses)
  - [Q3. Criterio técnico por grupo etario](#q3-criterio-técnico-por-grupo-etario-q3_criterio_grupo_etariojson-44-filas)
- [5. Resultados de ML](#5-resultados-de-ml)
  - [5.1 Qué modelo hay realmente detrás de cada nombre](#51-qué-modelo-hay-realmente-detrás-de-cada-nombre)
  - [5.2 Regresión: predicción de la edad](#52-regresión-predicción-de-la-edad)
  - [5.3 Clasificación: criterio virológico](#53-clasificación-criterio-virológico)
  - [5.4 Tiempos y *speedup*](#54-tiempos-y-speedup)
  - [5.5 Por qué el clúster fue más lento](#55-por-qué-el-clúster-fue-más-lento)
  - [5.6 Por qué cambian las métricas entre clúster y un nodo](#56-por-qué-cambian-las-métricas-entre-clúster-y-un-nodo-con-la-misma-semilla)
  - [5.7 Curvas de pérdida: qué grafica realmente cada una](#57-curvas-de-pérdida-qué-grafica-realmente-cada-una)
- [6. Relación con lo visto en clase](#6-relación-con-lo-visto-en-clase)
- [7. Cumplimiento del enunciado](#7-cumplimiento-del-enunciado-requisito-por-requisito)
- [**8. Riesgos**](#8-riesgos)
  - [8.1 Riesgos ordenados por gravedad](#81-riesgos-ordenados-por-gravedad)
  - [8.2 Inconsistencias en tus diapositivas y en el README](#82-inconsistencias-en-tus-diapositivas-y-en-el-readme-que-las-respalda)
  - [8.3 Cifras sin respaldo o no verificables](#83-cifras-sin-respaldo-o-no-verificables)
  - [8.4 Demo en vivo: qué respalda el repo](#84-demo-en-vivo-diapositiva-18-qué-respalda-el-repo)
  - [8.5 Preguntas probables del docente y respuestas veraces](#85-preguntas-probables-del-docente-y-respuestas-veraces)
  - [8.6 Correcciones en tus diapositivas](#86-correcciones-en-tus-diapositivas)
- [9. Cifras clave para tener a mano](#9-cifras-clave-para-tener-a-mano)

---

## 0. Resumen en un minuto

El grupo montó un clúster de 7 máquinas virtuales (1 maestro y 6 trabajadores) con HDFS (Hadoop Distributed File System, el sistema de archivos distribuido de Hadoop), Spark 3.5.1 en modo Standalone (el gestor de recursos propio de Spark) y Hive Metastore (catálogo persistente de bases de datos y tablas). Sobre él procesó el dataset oficial *Fallecidos por COVID-19* del MINSA (Ministerio de Salud), publicado en la PNDA (Plataforma Nacional de Datos Abiertos): 220,918 registros con corte al 17-03-2024.

El flujo tiene cuatro piezas:

1. Un script en Python localiza el CSV (Comma-Separated Values, texto tabular separado por un delimitador) mediante la API (Application Programming Interface, interfaz de programación) de la PNDA y lo descarga.
2. Un programa Scala convierte el CSV a Parquet (formato binario columnar) en HDFS. Luego crea la base lógica `covid_pnda_2026` con una tabla *staging* (zona de aterrizaje del dato crudo) y una tabla de hechos limpia, y exporta tres consultas Spark SQL a JSON (JavaScript Object Notation, formato de texto estructurado).
3. Otro programa Scala lee la tabla desde el metastore y entrena modelos de regresión (edad al fallecer) y de clasificación (¿se confirmó por criterio virológico?).
4. El mismo programa se corrió en el clúster y en un solo nodo para comparar tiempos.

```mermaid
flowchart TD
    subgraph P1["Paso 1. Extracción: step1_scraper_covid.py"]
        A["Consulta la API de la PNDA"] --> B["Descarga el CSV a /tmp de master"]
        B -.->|"a mano"| C["hdfs dfs -put: CSV a HDFS"]
    end
    subgraph P2["Paso 2. Carga y transformación: Step2_ELT_Covid.scala"]
        E[("2b. stg_fallecidos_covid<br/>Parquet crudo registrado como tabla staging")]
        E -->|"2c. se lee, se limpia y se derivan variables"| G[("fact_fallecidos_covid<br/>tabla de hechos limpia (gestionada)")]
        G -->|"2d. tres consultas SQL"| H["Resultados en JSON"]
    end
    subgraph P3["Paso 3. Modelos: Step3_ML_Covid.scala"]
        I["Lee fact_fallecidos_covid desde el metastore"] --> J["Prepara variables y divide 80/20"]
        J --> K["Entrena y mide regresión y clasificación"]
    end
    P1 -->|"2a. lee el CSV y lo escribe en Parquet"| P2
    P2 --> P3
    P3 --> P4["Paso 4. Repetir en un solo nodo y comparar tiempos"]
```

La flecha punteada es el único paso manual: no está en el código. En el paso 2, los cilindros son datos guardados. La tabla *staging* no es otra copia: son los mismos archivos del Parquet crudo, registrados con nombre en el metastore. No cambia al limpiar; la tabla de hechos es otra, construida a partir de ella.

Resultados reales: el mejor modelo es Random Forest (bosque de árboles de decisión), con 68.6 % de exactitud en clasificación frente al 61.9 % que se obtiene prediciendo siempre la clase mayoritaria. En regresión, ningún modelo explica la edad: R² (coeficiente de determinación: proporción de la varianza explicada) ≈ 0.02. El clúster fue entre 1.12 y 1.60 veces **más lento** que un solo nodo, porque los datos son pequeños (unos 20 MB).

**Antes de exponer, lee la sección 8.** El README y las diapositivas afirman cosas que el código no respalda. La más grave: lo que se presenta como «MLP» (perceptrón multicapa, una red neuronal) y «SVR» (regresión de vectores de soporte) de regresión son, en el código, dos regresiones lineales.

---

## 1. Problema y datos

### 1.1 Qué problema resuelve

Construye un *pipeline* (cadena de etapas que se ejecutan una tras otra) de punta a punta sobre un clúster. Descarga el registro oficial de fallecidos por COVID-19, lo almacena de forma distribuida, lo limpia, lo cataloga como base de datos lógica, lo consulta con SQL (Structured Query Language, lenguaje de consultas) y entrena modelos de ML (*machine learning*, aprendizaje automático) con Spark MLlib (la biblioteca de ML de Spark).

Hay dos tareas predictivas:

- **Regresión:** predecir `edad` (edad al fallecer) a partir de año, mes, ola, departamento, sexo y criterio de clasificación de la muerte.
- **Clasificación binaria:** predecir `label_criterio_virologico` (1 si la muerte se confirmó por criterio virológico, 0 si no) a partir de edad, año, mes, ola, departamento y sexo.

Y tres preguntas descriptivas, respondidas con Spark SQL:

- **Q1:** ¿en qué departamentos y en qué sexo se concentró la mortalidad?
- **Q2:** ¿cómo evolucionó mes a mes?
- **Q3:** ¿con qué criterio técnico se clasificaron las muertes en cada grupo de edad?

### 1.2 El dataset

| Aspecto | Valor | Evidencia |
| :--- | :--- | :--- |
| Nombre | *Fallecidos por COVID-19 – Ministerio de Salud (MINSA)* | README §3.1 |
| Portal | PNDA, `datosabiertos.gob.pe` | URL en el README y en el scraper |
| Identificador del paquete | `b44c937b-7f6d-4165-be78-f7d55651ee28` | `step1_scraper_covid.py`, línea 4 |
| Fecha de corte | 17-03-2024 (columna `FECHA_CORTE = 20240317`) | Solo se ve en la diapositiva 5 (imagen del CSV). El README no la menciona |
| Fechas de fallecimiento | de marzo de 2020 a marzo de 2024 | `outputs/json_queries/q2_evolucion_temporal.json` |
| Filas | 220,918 | `outputs/step2_elt_cluster.log` |
| Tamaño | 20.48 MB, separado por `;` | README y diapositiva 4. Ningún log ni captura lo muestra |
| Fecha de publicación del recurso | no consta en ningún archivo | — |
| Archivo en el repo | no está: `.gitignore` excluye `*.csv` (salvo `training_losses.csv`) | `.gitignore` |

### 1.3 Columnas del CSV crudo

Los nombres salen del código y de la diapositiva 5, que muestra las primeras filas del CSV.

| Columna | Contenido | Ejemplo | Uso en el proyecto |
| :--- | :--- | :--- | :--- |
| `FECHA_CORTE` | fecha de corte de la publicación (AAAAMMDD) | 20240317 | se descarta en la tabla limpia |
| `FECHA_FALLECIMIENTO` | fecha de la muerte, texto AAAAMMDD | 20220219 | se divide en año, mes y día; define la ola |
| `EDAD_DECLARADA` | edad en años | 63 | objetivo de regresión y grupo etario |
| `SEXO` | `MASCULINO` / `FEMENINO` | MASCULINO | variable de entrada |
| `CLASIFICACION_DEF` | criterio técnico con el que se clasificó la muerte como COVID | Criterio virológico | de aquí sale la etiqueta de clasificación |
| `DEPARTAMENTO`, `PROVINCIA`, `DISTRITO` | ubicación administrativa | TUMBES / TUMBES / TUMBES | geografía |
| `UBIGEO` | código de ubicación del INEI (Instituto Nacional de Estadística e Informática): 2 dígitos de departamento, 2 de provincia y 2 de distrito | 240101 | de aquí sale `cod_departamento` |
| `UUID` | identificador del registro (UUID significa *Universally Unique Identifier*, pero en este archivo es un número, por ejemplo 203506) | 203506 | clave |

Valores de `CLASIFICACION_DEF` que aparecen en Q3: *Criterio virológico*, *Criterio SINADEF* (SINADEF: Sistema Informático Nacional de Defunciones; la COVID figura en el certificado de defunción), *serológico* (prueba de anticuerpos), *investigación epidemiológica*, *clínico*, *radiológico*, *nexo epidemiológico*, *NotiCovid* y una variante en minúsculas, `sinadef`. Las definiciones exactas son del MINSA y no están documentadas en el repo.

---

## 2. Arquitectura y flujo de punta a punta

### 2.1 Infraestructura física

Todas las VM (*virtual machines*, máquinas virtuales) corren en VirtualBox sobre **un mismo PC con Windows**. Se crearon y arrancaron desde PowerShell con `VBoxManage clonevm`, `modifyvm` y `startvm --type headless` (captura `2026-12-14 230035`). La red es *host-only* (red privada entre el anfitrión y las VM), 192.168.56.0/24.

| VM | IP | Rol | Procesos vistos con `jps` (captura `124300`) | Recursos visibles |
| :--- | :--- | :--- | :--- | :--- |
| `master` | 192.168.56.101 | maestro | NameNode, SecondaryNameNode, Master (Spark), RunJar (servicio de Hive Metastore) | 3 GB de RAM, 2 CPU (captura `230035`) |
| `node1`–`node6` | 192.168.56.102–107 (inferido del *ping* de la captura `113324` y de las IP de los executors; el README no lista las IP) | trabajadores | DataNode, Worker | unos 1.9 GB de RAM y 1 CPU en el `htop` de node1 y node6 (captura `150335`); cada *executor* recibió 1 núcleo y 1 GB (captura `150204`) |
| `single-node` | — | VM clonada de `master` para comparar | aparece «Apagada» en la captura `114228` | 4 GB, 2 CPU |

Glosario de procesos:

- **NameNode:** guarda el índice de HDFS (qué bloques forman cada archivo y en qué nodo están).
- **DataNode:** guarda los bloques.
- **Master/Worker:** son los demonios (procesos de servicio en segundo plano) de Spark Standalone.
- **Executor:** proceso de un Worker que ejecuta tareas y guarda particiones en memoria.
- **Driver:** el programa principal; reparte el trabajo.

Versiones (captura `225426`): Spark 3.5.1 (`spark-3.5.1-bin-hadoop3`) y Hive 3.1.3 instalados en `/usr/local`; Java 11 (`htop`); Scala 2.12.18 y SBT 1.9.9 (Simple Build Tool, el compilador de proyectos Scala), según `build.sbt` y `project/build.properties`. La versión de Hadoop no aparece en ninguna captura.

Diferencia con la guía del curso: la guía instala Spark 3.5.8 y usa YARN (Yet Another Resource Negotiator, el gestor de recursos de Hadoop, con procesos ResourceManager y NodeManager). El proyecto usa **Spark Standalone** (`spark://192.168.56.101:7077`): la captura `150204` muestra `StandaloneSchedulerBackend` y el `jps` no muestra ni ResourceManager ni NodeManager. El enunciado pide «en el master el NameNode y el Máster Spark, y en los nodos DataNodes y Spark Workers», que es justamente el vocabulario de Standalone. Así que la arquitectura usada cumple el enunciado. Lo que no se sostiene es que el README y la diapositiva 3 digan que corre YARN.

SSH (Secure Shell, acceso remoto cifrado): la captura `221736` muestra la generación de una llave RSA (algoritmo de criptografía de clave pública) de 3072 bits en `master` para entrar sin contraseña, y `start-all.sh` arranca los Workers de node1 a node6 por SSH (captura `124300`).

### 2.2 Flujo de datos

| # | Etapa | Programa | Entrada | Salida | Letra de ELT |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | Extracción | `step1_scraper_covid.py` (Python) | API de la PNDA | `/tmp/fallecidos_covid.csv` en el disco local de `master` | E |
| 2 | Carga del crudo a HDFS | `hdfs dfs -put` manual (**no está en el repo**) | CSV local | `hdfs:///user/hadoop/covid_raw/fallecidos_covid.csv` | L |
| 3 | Copia a Parquet y tabla staging | `Step2_ELT_Covid.scala`, bloques 1–3 | CSV en HDFS | `hdfs:///user/hadoop/covid_warehouse/raw_parquet` y tabla `stg_fallecidos_covid` | L |
| 4 | Limpieza y variables derivadas | `Step2_ELT_Covid.scala`, bloques 4–5 | `stg_fallecidos_covid` | tabla `fact_fallecidos_covid` (Parquet, en el *warehouse*) | T |
| 5 | Consultas analíticas | `Step2_ELT_Covid.scala`, bloque 6 | `fact_fallecidos_covid` | 3 carpetas JSON en `hdfs:///user/hadoop/covid_outputs/`; copias en `outputs/json_queries/` | — |
| 6 | ML, dos veces (clúster y un nodo) | `Step3_ML_Covid.scala` | `covid_pnda_2026.fact_fallecidos_covid` | tablas de métricas (logs) y `outputs/training_losses.csv` | — |
| 7 | Gráficos de pérdida | `plot_losses.py` | `training_losses.csv` | 4 PNG en `outputs/` | — |

**ELT** (Extract, Load, Transform: extraer, cargar y luego transformar) se distingue de ETL (transformar antes de cargar) en que el dato crudo se guarda tal cual (CSV y Parquet crudo) y la limpieza ocurre después, dentro del motor (Spark) y del catálogo. La ventaja es que el crudo queda disponible para rehacer la transformación sin volver a descargarlo.

**Warehouse** (almacén): la carpeta donde Spark/Hive guarda los archivos de las tablas *gestionadas*. Su ruta depende de `hive-site.xml` o de `spark.sql.warehouse.dir`. Ese archivo de configuración no está en el repo, así que la ruta exacta de `fact_fallecidos_covid` no se puede comprobar.

---

## 3. Explicación de cada script, bloque por bloque

### 3.1 `step1_scraper_covid.py`: extracción

```python
# step1_scraper_covid.py, líneas 1–22
import urllib.request, json, os, ssl, subprocess

ctx = ssl._create_unverified_context()
api_url = "https://www.datosabiertos.gob.pe/api/3/action/package_show?id=b44c937b-7f6d-4165-be78-f7d55651ee28"

req_api = urllib.request.Request(api_url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'})
data = json.loads(urllib.request.urlopen(req_api, context=ctx).read().decode('utf-8'))
resources = data['result'][0]['resources'] if isinstance(data['result'], list) else data['result']['resources']

csv_url = next(r['url'] for r in resources if r.get('format', '').upper() == 'DATA')
print("URL extraída vía Web Scraping API:", csv_url)

# Descarga con cabeceras completas de navegador (curl -L)
cmd = [
    "curl", "-L", "-k",
    "-H", "User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "-H", "Referer: https://www.datosabiertos.gob.pe/",
    "-o", "/tmp/fallecidos_covid.csv",
    csv_url
]
subprocess.run(cmd, check=True)
print("Descarga completada. Tamaño:", os.path.getsize("/tmp/fallecidos_covid.csv"), "bytes")
```

**Salida en terminal:** no hay ninguna en el repo. El script imprime la URL del CSV y su tamaño en bytes, pero no se guardó ese texto ni una captura.

| Bloque | Qué hace | Cómo | Por qué |
| :--- | :--- | :--- | :--- |
| Contexto SSL | desactiva la verificación del certificado TLS (Transport Layer Security, el cifrado de HTTPS) | `ssl._create_unverified_context()` | probablemente el certificado del portal no validaba en la VM. Contra: acepta cualquier certificado |
| Consulta a la API | pide los metadatos del dataset | `package_show` es una llamada de la API de CKAN (Comprehensive Knowledge Archive Network). El portal peruano usa DKAN, una implementación compatible | devuelve en JSON la lista de *resources* (archivos) con sus URL, sin tener que leer HTML |
| Cabecera User-Agent | se presenta como navegador | cabecera HTTP | los portales suelen rechazar clientes automáticos. Es una inferencia: no hay log de un error previo |
| `resources = ...` | toma la lista de recursos | acepta `result` como lista (DKAN) o como diccionario (CKAN) | robustez ante los dos formatos de respuesta |
| `csv_url = next(...)` | elige el primer recurso con formato «DATA» | expresión generadora con `next` | el portal etiqueta así el CSV de este dataset. Si cambia la etiqueta, `next` lanza `StopIteration` |
| Descarga | baja el CSV a `/tmp/fallecidos_covid.csv` | `curl -L` (sigue redirecciones) `-k` (ignora el certificado), con User-Agent y Referer de navegador | evitar bloqueos del portal |
| Tamaño | imprime los bytes descargados | `os.path.getsize` | verificación mínima. No hay log ni captura de esta salida |

**Lo que el script no hace:**

- No usa Spark.
- No copia nada a HDFS.

El README (Paso 2) muestra un fragmento con `urllib.request.urlretrieve(CSV_URL, LOCAL_CSV)` y dos `subprocess.run(["hdfs", "dfs", ...])` que **no existen en el archivo**. Tampoco es *web scraping* en sentido estricto (leer HTML): es consumo de una API JSON, que es válido como extracción automatizada.

### 3.2 Carga del CSV a HDFS: paso manual que falta

Para que `Step2` funcione, alguien tuvo que ejecutar a mano algo equivalente a esto (no está en el repo ni en los comandos del README):

```bash
hdfs dfs -mkdir -p /user/hadoop/covid_raw
hdfs dfs -put -f /tmp/fallecidos_covid.csv /user/hadoop/covid_raw/fallecidos_covid.csv
```

**Salida en terminal:** no hay; es un paso manual que no está en el repo.

Prueba indirecta de que se hizo: `Step2` leyó 220,918 filas de esa ruta (`step2_elt_cluster.log`, línea 2).

### 3.3 `build.sbt`: compilación

```scala
name := "cc531-covid"
version := "1.0"
scalaVersion := "2.12.18"
libraryDependencies ++= Seq(
  "org.apache.spark" %% "spark-core" % "3.5.1" % "provided",
  "org.apache.spark" %% "spark-sql" % "3.5.1" % "provided",
  "org.apache.spark" %% "spark-hive" % "3.5.1" % "provided",
  "org.apache.spark" %% "spark-mllib" % "3.5.1" % "provided"
)
```

**Salida en terminal:** no aplica; es la configuración de compilación.

- **Qué hace:** declara el proyecto y sus dependencias.
- **Cómo:** `sbt clean package` produce `target/scala-2.12/cc531-covid_2.12-1.0.jar`. JAR (Java ARchive) es el paquete con las clases compiladas.
- **Por qué `provided`:** el clúster ya tiene las librerías de Spark. El JAR lleva solo las dos clases del proyecto, es pequeño y no choca con las versiones instaladas.
- **Por qué `spark-hive`:** sin ese módulo, `enableHiveSupport()` no funciona.

### 3.4 `Step2_ELT_Covid.scala`: carga, base lógica, limpieza y consultas

#### Bloque 1. Sesión de Spark con soporte de Hive

```scala
// Step2_ELT_Covid.scala, líneas 7–13
val spark = SparkSession.builder()
  .appName("CC531_Step2_ELT_Covid19")
  .enableHiveSupport()
  .getOrCreate()

import spark.implicits._
spark.sparkContext.setLogLevel("WARN")
```

**Salida en terminal:** ninguna; este bloque solo crea la sesión.

`SparkSession` es el punto de entrada de Spark SQL. `enableHiveSupport()` conecta el catálogo de la sesión con el Hive Metastore. Así las bases y tablas creadas **persisten** entre programas. Sin él, Spark usa un catálogo en memoria que desaparece al terminar la aplicación.

La dirección del clúster no está en el código: la pasa `spark-submit --master ...`. Por eso el mismo JAR sirve para el clúster y para un nodo.

#### Bloque 2. Lectura del CSV y copia a Parquet

```scala
// Step2_ELT_Covid.scala, líneas 15–24
println("=== 1. LECTURA CSV CRUDO DESDE HDFS Y CONVERSION A PARQUET ===")
val dfRaw = spark.read
  .option("header", "true")
  .option("delimiter", ";")
  .option("inferSchema", "false")
  .csv("hdfs:///user/hadoop/covid_raw/fallecidos_covid.csv")

val rawCount = dfRaw.count()
println(s"Registros crudos leidos: $rawCount")
dfRaw.write.mode("overwrite").parquet("hdfs:///user/hadoop/covid_warehouse/raw_parquet")
```

**Salida en terminal** (`outputs/step2_elt_cluster.log`, líneas 1–2):

```text
=== 1. LECTURA CSV CRUDO DESDE HDFS Y CONVERSION A PARQUET ===
Registros crudos leidos: 220918
```

- `dfRaw` es un DataFrame: una tabla distribuida en particiones, con columnas con nombre y tipo.
- `header`: la primera línea trae los nombres de columna. `delimiter ";"`: el CSV del MINSA usa punto y coma.
- `inferSchema false`: todas las columnas se leen como texto. Esto evita una pasada extra sobre los datos para adivinar tipos y deja el crudo como copia fiel. Los tipos se fijan después, en la transformación.
- `count()` es una **acción**: obliga a Spark a ejecutar la lectura. Imprime 220,918.
- **Parquet** es un formato binario **columnar**: guarda juntos los valores de cada columna, comprimidos, con el esquema dentro del archivo. Spark puede leer solo las columnas que necesita (*column pruning*) y saltarse bloques que no cumplen un filtro (*predicate pushdown*). `overwrite` permite volver a correr el programa sin errores.

#### Bloque 3. Base de datos lógica y tabla staging

```scala
// Step2_ELT_Covid.scala, líneas 26–33
println("=== 2. CREACION DE BASE DE DATOS LOGICA EN HIVE METASTORE ===")
spark.sql("CREATE DATABASE IF NOT EXISTS covid_pnda_2026")
spark.sql("USE covid_pnda_2026")
spark.sql("""
  CREATE TABLE IF NOT EXISTS stg_fallecidos_covid
  USING PARQUET
  LOCATION 'hdfs:///user/hadoop/covid_warehouse/raw_parquet'
""")
```

**Salida en terminal** (`outputs/step2_elt_cluster.log`, línea 3):

```text
=== 2. CREACION DE BASE DE DATOS LOGICA EN HIVE METASTORE ===
```

- **Base de datos lógica:** un espacio de nombres registrado en el metastore. En disco corresponde a una carpeta `covid_pnda_2026.db` dentro del warehouse.
- **`stg_fallecidos_covid`** es una tabla **externa**: como lleva `LOCATION`, el metastore guarda solo el esquema y la ruta. Los archivos siguen en `raw_parquet`, y borrar la tabla no borra los datos.
- **`IF NOT EXISTS`:** si la tabla ya existía de una corrida anterior, se conserva su definición. No da problemas mientras el esquema del CSV no cambie.

#### Bloque 4. Limpieza, estandarización y variables derivadas

```scala
// Step2_ELT_Covid.scala, líneas 35–76
println("=== 3. LIMPIEZA, ESTANDARIZACION E INGENIERIA DE VARIABLES ===")
val dfClean = spark.table("stg_fallecidos_covid")
  .filter($"EDAD_DECLARADA".isNotNull && $"FECHA_FALLECIMIENTO".isNotNull && $"DEPARTAMENTO".isNotNull)
  .withColumn("edad", $"EDAD_DECLARADA".cast(IntegerType))
  .filter($"edad" >= 0 && $"edad" <= 115)
  .withColumn("sexo_clean", upper(trim($"SEXO")))
  .filter($"sexo_clean".isin("MASCULINO", "FEMENINO"))
  .withColumn("departamento_clean", upper(trim($"DEPARTAMENTO")))
  .withColumn("provincia_clean", upper(trim($"PROVINCIA")))
  .withColumn("distrito_clean", upper(trim($"DISTRITO")))
  .withColumn("criterio_def", trim($"CLASIFICACION_DEF"))
  .withColumn("ubigeo_num", coalesce($"UBIGEO".cast(IntegerType), lit(0)))
  .withColumn("cod_departamento", floor($"ubigeo_num" / 10000))
  .withColumn("anio_fall", substring($"FECHA_FALLECIMIENTO", 1, 4).cast(IntegerType))
  .withColumn("mes_fall", substring($"FECHA_FALLECIMIENTO", 5, 2).cast(IntegerType))
  .withColumn("dia_fall", substring($"FECHA_FALLECIMIENTO", 7, 2).cast(IntegerType))
  .filter($"anio_fall".between(2020, 2026) && $"mes_fall".between(1, 12))
  .withColumn("ola_pandemica",
    when($"anio_fall" === 2020, 1)
    .when($"anio_fall" === 2021 && $"mes_fall" <= 7, 2)
    .when($"anio_fall" === 2021 && $"mes_fall" > 7, 3)
    .when($"anio_fall" === 2022, 4)
    .otherwise(5)
  )
  .withColumn("grupo_etario",
    when($"edad" < 18, "01_MENOR_18")
    .when($"edad" < 30, "02_JOVEN_18_29")
    .when($"edad" < 60, "03_ADULTO_30_59")
    .when($"edad" < 80, "04_ADULTO_MAYOR_60_79")
    .otherwise("05_LONGEVO_80_MAS")
  )
  .withColumn("label_adulto_mayor", when($"edad" >= 60, 1.0).otherwise(0.0))
  .withColumn("label_criterio_virologico", when(lower($"criterio_def").contains("virol"), 1.0).otherwise(0.0))
  .select(
    $"UUID".as("uuid"),
    $"anio_fall", $"mes_fall", $"dia_fall", $"ola_pandemica",
    $"edad", $"grupo_etario", $"sexo_clean".as("sexo"),
    $"criterio_def", $"departamento_clean".as("departamento"),
    $"provincia_clean".as("provincia"), $"distrito_clean".as("distrito"),
    $"ubigeo_num", $"cod_departamento",
    $"label_adulto_mayor", $"label_criterio_virologico"
  )
```

**Salida en terminal** (`outputs/step2_elt_cluster.log`, línea 4):

Solo el título: la limpieza es perezosa (*lazy*) y se ejecuta recién en el bloque 5, al guardar la tabla.

```text
=== 3. LIMPIEZA, ESTANDARIZACION E INGENIERIA DE VARIABLES ===
```

Todo es *lazy* (perezoso): Spark arma un plan y lo ejecuta recién cuando una acción lo pide, aquí `saveAsTable`.

| Regla | Qué hace | Detalle técnico |
| :--- | :--- | :--- |
| Nulos críticos | descarta filas sin edad, fecha o departamento | en Spark, un campo vacío del CSV se lee como nulo |
| Edad válida | castea a entero y exige [0, 115] | un texto no numérico castea a nulo, y `nulo >= 0` no es verdadero, así que también se descarta |
| Sexo | `TRIM` (quita espacios) + `UPPER` (mayúsculas) y solo admite dos valores | — |
| Geografía | `TRIM` + `UPPER` en departamento, provincia y distrito | — |
| Criterio | solo `TRIM` | **no** pasa a mayúsculas: por eso `sinadef` (16 filas) queda separado de `Criterio SINADEF` |
| Ubigeo | castea a entero; si falla, pone 0 | `coalesce` devuelve el primer valor no nulo |
| Fecha | año, mes y día con `substring` sobre el texto AAAAMMDD | filtra años 2020–2026 y meses 1–12 |

Variables derivadas:

| Variable | Regla | Comentario |
| :--- | :--- | :--- |
| `anio_fall`, `mes_fall`, `dia_fall` | partes de la fecha | enteros |
| `ola_pandemica` | 2020 → 1; ene–jul 2021 → 2; ago–dic 2021 → 3; 2022 → 4; 2023 en adelante → 5 | regla de **calendario**, no epidemiológica (ver Q2 y sección 8) |
| `grupo_etario` | <18, 18–29, 30–59, 60–79, ≥80 | el prefijo numérico (`01_`…`05_`) hace que el orden alfabético coincida con el de edad |
| `cod_departamento` | `floor(ubigeo / 10000)` | primeros 2 dígitos del UBIGEO: 15 = Lima, 8 = Cusco (el entero pierde el cero inicial). El tipo real es BIGINT (entero de 64 bits), no INT como dice el README |
| `label_adulto_mayor` | 1.0 si edad ≥ 60 | se usa solo en Q1; no entra a ningún modelo |
| `label_criterio_virologico` | 1.0 si el criterio, en minúsculas, contiene «virol» | etiqueta de clasificación |

**Resultado de la limpieza:** 220,918 filas crudas y 220,918 limpias (log, líneas 2 y 5). **Ningún filtro eliminó filas**, aunque quedaron anomalías que los filtros no detectan:

- departamento `LIMA METROPOLITANA` (8 filas), separado de `LIMA`;
- un departamento llamado `MASCULINO` (2 filas, con columnas corridas);
- el criterio `sinadef` en minúsculas.

Todo esto se ve en los JSON de Q1 y Q3.

#### Bloque 5. Tabla de hechos

```scala
// Step2_ELT_Covid.scala, líneas 78–80
dfClean.write.mode("overwrite").saveAsTable("fact_fallecidos_covid")
val cleanCount = spark.table("fact_fallecidos_covid").count()
println(s"=== REGISTROS LIMPIOS GUARDADOS EN fact_fallecidos_covid: $cleanCount ===")
```

**Salida en terminal** (`outputs/step2_elt_cluster.log`, línea 5):

```text
=== REGISTROS LIMPIOS GUARDADOS EN fact_fallecidos_covid: 220918 ===
```

- `saveAsTable` crea una tabla **gestionada** en la base activa (`covid_pnda_2026`), con el formato por defecto de Spark (`spark.sql.sources.default`, que es Parquet). «Gestionada» significa que Spark es dueño de los archivos.
- Los archivos quedan en `<warehouse>/covid_pnda_2026.db/fact_fallecidos_covid`. El código **no** fija esa ruta. La afirmación del README de que la base está en `/user/hadoop/covid_warehouse` solo vale para el Parquet crudo.
- El `count()` siguiente vuelve a leer la tabla desde el catálogo: confirma que se escribió.

Esquema final: 16 columnas. `uuid`, `grupo_etario`, `sexo`, `criterio_def`, `departamento`, `provincia` y `distrito` son texto. `anio_fall`, `mes_fall`, `dia_fall`, `ola_pandemica`, `edad` y `ubigeo_num` son enteros. `cod_departamento` es BIGINT. Las dos etiquetas son DOUBLE.

#### Bloque 6. Tres consultas y exportación a JSON

```scala
// Step2_ELT_Covid.scala, líneas 82–105
val q1 = spark.sql("""
  SELECT departamento, sexo, COUNT(*) AS total_fallecidos,
         ROUND(AVG(edad), 2) AS edad_promedio,
         SUM(CAST(label_adulto_mayor AS INT)) AS total_adultos_mayores
  FROM fact_fallecidos_covid GROUP BY departamento, sexo ORDER BY total_fallecidos DESC
""")
q1.show(10, false)
q1.coalesce(1).write.mode("overwrite").json("hdfs:///user/hadoop/covid_outputs/q1_departamento_sexo")

val q2 = spark.sql("""
  SELECT anio_fall, mes_fall, ola_pandemica, COUNT(*) AS fallecidos_mes,
         ROUND(AVG(edad), 2) AS edad_media
  FROM fact_fallecidos_covid GROUP BY anio_fall, mes_fall, ola_pandemica ORDER BY anio_fall ASC, mes_fall ASC
""")
q2.show(12, false)
q2.coalesce(1).write.mode("overwrite").json("hdfs:///user/hadoop/covid_outputs/q2_evolucion_temporal")

val q3 = spark.sql("""
  SELECT criterio_def, grupo_etario, COUNT(*) AS total_casos,
         ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(), 2) AS porcentaje_nacional
  FROM fact_fallecidos_covid GROUP BY criterio_def, grupo_etario ORDER BY total_casos DESC
""")
q3.show(12, false)
q3.coalesce(1).write.mode("overwrite").json("hdfs:///user/hadoop/covid_outputs/q3_criterio_grupo_etario")
```

**Salida en terminal** (`outputs/step2_elt_cluster.log`, líneas 6–56):

`show(10)` y `show(12)` imprimen solo las primeras filas de cada consulta; el resultado completo está en los JSON (sección 4).

```text
+------------+---------+----------------+-------------+---------------------+
|departamento|sexo     |total_fallecidos|edad_promedio|total_adultos_mayores|
+------------+---------+----------------+-------------+---------------------+
|LIMA        |MASCULINO|61729           |65.54        |41619                |
|LIMA        |FEMENINO |35912           |67.87        |26418                |
|PIURA       |MASCULINO|8314            |65.96        |5855                 |
|CALLAO      |MASCULINO|7048            |65.89        |4843                 |
|LA LIBERTAD |MASCULINO|6984            |66.31        |4821                 |
|AREQUIPA    |MASCULINO|6196            |67.01        |4365                 |
|LAMBAYEQUE  |MASCULINO|5974            |66.24        |4165                 |
|ICA         |MASCULINO|5613            |65.59        |3748                 |
|PIURA       |FEMENINO |4938            |67.05        |3611                 |
|JUNIN       |MASCULINO|4889            |65.45        |3312                 |
+------------+---------+----------------+-------------+---------------------+
only showing top 10 rows

+---------+--------+-------------+--------------+----------+
|anio_fall|mes_fall|ola_pandemica|fallecidos_mes|edad_media|
+---------+--------+-------------+--------------+----------+
|2020     |3       |1            |181           |61.01     |
|2020     |4       |1            |5134          |65.31     |
|2020     |5       |1            |16363         |66.26     |
|2020     |6       |1            |17462         |66.14     |
|2020     |7       |1            |18501         |66.46     |
|2020     |8       |1            |17668         |66.5      |
|2020     |9       |1            |8437          |67.18     |
|2020     |10      |1            |4471          |67.09     |
|2020     |11      |1            |3229          |67.42     |
|2020     |12      |1            |3885          |67.72     |
|2021     |1       |2            |11175         |66.94     |
|2021     |2       |2            |18645         |65.78     |
+---------+--------+-------------+--------------+----------+
only showing top 12 rows

+-------------------------------------+---------------------+-----------+-------------------+
|criterio_def                         |grupo_etario         |total_casos|porcentaje_nacional|
+-------------------------------------+---------------------+-----------+-------------------+
|Criterio virológico                  |04_ADULTO_MAYOR_60_79|40777      |18.46              |
|Criterio SINADEF                     |04_ADULTO_MAYOR_60_79|31275      |14.16              |
|Criterio virológico                  |03_ADULTO_30_59      |24510      |11.09              |
|Criterio serológico                  |04_ADULTO_MAYOR_60_79|21835      |9.88               |
|Criterio SINADEF                     |03_ADULTO_30_59      |18054      |8.17               |
|Criterio virológico                  |05_LONGEVO_80_MAS    |17746      |8.03               |
|Criterio SINADEF                     |05_LONGEVO_80_MAS    |15501      |7.02               |
|Criterio serológico                  |03_ADULTO_30_59      |12230      |5.54               |
|Criterio serológico                  |05_LONGEVO_80_MAS    |8165       |3.70               |
|Criterio investigación Epidemiológica|04_ADULTO_MAYOR_60_79|5542       |2.51               |
|Criterio clínico                     |04_ADULTO_MAYOR_60_79|3601       |1.63               |
|Criterio investigación Epidemiológica|03_ADULTO_30_59      |2930       |1.33               |
+-------------------------------------+---------------------+-----------+-------------------+
only showing top 12 rows
```

**Capturas del repo.** Step2 en el clúster, títulos, conteos y las dos primeras consultas (`Captura de pantalla 2026-12-15 154229.png`):

![Salida de Step2 en el clúster](<../proyecto_final/Captura de pantalla 2026-12-15 154229.png>)

Las tres consultas en `sql/consultas_analiticas.sql` y los archivos generados en `outputs/` (`Captura de pantalla 2026-12-15 160642.png`):

![Consultas SQL y archivos de salida](<../proyecto_final/Captura de pantalla 2026-12-15 160642.png>)

- Cada consulta se ejecuta con `spark.sql` sobre la tabla del catálogo.
- `show(10)` o `show(12)` imprime solo las primeras filas. Por eso el log está truncado, y por eso el README y las diapositivas interpretan mal el pico de la segunda ola (ver Q2).
- `coalesce(1)` junta el resultado en una partición para escribir **un solo archivo**. Es razonable para resultados de 44 a 53 filas.
- El formato es *JSON Lines* (un objeto JSON por línea), no un arreglo JSON.
- Spark escribe una **carpeta** por consulta en HDFS. Cómo llegaron los archivos a `outputs/json_queries/*.json` no está en el repo; probablemente con `hdfs dfs -get` o `-getmerge`. La captura `160642` los muestra creados a las 20:52–20:53, hora de la VM.

### 3.5 `sql/consultas_analiticas.sql`

Contiene, en SQL puro:

- `CREATE DATABASE` y `USE`;
- la tabla staging externa;
- un CTAS (CREATE TABLE AS SELECT: crear una tabla a partir del resultado de una consulta) que replica la limpieza del bloque 4;
- las tres consultas.

Es el «script de Spark SQL con sentencias de creación, carga y transformación» que pide el enunciado. Tiene dos diferencias pequeñas con el Scala: no filtra meses fuera de 1–12, y usa `LIKE '%virol%'` en vez de `contains` (equivalentes).

**Ningún programa del repo lo ejecuta.** Las tablas y los JSON salieron del Scala. La captura `160642`, presentada en el README como «validación», muestra el archivo escrito con `cat <<EOF` y listado con `tail` y `ls`, no ejecutado. Si se corriera ahora con `spark-sql -f`, el CTAS no haría nada por el `IF NOT EXISTS`, y las tres consultas sí devolverían resultados.

### 3.6 `Step3_ML_Covid.scala`: modelos

#### Bloque 1. Lectura desde la base lógica

```scala
// Step3_ML_Covid.scala, líneas 13–20
val spark = SparkSession.builder().appName("CC531_Step3_ML_Covid19").enableHiveSupport().getOrCreate()
import spark.implicits._
spark.sparkContext.setLogLevel("WARN")

val df = spark.table("covid_pnda_2026.fact_fallecidos_covid")
  .filter($"edad".isNotNull && $"sexo".isNotNull && $"criterio_def".isNotNull && $"departamento".isNotNull)
  .repartition(12).cache()
println(s"=== REGISTROS CARGADOS DESDE BD LOGICA covid_pnda_2026: ${df.count()} ===")
```

**Salida en terminal** (`outputs/step3_ml_cluster.log`, línea 1):

```text
=== REGISTROS CARGADOS DESDE BD LOGICA covid_pnda_2026: 220918 ===
```

- **Qué es `spark`:** un objeto `SparkSession`, la **sesión de Spark**. Es el punto de entrada del programa a Spark 3.5.1: con él se leen tablas (`spark.table`), se ejecuta SQL (`spark.sql`) y se crean DataFrames. Vive dentro del *driver*, el proceso que ejecuta el `main` y reparte el trabajo a los executors de los workers. `enableHiveSupport()` le conecta el catálogo del Hive Metastore, y por eso puede abrir la tabla **por su nombre**, sin dar la ruta en HDFS.
- Cumple lo que pide el enunciado: los datos de ML salen **de la base de datos creada**, no del CSV. La tabla que lee es `fact_fallecidos_covid`, la tabla de hechos limpia que creó Step2.
- Además prueba que el metastore funciona. Esta es otra aplicación de Spark, distinta de la que creó la tabla. Si el catálogo fuera en memoria, la tabla no existiría y el programa fallaría.
- `repartition(12)` reparte las filas en 12 particiones: 2 por núcleo con 6 executors de 1 núcleo.
- `cache()` guarda el resultado en memoria, porque se reutiliza en unos 10 entrenamientos. El `count()` materializa la caché: 220,918 filas.

#### Bloque 2. Preparación de variables: dos *pipelines*

Un *Pipeline* de MLlib encadena etapas de transformación que se ajustan (`fit`) y se aplican (`transform`) juntas.

```scala
// Step3_ML_Covid.scala, líneas 22–38
val idxSexo = new StringIndexer().setInputCol("sexo").setOutputCol("sexo_idx").setHandleInvalid("keep")
val idxCrit = new StringIndexer().setInputCol("criterio_def").setOutputCol("crit_idx").setHandleInvalid("keep")
val idxDept = new StringIndexer().setInputCol("departamento").setOutputCol("dept_idx").setHandleInvalid("keep")

val oheReg = new OneHotEncoder().setInputCols(Array("sexo_idx", "crit_idx", "dept_idx")).setOutputCols(Array("sexo_vec", "crit_vec", "dept_vec"))
val asmReg = new VectorAssembler().setInputCols(Array("anio_fall", "mes_fall", "ola_pandemica", "cod_departamento", "sexo_vec", "crit_vec", "dept_vec")).setOutputCol("raw_f")
val sclReg = new StandardScaler().setInputCol("raw_f").setOutputCol("features").setWithStd(true).setWithMean(false)
val dfReg = new Pipeline().setStages(Array(idxSexo, idxCrit, idxDept, oheReg, asmReg, sclReg)).fit(df).transform(df).select($"features", $"edad".cast("double").as("label")).cache()
val Array(trainReg, testReg) = dfReg.randomSplit(Array(0.8, 0.2), seed = 42)
trainReg.cache(); testReg.cache()

val oheClf = new OneHotEncoder().setInputCols(Array("sexo_idx", "dept_idx")).setOutputCols(Array("sexo_vec", "dept_vec"))
val asmClf = new VectorAssembler().setInputCols(Array("edad", "anio_fall", "mes_fall", "ola_pandemica", "cod_departamento", "sexo_vec", "dept_vec")).setOutputCol("raw_f")
val sclClf = new StandardScaler().setInputCol("raw_f").setOutputCol("features").setWithStd(true).setWithMean(false)
val dfClf = new Pipeline().setStages(Array(idxSexo, idxDept, oheClf, asmClf, sclClf)).fit(df).transform(df).select($"features", $"label_criterio_virologico".as("label")).cache()
val Array(trainClf, testClf) = dfClf.randomSplit(Array(0.8, 0.2), seed = 42)
trainClf.cache(); testClf.cache()
```

**Salida en terminal:** ninguna; este bloque solo prepara los datos.

| Etapa | Qué hace | Por qué así |
| :--- | :--- | :--- |
| `StringIndexer` | convierte cada texto en un índice numérico (el más frecuente recibe 0) | los modelos solo aceptan números. `handleInvalid("keep")` manda las categorías no vistas a un índice extra en vez de fallar |
| `OneHotEncoder` (codificación *one-hot*) | convierte el índice en un vector de 0 y 1, una posición por categoría | evita que el modelo trate «departamento 14» como mayor que «departamento 3» |
| `VectorAssembler` | une las columnas numéricas y los vectores en un solo vector `raw_f` | MLlib espera una única columna de características |
| `StandardScaler` | divide cada componente por su desviación estándar | pone las variables en escalas comparables, importante para KNN y los optimizadores. `withMean(false)` no resta la media porque eso volvería densos los vectores *one-hot*, que son dispersos (casi todo ceros) |

| Aspecto | Pipeline de regresión | Pipeline de clasificación |
| :--- | :--- | :--- |
| Etiqueta | `edad` (como double) | `label_criterio_virologico` |
| Numéricas | `anio_fall`, `mes_fall`, `ola_pandemica`, `cod_departamento` | `edad`, `anio_fall`, `mes_fall`, `ola_pandemica`, `cod_departamento` |
| Categóricas *one-hot* | sexo, criterio, departamento | sexo, departamento (el criterio no entra: es el objetivo) |
| Tamaño del vector (cálculo propio, el log no lo imprime) | unas 42 posiciones (4 + 2 + 9 + 27) | unas 34 posiciones (5 + 2 + 27) |

El tamaño sale de 2 sexos, 9 criterios y 27 valores de departamento (los 25 reales más las dos anomalías). Con `keep`, el indexador añade una categoría «desconocida» y el codificador descarta la última, así que n categorías dan n posiciones.

**«Una única columna de características», fila por fila.** Los modelos de MLlib no leen varias columnas de entrada: leen una sola columna, `features`, que en **cada fila** guarda un vector con todos los datos de entrada de esa fila, y una columna `label` con lo que se quiere predecir. La tabla preparada sigue teniendo 220,918 filas, una por fallecido; no hay un vector único para todo el dataset. Todos los vectores tienen el mismo largo y cada posición significa lo mismo en todas las filas (por ejemplo, la primera siempre es el año). Ejemplo ilustrativo de una fila:

| Antes: columnas de la tabla | Después: lo que recibe el modelo |
| :--- | :--- |
| `anio_fall` 2021 · `mes_fall` 4 · `ola_pandemica` 2 · `cod_departamento` 20 · `sexo` MASCULINO · `criterio_def` Criterio virológico · `departamento` PIURA · `edad` 63 | `features` = `[2021, 4, 2, 20, 1, 0, …]` (≈ 42 posiciones, luego escaladas) · `label` = 63 |

Los modelos no indican qué columnas usar: toman por defecto `features` y `label`, y por eso el código las nombra así.

**Ejemplo de *one-hot* con los departamentos reales.** `StringIndexer` numera por frecuencia (totales de la consulta Q1):

| Departamento | Fallecidos | Índice |
| :--- | ---: | :---: |
| LIMA | 97,641 | 0 |
| PIURA | 13,252 | 1 |
| LA LIBERTAD | 11,096 | 2 |
| CALLAO | 10,968 | 3 |
| AREQUIPA | 10,695 | 4 |

*Por qué no basta el índice.* Un modelo lineal predice «edad = b + w × valor + …». Si el departamento entrara como índice, habría **un solo peso `w`** para todos. Con un `w` ilustrativo de 0.5 años:

| Departamento | Índice | Lo que suma a la edad predicha |
| :--- | :---: | :---: |
| LIMA | 0 | 0 × 0.5 = **0** |
| PIURA | 1 | 1 × 0.5 = **0.5** |
| LA LIBERTAD | 2 | 2 × 0.5 = **1.0** |
| CALLAO | 3 | 3 × 0.5 = **1.5** |
| AREQUIPA | 4 | 4 × 0.5 = **2.0** |

Quedan forzados escalones iguales en un orden arbitrario (el de la frecuencia, no algo relacionado con la edad), y todos los departamentos quedan amarrados al mismo peso. No es que el modelo «memorice»: le impone a la variable un orden y una proporción que no tiene. Técnicamente, el departamento es una **variable categórica nominal** (sin orden) y el índice la trataría como numérica.

*Con one-hot.* Cada departamento tiene su casillero (1 si la fila es de ese departamento, 0 si no) y **su propio peso**. Con pesos ilustrativos Lima +0.3, Piura −0.8, La Libertad +0.1, Callao +1.2 y Arequipa −0.4:

| Departamento | Vector *one-hot* (Lima, Piura, La Libertad, Callao, Arequipa, …) | Lo que suma a la edad predicha |
| :--- | :---: | :---: |
| LIMA | `[1, 0, 0, 0, 0, …]` | 1 × 0.3 = **+0.3** |
| PIURA | `[0, 1, 0, 0, 0, …]` | 1 × (−0.8) = **−0.8** |
| LA LIBERTAD | `[0, 0, 1, 0, 0, …]` | 1 × 0.1 = **+0.1** |
| CALLAO | `[0, 0, 0, 1, 0, …]` | 1 × 1.2 = **+1.2** |
| AREQUIPA | `[0, 0, 0, 0, 1, …]` | 1 × (−0.4) = **−0.4** |

En cada fila todos los casilleros valen 0 menos uno, así que solo cuenta el peso del departamento de esa fila: ajustar el de Callao no mueve el de Lima. Los pesos se siguen ajustando todos juntos (y la regularización *elastic net* los encoge hacia cero), pero desaparece el amarre artificial del índice. En los árboles el problema del índice es menor, porque cortan con preguntas como «¿índice ≤ 2?», aunque esa pregunta junta a Lima, Piura y La Libertad solo por tener números vecinos.

Con `sexo`, de dos valores: MASCULINO (índice 0) → `[1, 0]`; FEMENINO (1) → `[0, 1]`; un valor no visto (2, por `keep`) → `[0, 0]`, porque el codificador descarta la última categoría (`dropLast`).

Dos observaciones de método:

1. **Fuga de datos menor.** El pipeline se ajusta con `fit(df)` sobre **todos** los datos, y el `randomSplit` se hace después. El escalador calcula su desviación estándar incluyendo el conjunto de prueba. El efecto es despreciable con 220 mil filas, pero el README afirma lo contrario: que se ajustó «exclusivamente sobre entrenamiento para evitar fuga de datos».
2. **Redundancia.** `cod_departamento` entra como número **y** el departamento entra como *one-hot*. Como número, el código no tiene orden real; los árboles lo toleran, los modelos lineales no le sacan provecho.

#### Bloque 3. División y evaluadores

```scala
// Step3_ML_Covid.scala, líneas 30–31
val Array(trainReg, testReg) = dfReg.randomSplit(Array(0.8, 0.2), seed = 42)
trainReg.cache(); testReg.cache()

// Step3_ML_Covid.scala, líneas 37–38
val Array(trainClf, testClf) = dfClf.randomSplit(Array(0.8, 0.2), seed = 42)
trainClf.cache(); testClf.cache()

// Step3_ML_Covid.scala, líneas 40–46
val evalRMSE = new RegressionEvaluator().setLabelCol("label").setPredictionCol("prediction").setMetricName("rmse")
val evalMAE  = new RegressionEvaluator().setLabelCol("label").setPredictionCol("prediction").setMetricName("mae")
val evalR2   = new RegressionEvaluator().setLabelCol("label").setPredictionCol("prediction").setMetricName("r2")
val evalAcc  = new MulticlassClassificationEvaluator().setLabelCol("label").setPredictionCol("prediction").setMetricName("accuracy")
val evalF1   = new MulticlassClassificationEvaluator().setLabelCol("label").setPredictionCol("prediction").setMetricName("f1")
val evalPrec = new MulticlassClassificationEvaluator().setLabelCol("label").setPredictionCol("prediction").setMetricName("weightedPrecision")
val evalRec  = new MulticlassClassificationEvaluator().setLabelCol("label").setPredictionCol("prediction").setMetricName("weightedRecall")
```

**Salida en terminal:** ninguna; la división y los evaluadores no imprimen nada.

- **Validación *hold-out*:** `randomSplit` asigna cada fila al azar, con 80 % de probabilidad a entrenamiento y 20 % a prueba. Hay dos divisiones, una para regresión y otra para clasificación. Las cifras «~176,734 / ~44,184» del README son el 80/20 teórico; el tamaño real del split no se imprimió.
- **La semilla (`seed = 42`)** fija el punto de partida del generador de números aleatorios para que el azar se repita igual en cada corrida (reproducibilidad). El 42 es una convención; cualquier número fijo sirve. En Step3 aparece en cuatro lugares:

  | Dónde | Qué hace aleatorio |
  | :--- | :--- |
  | `randomSplit(Array(0.8, 0.2), seed = 42)` (este bloque) | qué filas van a entrenamiento y cuáles a prueba |
  | `.setSeed(42)` en `MultilayerPerceptronClassifier` (bloque 4) | los pesos iniciales de la red |
  | `.setSeed(42)` en `RandomForestRegressor` y `RandomForestClassifier` (bloque 6) | la muestra de filas de cada árbol y las variables que prueba en cada corte |
  | `sample(false, 0.03, 42)` (bloque 7) | las filas de entrenamiento que usa KNN |

  Las regresiones lineales y `LinearSVC` no llevan semilla: no tienen nada aleatorio. La semilla solo garantiza el mismo resultado si las filas llegan en el mismo orden y con el mismo particionado; entre el clúster y un nodo eso cambia, y por eso los conjuntos de prueba salieron distintos (ver 5.6).
- **Métricas de regresión:** RMSE (*root mean squared error*, raíz del error cuadrático medio, en años; castiga más los errores grandes), MAE (*mean absolute error*, error absoluto medio, en años) y R² (coeficiente de determinación: fracción de la varianza de la edad que explica el modelo; 0 equivale a predecir siempre la media, y un valor negativo es peor que eso). **No se calcula MSE** (*mean squared error*), aunque el enunciado lo pide. Es RMSE² (ver 5.2).
- **Métricas de clasificación:** accuracy (exactitud: aciertos sobre total). Precision, recall y F1 son **ponderadas**: se calculan por clase y se promedian según cuántas filas tiene cada clase. Una consecuencia matemática: el *recall* ponderado siempre es igual a la exactitud, por eso esas dos columnas coinciden en todas las filas de la tabla. F1 es la media armónica de precisión y *recall*.

#### Bloque 4. Regresión lineal *elastic net* y MLP clasificador

El código llama «MLP» a todo este bloque, pero contiene dos modelos. Los nombres de las variables del código no describen el algoritmo; esta es la correspondencia:

| Nombre en el repo | Nombre en este md | Qué es en realidad |
| :--- | :--- | :--- |
| `modelMlpReg` | `modelLinealEN` | regresión lineal *elastic net* entrenada (predice la edad) |
| `pMlpR` | `predLinealEN` | predicciones de esa regresión lineal sobre `testReg` |
| `mlpRmse`, `mlpMae`, `mlpR2` | `linealEnRmse`, `linealEnMae`, `linealEnR2` | métricas de la regresión lineal, comparando la edad predicha con la real en `testReg`: **RMSE** (raíz del error cuadrático medio) = cuántos años se equivoca en promedio, castigando más los errores grandes; 15.7424 en el clúster · **MAE** (error absoluto medio) = el promedio simple de cuántos años se equivoca; 12.3878 · **R²** (coeficiente de determinación) = qué fracción de la variación de la edad explica el modelo (1 es perfecto; 0, igual que predecir siempre la edad media); 0.0141, o sea, cerca del 1.4 % |
| `t0Mlp`, `tMlp` | `t0Bloque4`, `tBloque4` | inicio y duración del bloque, con los dos modelos juntos |
| `pMlpC` | `pMlpC` (sin cambio) | predicciones del MLP clasificador, que sí es un MLP, sobre `testClf` |
| `mlpAcc`, `mlpF1`, `mlpPrec`, `mlpRec` | sin cambio | métricas del MLP clasificador |

También se corrigieron los textos que imprime y escribe el bloque:

| En el repo (y en los logs y el CSV) | En este md |
| :--- | :--- |
| `>>> ENTRENANDO MODELO 1: MULTILAYER PERCEPTRON (MLP) <<<` | `>>> ENTRENANDO BLOQUE 4: REGRESION LINEAL ELASTIC NET + MLP CLASIFICADOR <<<` |
| `MLP,<iteración>,<pérdida>` en `training_losses.csv` | `LinealElasticNet,<iteración>,<pérdida>` |
| `[MLP] Epoca 1/20 - Loss MSE: ...` | `[Lineal EN] Iteracion 1/20 - Funcion objetivo: ...` |

**Ojo:** el repo, `outputs/step3_ml_cluster.log`, `outputs/step3_ml_singlenode.log` y `training_losses.csv` siguen con los nombres y textos originales («MLP», «Epoca»). Si el docente abre el `.scala` o los logs, verá esos.

```scala
// Step3_ML_Covid.scala, líneas 50–63, con nombres y textos corregidos (ver la tabla de arriba)
// 1. Regresión lineal elastic net + MLP clasificador
println("\n>>> ENTRENANDO BLOQUE 4: REGRESION LINEAL ELASTIC NET + MLP CLASIFICADOR <<<")
val t0Bloque4 = System.nanoTime()
val modelLinealEN = new LinearRegression().setMaxIter(20).setRegParam(0.05).setElasticNetParam(0.2).fit(trainReg)
modelLinealEN.summary.objectiveHistory.zipWithIndex.foreach { case (loss, idx) =>
  lossWriter.println(s"LinealElasticNet,${idx + 1},$loss")
  if ((idx + 1) % 5 == 0 || idx == 0) println(f"  [Lineal EN] Iteracion ${idx + 1}%2d/20 - Funcion objetivo: $loss%.6f")
}
val predLinealEN = modelLinealEN.transform(testReg)
val (linealEnRmse, linealEnMae, linealEnR2) = (evalRMSE.evaluate(predLinealEN), evalMAE.evaluate(predLinealEN), evalR2.evaluate(predLinealEN))
val nFeatClf = trainClf.first().getAs[Vector]("features").size
val pMlpC = new MultilayerPerceptronClassifier().setLayers(Array(nFeatClf, 16, 8, 2)).setBlockSize(128).setSeed(42).setMaxIter(20).fit(trainClf).transform(testClf)
val (mlpAcc, mlpF1, mlpPrec, mlpRec) = (evalAcc.evaluate(pMlpC), evalF1.evaluate(pMlpC), evalPrec.evaluate(pMlpC), evalRec.evaluate(pMlpC))
val tBloque4 = (System.nanoTime() - t0Bloque4) / 1e9
```

**Salida en terminal** (`outputs/step3_ml_cluster.log`, líneas 3–8):

El log muestra los textos originales del repo («MLP», «Epoca»). Son las iteraciones de la regresión lineal *elastic net*. Las métricas no se imprimen aquí sino al final, en las tablas del bloque 8 (fila «Multilayer Perceptron»: regresión lineal en la tabla 1 y MLP clasificador en la tabla 2).

```text
>>> ENTRENANDO MODELO 1: MULTILAYER PERCEPTRON (MLP) <<<
  [MLP] Epoca  1/20 - Loss MSE: 0,500000
  [MLP] Epoca  5/20 - Loss MSE: 0,495109
  [MLP] Epoca 10/20 - Loss MSE: 0,494456
  [MLP] Epoca 15/20 - Loss MSE: 0,494405
  [MLP] Epoca 20/20 - Loss MSE: 0,494403
```

**Lo que predice el bloque.** El código sí predice: `transform` agrega a cada fila de prueba una columna `prediction`. Pero **no imprime ninguna predicción fila por fila**: las compara con `label` y solo muestra el resumen, en las tablas finales del programa (bloque 8). Las filas de este bloque, en el clúster (`outputs/step3_ml_cluster.log`):

| Tarea | Qué predice | Fila del log | Resultado |
| :--- | :--- | :--- | :--- |
| Regresión | la edad de cada fallecido de prueba | «Multilayer Perceptron» (tabla 1, línea 36) | RMSE 15.7424 · MAE 12.3878 · R² 0.0141: se equivoca en unos 12 años en promedio |
| Clasificación | si cada fallecido de prueba fue virológico (1.0) o no (0.0) | «Multilayer Perceptron» (tabla 2, línea 46) | exactitud 0.6188 · F1 0.4731 · precisión 0.3830: predice casi siempre «no virológico» |

Curva del repo (`outputs/mlp_loss.png`, corrida de un nodo):

![Curva de pérdida «MLP» (regresión lineal elastic net)](<../proyecto_final/outputs/mlp_loss.png>)

- **Regresión:** **no hay red neuronal.** Es una **regresión lineal con regularización *elastic net***: penaliza el tamaño de los coeficientes mezclando L1 (suma de valores absolutos, 20 %) y L2 (suma de cuadrados, 80 %), con fuerza 0.05.
  - **Qué es la regularización.** Es un castigo que se suma al error para que el modelo no use coeficientes (pesos) grandes. Sin ella, la regresión solo busca el menor error en entrenamiento y puede apoyarse en pesos enormes que se ajustan al ruido. Spark minimiza:

    > error cuadrático medio / 2 + **λ** × [ **α** × (suma de |pesos|) + (1 − α) / 2 × (suma de pesos²) ]

    | Parámetro en el código | Símbolo | Valor | Qué controla |
    | :--- | :---: | :---: | :--- |
    | `setRegParam(0.05)` | λ | 0.05 | **Cuánto** se castiga: 0 es sin regularización; cuanto más grande, más se encogen los pesos |
    | `setElasticNetParam(0.2)` | α | 0.2 | **Cómo** se castiga: la mezcla entre L1 (α = 1) y L2 (α = 0). Aquí, 20 % L1 y 80 % L2 |

    | Tipo | Castigo | Efecto en los pesos |
    | :--- | :--- | :--- |
    | **L1** (*lasso*) | suma de valores absolutos | puede dejar pesos **exactamente en 0**: descarta variables |
    | **L2** (*ridge*) | suma de cuadrados | **encoge** todos los pesos sin anularlos; reparte el peso entre variables parecidas |
    | ***Elastic net*** | mezcla de los dos | encoge y además puede anular algunos |

    En este proyecto viene bien por la redundancia del bloque 2: el departamento entra dos veces (`cod_departamento` y su *one-hot*) y hay 27 columnas de departamento; L2 evita que pesos de columnas parecidas se disparen en direcciones opuestas. Por eso, en el ejemplo *one-hot* del bloque 2, los pesos tienden a quedar pequeños. La regularización no arregla que las variables casi no expliquen la edad (R² ≈ 0.014, ver 5.2). Los otros modelos lineales usan solo L2 con λ = 0.1: la regresión Huber y `LinearSVC` (bloque 5).
  - Con L1 presente, Spark la optimiza con OWL-QN (Orthant-Wise Limited-memory Quasi-Newton), una variante de L-BFGS (Limited-memory Broyden–Fletcher–Goldfarb–Shanno, método de optimización de segundo orden aproximado) que admite el término L1.
  - `objectiveHistory` es el valor de la función objetivo en cada iteración, y es lo que se guarda como «MLP» en el CSV y se grafica como «Curva de pérdida – MLP».
  - Spark MLlib no tiene un regresor MLP.
- **Clasificación:** sí es un MLP (*Multilayer Perceptron*, perceptrón multicapa) real.
  - Capas: entrada de unas 34 neuronas, ocultas de 16 y 8 (activación sigmoide), salida de 2 (*softmax*, que convierte las salidas en probabilidades). Optimizador L-BFGS, solo 20 iteraciones, `blockSize` 128 (filas apiladas por bloque para operar con matrices).
  - Su pérdida **no se registra** en ninguna parte.
  - Como se ve en 5.3, el modelo terminó prediciendo siempre la misma clase.

#### Bloque 5. Regresión lineal Huber y LinearSVC

El código llama «SVR / SVM» a todo este bloque, pero contiene dos modelos:

| Nombre en el repo | Nombre en este md | Qué es en realidad |
| :--- | :--- | :--- |
| `modelSvrReg` | `modelLinealHuber` | regresión lineal con pérdida Huber entrenada (predice la edad) |
| `pSvrR` | `predLinealHuber` | predicciones de esa regresión lineal sobre `testReg` |
| `svrRmse`, `svrMae`, `svrR2` | `linealHuberRmse`, `linealHuberMae`, `linealHuberR2` | métricas de la regresión lineal Huber, comparando la edad predicha con la real en `testReg`: RMSE 15.8296 · MAE 12.3857 · R² 0.0032 en el clúster (qué mide cada una: ver la tabla del bloque 4) |
| `t0Svr`, `tSvr` | `t0Bloque5`, `tBloque5` | inicio y duración del bloque, con los dos modelos juntos |
| `pSvrC` | sin cambio | predicciones de `LinearSVC` (este sí es una SVM lineal) sobre `testClf` |
| `svrAcc`, `svrF1`, `svrPrec`, `svrRec` | sin cambio | métricas de `LinearSVC` |

También se corrigieron los textos que imprime y escribe la regresión:

| En el repo (y en los logs y el CSV) | En este md |
| :--- | :--- |
| `>>> ENTRENANDO MODELO 2: SUPPORT VECTOR REGRESSION / SVM (SVR) <<<` | `>>> ENTRENANDO BLOQUE 5: REGRESION LINEAL HUBER + LINEARSVC <<<` |
| `SVR,<iteración>,<pérdida>` en `training_losses.csv` | `LinealHuber,<iteración>,<pérdida>` |
| `[SVR] Iteracion 1/20 - Loss Huber: ...` | `[Lineal Huber] Iteracion 1/20 - Funcion objetivo: ...` |

**Ojo:** el repo, los logs y `training_losses.csv` siguen con los nombres y textos originales («SVR»).

```scala
// Step3_ML_Covid.scala, líneas 65–77, con nombres y textos de la regresión corregidos (ver la tabla de arriba)
// 2. Regresión lineal Huber + LinearSVC
println("\n>>> ENTRENANDO BLOQUE 5: REGRESION LINEAL HUBER + LINEARSVC <<<")
val t0Bloque5 = System.nanoTime()
val modelLinealHuber = new LinearRegression().setMaxIter(20).setRegParam(0.1).setLoss("huber").fit(trainReg)
modelLinealHuber.summary.objectiveHistory.zipWithIndex.foreach { case (loss, idx) =>
  lossWriter.println(s"LinealHuber,${idx + 1},$loss")
  if ((idx + 1) % 5 == 0 || idx == 0) println(f"  [Lineal Huber] Iteracion ${idx + 1}%2d/20 - Funcion objetivo: $loss%.6f")
}
val predLinealHuber = modelLinealHuber.transform(testReg)
val (linealHuberRmse, linealHuberMae, linealHuberR2) = (evalRMSE.evaluate(predLinealHuber), evalMAE.evaluate(predLinealHuber), evalR2.evaluate(predLinealHuber))
val pSvrC = new LinearSVC().setMaxIter(20).setRegParam(0.1).fit(trainClf).transform(testClf)
val (svrAcc, svrF1, svrPrec, svrRec) = (evalAcc.evaluate(pSvrC), evalF1.evaluate(pSvrC), evalPrec.evaluate(pSvrC), evalRec.evaluate(pSvrC))
val tBloque5 = (System.nanoTime() - t0Bloque5) / 1e9
```

**Salida en terminal** (`outputs/step3_ml_cluster.log`, líneas 10–15):

Textos originales del repo («SVR»): son las iteraciones de la regresión lineal Huber. Sus métricas están en las tablas del bloque 8 (fila «Support Vector Reg.» en la tabla 1 y «Support Vector Machine», es decir `LinearSVC`, en la tabla 2).

```text
>>> ENTRENANDO MODELO 2: SUPPORT VECTOR REGRESSION / SVM (SVR) <<<
  [SVR] Iteracion  1/20 - Loss Huber: 4032,710264
  [SVR] Iteracion  5/20 - Loss Huber: 2619,914931
  [SVR] Iteracion 10/20 - Loss Huber: 384,312976
  [SVR] Iteracion 15/20 - Loss Huber: 33,776853
  [SVR] Iteracion 20/20 - Loss Huber: 14,695410
```

**Lo que predice el bloque.** El código sí predice: `transform` agrega a cada fila de prueba una columna `prediction`. Pero **no imprime ninguna predicción fila por fila**: las compara con `label` y solo muestra el resumen, en las tablas finales del programa (bloque 8). Las filas de este bloque, en el clúster (`outputs/step3_ml_cluster.log`):

| Tarea | Qué predice | Fila del log | Resultado |
| :--- | :--- | :--- | :--- |
| Regresión | la edad de cada fallecido de prueba | «Support Vector Reg.» (tabla 1, línea 37) | RMSE 15.8296 · MAE 12.3857 · R² 0.0032 |
| Clasificación | si cada fallecido de prueba fue virológico (1.0) o no (0.0) | «Support Vector Machine» (tabla 2, línea 47) | exactitud 0.6479 · F1 0.5813 · precisión 0.6439 |

Curva del repo (`outputs/svr_loss.png`, corrida de un nodo):

![Curva de pérdida «SVR» (regresión lineal Huber)](<../proyecto_final/outputs/svr_loss.png>)

- **Regresión:** **no es una SVR** (*Support Vector Regression*, regresión de vectores de soporte, que usa una pérdida insensible a errores menores que ε). Es una **regresión lineal robusta con pérdida Huber**: cuadrática para residuos pequeños y lineal para los grandes, así los valores atípicos pesan menos. Spark estima además un parámetro de escala σ.
  - Con Huber, Spark solo admite regularización L2 (aquí 0.1) y el optimizador L-BFGS.
  - Su `objectiveHistory` se guarda como «SVR».
  - Spark MLlib no tiene SVR.
  - **Fórmula.** Según la documentación de Spark MLlib (que sigue a Owen, 2007, *A robust hybrid of lasso and ridge regression*), el bloque minimiza:

$$
\min_{\mathbf{w},\, b,\, \sigma > 0} \; \frac{1}{2n} \sum_{i=1}^{n} \left[ \sigma + H_\varepsilon\!\left( \frac{\mathbf{x}_i^\top \mathbf{w} + b - y_i}{\sigma} \right) \sigma \right] + \frac{\lambda}{2} \lVert \mathbf{w} \rVert_2^2
$$

    donde la pérdida Huber, aplicada al residuo escalado $z$, es:

$$
H_\varepsilon(z) =
\begin{cases}
z^2 & \text{si } |z| < \varepsilon \\[4pt]
2\varepsilon |z| - \varepsilon^2 & \text{si } |z| \ge \varepsilon
\end{cases}
$$

| Símbolo | Qué es | De dónde sale en el código |
| :--- | :--- | :--- |
| $n$ | número de filas de entrenamiento (≈ 177 mil, el 80 %) | `trainReg` |
| $\mathbf{x}_i$ | vector de variables de la fila $i$: la columna `features`, de ≈ 42 posiciones ya escaladas | bloque 2 |
| $y_i$ | edad real del fallecido $i$: la columna `label` | `$"edad".cast("double").as("label")` |
| $\mathbf{w}$ | vector de pesos, uno por posición de $\mathbf{x}_i$ (`coefficients`) | se aprende en `fit` |
| $b$ | sesgo o término constante (`intercept`) | se aprende en `fit` |
| $\mathbf{x}_i^\top \mathbf{w} + b$ | edad predicha de la fila $i$: suma de peso × valor, más el sesgo | lo que `transform` pone en `prediction` |
| $\mathbf{x}_i^\top \mathbf{w} + b - y_i$ | residuo: cuánto se equivoca en la fila $i$, en años | — |
| $\sigma$ | escala de los residuos (cuán dispersos son). **Se aprende junto con $\mathbf{w}$ y $b$** | se aprende en `fit` |
| $z$ | residuo dividido por $\sigma$: el error medido en «unidades de dispersión» y no en años | — |
| $\varepsilon$ | umbral entre el tramo cuadrático y el lineal | **1.35**, el valor por defecto de Spark: el código no llama a `setEpsilon` |
| $H_\varepsilon(z)$ | castigo de cada fila: al cuadrado si el error es pequeño ($\lvert z\rvert < \varepsilon$), en línea recta si es grande | `setLoss("huber")` |
| $\lambda$ | fuerza de la regularización | `setRegParam(0.1)` |
| $\lVert \mathbf{w} \rVert_2^2$ | suma de los pesos al cuadrado: regularización **L2**, que castiga los pesos grandes | Spark no admite L1 con Huber |

  - **Por qué funciona así.** En $\lvert z\rvert = \varepsilon$ los dos tramos valen $\varepsilon^2$, así que la curva es continua. Su derivada vale $2z$ en el tramo cuadrático y $2\varepsilon \cdot \operatorname{signo}(z)$ en el lineal: **está acotada**, de modo que una fila con un error enorme empuja el ajuste como mucho $2\varepsilon$; con el error cuadrático empujaría en proporción a su error. El término $\sigma$ sumado fuera de $H_\varepsilon$ impide que el optimizador infle $\sigma$ sin límite para que todos los errores parezcan pequeños.
  - **Por qué su pérdida no se compara con la del bloque 4.** El bloque 4 minimiza $\frac{1}{2n}\sum_i (\mathbf{x}_i^\top \mathbf{w} + b - y_i)^2 + \lambda\left[\alpha \lVert \mathbf{w}\rVert_1 + \frac{1-\alpha}{2}\lVert \mathbf{w}\rVert_2^2\right]$, que es otra función y no incluye $\sigma$. Por eso el log del bloque 5 va de 4032.71 a 14.70 y el del bloque 4 se queda en 0.49: solo muestran que cada optimizador convergió.
- **Clasificación:** `LinearSVC` sí es una SVM (*Support Vector Machine*, máquina de vectores de soporte) lineal real: pérdida *hinge* (de bisagra), regularización L2 de 0.1, 20 iteraciones, optimizada con OWL-QN.

#### Bloque 6. Random Forest

```scala
// Step3_ML_Covid.scala, líneas 79–92
// 3. Random Forest
println("\n>>> ENTRENANDO MODELO 3: RANDOM FOREST (RF) <<<")
val t0Rf = System.nanoTime()
var (rfRmse, rfMae, rfR2) = (0.0, 0.0, 0.0)
Seq(5, 10, 15, 20, 25).foreach { nTrees =>
  val pred = new RandomForestRegressor().setNumTrees(nTrees).setMaxDepth(6).setSeed(42).fit(trainReg).transform(testReg)
  val rmse = evalRMSE.evaluate(pred)
  lossWriter.println(s"RandomForest,$nTrees,$rmse")
  println(f"  [RF] Arboles: $nTrees%2d - RMSE Test: $rmse%.6f")
  if (nTrees == 25) { rfRmse = rmse; rfMae = evalMAE.evaluate(pred); rfR2 = evalR2.evaluate(pred) }
}
val pRfC = new RandomForestClassifier().setNumTrees(25).setMaxDepth(6).setSeed(42).fit(trainClf).transform(testClf)
val (rfAcc, rfF1, rfPrec, rfRec) = (evalAcc.evaluate(pRfC), evalF1.evaluate(pRfC), evalPrec.evaluate(pRfC), evalRec.evaluate(pRfC))
val tRf = (System.nanoTime() - t0Rf) / 1e9
```

**Salida en terminal** (`outputs/step3_ml_cluster.log`, líneas 17–22):

RMSE de prueba de cada bosque de regresión. Las métricas del bosque de 25 árboles y del clasificador están en las tablas del bloque 8 (fila «Random Forest»).

```text
>>> ENTRENANDO MODELO 3: RANDOM FOREST (RF) <<<
  [RF] Arboles:  5 - RMSE Test: 15,710327
  [RF] Arboles: 10 - RMSE Test: 15,706502
  [RF] Arboles: 15 - RMSE Test: 15,700130
  [RF] Arboles: 20 - RMSE Test: 15,704481
  [RF] Arboles: 25 - RMSE Test: 15,702131
```

**Lo que predice el bloque.** El código sí predice: `transform` agrega a cada fila de prueba una columna `prediction`. Pero **no imprime ninguna predicción fila por fila**: las compara con `label` y solo muestra el resumen, en las tablas finales del programa (bloque 8). Las filas de este bloque, en el clúster (`outputs/step3_ml_cluster.log`):

| Tarea | Qué predice | Fila del log | Resultado |
| :--- | :--- | :--- | :--- |
| Regresión | la edad de cada fallecido de prueba | «Random Forest» (tabla 1, línea 38) | RMSE 15.7021 · MAE 12.3475 · R² 0.0192: el mejor en regresión |
| Clasificación | si cada fallecido de prueba fue virológico (1.0) o no (0.0) | «Random Forest» (tabla 2, línea 48) | exactitud 0.6856 · F1 0.6889 · precisión 0.6967: el mejor en clasificación |

Curva del repo (`outputs/rf_loss.png`, corrida de un nodo):

![RMSE de Random Forest según el número de árboles](<../proyecto_final/outputs/rf_loss.png>)

Random Forest (bosque aleatorio) entrena muchos árboles de decisión, cada uno sobre una muestra con reemplazo (*bootstrap*) y con subconjuntos aleatorios de variables. En regresión promedia las predicciones; en clasificación vota.

- **Regresión:** entrena **5 bosques independientes** (5, 10, 15, 20 y 25 árboles) y mide el RMSE de **prueba** de cada uno. Esa es la «curva de convergencia» de RF. Las métricas finales son las del bosque de 25.
- **Clasificación:** un bosque de 25 árboles con impureza Gini (mide qué tan mezcladas quedan las clases en cada nodo del árbol; es la medida por defecto).
- **Profundidad máxima en el código: 6.** El README y la diapositiva 10 dicen 8.

#### Bloque 7. KNN «distribuido»

```scala
// Step3_ML_Covid.scala, líneas 94–127
// 4. KNN Distribuido
println("\n>>> ENTRENANDO MODELO 4: K-NEAREST NEIGHBORS DISTRIBUIDO (KNN) <<<")
val t0Knn = System.nanoTime()
val bcTrR = spark.sparkContext.broadcast(trainReg.sample(false, 0.03, 42).limit(2500).collect())
val evTsR = testReg.limit(1500).cache()
var (knnRmse, knnMae, knnR2) = (0.0, 0.0, 0.0)
Seq(3, 5, 7, 9, 11).foreach { k =>
  val preds = evTsR.map { row =>
    val f1 = row.getAs[Vector]("features").toArray
    val nb = bcTrR.value.map { tr =>
      val f2 = tr.getAs[Vector]("features").toArray
      var d = 0.0; var i = 0; while (i < f1.length) { val x = f1(i) - f2(i); d += x * x; i += 1 }
      (d, tr.getDouble(1))
    }.sortBy(_._1).take(k)
    (nb.map(_._2).sum / k.toDouble, row.getDouble(1))
  }.toDF("prediction", "label")
  val rmse = evalRMSE.evaluate(preds)
  lossWriter.println(s"KNN,$k,$rmse")
  println(f"  [KNN] Vecinos K=$k%2d - RMSE Validacion: $rmse%.6f")
  if (k == 7) { knnRmse = rmse; knnMae = evalMAE.evaluate(preds); knnR2 = evalR2.evaluate(preds) }
}
val bcTrC = spark.sparkContext.broadcast(trainClf.sample(false, 0.03, 42).limit(2500).collect())
val pKnnC = testClf.limit(1500).map { row =>
  val f1 = row.getAs[Vector]("features").toArray
  val nb = bcTrC.value.map { tr =>
    val f2 = tr.getAs[Vector]("features").toArray
    var d = 0.0; var i = 0; while (i < f1.length) { val x = f1(i) - f2(i); d += x * x; i += 1 }
    (d, tr.getDouble(1))
  }.sortBy(_._1).take(7)
  (if (nb.map(_._2).sum >= 3.5) 1.0 else 0.0, row.getDouble(1))
}.toDF("prediction", "label")
val (knnAcc, knnF1, knnPrec, knnRec) = (evalAcc.evaluate(pKnnC), evalF1.evaluate(pKnnC), evalPrec.evaluate(pKnnC), evalRec.evaluate(pKnnC))
val tKnn = (System.nanoTime() - t0Knn) / 1e9
lossWriter.close()
```

**Salida en terminal** (`outputs/step3_ml_cluster.log`, líneas 24–29):

RMSE de KNN en regresión según k, sobre 1,500 filas de prueba. Las métricas con k = 7 están en las tablas del bloque 8 (fila «KNN Distribuido (K=7)»).

```text
>>> ENTRENANDO MODELO 4: K-NEAREST NEIGHBORS DISTRIBUIDO (KNN) <<<
  [KNN] Vecinos K= 3 - RMSE Validacion: 18,481460
  [KNN] Vecinos K= 5 - RMSE Validacion: 16,963928
  [KNN] Vecinos K= 7 - RMSE Validacion: 16,410006
  [KNN] Vecinos K= 9 - RMSE Validacion: 16,057952
  [KNN] Vecinos K=11 - RMSE Validacion: 15,919059
```

**Lo que predice el bloque.** El código sí predice: `transform` agrega a cada fila de prueba una columna `prediction`. Pero **no imprime ninguna predicción fila por fila**: las compara con `label` y solo muestra el resumen, en las tablas finales del programa (bloque 8). Las filas de este bloque, en el clúster (`outputs/step3_ml_cluster.log`):

| Tarea | Qué predice | Fila del log | Resultado |
| :--- | :--- | :--- | :--- |
| Regresión | la edad de cada fallecido de prueba | «KNN Distribuido (K=7)» (tabla 1, línea 39) | RMSE 16.4100 · MAE 12.9635 · R² −0.1234: peor que predecir siempre la edad media |
| Clasificación | si cada fallecido de prueba fue virológico (1.0) o no (0.0) | «KNN Distribuido (K=7)» (tabla 2, línea 49) | exactitud 0.6320 · F1 0.6420 · precisión 0.6398 |

Curva del repo (`outputs/knn_loss.png`, corrida de un nodo):

![RMSE de KNN según k](<../proyecto_final/outputs/knn_loss.png>)

KNN (*k-nearest neighbors*, k vecinos más cercanos) predice a partir de los k ejemplos de entrenamiento más parecidos. Spark MLlib no lo trae, así que está **implementado a mano**:

1. Toma una muestra de entrenamiento (3 %, recortada a **2,500 filas**), la trae al *driver* con `collect()` y la envía a los executors como **variable broadcast**: una copia de solo lectura por nodo.
2. Recorre **solo 1,500 filas** de prueba. `limit(1500)` toma las primeras, no una muestra aleatoria.
3. Para cada fila, calcula la distancia euclidiana al cuadrado (sobre las variables escaladas) a las 2,500 de entrenamiento, ordena y toma las k más cercanas.
4. En regresión, la predicción es el **promedio simple** de las k edades. En clasificación (k = 7) es **mayoría simple**: positivo si al menos 4 de los 7 vecinos son positivos (suma ≥ 3.5). No hay votación ponderada, aunque el README la mencione.
5. El reporte usa k = 7, fijado de antemano, aunque k = 11 dio mejor RMSE.

¿Es distribuido? Solo en apariencia. En el plan físico habitual de Spark, `limit(n)` en medio de un plan junta las filas en **una sola partición**, así que el `map` corre como **una sola tarea** en un solo núcleo. Esto no se verificó con `.explain()`, pero explica que KNN tarde casi lo mismo en el clúster (45.18 s) y en un nodo (40.51 s). Además, sus métricas salen de 1,500 filas y no de unas 44 mil como en los demás modelos, así que **no son comparables**.

#### Bloque 8. Tiempos, CSV de pérdidas y tablas

```scala
// Step3_ML_Covid.scala, líneas 48–49
val lossWriter = new PrintWriter("/home/hadoop/cc531-covid/outputs/training_losses.csv")
lossWriter.println("modelo,iteracion,loss")

// Step3_ML_Covid.scala, línea 52
val t0Mlp = System.nanoTime()

// Step3_ML_Covid.scala, línea 63
val tMlp = (System.nanoTime() - t0Mlp) / 1e9
```

**Salida en terminal** (`outputs/step3_ml_cluster.log`, líneas 31–49):

Las dos tablas finales del programa (las imprime el código de las líneas 129–147 de `Step3_ML_Covid.scala`). Corrida en el clúster:

```text
==================================================================================
TABLA 1: METRICAS DE REGRESION (PREDICCION DE EDAD AL FALLECIMIENTO) + TIEMPOS
==================================================================================
| Modelo                 | RMSE       | MAE        | R2         | Tiempo (s)   |
|------------------------|------------|------------|------------|--------------|
| Multilayer Perceptron  |    15,7424 |    12,3878 |     0,0141 |        69,94 |
| Support Vector Reg.    |    15,8296 |    12,3857 |     0,0032 |       137,26 |
| Random Forest          |    15,7021 |    12,3475 |     0,0192 |       153,94 |
| KNN Distribuido (K=7)  |    16,4100 |    12,9635 |    -0,1234 |        45,18 |

==================================================================================
TABLA 2: METRICAS DE CLASIFICACION (PREDICCION CRITERIO VIROLOGICO) + TIEMPOS
==================================================================================
| Modelo                 | Accuracy   | F1-Score   | Precision  | Recall     | Tiempo (s)   |
|------------------------|------------|------------|------------|------------|--------------|
| Multilayer Perceptron  |     0,6188 |     0,4731 |     0,3830 |     0,6188 |        69,94 |
| Support Vector Machine |     0,6479 |     0,5813 |     0,6439 |     0,6479 |       137,26 |
| Random Forest          |     0,6856 |     0,6889 |     0,6967 |     0,6856 |       153,94 |
| KNN Distribuido (K=7)  |     0,6320 |     0,6420 |     0,6398 |     0,6320 |        45,18 |
```

**Salida en terminal** (`outputs/step3_ml_singlenode.log`, líneas 31–49):

La misma salida en la corrida de un nodo:

```text
==================================================================================
TABLA 1: METRICAS DE REGRESION (PREDICCION DE EDAD AL FALLECIMIENTO) + TIEMPOS
==================================================================================
| Modelo                 | RMSE       | MAE        | R2         | Tiempo (s)   |
|------------------------|------------|------------|------------|--------------|
| Multilayer Perceptron  |    15,7985 |    12,4034 |     0,0121 |        62,36 |
| Support Vector Reg.    |    15,8853 |    12,4003 |     0,0012 |        86,00 |
| Random Forest          |    15,7701 |    12,3642 |     0,0156 |       118,11 |
| KNN Distribuido (K=7)  |    17,1330 |    13,5929 |    -0,1224 |        40,51 |

==================================================================================
TABLA 2: METRICAS DE CLASIFICACION (PREDICCION CRITERIO VIROLOGICO) + TIEMPOS
==================================================================================
| Modelo                 | Accuracy   | F1-Score   | Precision  | Recall     | Tiempo (s)   |
|------------------------|------------|------------|------------|------------|--------------|
| Multilayer Perceptron  |     0,6187 |     0,4730 |     0,3828 |     0,6187 |        62,36 |
| Support Vector Machine |     0,6460 |     0,5781 |     0,6408 |     0,6460 |        86,00 |
| Random Forest          |     0,6768 |     0,6790 |     0,6824 |     0,6768 |       118,11 |
| KNN Distribuido (K=7)  |     0,6320 |     0,6215 |     0,6210 |     0,6320 |        40,51 |
```

**Capturas del repo.** Clúster, tablas finales (`Captura de pantalla 2026-12-15 155117.png`):

![Tablas finales en el clúster](<../proyecto_final/Captura de pantalla 2026-12-15 155117.png>)

Un nodo, salida completa de Step3: iteraciones de los cuatro bloques y tablas finales (`Captura de pantalla 2026-12-15 160030.png`; termina en `hadoop@master`):

![Salida completa de Step3 en un nodo](<../proyecto_final/Captura de pantalla 2026-12-15 160030.png>)

De la corrida de Step3 en el clúster no hay captura de las iteraciones, solo de las tablas; las iteraciones están en el log.

- El CSV se escribe en el disco local del *driver* (`master`) y **se sobrescribe en cada corrida**.
- Cada tiempo es el reloj de pared de un bloque completo e incluye **ambas tareas** (regresión y clasificación), más las evaluaciones. Por eso el README pone el mismo tiempo en las tablas de regresión y de clasificación.

| Tiempo reportado como | Qué incluye en realidad |
| :--- | :--- |
| Bloque 4 (el código lo llama «MLP») | regresión lineal *elastic net* + 3 evaluaciones + MLP clasificador + 4 evaluaciones. Además paga la materialización de las cachés de `trainReg` y `trainClf`, porque es el primer bloque que las usa |
| Bloque 5 (el código lo llama «SVR») | regresión Huber + 3 evaluaciones + LinearSVC + 4 evaluaciones |
| «Random Forest» | **5** bosques de regresión + 7 evaluaciones + 1 bosque de clasificación + 4 evaluaciones |
| «KNN» | dos muestras, dos `collect` y dos broadcasts; 5 valores de k (con 2 evaluaciones extra en k = 7) y 4 evaluaciones de clasificación, sobre 1,500 filas |

### 3.7 `plot_losses.py`

Lee `/home/hadoop/cc531-covid/outputs/training_losses.csv` (ruta fija de la VM), agrupa por modelo y dibuja una línea por modelo con Matplotlib (biblioteca de gráficos de Python), en modo `Agg` (sin pantalla). Cada modelo tiene un límite de puntos: MLP 20, SVR 20, RF 5 y KNN 5.

- El comentario «Tomar solo la corrida del cluster (primeros puntos de cada modelo)» es **falso**. El CSV solo contiene la **última** corrida, porque `PrintWriter` lo reescribe. La última fue la de un nodo: el CSV y `step3_ml_singlenode.log` tienen hora 20:59 en la captura `160642`, y los valores del CSV coinciden con ese log (por ejemplo, SVR 4028.75 y RF 15.7701).
- Los límites de 20 descartan el punto 21 de MLP y SVR: `objectiveHistory` incluye el estado inicial más las 20 iteraciones.

---

## 4. Consultas SQL: interpretación y salidas

### Q1. Mortalidad por departamento y sexo (`q1_departamento_sexo.json`, 53 filas)

- **Pregunta:** ¿cuántos fallecidos hubo por departamento y sexo, a qué edad promedio y cuántos tenían 60 años o más?
- **Cómo la responde:** `GROUP BY departamento, sexo` con `COUNT(*)`, `ROUND(AVG(edad), 2)` y `SUM(CAST(label_adulto_mayor AS INT))`, porque sumar una etiqueta 0/1 cuenta los unos. Ordena por total descendente.

| Departamento | Sexo | Fallecidos | Edad promedio | ≥ 60 años |
| :--- | :--- | ---: | ---: | ---: |
| LIMA | MASCULINO | 61,729 | 65.54 | 41,619 |
| LIMA | FEMENINO | 35,912 | 67.87 | 26,418 |
| PIURA | MASCULINO | 8,314 | 65.96 | 5,855 |
| CALLAO | MASCULINO | 7,048 | 65.89 | 4,843 |
| LA LIBERTAD | MASCULINO | 6,984 | 66.31 | 4,821 |

Lectura verificada con el JSON completo:

- **Lima concentra 97,641 muertes, el 44.20 % del país.** Correcto. «LIMA» incluye Lima Metropolitana y Lima Provincias; además hay 8 filas con el valor «LIMA METROPOLITANA».
- **Predominio masculino:** 139,317 hombres (63.06 %) frente a 81,601 mujeres (36.94 %). Hay mayoría masculina en todos los departamentos, aunque varía entre 57.9 % (Arequipa) y 70.2 % (Madre de Dios). Decir «~63 % constante en todas las regiones» es una simplificación.
- **Edad media nacional:** unos 66.4 años; 65.73 en hombres y 67.45 en mujeres (promedios ponderados calculados desde el JSON). La diferencia nacional es de **unos 1.7 años**, no 2.3. El 2.33 es la cifra de Lima. En Madre de Dios y Ucayali las mujeres murieron más jóvenes que los hombres.
- **Adultos mayores:** el 69.8 % de los fallecidos tenía 60 años o más (154,194).
- **Anomalías visibles:** «LIMA METROPOLITANA» (4 + 4 filas) y una fila con departamento «MASCULINO» (2 casos, con columnas corridas).

### Q2. Evolución mensual y olas (`q2_evolucion_temporal.json`, 49 meses)

- **Pregunta:** ¿cuántas muertes hubo cada mes y a qué edad media?
- **Cómo la responde:** `GROUP BY anio_fall, mes_fall, ola_pandemica`, ordenado cronológicamente.

Los meses con más muertes según el JSON completo:

| Mes | Fallecidos | Edad media |
| :--- | ---: | ---: |
| **abril 2021** | **23,110** | 65.42 |
| marzo 2021 | 20,691 | 65.54 |
| febrero 2021 | 18,645 | 65.78 |
| julio 2020 | 18,501 | 66.46 |
| agosto 2020 | 17,668 | 66.50 |

- **Primera ola:** pico en julio de 2020 (18,501). Correcto.
- **Segunda ola y máximo nacional: abril de 2021 (23,110).** El README y la diapositiva 9 dicen «febrero 2021, máximo nacional con 18,645». Es un error causado por leer solo las 12 filas que imprime `show(12)`.
- Por ola, según la regla del código: ola 1 tiene 95,331 muertes (43.2 %); ola 2, 101,516 (46.0 %); ola 3, 6,446; ola 4, 14,742; ola 5, 2,883. Por año: 2020, 95,331; 2021, 107,962; 2022, 14,742; 2023, 2,570; 2024, 313.
- **Las «olas» del código son cortes de calendario.** Los datos muestran repuntes en enero–febrero de 2022 (3,562 y 3,503) y en julio–agosto de 2022 (1,025 y 1,429), y el código los junta como «ola 4». Al mismo tiempo, llama «ola 3» a agosto–diciembre de 2021, que en los datos es un valle (entre 1,066 y 1,850 por mes).
- **Edad media:** baja a 61.7 en julio de 2021 y sube a 71–73 años a inicios de 2022. Una hipótesis plausible es la vacunación priorizada de adultos mayores en 2021, pero los datos del proyecto no la prueban.

### Q3. Criterio técnico por grupo etario (`q3_criterio_grupo_etario.json`, 44 filas)

- **Pregunta:** ¿qué porcentaje del total nacional representa cada combinación de criterio de clasificación y grupo de edad?
- **Cómo la responde:** `GROUP BY criterio_def, grupo_etario`. El porcentaje usa una **función de ventana**: `SUM(COUNT(*)) OVER ()` suma los conteos de todos los grupos (220,918) sin colapsar filas, y cada conteo se divide entre ese total.

| Criterio | Grupo | Casos | % nacional |
| :--- | :--- | ---: | ---: |
| Criterio virológico | 60–79 | 40,777 | 18.46 |
| Criterio SINADEF | 60–79 | 31,275 | 14.16 |
| Criterio virológico | 30–59 | 24,510 | 11.09 |
| Criterio serológico | 60–79 | 21,835 | 9.88 |

Totales calculados desde el JSON:

| Criterio | Casos | % |
| :--- | ---: | ---: |
| virológico | 84,557 | 38.3 |
| SINADEF (más 16 `sinadef`) | 66,214 | 30.0 |
| serológico | 42,910 | 19.4 |
| investigación epidemiológica | 10,783 | 4.9 |
| clínico | 8,994 | 4.1 |
| radiológico | 5,113 | 2.3 |
| nexo epidemiológico | 2,215 | 1.0 |
| NotiCovid | 132 | 0.1 |

Por grupo de edad: 60–79, 48.3 %; 30–59, 28.1 %; 80 o más, 21.5 %; 18–29, 1.4 %; menores de 18, 0.7 %. Los porcentajes suman 100.00.

**Relación con el ML:** como solo el 38.3 % de las muertes es virológica, prediciendo siempre «no virológico» se acierta alrededor del 62 %. Esa es la línea base contra la que hay que juzgar los clasificadores (sección 5.3).

---

## 5. Resultados de ML

### 5.1 Qué modelo hay realmente detrás de cada nombre

| Nombre en README y diapositivas | Regresión (edad) en el código | Clasificación (virológico) en el código |
| :--- | :--- | :--- |
| Multilayer Perceptron | `LinearRegression` *elastic net* (regParam 0.05, elasticNet 0.2, 20 iteraciones). **No es un MLP** | `MultilayerPerceptronClassifier` [~34, 16, 8, 2], 20 iteraciones. Es un MLP, pero **predice siempre la clase mayoritaria** |
| SVR / SVM | `LinearRegression` con pérdida Huber (regParam 0.1, 20 iteraciones). **No es una SVR** | `LinearSVC` (regParam 0.1, 20 iteraciones). Es una SVM lineal |
| Random Forest | `RandomForestRegressor`, 25 árboles, **profundidad 6** | `RandomForestClassifier`, 25 árboles, profundidad 6, Gini |
| KNN distribuido | KNN manual: 2,500 de entrenamiento, 1,500 de prueba, promedio de 7 vecinos | KNN manual con la misma muestra, mayoría simple de 7 |

### 5.2 Regresión: predicción de la edad

| Modelo (nombre real) | RMSE clúster | MAE clúster | R² clúster | MSE clúster (calculado) | RMSE 1 nodo | MAE 1 nodo | R² 1 nodo | MSE 1 nodo (calculado) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Lineal *elastic net* («MLP») | 15.7424 | 12.3878 | 0.0141 | 247.82 | 15.7985 | 12.4034 | 0.0121 | 249.59 |
| Lineal Huber («SVR») | 15.8296 | 12.3857 | 0.0032 | 250.58 | 15.8853 | 12.4003 | 0.0012 | 252.34 |
| Random Forest | **15.7021** | **12.3475** | **0.0192** | 246.56 | **15.7701** | **12.3642** | **0.0156** | 248.70 |
| KNN, k = 7 (1,500 filas) | 16.4100 | 12.9635 | −0.1234 | 269.29 | 17.1330 | 13.5929 | −0.1224 | 293.54 |

Fuente: `step3_ml_cluster.log` y `step3_ml_singlenode.log`. El MSE es RMSE²; no está en los logs.

**Qué significan estas cifras.** De RMSE y R² se deduce la desviación estándar de la edad en el conjunto de prueba: unos 15.86 años en el clúster y 15.90 en un nodo. Un modelo que predijera siempre la edad media tendría ese RMSE. El mejor modelo (RF, 15.70) mejora en unos **0.15 años**, alrededor del 1 %.

En la práctica, **ningún modelo explica la edad**: año, mes, ola, departamento, sexo y criterio casi no contienen información sobre la edad del fallecido. El README lo presenta como hallazgo («la mortalidad afectó de forma transversal»). Es una lectura posible, pero lo que los datos dicen con seguridad es más simple: **estas variables no predicen la edad**. KNN tiene R² negativo, es decir, peor que predecir la media, y además se evaluó con otra muestra.

### 5.3 Clasificación: criterio virológico

| Modelo (nombre real) | Exactitud clúster | F1 | Precisión | *Recall* | Exactitud 1 nodo | F1 | Precisión | *Recall* |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| MLP | 0.6188 | 0.4731 | 0.3830 | 0.6188 | 0.6187 | 0.4730 | 0.3828 | 0.6187 |
| LinearSVC | 0.6479 | 0.5813 | 0.6439 | 0.6479 | 0.6460 | 0.5781 | 0.6408 | 0.6460 |
| Random Forest | **0.6856** | **0.6889** | **0.6967** | **0.6856** | **0.6768** | **0.6790** | **0.6824** | **0.6768** |
| KNN, k = 7 (1,500 filas) | 0.6320 | 0.6420 | 0.6398 | 0.6320 | 0.6320 | 0.6215 | 0.6210 | 0.6320 |

- **Línea base:** en la prueba del clúster, el 61.88 % de las filas son «no virológico». Esa es la exactitud de un modelo que siempre dice «no».
- **El MLP es exactamente ese modelo constante.** Si un clasificador siempre predice la clase de proporción p = 0.6188:
  - la precisión ponderada es p² = 0.3829;
  - el F1 ponderado es p · 2p / (1 + p) = 0.4731.

  Son exactamente los valores del log. **El MLP no aprendió nada**, con mucha probabilidad por las pocas iteraciones (20). Presentarlo como un modelo con resultados es un riesgo.
- **Random Forest** es el único que mejora con claridad la línea base: unos 6.7 puntos de exactitud.
- **LinearSVC** mejora unos 3 puntos.
- **KNN** queda a 1.3 puntos sobre la línea base, y medido sobre 1,500 filas.
- En todas las filas, *recall* = exactitud, por ser ponderado (ver 3.6, bloque 3). No se calculó el AUC (*Area Under the Curve*, área bajo la curva ROC, *Receiver Operating Characteristic*), que sería más informativo para un problema binario desbalanceado.

### 5.4 Tiempos y *speedup*

***Speedup*** (aceleración) = T(un nodo) / T(clúster). Si es mayor que 1, el clúster gana. Si es menor que 1, el clúster es más lento.

| Bloque | Clúster (s) | Un nodo (s) | *Speedup* | Veces más lento el clúster |
| :--- | ---: | ---: | ---: | ---: |
| Bloque 4: *elastic net* + MLP clasificador | 69.94 | 62.36 | 0.89 | 1.12 |
| Bloque 5: Huber + LinearSVC | 137.26 | 86.00 | 0.63 | 1.60 |
| Random Forest | 153.94 | 118.11 | 0.77 | 1.30 |
| KNN | 45.18 | 40.51 | 0.90 | 1.12 |
| **Total Step3** | **406.32** | **306.98** | **0.76** | **1.32** |

El README dice que un nodo «resulta entre 1.11x y 1.60x más rápido». La columna derecha da entre 1.12 y 1.60 (1.115 truncado a 1.11): es correcto, pero el *speedup* como tal nunca se presenta. La eficiencia (*speedup* dividido entre el número de trabajadores) del total es 0.76 / 6 ≈ 0.13.

**No se midió el uso promedio de CPU ni de memoria**, que el enunciado pide.

### 5.5 Por qué el clúster fue más lento

Hechos comprobados:

- Los datos son pequeños: 220,918 filas y unos 20 MB. Caben de sobra en la memoria de una sola JVM (Java Virtual Machine, la máquina virtual de Java).
- Cada executor del clúster tiene **1 núcleo y 1 GB** (captura `150204`, de una corrida con el mismo clúster).
- Las 7 VM comparten **el mismo PC físico**: el clúster no suma hardware real, reparte el mismo.

Explicaciones coherentes con lo anterior. Son razonables, pero no se midieron:

- Los algoritmos iterativos (L-BFGS en las regresiones lineales, el MLP y LinearSVC) lanzan en cada iteración un trabajo distribuido (*treeAggregate*). Ese trabajo junta gradientes de todos los executors y los devuelve al *driver*. Con datos pequeños domina el costo fijo de planificar tareas, serializar y comunicarse por red, no el cálculo. Por eso el bloque «SVR», con dos optimizadores iterativos, es el más penalizado (0.63).
- Random Forest hace agregaciones de estadísticas por nivel de árbol, que también viajan por la red.
- KNN es prácticamente secuencial en ambos modos (una sola partición por el `limit`), así que la diferencia es mínima (0.90).
- La diapositiva 12 atribuye todo al «*Network Shuffle Overhead*». *Shuffle* (redistribución de datos entre nodos) es solo una parte del costo. Sería más exacto hablar de costos fijos de coordinación y comunicación por iteración.
- Esto coincide con lo visto en clase: en ML distribuido «la comunicación de red suele ser el cuello de botella» (`semana_16/extraccion/mllib.md`, pág. 7).

Lo que no se puede comprobar: con qué comando se hizo la corrida de un nodo. El README y la diapositiva 12 dicen `local[1]` (un hilo), pero ningún archivo muestra el comando. La captura `160030` termina con el *prompt* `hadoop@master`, así que se ejecutó en `master` y no en la VM `single-node`. En modo local el cálculo se hace en una sola JVM, pero los datos se siguen leyendo del HDFS del clúster.

### 5.6 Por qué cambian las métricas entre clúster y un nodo con la misma semilla

`randomSplit(seed = 42)` es determinista solo si las filas llegan **en el mismo orden y con el mismo particionado**. En el clúster, la lectura del Parquet se reparte según el paralelismo disponible (varios núcleos), y en `local[1]` según un solo núcleo. Después, `repartition(12)` distribuye las filas de otra manera, y el split resultante es otro.

Prueba: la desviación estándar implícita del conjunto de prueba es 15.855 en el clúster y 15.895 en un nodo, la misma para los tres modelos de cada corrida. Son conjuntos de prueba distintos. Por eso RF sale 15.70 en el clúster y 15.77 en un nodo: la diferencia no viene de la arquitectura.

### 5.7 Curvas de pérdida: qué grafica realmente cada una

Todas las curvas salen del CSV de la **corrida de un nodo**. Los valores son reales, no simulados: vienen de `objectiveHistory` y de evaluaciones reales. Pero varias no son lo que dicen sus títulos.

| Archivo | Título | Qué grafica en realidad | Lectura honesta |
| :--- | :--- | :--- | :--- |
| `mlp_loss.png` | «Curva de Pérdida – MLP», eje «Época» | Función objetivo de la **regresión lineal *elastic net*** en las iteraciones de OWL-QN (no son épocas) | Con la edad estandarizada internamente, el valor inicial 0.5 equivale a predecir la media. Baja a 0.4941 en la iteración 11 y se estanca. 1 − 2 × 0.4941 ≈ 0.012: explica cerca del 1.2 % de la varianza, coherente con R² ≈ 0.012 |
| `svr_loss.png` | «Curva de Pérdida – SVR (Huber)» | Función objetivo de la **regresión lineal Huber** | Está en otra escala: la etiqueta no se estandariza igual que en el caso cuadrático y hay un parámetro σ. Por eso arranca en ~4,029 y termina en ~14.70. Converge hacia la iteración 19, no en la 16: en la 16 vale 19.04 |
| `rf_loss.png` | «Convergencia de Error – RF», eje «Número de Árboles» | RMSE de **prueba** de 5 bosques entrenados por separado | No es una curva de entrenamiento. Va de 15.7750 a 15.7701: diferencias de 0.005 años, ruido. El eje vertical ampliado exagera la caída. En el clúster el mínimo está en 15 árboles, no en 25 |
| `knn_loss.png` | «Curva de Error – KNN» | RMSE en 1,500 filas de prueba según k | KNN no se entrena; es una curva de ajuste del hiperparámetro k. Baja de forma monótona de 18.02 (k = 3) a 16.68 (k = 11); el modelo reportado usa k = 7 |

El MLP verdadero (el clasificador) no tiene curva de pérdida. Habría podido obtenerse de su resumen de entrenamiento, pero el código no la guarda.

---

## 6. Relación con lo visto en clase

- **API Pipeline de MLlib** (`StringIndexer`, `VectorAssembler`, `randomSplit`): es el patrón de los cuadernos de clase (`semana_16/extraccion/mllib.md`, págs. 12–13; `paginas_drive.md`).
- **Mismos modelos que los cuadernos:** `MultilayerPerceptronClassifier` (ClaSp12_V08), `LinearSVC` (ClaSp12_V09), `LinearRegression` con `objectiveHistory` (ClaSp12_V11) y `RandomForestClassifier` (ClaSp11_V09). En clase, MLP y LinearSVC se usaron como **clasificadores**. El resumen del curso (`survey_examen_final.md`, punto 421) ya advierte que spark.ml no trae KNN y que su MLP y su LinearSVC no son regresores: el docente lo sabe.
- **Variables broadcast y caché**, usadas en KNN y en el `cache()` de Step3: son conceptos de RDD y SparkContext del curso.
- ***Speedup* y escalamiento** (`mllib.md`, pág. 8) y «la red es el cuello de botella» (pág. 7): justifican el resultado de la sección 5.5.
- **Standalone frente a YARN:** el enunciado describe Standalone y la guía configura YARN (`survey_examen_final.md`, punto 397). El proyecto usó Standalone.
- **Hive Metastore, warehouse, Parquet y ELT:** `survey_examen_final.md`, §8 y §9.2.

---

## 7. Cumplimiento del enunciado, requisito por requisito

| # | Requisito del enunciado | Estado | Evidencia y comentario |
| :---: | :--- | :---: | :--- |
| 1 | Clúster Spark con HDFS: 1 maestro y 2 o más esclavos en VM Ubuntu; NameNode y Máster Spark en el maestro, DataNodes y Workers en los nodos | Cumple | Capturas `124300` (`jps`), `114228` (VirtualBox) y `230035`. Son 6 trabajadores |
| 2 | Informe con sección inicial de implementación y capturas de cada paso | Parcial | El README tiene «Paso 1» y una sección de evidencias, pero faltan capturas de la configuración de Hadoop, Spark y `hive-site.xml`. No se sabe si se usó la plantilla oficial |
| 3 | Configurar Hive Metastore para bases lógicas con Spark SQL, y describir y sustentar el proceso | Parcial | Funciona: `schemaTool completed` y `RunJar` en la captura `124300`, y Step3 lee la tabla desde otra aplicación. Pero la configuración (backend del metastore, `hive-site.xml`, warehouse) no se describe |
| 4 | VM de un solo nodo, también con bases lógicas, para comparar | Parcial | La VM `single-node` existe (captura `230035`), pero la corrida de un nodo se hizo en `master` (captura `160030`), según el README en `local[1]`, sin que el comando aparezca en ningún archivo |
| 5 | Dataset de salud de la PNDA no usado en evaluaciones anteriores | Cumple (exclusividad no verificable) | Fallecidos COVID-19, MINSA. Es un dataset muy popular: conviene confirmar que ningún otro grupo lo usó |
| 6 | Referenciar la base, investigaciones previas, fuente, fecha de publicación y artículos | Parcial | Hay URL e ID. Faltan la fecha de publicación, las investigaciones previas y los artículos. La fecha de corte solo aparece dentro de una imagen (diapositiva 5) |
| 7 | *Web scraping* automatizado **con Apache Spark** que extraiga y cargue sin descarga manual | Parcial / no cumple | El script es Python puro (API + `curl`), no usa Spark y no carga a HDFS: ese paso fue manual |
| 8 | ELT con Spark SQL que cree y gestione una base lógica (.db) con almacenamiento en HDFS; el ML debe leer de esa base | Cumple, con reservas | `covid_pnda_2026` con `stg` (Parquet en HDFS) y `fact`; Step3 lee de la base. La ruta física de `fact` no está evidenciada y la transformación usa la API DataFrame, no SQL (el SQL equivalente está en el script) |
| 9 | Dos consultas de **regresión** con MLP y con SVM | **No cumple** como se presenta | La regresión «MLP» es una regresión lineal *elastic net* y la «SVR» es una regresión lineal Huber. MLP y SVM solo se usaron en clasificación |
| 10 | Dos consultas de **clasificación** con Random Forest y KNN | Cumple, con reservas | RF real. KNN manual sobre 2,500 / 1,500 filas y prácticamente no distribuido |
| 11 | Correr en el clúster y en un solo nodo | Cumple | Dos logs y las capturas `155117` y `160030` |
| 12 | Tabla con tiempos, *speedup* y uso promedio de CPU y memoria, explicando las salidas | Parcial | Hay tiempos y el inverso del *speedup* (diapositiva 12). No hay CPU ni memoria. La explicación es cualitativa |
| 13 | Tabla de clasificación: exactitud, precisión, *recall* y F1 | Cumple | Métricas ponderadas. El MLP es trivial |
| 14 | Tabla de regresión: RMSE, MSE, MAE y R² | Parcial | Falta el MSE (se calcula como RMSE², ver 5.2) |
| 15 | Tabla de métricas clúster frente a un nodo para cada modelo | Parcial | Las dos series están en los logs, pero README y diapositivas solo muestran las métricas del clúster |
| 16 | Gráficos de pérdida de entrenamiento | Parcial | Hay 4 PNG, pero el «MLP» es la regresión lineal, RF y KNN no son pérdidas de entrenamiento y todos salen de la corrida de un nodo |
| 17 | Imagen del monitor de recursos (htop) durante la ejecución en paralelo, de cada nodo | **No cumple** para este proyecto | La única captura de htop (`150335`) es de una corrida con **otro dataset** (`salud_pnda_2026`, 5,034,885 registros) y muestra 3 terminales, dos de ellas inactivas |
| 18 | Descripción del *scraping* y del ELT, con diagrama de arquitectura, diagrama ELT, modelo lógico, evidencia de Parquet en HDFS y de la base lógica | Parcial | Hay un esquema del clúster en texto y la tabla de atributos. No hay diagrama ELT ni listado de HDFS (`hdfs dfs -ls`). La única captura de `SHOW DATABASES` (`141835`) muestra `salud_pnda_2026`, no `covid_pnda_2026` |
| 19 | Adjuntar entradas y salidas de las consultas | Cumple | `sql/consultas_analiticas.sql` y los 3 JSON |
| 20 | Indicar el ítem del enunciado al que responde cada parte, con interpretación de cada consulta | Parcial | Las consultas se interpretan, pero no se numeran según los ítems del enunciado. Dos interpretaciones son erróneas (pico de febrero y «2.3 años») |
| 21 | Mostrar en vivo la ejecución del clúster y del nodo único | Pendiente | Hoy. Ver riesgos de tiempo en 8.4 |
| 22 | Versiones de Spark y Hadoop de clase | Parcial | Spark 3.5.1 frente a 3.5.8 de la guía; Hive 3.1.3; versión de Hadoop sin evidencia |
| E1 | Entregable: código `.scala` y sus salidas | Cumple | `src/main/scala/` y `outputs/*.log` |
| E2 | Entregable: archivos JSON de las consultas | Cumple | `outputs/json_queries/` |
| E3 | Entregable: código de *scraping* y **archivos Parquet resultantes en HDFS** | Parcial | Está el código. No hay Parquet ni prueba de que estén en HDFS |
| E4 | Entregable: script Spark SQL de creación, carga y transformación | Cumple | `sql/consultas_analiticas.sql` (no ejecutado por el pipeline) |
| E5 | Entregable: gráficos de pérdida | Cumple, con reservas | Ver fila 16 |
| E6 | Entregable: dataset usado | No está en el repo | `.gitignore` excluye `*.csv`. Si se entrega aparte, cumple |

---

## 8. Riesgos

> **Actualizada el 16-12-2026.** Solo cubre **tus diapositivas, de la 12 a la 19** (modelos, métricas, benchmarking, demo y conclusiones), y el código y el README que las respaldan. Lo de Montalvo (diapositivas 2 a 11) quedó fuera. Desde las 16:30 la presentación tiene 19 diapositivas: alguien del grupo insertó una nueva en la posición 7 (diagrama del flujo de extracción) y todo se corrió una posición. Ojo: ese diagrama muestra el logo de Spark en `step1_scraper_covid.py`, pero el script es Python puro y no usa Spark. **Fuente de verdad: los archivos del repo del grupo** (código, `outputs/`, capturas y el README del commit `36afd0f`, el más reciente en GitHub). No se ejecutó nada: lo que no está en esos archivos se marca como no verificable o como inferencia. El código y `outputs/` no cambiaron en los commits de hoy. Las **imágenes de las diapositivas 16 y 17** seguían sin corregir al escribir esto.

### 8.1 Riesgos ordenados por gravedad

1. **Métricas de un nodo que no son las de los logs.** La imagen de la diapositiva 17 dice «Métricas Predictivas Idénticas», y la tabla D que hoy se agregó al README repite las cifras del clúster en las filas de un nodo. Los logs dicen otra cosa: Random Forest tiene exactitud 0.6856 en el clúster y 0.6768 en un nodo; `LinearSVC`, 0.6479 y 0.6460; KNN, RMSE 16.41 y 17.13.
2. **CPU y RAM sin respaldo.** La imagen de la diapositiva 17 y la tabla C del README dan valores con «~». No hay log ni captura que los muestre. La única captura de `htop` es de otro dataset.
3. **Modelos sustituidos.** La regresión «MLP» es `LinearRegression` *elastic net* y la «SVR» es `LinearRegression` Huber. El enunciado pide regresión con MLP y SVM. Las diapositivas 12, 13 y 15 ya lo dicen; la imagen de la 16 y el README todavía los llaman MLP y SVR.
4. **Modelos que no aprenden.** El MLP clasificador predice siempre la clase mayoritaria (prueba en 5.3), y en regresión todos los modelos tienen R² (coeficiente de determinación) de 0.02 o menos.
5. **Evidencias de otro dataset.** Las capturas `150204` y `150335`, que el README presenta como entrenamiento y trabajo nodo por nodo, muestran `salud_pnda_2026` con 5,034,885 registros (un trabajo previo con nacidos vivos).
6. **Comparación clúster frente a nodo incompleta.** El *speedup* (tiempo de un nodo dividido entre tiempo del clúster) es menor que 1 y la causa no se midió. La única captura de la corrida de un nodo muestra `hadoop@master`, no la VM «PC4» que nombran las diapositivas 17 y 18.
7. **Curvas mal rotuladas (diapositiva 16).** Son de la corrida de un nodo, mientras que las tablas son del clúster. La curva «MLP» es la regresión lineal. RF y KNN muestran error de prueba, no pérdida de entrenamiento.
8. **KNN «distribuido»** (diapositivas 14 y 15): se evalúa con 1,500 filas (`limit(1500)` en el código), no con unas 44 mil como los demás. Además, por ese `limit`, lo más probable es que corra en una sola tarea; es una inferencia del código, no está comprobada.
9. **Demo en vivo (diapositiva 18):** según los logs, los bloques de Step3 suman unos 6.8 minutos en el clúster y 5.1 en un nodo, y tu parte dura 6.
10. **Afirmaciones del README que no coinciden con el código:** profundidad de RF 8 (es 6), «votación ponderada» en KNN (es mayoría simple) y «escalador ajustado solo con entrenamiento» (se ajusta con todo).

### 8.2 Inconsistencias en tus diapositivas y en el README que las respalda

| Afirmación | Dónde está hoy | Realidad (código o logs) |
| :--- | :--- | :--- |
| Métricas idénticas en clúster y un nodo | diapositiva 17 (imagen); README, tabla D | Difieren (ver 8.1, punto 1) |
| Uso de CPU y RAM por modelo | diapositiva 17 (imagen); README, tabla C | No hay medición registrada |
| «MLP [N,16,8,2]» en la barra de tiempos | diapositiva 17 (imagen) | Ese bloque incluye la regresión lineal y el MLP clasificador |
| SVR converge en la iteración 16; «sin sobreajuste» | diapositiva 16 (imagen) | En la 16 vale 19.04 y llega a 14.70 en la 19–20. No hay pérdida de validación |
| RF baja de 15.7750 a 15.7701 con 25 árboles | diapositiva 16 (imagen); README §5.4 | Son cifras de un nodo; en el clúster el mínimo es 15.7001 con 15 árboles |
| Regresión con MLP `[N,16,8,2]` y con SVR | diapositiva 16 (imagen); README | Son dos `LinearRegression` |
| «¿Cuál es la edad estimada al fallecimiento según sexo, departamento, mes y ola?» | diapositiva «Predicción de Edad Decimal»; README §5.2 | Las variables de entrada también incluyen **año** y **criterio de clasificación** (3.6, bloque 2). La tarjeta tampoco muestra R² = 0.0141, y su MSE (247.8232) no está en los logs: es RMSE² |
| Corrida de un nodo en la VM «PC4» | diapositivas 17 y 18; README §4 | La captura `160030` muestra `hadoop@master` |
| RF `maxDepth=8` | README | `setMaxDepth(6)` |
| Fragmento con `setLabelCol("edad").setFeaturesCol("scaledFeatures")` | README | No existe; el código usa `label` y `features` |
| Precisión del MLP 0.3828 en el clúster | README, tablas B y D | 0.3830; 0.3828 es la de un nodo |
| KNN con votación ponderada | README | Mayoría simple |
| `StandardScaler` ajustado solo con entrenamiento | README §5.2 | Se ajusta sobre todos los datos |
| Curvas «de la corrida del clúster» | comentario de `plot_losses.py` | Son de la corrida de un nodo |
| Un tiempo de regresión y otro de clasificación | README, tablas de tiempos | Es un solo tiempo por bloque con ambas tareas |

### 8.3 Cifras sin respaldo o no verificables

- **CPU y RAM:** sin log ni captura.
- **20.48 MB** (diapositivas 17 y 19): ningún log muestra la salida del scraper.
- **Partición «~176,734 / ~44,184»** (diapositiva 12): es el 80/20 teórico; el tamaño real no se imprimió.
- **Corrida en `local[1]`:** el README ya trae el comando, pero no hay captura del modo.
- **Recursos de las VM trabajadoras:** se infieren del `htop` y del log de otra corrida (executors de 1 núcleo y 1 GB).

### 8.4 Demo en vivo (diapositiva 18): qué respalda el repo

- **Tiempo.** Según los logs, los bloques de Step3 suman 406.32 s (unos 6.8 min) en el clúster y 306.98 s (unos 5.1 min) en un nodo. Es la suma de los tiempos por bloque; el tiempo total del programa no está registrado. Tu parte dura 6 minutos.
- **Lo que hay como evidencia de las corridas:** `outputs/step3_ml_cluster.log`, `outputs/step3_ml_singlenode.log` y las capturas `155117` (clúster) y `160030` (un nodo, con el *prompt* `hadoop@master`).
- **Comandos de la caja derecha:** coinciden con los pasos 4 y 4b del README §7.
- **Comandos de la caja izquierda** (`jps`, `hdfs dfs -ls`, `spark-sql -e ...`): no están en el README ni en ningún archivo del repo. La única evidencia de `jps` es la captura `124300`.
- **Por el código:** cada corrida de Step3 reescribe `training_losses.csv` (`PrintWriter` sobre la misma ruta), así que una corrida nueva reemplazaría las curvas actuales.

### 8.5 Preguntas probables del docente y respuestas veraces

1. **«¿Dónde está la regresión con MLP?»** Spark MLlib solo trae el MLP como clasificador. En regresión usamos una regresión lineal *elastic net* en su lugar. El MLP real está en la clasificación.
2. **«¿Y la SVR?»** MLlib tampoco la tiene. Usamos una regresión lineal con pérdida Huber, robusta a atípicos, que no es SVR. En clasificación usamos `LinearSVC`, una SVM lineal.
3. **«El MLP tiene precisión 0.38, ¿por qué?»** Predice siempre «no virológico». Con proporción p = 0.619, la precisión ponderada es p² = 0.383 y el F1 ponderado 0.473, justo nuestros valores. Con 20 iteraciones no llegó a aprender.
4. **«R² = 0.02, ¿sirven los modelos de regresión?»** No para predecir la edad. El RMSE (15.70) es casi igual a la desviación estándar de la edad (15.86): equivale a predecir la media.
5. **«¿Por qué el clúster es más lento?»** Los datos son pequeños (unos 20 MB). Los algoritmos iterativos pagan coordinación y red en cada iteración, los executors tienen 1 núcleo y 1 GB, y las 7 VM comparten un PC. El *speedup* es 0.63–0.90 y 0.76 en total. Es una explicación razonable, pero no está medida en ningún archivo.
6. **«¿Uso promedio de CPU y memoria?»** No tenemos una medición registrada.
7. **«¿Las métricas de un nodo son iguales a las del clúster?»** No. RF tiene 68.56 % de exactitud en el clúster y 67.68 % en un nodo; KNN, RMSE 16.41 y 17.13.
8. **«¿Por qué cambian si la semilla es 42?»** El particionado de los datos es distinto en cada modo, así que los conjuntos de prueba son distintos (desviación estándar 15.855 frente a 15.895).
9. **«¿Por qué hay capturas con `salud_pnda_2026`?»** Son de una prueba previa con nacidos vivos en el mismo clúster. No son evidencia de este procesamiento.
10. **«¿De dónde lee los datos el ML?»** De la tabla de hechos limpia `covid_pnda_2026.fact_fallecidos_covid`, por nombre, a través del Hive Metastore. Como Step3 es otra aplicación, eso prueba que el catálogo persiste.
11. **«¿Las curvas de pérdida son del clúster?»** No, de la corrida de un nodo. La curva «MLP» es la de la regresión lineal. RF y KNN muestran error de prueba según árboles o vecinos, no pérdida de entrenamiento.
12. **«¿Profundidad del Random Forest?»** 6. El README dice 8 por error.
13. **«¿El KNN es distribuido?»** Envía 2,500 ejemplos por *broadcast* (copia de solo lectura a cada nodo) y evalúa 1,500 filas. Por el `limit`, esas filas probablemente quedan en una sola partición, así que en la práctica correría en una sola tarea; es una inferencia del código, no la medimos.
14. **«¿Hubo fuga de datos?»** Una menor: el escalador y los indexadores se ajustaron antes de dividir.
15. **«¿Usaron la VM de un solo nodo?»** La captura de esa corrida muestra `master`, según el README en modo `local[1]` (un solo hilo).
16. **«¿Recall igual a accuracy en todas las filas?»** Es el *recall* ponderado, que por definición coincide con la exactitud.

### 8.6 Correcciones en tus diapositivas

| Corrección | Hecho | Pendiente |
| :--- | :--- | :--- |
| Quitar «métricas idénticas» | Diapositiva 19 | Imagen de la 17 |
| Quitar CPU y RAM sin medición | Subtítulo de la 17 | Imagen de la 17 |
| Decir que «MLP» y «SVR» de regresión son lineales | Diapositivas 12, 13 y 15 | Imagen de la 16 |
| Añadir la línea base de 61.9 % | Diapositivas 14, 15 y 19 | — |
| Aclarar qué grafica cada curva y que son de un nodo | Subtítulo de la 16 | Imagen de la 16 |
| Comandos de la demo separados y con ruta del `.jar` | Diapositiva 18 | Texto que se sale de la tarjeta derecha |

---

## 9. Cifras clave para tener a mano

| Dato | Valor |
| :--- | :--- |
| Registros (crudos = limpios) | 220,918 |
| Fecha de corte y rango | 17-03-2024; de marzo de 2020 a marzo de 2024 |
| Base lógica y tablas | `covid_pnda_2026`: `stg_fallecidos_covid` (externa) y `fact_fallecidos_covid` (gestionada, 16 columnas) |
| Clúster | 1 maestro + 6 trabajadores, Spark 3.5.1 Standalone, Hive 3.1.3, en un solo PC con VirtualBox |
| Lima | 97,641 muertes (44.2 %) |
| Hombres | 63.1 % |
| ≥ 60 años | 69.8 % |
| Mes con más muertes | abril de 2021, 23,110 |
| Pico de la primera ola | julio de 2020, 18,501 |
| Proporción virológica | 38.3 % (línea base de clasificación ≈ 61.9 %) |
| Mejor clasificador | Random Forest: exactitud 0.6856, F1 0.6889 (clúster) |
| Mejor regresor | Random Forest: RMSE 15.70 frente a ≈ 15.86 de predecir la media; R² 0.019 |
| Tiempo total de Step3 | 406.3 s en el clúster, 307.0 s en un nodo; *speedup* 0.76 |
| *Speedup* por bloque | bloque 4 (*elastic net* + MLP) 0.89 · bloque 5 (Huber + LinearSVC) 0.63 · RF 0.77 · KNN 0.90 |
