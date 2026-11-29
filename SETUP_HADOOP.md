# Setup de Hadoop para CC531 (instalado el 2026-11-28)

Sigue al pie de la letra `semana_1/Instalacion-Hadoop-3.md`.

## Lo instalado

| Qué | Versión | Ruta |
|-----|---------|------|
| Apache Hadoop | 3.3.0 | `C:\Hadoop3` |
| winutils + hadoop.dll | `hadoop-3.3.0-YARN-8246` | `C:\Hadoop3\bin` |
| Java | Temurin JDK 8 (1.8.0_512) | `C:\java` |

Integridad: `hadoop-3.3.0.tar.gz` verificado contra el **SHA-512** de Apache
(`9ac5a5a8…b4f5b`). El binario de winutils es la variante **YARN-8246**, que es la
que indica la guía (no la carpeta genérica `hadoop-3.3.0`).

> El JDK 8 en `C:\java` es el que exige la guía. Windows no distingue mayúsculas, así
> que `C:\Java` y `C:\java` son la misma ruta.

## Configuración aplicada (`C:\Hadoop3\etc\hadoop`)

- **core-site.xml** — `fs.default.name = hdfs://0.0.0.0:19000`
- **hdfs-site.xml** — `dfs.replication = 1`, `dfs.namenode.name.dir = /Hadoop3/data/namenode`,
  `dfs.datanode.data.dir = /Hadoop3/data/datanode`
- **mapred-site.xml** — `mapreduce.framework.name = yarn` + `mapreduce.application.classpath`
- **yarn-site.xml** — `yarn.nodemanager.aux-services = mapreduce_shuffle` + `env-whitelist`
- **hadoop-env.cmd** — `set JAVA_HOME=C:\java`

Directorios creados: `C:\Hadoop3\data\namenode` y `C:\Hadoop3\data\datanode`.

## Variables de entorno

```
JAVA_HOME   = C:\java
HADOOP_HOME = C:\Hadoop3
PATH        += C:\Hadoop3\bin; C:\java\bin; C:\scala-2.12.15\bin; C:\spark\bin
```

## Lo que ya está hecho y verificado

```powershell
hadoop version
# Hadoop 3.3.0
# Source code repository https://gitbox.apache.org/repos/asf/hadoop.git
```

`hdfs namenode -format` → **`Storage directory C:\Hadoop3\data\namenode has been successfully formatted.`**

## Lo que falta: arrancar el cluster (requiere Administrador)

El arranque usa `start-dfs.cmd` y `start-yarn.cmd`, que abren **ventanas de consola** y
crean el NodeManager de YARN. Eso necesita una **PowerShell como Administrador**; no se
puede hacer desde un proceso sin elevación.

1. Abre **PowerShell como Administrador** (clic derecho → Ejecutar como administrador).
2. Ve a la carpeta del repo y arranca:

```powershell
cd C:\Users\USUARIO\OneDrive\Desktop\macro-datos
.\hadoop.ps1 start
```

`hadoop.ps1 start` llama a `C:\Hadoop3\sbin\start-dfs.cmd` y `start-yarn.cmd`.

3. Comprueba los puertos:

```powershell
.\hadoop.ps1 status
```

| Puerto | Servicio |
|--------|----------|
| 9870 | NameNode UI |
| 8088 | ResourceManager UI |
| 8042 | NodeManager UI |
| 19000 | HDFS RPC |

4. Abre en el navegador: http://localhost:8088/

## Prueba de extremo a extremo (la del repo)

`GUIA_EJECUCION.md` (raíz) documenta esta prueba. Los archivos deben estar en una ruta
local absoluta; la guía usa `C:/` directamente, pero **crear archivos en la raíz de `C:\`
requiere administrador**, así que quedaron en `C:\prueba\`:

| Archivo | Origen | Destino |
|---|---|---|
| `input_file.txt` | `semana_1/input_file.txt` | `C:\prueba\input_file.txt` |
| `MapReduceClient.jar` | `semana_1/MapReduceClient.zip` | `C:\prueba\MapReduceClient.jar` |

Con el cluster arrancado:

```cmd
hadoop fs -mkdir -p /input_dir
hadoop fs -put C:/prueba/input_file.txt /input_dir
hadoop fs -ls /input_dir/
hadoop fs -rm -r /output_dir
hadoop jar C:/prueba/MapReduceClient.jar wordcount /input_dir /output_dir
hadoop fs -cat /output_dir/*
```

## Notas

- El antiguo `C:\hadoop` (solo con `winutils.exe`) **se eliminó** el 2026-11-28: ahora todo
  está en `C:\Hadoop3`.
- Para detener el cluster: `.\hadoop.ps1 stop` (o `C:\Hadoop3\sbin\stop-all.cmd`).
- Si algún día hay que reformatear: `.\hadoop.ps1 format` (pide confirmación y borra el
  datanode).
- Spark no necesita el cluster arrancado: corre en `local[*]`. Lo que sí necesita es
  `HADOOP_HOME` apuntando a `C:\Hadoop3` para encontrar `winutils.exe`.
