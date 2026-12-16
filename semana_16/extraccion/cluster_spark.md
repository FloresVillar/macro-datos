# Extracción: GuiaSpark.pdf (5 páginas): instalación de Spark en clúster

Fuente: `semana_15/GuiaSpark.pdf` (fecha del documento: 2026-12-05). Guía para instalar **Spark 3.5.8** sobre un clúster **Hadoop 3.3.6** (VirtualBox, Ubuntu Server) para el curso de Análisis de Macrodatos. Requisitos: VirtualBox y un clúster Hadoop ya configurado (guía anterior).

Todas las páginas son texto con código, legible como imagen y coinciden con el `.md` existente (`semana_15/GuiaSpark.pdf.md`). No hay diagramas.

---

## Página 1. Requisitos y paso 0 (previos)

- **Snapshots en VirtualBox:** recomendado para poder volver a empezar. Pasos: seleccionar la VM, pestaña *Instantáneas*, nombrar y pulsar *Tomar*; para volver atrás, *Restaurar*.
- **Almacenamiento de Ubuntu Server:** por defecto no ocupa todo el disco. Comando en cada nodo:

```bash
sudo lvextend -l +100%FREE /dev/mapper/ubuntu--vg-ubuntu--lv --resizefs
```

- **Carpeta temporal para Spark:** Spark descomprime librerías en `/tmp`, que puede ser muy pequeño. En cada nodo:

```bash
mkdir -p $HOME/spark-tmp
```

- **Paso 1 (inicio):** en el nodo **MASTER**, descargar Spark.

## Página 2. Paso 1 (descarga) y paso 2 (variables de entorno)

Paso 1 en el MASTER:

```bash
cd /tmp
wget https://archive.apache.org/dist/spark/spark-3.5.8/spark-3.5.8-bin-hadoop3.tgz
sudo tar -xvf /tmp/spark-3.5.8-bin-hadoop3.tgz -C /opt/
sudo mv /opt/spark-3.5.8-bin-hadoop3 /opt/spark
sudo chown -R $USER:$USER /opt/spark
```

Paso 2 en el MASTER: añadir al final de `~/.bashrc` (`nano ~/.bashrc`):

```bash
export SPARK_HOME=/opt/spark
export HADOOP_CONF_DIR=$HADOOP_HOME/etc/hadoop
export YARN_CONF_DIR=$HADOOP_HOME/etc/hadoop
export SPARK_LOCAL_DIRS=$HOME/spark-tmp
export PATH=$PATH:$SPARK_HOME/bin:$SPARK_HOME/sbin
```

Luego: `source ~/.bashrc` y comprobar con `spark-shell --version`.

## Página 3. Paso 3 (spark-env.sh)

En el MASTER, dentro de `/opt/spark/conf`:

```bash
cp spark-env.sh.template spark-env.sh
nano spark-env.sh
```

Al final de `spark-env.sh`:

```bash
export JAVA_HOME=/usr/lib/jvm/java-11-openjdk-amd64   # MODIFICA si usas otra versión de Java
export HADOOP_CONF_DIR=$HADOOP_HOME/etc/hadoop
export YARN_CONF_DIR=$HADOOP_HOME/etc/hadoop
```

Paso 4 (inicio) en el MASTER: `cp spark-defaults.conf.template spark-defaults.conf` y `nano spark-defaults.conf`.

## Página 4. Paso 4 (spark-defaults.conf), paso 5 (logs en HDFS), paso 6 (workers) y paso 8 (demo Scala)

Al final de `spark-defaults.conf`:

```
spark.master yarn
spark.submit.deployMode client
spark.eventLog.enabled true
spark.eventLog.dir hdfs:///spark-logs
spark.history.fs.logDirectory hdfs:///spark-logs
spark.local.dir $HOME/spark-tmp
spark.yarn.jars local:/opt/spark/jars/*
spark.hadoop.validateOutputSpecs false
```

Paso 5: con Hadoop corriendo (`start-dfs.sh`, `start-yarn.sh`), crear la carpeta de logs:

