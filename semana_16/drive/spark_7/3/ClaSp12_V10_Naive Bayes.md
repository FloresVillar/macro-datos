# ClaSp12_V10_Naive Bayes.ipynb

kernel: Python 3 | celdas: 7


## Celda 1 (markdown)

Naive Bayes
===========


## Celda 2 (código)

```python
import org.apache.spark.ml.classification.NaiveBayes
import org.apache.spark.ml.evaluation.MulticlassClassificationEvaluator
```


## Celda 3 (código)

```python
val data = spark.read.format("libsvm").load("sample_libsvm_data.txt")
```


## Celda 4 (código)

```python
data.show
+-----+--------------------+
|label|            features|
+-----+--------------------+
|  0.0|(692,[127,128,129...|
|  1.0|(692,[158,159,160...|
|  1.0|(692,[124,125,126...|
+-----+--------------------+
```


## Celda 5 (código)

```python
val Array(trainingData, testData) = data.randomSplit(Array(0.7, 0.3), seed = 1234L)
val model = new NaiveBayes().fit(trainingData)
```


## Celda 6 (código)

```python
val predictions = model.transform(testData)
predictions.show
+-----+--------------------+--------------------+-----------+----------+
|label|            features|       rawPrediction|probability|prediction|
+-----+--------------------+--------------------+-----------+----------+
|  0.0|(692,[95,96,97,12...|[-173678.60946628...|  [1.0,0.0]|       0.0|
|  0.0|(692,[98,99,100,1...|[-178107.24302988...|  [1.0,0.0]|       0.0|
|  0.0|(692,[100,101,102...|[-100020.80519087...|  [1.0,0.0]|       0.0|
+-----+--------------------+--------------------+-----------+----------+
```


## Celda 7 (código)

```python
val evaluator = new MulticlassClassificationEvaluator().setLabelCol("label").setPredictionCol("prediction").setMetricName("accuracy")
val accuracy = evaluator.evaluate(predictions)
println(s"Test set accuracy = $accuracy")
```
