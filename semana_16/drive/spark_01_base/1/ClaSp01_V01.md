# ClaSp01_V01.ipynb

kernel: Python 3 | celdas: 7


## Celda 1 (código)

```python
INGRESAR A LA PAGINA DE APACHE SPARK
DESCARGAR EL SPARK
Instalar scala-2.12.10

https://spark.apache.org/
https://archive.apache.org/dist/spark/spark-3.0.1/
https://archive.apache.org/dist/spark/spark-3.0.1/
spark-3.0.1-bin-hadoop2.7.tgz

c:-
  +spark
     +bin
     +conf
     +...

VARIABLES DE USUARIO
--------------------
JAVA_HOME  C:\java
SCALA_HOME C:\Program Files (x86)\scala
SPARK_HOME C:\spark

VARIABLES DEL SISTEMA
---------------------
PATH
C:\java\bin
C:\spark\bin


```


## Celda 2 (markdown)

Ejecutar un ejemplo
Ingresar a:


## Celda 3 (código)

```python
cd C:\spark\bin
run-example SparkPi 10
```


## Celda 4 (markdown)

Ejecutar Spark


## Celda 5 (código)

```python
spark-shell
```


## Celda 6 (markdown)

Ejemplo


## Celda 7 (código)

```python
val txtShake = sc.textFile("repos.txt")
txtShake.collect

val query = txtShake.flatMap(line => line.split(",")).map(word => (word,1)).reduceByKey(_ + _)
query.toDebugString
query.cache()

query.saveAsTextFile("output_shake_")
query.collect
```
