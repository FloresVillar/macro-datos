# ClaSp11_V06_LogBin.ipynb

kernel: Python 3 | celdas: 8


## Celda 1 (markdown)

Regresion logistica binomial
=============================


## Celda 2 (código)

```python
import org.apache.spark.ml.classification.LogisticRegression
val training = spark.read.format("libsvm").load("sample_libsvm_data.txt")
training
training.show()
+-----+--------------------+
|label|            features|
+-----+--------------------+
|  0.0|(692,[127,128,129...|
|  1.0|(692,[158,159,160...|
|  1.0|(692,[124,125,126...|
+-----+--------------------+
```


## Celda 3 (código)

```python
val lr = new LogisticRegression().setMaxIter(10).setRegParam(0.3).setElasticNetParam(0.8)
val lrModel = lr.fit(training)
```


## Celda 4 (código)

```python
println(s"Coefficients: ${lrModel.coefficients} Intercept: ${lrModel.intercept}")
```


## Celda 5 (código)

```python
val mlr = new LogisticRegression().setMaxIter(10).setRegParam(0.3).setElasticNetParam(0.8).setFamily("multinomial")
val mlrModel = mlr.fit(training)
```


## Celda 6 (código)

```python
println(s"Multinomial coefficients: ${mlrModel.coefficientMatrix}")
println(s"Multinomial intercepts: ${mlrModel.interceptVector}")
```


## Celda 7 (código)

```python
val trainingSummary = lrModel.binarySummary

val objectiveHistory = trainingSummary.objectiveHistory
println("objectiveHistory:")
objectiveHistory.foreach(loss => println(loss))
```


## Celda 8 (código)

```python
val fMeasure = trainingSummary.fMeasureByThreshold
val maxFMeasure = fMeasure.select(max("F-Measure")).head().getDouble(0)
val bestThreshold = fMeasure.where($"F-Measure" === maxFMeasure).select("threshold").head().getDouble(0)
lrModel.setThreshold(bestThreshold)
```
