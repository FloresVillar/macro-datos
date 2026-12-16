# ClaSp01_V05.ipynb

kernel: Python 3 | celdas: 6


## Celda 1 (código)

```python
val lines = sc.textFile("shake.txt")
lines.collect
val errorsexam = lines.filter(_.startsWith("The"))
errorsexam 
errorsexam.collect 
errorsexam.persist()
errorsexam.count()
```


## Celda 2 (código)

```python
val lineas = sc.textFile("shake.txt") 
lineas.collect
lineas.count
```


## Celda 3 (código)

```python
val errorsexam02 = lineas.filter(_.contains("they"))
errorsexam02.collect
errorsexam02.count
```


## Celda 4 (código)

```python
val errorsexam03 = lineas.filter(_.contains("They"))
errorsexam03.collect
errorsexam03.count
```


## Celda 5 (código)

```python
val errorsexam04 = errorsexam02.map(_.split(" ")(2))
errorsexam04.collect
errorsexam04.count
```


## Celda 6 (código)

```python
val errorsexam05 = errorsexam02.map(_.split(" ")(4))
errorsexam05.collect
errorsexam05.count
```
