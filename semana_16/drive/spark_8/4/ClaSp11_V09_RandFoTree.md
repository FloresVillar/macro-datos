# ClaSp11_V09_RandFoTree.ipynb

kernel: Python 3 | celdas: 14


## Celda 1 (markdown)

Random Forest (Bosques Aleatorios)
================================== 


## Celda 2 (código)

```python
import org.apache.spark.ml.Pipeline
import org.apache.spark.ml.classification.{RandomForestClassificationModel, RandomForestClassifier}
import org.apache.spark.ml.evaluation.MulticlassClassificationEvaluator
import org.apache.spark.ml.feature.{IndexToString, StringIndexer, VectorIndexer}
```


## Celda 3 (código)

```python
val data = spark.read.format("libsvm").load("sample_libsvm_data.txt")
data.collect
data.show()
data.count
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
val Array(trainingData, testData) = data.randomSplit(Array(0.7, 0.3))
trainingData.show()
+-----+--------------------+
|label|            features|
+-----+--------------------+
|  0.0|(692,[95,96,97,12...|
|  0.0|(692,[100,101,102...|
|  0.0|(692,[121,122,123...|
+-----+--------------------+
```


## Celda 6 (código)

```python
trainingData.count
testData.show()
+-----+--------------------+
|label|            features|
+-----+--------------------+
|  0.0|(692,[98,99,100,1...|
|  0.0|(692,[123,124,125...|
|  0.0|(692,[124,125,126...|
+-----+--------------------+
testData.count
```


## Celda 7 (código)

```python
val rf = new RandomForestClassifier().setLabelCol("indexedLabel").setFeaturesCol("indexedFeatures").setNumTrees(10)
val labelConverter = new IndexToString().setInputCol("prediction").setOutputCol("predictedLabel").setLabels(labelIndexer.labels)
```


## Celda 8 (código)

```python
val pipeline = new Pipeline().setStages(Array(labelIndexer,featureIndexer,rf,labelConverter))
trainingData.show()
+-----+--------------------+
|label|            features|
+-----+--------------------+
|  0.0|(692,[95,96,97,12...|
|  0.0|(692,[100,101,102...|
|  0.0|(692,[121,122,123...|
+-----+--------------------+
```


## Celda 9 (código)

```python
val model = pipeline.fit(trainingData)
testData.show()
+-----+--------------------+
|label|            features|
+-----+--------------------+
|  0.0|(692,[98,99,100,1...|
|  0.0|(692,[123,124,125...|
|  0.0|(692,[124,125,126...|
+-----+--------------------+
```


## Celda 10 (código)

```python
val predictions = model.transform(testData)
predictions.show()
+-----+--------------------+------------+--------------------+-------------+-----------+----------+--------------+
|label|            features|indexedLabel|     indexedFeatures|rawPrediction|probability|prediction|predictedLabel|
+-----+--------------------+------------+--------------------+-------------+-----------+----------+--------------+
|  0.0|(692,[98,99,100,1...|         1.0|(692,[98,99,100,1...|   [0.0,10.0]|  [0.0,1.0]|       1.0|           0.0|
|  0.0|(692,[123,124,125...|         1.0|(692,[123,124,125...|   [0.0,10.0]|  [0.0,1.0]|       1.0|           0.0|
|  0.0|(692,[124,125,126...|         1.0|(692,[124,125,126...|    [2.0,8.0]|  [0.2,0.8]|       1.0|           0.0|
+-----+--------------------+------------+--------------------+-------------+-----------+----------+--------------+
```


## Celda 11 (código)

```python
predictions.select("predictedLabel","label","features").show(3)
```


## Celda 12 (código)

```python
val evaluator = new MulticlassClassificationEvaluator().setLabelCol("indexedLabel").setPredictionCol("prediction").setMetricName("accuracy")
```


## Celda 13 (código)

```python
val accuracy = evaluator.evaluate(predictions)
println(s"Test Error = ${(1.0 - accuracy  )}")
println(s"Accuracy = ${(accuracy)}")
```


## Celda 14 (código)

```python
val treeModel = model.stages(2).asInstanceOf[RandomForestClassificationModel]
println(s"Learned classification tree model:\n ${treeModel.toDebugString}")
```
