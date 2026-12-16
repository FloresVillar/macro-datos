# ClaSp11_V02.ipynb

kernel: Python 3 | celdas: 3


## Celda 1 (código)

```python
val alumnos = spark.read.json("jsonstudent.json")
alumnos.printSchema()
alumnos.collect
alumnos.show

alumnos.cre<tab>

```


## Celda 2 (código)

```python

alumnos.createOrReplaceTempView("alumnos")
spark.sql("SELECT * FROM alumnos").show
spark.sql("SELECT count(1) FROM alumnos GROUP BY sexo").show
spark.sql("SELECT edad,nombre,sexo FROM alumnos WHERE edad = 33").show
spark.sql("SELECT edad,nombre,sexo FROM alumnos WHERE edad = 23 AND sexo = 'F'").show
spark.sql("SELECT edad,nombre,sexo FROM alumnos WHERE edad = 23 AND sexo = 'M'").show
```


## Celda 3 (código)

```python
spark.sql("SELECT count(1) FROM alumnos GROUP BY sexo").show
spark.sql("SELECT edad,nombre,sexo FROM alumnos WHERE edad < 30 and sexo = 'M' ").show
```
