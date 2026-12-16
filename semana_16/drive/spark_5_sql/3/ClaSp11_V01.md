# ClaSp11_V01.ipynb

kernel: Python 3 | celdas: 2


## Celda 1 (código)

```python
val alumni = spark.read.json("mijson.json")
alumni.printSchema()
alumni.collect
alumni.createOrReplaceTempView("alumni")
alumni.show()
```


## Celda 2 (código)

```python
spark.sql("SELECT * FROM alumni").show
spark.sql("SELECT count(1) as nombre FROM alumni").show
spark.sql("SELECT * FROM alumni ORDER BY nombre").show
spark.sql("SELECT * FROM alumni ORDER BY nombre").show(2)
spark.sql("SELECT * FROM alumni ORDER BY edad").show
```
