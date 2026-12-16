# ClaSp01_V06.ipynb

kernel: Python 3 | celdas: 3


## Celda 1 (código)

```python
val txtShake = sc.textFile("shake.txt")
txtShake.collect
```


## Celda 2 (código)

```python
val contar = txtShake.flatMap(line => line.split(" ")).map(word => (word,1)).reduceByKey(_ + _)
```


## Celda 3 (código)

```python
contar.count
contar.collect
contar.toDebugString
contar.cache()
contar.saveAsTextFile("output_shake")
```
