# ClaSp11_V08_DeTree.ipynb

kernel: Python 3 | celdas: 14


## Celda 1 (markdown)

Clasificacion Arboles de Decisiòn
=================================


## Celda 2 (código)

```python
import org.apache.spark.ml.Pipeline
import org.apache.spark.ml.classification.DecisionTreeClassificationModel
import org.apache.spark.ml.classification.DecisionTreeClassifier
import org.apache.spark.ml.evaluation.MulticlassClassificationEvaluator
import org.apache.spark.ml.feature.{IndexToString, StringIndexer, VectorIndexer}
import org.apache.spark.sql.DataFrame
```


## Celda 3 (código)

```python
val data = spark.read.format("libsvm").load("sample_libsvm_data.txt")
data.show()
+-----+--------------------+
|s|
+---label|            feature
--+--------------------+
|  0.0|(692,[127,128,129...|
|  1.0|(692,[158,159,160...|
|  1.0|(692,[124,125,126...|
+-----+--------------------+
data.count
```


## Celda 4 (código)

```python
val labelIndexer = new StringIndexer().setInputCol("label").setOutputCol("indexedLabel").fit(data)
val featureIndexer = new VectorIndexer().setInputCol("features").setOutputCol("indexedFeatures").setMaxCategories(4).fit(data)
```


## Celda 5 (código)

```python
val Array(trainingData,testData) = data.randomSplit(Array(0.7,0.3))
trainingData.count
trainingData.show()
+-----+--------------------+
|label|            features|
+-----+--------------------+
|  0.0|(692,[95,96,97,12...|
|  0.0|(692,[98,99,100,1...|
|  0.0|(692,[100,101,102...|
+-----+--------------------+
```


## Celda 6 (código)

```python
testData.count
testData.show
+-----+--------------------+
|label|            features|
+-----+--------------------+
|  0.0|(692,[121,122,123...|
|  0.0|(692,[123,124,125...|
|  0.0|(692,[124,125,126...|
+-----+--------------------+
```


## Celda 7 (código)

```python
val dt = new DecisionTreeClassifier().setLabelCol("indexedLabel").setFeaturesCol("indexedFeatures")
val labelConverter = new IndexToString().setInputCol("prediction").setOutputCol("predictedLabel").setLabels(labelIndexer.labels)
```


## Celda 8 (markdown)




## Celda 9 (código)

```python
val pipeline = new Pipeline().setStages(Array(labelIndexer,featureIndexer,dt,labelConverter))
```


## Celda 10 (código)

```python
val model = pipeline.fit(trainingData)
val predictions = model.transform(testData)
```


## Celda 11 (código)

```python
predictions.show()
+-----+--------------------+------------+--------------------+-------------+-----------+----------+--------------+
|label|            features|indexedLabel|     indexedFeatures|rawPrediction|probability|prediction|predictedLabel|
+-----+--------------------+------------+--------------------+-------------+-----------+----------+--------------+
|  0.0|(692,[121,122,123...|         1.0|(692,[121,122,123...|   [0.0,31.0]|  [0.0,1.0]|       1.0|           0.0|
|  0.0|(692,[123,124,125...|         1.0|(692,[123,124,125...|   [0.0,31.0]|  [0.0,1.0]|       1.0|           0.0|
|  0.0|(692,[124,125,126...|         1.0|(692,[124,125,126...|   [0.0,31.0]|  [0.0,1.0]|       1.0|           0.0|
+-----+--------------------+------------+--------------------+-------------+-----------+----------+--------------+
```


## Celda 12 (código)

```python
predictions.select("predictedLabel","label","features").show(5)
+--------------+-----+--------------------+
|predictedLabel|label|            features|
+--------------+-----+--------------------+
|           0.0|  0.0|(692,[121,122,123...|
|           0.0|  0.0|(692,[123,124,125...|
|           0.0|  0.0|(692,[124,125,126...|
+--------------+-----+--------------------+
```


## Celda 13 (código)

```python
val evaluator = new MulticlassClassificationEvaluator().setLabelCol("indexedLabel").setPredictionCol("prediction").setMetricName("accuracy")
val accuracy = evaluator.evaluate(predictions)
println(s"Test Error = ${(1.0 - accuracy  )}")
println(s"Axxuracy = ${(accuracy)}")
```


## Celda 14 (código)

```python
val treeModel = model.stages(2).asInstanceOf[DecisionTreeClassificationModel]
println(s"Learned classification tree model:\n ${treeModel.toDebugString}")
```
