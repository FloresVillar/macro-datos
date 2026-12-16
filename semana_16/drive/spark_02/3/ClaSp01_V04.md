# ClaSp01_V04.ipynb

kernel: Python 3 | celdas: 3


## Celda 1 (código)

```python
val logFile = "shake.txt"
val logData = spark.read.textFile(logFile).cache()
logData 
logData.collect 
logData.count 
```


## Celda 2 (código)

```python
val contA = logData.filter(line => line.contains("a")).count()
val contB = logData.filter(line => line.contains("b")).count()
println(s"Lineas con a: $contA, lineas con b: $contB")
logData.first()
val contW = logData.filter(line => line.contains("without"))
contW.collect
contW.first
contW.count
```


## Celda 3 (código)

```python
val contThe = logData.filter(line => line.contains("the"))
contThe.collect
contThe.first
contThe.count
```
