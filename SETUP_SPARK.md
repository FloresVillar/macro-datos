# Setup de Spark para CC531 (instalado el 2026-11-28)

Este repo estaba **clonado y sin nada instalado**. Aquí queda lo instalado para Spark,
siguiendo `semana_9/instalacion spark3.3.2.pdf` y `semana_9/GUIA_EJECUCION.md`.
Para Hadoop ver **`SETUP_HADOOP.md`**.

## Lo instalado

| Qué | Versión | Ruta | Tamaño |
|-----|---------|------|--------|
| Apache Spark | 3.3.2 (bin-hadoop3) | `C:\spark` | ~326 MB |
| **Temurin JDK** | **8 (1.8.0_512)** | **`C:\java`** | ~290 MB |
| Scala | 2.12.15 | `C:\scala-2.12.15` | ~20 MB |
| Apache Hadoop | 3.3.0 | `C:\Hadoop3` | ~1.1 GB |
| XGBoost | xgboost4j-spark 1.7.6 | `C:\spark\jars` | ~5.5 MB |

Integridad: el tgz de Spark se verificó contra el **SHA-512** publicado por Apache
(`4cd23960…ded23a1`). El JDK vino del API oficial de Adoptium.

> El 2026-11-28 se eliminaron los restos de intentos previos: `C:\jdk-11` (305 MB, JDK 11
> ya innecesario) y `C:\hadoop` (3 MB, solo `winutils.exe`). Ahora todo está en `C:\java`
> y `C:\Hadoop3`. En total se liberaron 308 MB.

### Variables de entorno (persistentes, perfil de usuario)

```
JAVA_HOME   = C:\java
HADOOP_HOME = C:\Hadoop3
SCALA_HOME  = C:\scala-2.12.15
SPARK_HOME  = C:\spark
PATH        += C:\spark\bin; C:\Hadoop3\bin; C:\java\bin; C:\scala-2.12.15\bin
```

> Abre una **terminal nueva** para que tome las variables (Windows no actualiza las
> ventanas ya abiertas). En la sesión actual: `. .\spark-env.ps1`.

### Si `spark-env.ps1` no se deja ejecutar

La política es `RemoteSigned`. Si sale *"no está firmado digitalmente"*:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
. .\spark-env.ps1
```

Alternativa en cmd, sin scripts:

```cmd
set JAVA_HOME=C:\java
set HADOOP_HOME=C:\Hadoop3
set SCALA_HOME=C:\scala-2.12.15
set SPARK_HOME=C:\spark
set PATH=C:\spark\bin;C:\Hadoop3\bin;C:\java\bin;C:\scala-2.12.15\bin;%PATH%
```

Además, `C:\spark\conf\spark-env.cmd` ya deja `JAVA_HOME`/`HADOOP_HOME` definidos para
Spark, así que `spark-submit`/`spark-shell`/`run-example` funcionan incluso si la terminal
no tiene las variables.

## Comparación con el PDF (`instalacion spark3.3.2.pdf`)

| PDF pide | Real | Estado |
|---|---|---|
| `JAVA_HOME = C:\java` | `C:\java` (JDK 8) | ✅ idéntico |
| `SCALA_HOME = C:\Program Files (x86)\scala` | `C:\scala-2.12.15` | ⚠️ distinta ruta |
| `SPARK_HOME = C:\spark` | `C:\spark` | ✅ idéntico |
| `PATH`: `C:\java\bin`, `C:\spark\bin` | ambos + hadoop + scala | ✅ están |
| Instalar scala-2.12.15 | instalado (ZIP) | ✅ versión correcta |

**Única diferencia pendiente:** la carpeta de Scala. El `.msi` instala en
`C:\Program Files (x86)\scala` y crear carpetas ahí exige **administrador**. Si se ejecuta
(https://github.com/scala/scala/releases/download/v2.12.15/scala-2.12.15.msi), basta
cambiar `SCALA_HOME`. Funcionalmente es equivalente.

## Comprobar que funciona

```powershell
java -version              # openjdk version "1.8.0_512"
scala -version             # Scala code runner version 2.12.15
hadoop version             # Hadoop 3.3.0
spark-submit --version     # 3.3.2 / Scala 2.12.15 / OpenJDK 1.8.0_512
cd C:\spark\bin
run-example SparkPi 10     # "Pi is roughly 3.14..."
```

Pruebas de ML de este repo (desde la raíz):

```powershell
spark-shell -i .\smoke_ml.scala    # Pipeline + LR + RandomForest + LinearRegression + métricas
spark-shell -i .\xgb_test.scala    # XGBoost + curva de pérdida
```

Resultados obtenidos: `accuracy 1.0000`, `f1 1.0000`, `rmse 0.8355`, `r2 0.9957`,
`XGBoost DISPONIBLE`.

## Notas importantes

- **Spark no necesita el cluster Hadoop arrancado**: corre en `local[*]`. Solo necesita
  `HADOOP_HOME` para encontrar `winutils.exe` (si no, falla con
  `HADOOP_HOME and hadoop.home.dir are unset`).
- **JDK 17 no sirve** para Spark 3.3.2. El sistema tiene JDK 17 en
  `C:\Program Files\Java\jdk-17`; no se tocó, pero **no debe usarse con Spark ni Hadoop**.
- **XGBoost ya está en `C:\spark\jars`**, así que *no* hace falta `--packages`.
  Si se vuelve a usar `--packages`, Ivy puede traer `scala-library`/`scala-reflect` de
  otra versión y **romper el REPL** con `NoSuchMethodError ... MutableSettings`.
  Solo deben copiarse a `C:\spark\jars` los jars `ml.dmlc_xgboost4j*`.
- **SVR no existe en Spark.** `spark.ml` solo tiene `LinearSVC` (clasificación). Para la
  regresión del enunciado hay que implementarlo aparte (SGD sobre pérdida ε-insensible)
  o justificar `LinearRegression` con `loss="huber"`.

## Reinstalar en otra máquina

1. Spark: `archive.apache.org/dist/spark/spark-3.3.2/spark-3.3.2-bin-hadoop3.tgz` → `C:\spark`
2. JDK 8: `api.adoptium.net/v3/binary/latest/8/ga/windows/x64/jdk/hotspot/normal/eclipse` → `C:\java`
3. Scala: `github.com/scala/scala/releases/download/v2.12.15/scala-2.12.15.zip` → `C:\scala-2.12.15`
4. Hadoop: ver `SETUP_HADOOP.md`
5. Variables de entorno de arriba
6. XGBoost: `spark-shell --packages ml.dmlc:xgboost4j-spark_2.12:1.7.6` una vez, y copiar
   solo los jars `ml.dmlc_xgboost4j*` del caché Ivy a `C:\spark\jars`
