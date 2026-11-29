# spark-env.ps1 — carga el entorno de Spark 3.3.2 + Hadoop 3.3.0 de esta maquina.
#
#   . .\spark-env.ps1          (dot-source, para que afecte a la sesion actual)
#
# Rutas instaladas el 2026-11-28 (ver SETUP_SPARK.md y SETUP_HADOOP.md):
#   C:\spark          Spark 3.3.2 (bin-hadoop3)                -> SPARK_HOME
#   C:\Hadoop3        Hadoop 3.3.0 + winutils YARN-8246        -> HADOOP_HOME
#   C:\java           Temurin JDK 8 (1.8.0_512)                -> JAVA_HOME
#   C:\scala-2.12.15  Scala 2.12.15                            -> SCALA_HOME

$env:JAVA_HOME   = 'C:\java'
$env:HADOOP_HOME = 'C:\Hadoop3'
$env:SCALA_HOME  = 'C:\scala-2.12.15'
$env:SPARK_HOME  = 'C:\spark'

$rutas = @('C:\spark\bin', 'C:\Hadoop3\bin', 'C:\Hadoop3\sbin', 'C:\java\bin', 'C:\scala-2.12.15\bin')

# PATH sin duplicados: se quitan las entradas previas de estas mismas rutas
$partes = $env:PATH -split ';' | Where-Object {
    $_ -and $rutas -notcontains $_
}
$env:PATH = (($rutas + $partes) -join ';')

Write-Host "Entorno cargado:" -ForegroundColor Green
Write-Host "  JAVA_HOME   = $env:JAVA_HOME"
Write-Host "  HADOOP_HOME = $env:HADOOP_HOME"
Write-Host "  SCALA_HOME  = $env:SCALA_HOME"
Write-Host "  SPARK_HOME  = $env:SPARK_HOME"
Write-Host ""
Write-Host "Pruebas:" -ForegroundColor Cyan
Write-Host "  java -version      -> 1.8.0_512"
Write-Host "  scala -version     -> 2.12.15"
Write-Host "  hadoop version     -> 3.3.0"
Write-Host "  spark-submit --version"
Write-Host "  cd C:\spark\bin; .\run-example SparkPi 10"
Write-Host "  spark-shell -i .\smoke_ml.scala"
Write-Host ""
Write-Host "Cluster Hadoop (necesita PowerShell como Administrador):" -ForegroundColor Yellow
Write-Host "  .\hadoop.ps1 start | status | stop"
