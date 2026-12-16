# ClaSp12_V01_GradientBoosted.ipynb

kernel: Python 3 | celdas: 15


## Celda 1 (markdown)


Gradient-boosted tree classifier
================================



## Celda 2 (código)

```python
import org.apache.spark.ml.Pipeline
import org.apache.spark.ml.classification.{GBTClassificationModel, GBTClassifier}
import org.apache.spark.ml.evaluation.MulticlassClassificationEvaluator
import org.apache.spark.ml.feature.{IndexToString,StringIndexer,VectorIndexer}
```


## Celda 3 (código)

```python
val data = spark.read.format("libsvm").load("sample_libsvm_data.txt")
data.collect
data.show
+-----+--------------------+
|label|            features|
+-----+--------------------+
|  0.0|(692,[127,128,129...|
|  1.0|(692,[158,159,160...|
|  1.0|(692,[124,125,126...|
+-----+--------------------+
```


## Celda 4 (código)

```python
val labelIndexer = new StringIndexer().setInputCol("label").setOutputCol("indexedLabel").fit(data)
val featureIndexer = new VectorIndexer().setInputCol("features").setOutputCol("indexedFeatures").setMaxCategories(4).fit(data)
```


## Celda 5 (código)

```python
val Array(trainingData, testData) = data.randomSplit(Array(0.7,0.3))
```


## Celda 6 (código)

```python
trainingData.show
+-----+--------------------+
|label|            features|
+-----+--------------------+
|  0.0|(692,[95,96,97,12...|
|  0.0|(692,[121,122,123...|
|  0.0|(692,[122,123,124...|
+-----+--------------------+
trainingData.count
```


## Celda 7 (código)

```python
testData.show
+-----+--------------------+
|label|            features|
+-----+--------------------+
|  0.0|(692,[98,99,100,1...|
|  0.0|(692,[100,101,102...|
|  0.0|(692,[123,124,125...|
+-----+--------------------+
testData.count
```


## Celda 8 (código)

```python
val gbt = new GBTClassifier().setLabelCol("indexedLabel").setFeaturesCol("indexedFeatures").setMaxIter(10).setFeatureSubsetStrategy("auto")
val labelConverter = new IndexToString().setInputCol("prediction").setOutputCol("predictedLabel").setLabels(labelIndexer.labels)
```


## Celda 9 (código)

```python
val pipeline = new Pipeline().setStages(Array(labelIndexer, featureIndexer, gbt, labelConverter))
```


## Celda 10 (código)

```python
val model = pipeline.fit(trainingData)
val predictions = model.transform(testData)
```


## Celda 11 (código)

```python
predictions.show
+-----+--------------------+------------+--------------------+--------------------+--------------------+----------+--------------+
|label|            features|indexedLabel|     indexedFeatures|       rawPrediction|         probability|prediction|predictedLabel|
+-----+--------------------+------------+--------------------+--------------------+--------------------+----------+--------------+
|  0.0|(692,[98,99,100,1...|         1.0|(692,[98,99,100,1...|[-1.3259026792203...|[0.06587782434721...|       1.0|           0.0|
|  0.0|(692,[100,101,102...|         1.0|(692,[100,101,102...|[-1.3259026792203...|[0.06587782434721...|       1.0|           0.0|
|  0.0|(692,[123,124,125...|         1.0|(692,[123,124,125...|[-1.3259026792203...|[0.06587782434721...|       1.0|           0.0|
+-----+--------------------+------------+--------------------+--------------------+--------------------+----------+--------------+
```


## Celda 12 (código)

```python
predictions.select("predictedLabel","label","features").show(5)
+--------------+-----+--------------------+
|predictedLabel|label|            features|
+--------------+-----+--------------------+
|           0.0|  0.0|(692,[98,99,100,1...|
|           0.0|  0.0|(692,[100,101,102...|
|           0.0|  0.0|(692,[123,124,125...|
+--------------+-----+--------------------+
```


## Celda 13 (código)

```python
val evaluator = new MulticlassClassificationEvaluator().setLabelCol("indexedLabel").setPredictionCol("prediction").setMetricName("accuracy")
```


## Celda 14 (código)

```python
val accuracy = evaluator.evaluate(predictions)
println(s"Test Error = ${1.0 - accuracy}")
println(s"Test Error = ${accuracy}")
```


## Celda 15 (código)

```python
val gbtModel = model.stages(2).asInstanceOf[GBTClassificationModel]
println(s"Learned classification GBT model:\n ${gbtModel.toDebugString}")
```