```bash
hdfs dfs -mkdir /spark-logs
hdfs dfs -chmod 777 /spark-logs
```

Paso 6 (desde el MASTER, por cada worker):

```bash
scp -r /opt/spark hadoop@worker1:/tmp/
scp ~/.bashrc hadoop@worker1:~/.bashrc
```

Paso 7 (en cada WORKER): mover `/tmp/spark` a `/opt/spark`, asignar permisos (`sudo chown -R $USER:$USER /opt/spark`) y `source ~/.bashrc`.

Paso 8, demo de conteo de errores: crear un log de prueba en `/tmp/dummy.log` con 6 líneas (3 `ERROR`, 2 `INFO`, 1 `WARN`), subirlo a HDFS:

```bash
hdfs dfs -mkdir /logs
hdfs dfs -put -f /tmp/dummy.log /logs/system_traffic.txt
```

## Página 5. Paso 8 (continuación) y paso 9 (K-Means)

Sesión interactiva:

```bash
spark-shell --master yarn --deploy-mode client
```

Dentro de Scala:

```scala
// Leer el log
val logFile = spark.read.textFile("hdfs:///logs/system_traffic.txt")

// Contar las veces que ocurrió un error
val errorCount = logFile.filter(line => line.contains("ERROR")).count()

// Imprimir el resultado
println(s"Errores detectados: $errorCount")
```

Paso 9, demo de clustering con K-Means: descargar `points.csv` y `kmeans_demo.scala` desde el repositorio de la ayudantía (`HectorBobbio/Ayudantia-Macrodatos-2026I`) con `wget` a `/tmp`, subir el CSV a HDFS y ejecutar el script:

```bash
hdfs dfs -mkdir -p /ejemplo-scala
hdfs dfs -put -f /tmp/points.csv /ejemplo-scala/points.csv
spark-shell --master yarn --deploy-mode client -i /tmp/kmeans_demo.scala
```

El contenido de `kmeans_demo.scala` no está en la guía (solo el enlace); no se pudo revisar.

---

## Resumen para el examen (qué hace cada paso)

| Paso | Qué se hace | Dónde |
|---|---|---|
| 0 | Snapshot de VMs, extender disco, carpeta `spark-tmp` | Cada nodo |
| 1 | Descargar Spark 3.5.8 a `/opt/spark` | MASTER |
| 2 | Variables de entorno (`SPARK_HOME`, `HADOOP_CONF_DIR`, `YARN_CONF_DIR`, `SPARK_LOCAL_DIRS`, `PATH`) | MASTER (`~/.bashrc`) |
| 3 | `spark-env.sh`: `JAVA_HOME`, `HADOOP_CONF_DIR`, `YARN_CONF_DIR` | MASTER |
| 4 | `spark-defaults.conf`: master YARN, deploy mode client, event log en HDFS, `spark.local.dir`, `spark.yarn.jars` | MASTER |
| 5 | Crear `/spark-logs` en HDFS con permisos 777 | HDFS |
| 6 y 7 | Copiar Spark y `.bashrc` a los workers; mover, dar permisos y recargar | MASTER -> WORKERS |
| 8 | Demo: contar líneas con `ERROR` en `hdfs:///logs/system_traffic.txt` | spark-shell (YARN) |
| 9 | Demo: K-Means sobre `points.csv` con `spark-shell -i kmeans_demo.scala` | spark-shell (YARN) |

## Observaciones de la guía (tal como están escritas)

- Los pasos 2 y 3 usan `$HADOOP_HOME`, pero la guía no la define en ningún paso: se asume que ya existe por la guía de Hadoop anterior.
- En el paso 1 el tarball se descarga a `/tmp`, y el paso 7 mueve `/tmp/spark` (no `/tmp/spark-3.5.8...`), porque el paso 6 copió la carpeta ya renombrada.
- El paso 9 usa `/tmp` para los archivos de demo, mientras que los pasos 0 y 4 usan `$HOME/spark-tmp` para el almacenamiento temporal de Spark; son cosas distintas.
