# ClaSp12_V08_ClaPerceptron.ipynb

kernel: Python 3 | celdas: 11


## Celda 1 (markdown)

Clasificacion Perceptron Multicapa
===================================


## Celda 2 (código)

```python
import org.apache.spark.ml.classification.MultilayerPerceptronClassifier
import org.apache.spark.ml.evaluation.MulticlassClassificationEvaluator
```


## Celda 3 (código)

```python
data.collect
data.show
+-----+--------------------+
|label|            features|
+-----+--------------------+
|  1.0|(4,[0,1,2,3],[-0....|
|  1.0|(4,[0,1,2,3],[-0....|
|  1.0|(4,[0,1,2,3],[-0....|
+-----+--------------------+
```


## Celda 4 (código)

```python
val data = spark.read.format("libsvm").load("sample_multiclass_classification_data.txt")
```


## Celda 5 (código)

```python
val splits = data.randomSplit(Array(0.6, 0.4), seed = 1234L)
val train = splits(0)
val test = splits(1)
```


## Celda 6 (código)

```python
train.show
+-----+--------------------+
|label|            features|
+-----+--------------------+
|  0.0|(4,[0,1,2,3],[-0....|
|  0.0|(4,[0,1,2,3],[-0....|
|  0.0|(4,[0,1,2,3],[-0....|
+-----+--------------------+
train.count
```


## Celda 7 (código)

```python
test.show
+-----+--------------------+
|label|            features|
+-----+--------------------+
|  0.0|(4,[0,1,2,3],[-0....|
|  0.0|(4,[0,1,2,3],[-0....|
|  0.0|(4,[0,1,2,3],[-0....|
+-----+--------------------+
test.count
```


## Celda 8 (código)

```python
val layers = Array[Int](4, 5, 4, 3)
val trainer = new MultilayerPerceptronClassifier().setLayers(layers).setBlockSize(128).setSeed(1234L).setMaxIter(100)
val model = trainer.fit(train)
val result = model.transform(test)
```


## Celda 9 (código)

```python
result.collect
result.show
+-----+--------------------+--------------------+--------------------+----------+
|label|            features|       rawPrediction|         probability|prediction|
+-----+--------------------+--------------------+--------------------+----------+
|  0.0|(4,[0,1,2,3],[-0....|[-29.588369001638...|[2.63020383878084...|       2.0|
|  0.0|(4,[0,1,2,3],[-0....|[125.657894478296...|[1.0,1.4484875476...|       0.0|
|  0.0|(4,[0,1,2,3],[-0....|[126.190155254739...|[1.0,5.1578089761...|       0.0|
+-----+--------------------+--------------------+--------------------+----------+
```


## Celda 10 (código)

```python
val predictionAndLabels = result.select("prediction", "label")
predictionAndLabels.show
```


## Celda 11 (código)

```python
val evaluator = new MulticlassClassificationEvaluator().setMetricName("accuracy")
evaluator.evaluate(predictionAndLabels)
```
