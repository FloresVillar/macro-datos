# ClaSp12_V09_LSVM.ipynb

kernel: Python 3 | celdas: 5


## Celda 1 (markdown)

Linear Support Vector Machine
=============================


## Celda 2 (código)

```python
import org.apache.spark.ml.classification.LinearSVC
```


## Celda 3 (código)

```python
val training = spark.read.format("libsvm").load("sample_libsvm_data.txt")
```


## Celda 4 (código)

```python
training.collect
training.show
+-----+--------------------+
|label|            features|
+-----+--------------------+
|  0.0|(692,[127,128,129...|
|  1.0|(692,[158,159,160...|
|  1.0|(692,[124,125,126...|
+-----+--------------------+
training.count
```


## Celda 5 (código)

```python
val lsvc = new LinearSVC().setMaxIter(10).setRegParam(0.1)
val lsvcModel = lsvc.fit(training)
println(s"Coefficients: ${lsvcModel.coefficients} Intercept: ${lsvcModel.intercept}")
```
