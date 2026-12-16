# ClaSp10_V01.ipynb

kernel: Python 3 | celdas: 4


## Celda 1 (código)

```python
val inputfile = sc.textFile("ejemtexto.txt")

inputfile.map(x => x.split(" ")).collect()
inputfile.flatMap(x => x.split(" ")).collect()
```


## Celda 2 (código)

```python
val pairs = sc.parallelize( List( (“This”, 2), (“is”, 3), (“Spark”, 5), (“is”, 3) ) )
pairs.collect().foreach(println)
val pair1 = pairs.reduceByKey((x,y) => x + y)
pair1.collect()
pair1.collect().foreach(println)
```


## Celda 3 (código)

```python
val pair2 = pairs.mapValues( x => x - 1 )
pair2.collect()
pair2.collect().foreach(println)
```


## Celda 4 (código)

```python
pairs.groupByKey().collect().foreach(println)

pairs.reduceByKey((x,y) => x + y, 5).collect().foreach(println)

pairs.groupByKey(2).collect().foreach(println)
```
