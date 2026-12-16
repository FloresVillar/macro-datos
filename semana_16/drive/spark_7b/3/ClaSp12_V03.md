# ClaSp12_V03.ipynb

kernel: Python 3 | celdas: 25


## Celda 1 (markdown)

Heatlh Case


## Celda 2 (código)

```python
import org.apache.spark.ml.feature.VectorAssembler
import org.apache.spark.ml.linalg.Vectors
import org.apache.spark.ml.feature.StringIndexer
import org.apache.spark.ml.Pipeline
import org.apache.spark.ml.classification.{RandomForestClassificationModel, RandomForestClassifier}
import org.apache.spark.ml.evaluation.MulticlassClassificationEvaluator
import org.apache.spark.ml.feature.{IndexToString, StringIndexer, VectorIndexer}
import org.apache.spark.sql.SparkSession
import org.apache.spark.rdd.RDD
import org.apache.spark.ml.evaluation.BinaryClassificationEvaluator
import spark.sqlContext.implicits._
import org.apache.spark.ml.classification.LogisticRegression
import org.apache.spark.ml.classification.{BinaryLogisticRegressionSummary, LogisticRegression}
import org.apache.spark.sql.functions._
```


## Celda 3 (código)

```python
val rdd = spark.sparkContext.textFile("wbcd03.csv")
```


## Celda 4 (markdown)




## Celda 5 (markdown)

hickness
size
shape
madh
epsize
bnuc
bchrom
nNuc


## Celda 6 (código)

```python
case class Cancer(cancer_class: Double, thickness: Double, size: Double,
shape: Double, madh: Double, epsize: Double, bnuc: Double, bchrom: Double,
nNuc: Double, mit: Double)
```


## Celda 7 (código)

```python
def parseCancer(line: Array[Double]): Cancer = {
Cancer(if (line(9) == 4.0) 1 else 0, line(0), line(1), line(2), line(3),
line(4), line(5), line(6), line(7), line(8))
}
```


## Celda 8 (código)

```python
def parseRDD(rdd: RDD[String]): RDD[Array[Double]] = {rdd.map(_.split(",")).map(_.map(_.toDouble))}
val cancerRDD = parseRDD(rdd).map(parseCancer)
cancerRDD
```


## Celda 9 (código)

```python
val cancerDF = cancerRDD.toDF().cache()
cancerDF.show()
+------------+---------+----+-----+----+------+----+------+----+---+
|cancer_class|thickness|size|shape|madh|epsize|bnuc|bchrom|nNuc|mit|
+------------+---------+----+-----+----+------+----+------+----+---+
|         0.0|      2.0| 5.0|  1.0| 1.0|   1.0| 2.0|   1.0| 3.0|1.0|
|         0.0|      2.0| 5.0|  4.0| 4.0|   5.0| 7.0|  10.0| 3.0|2.0|
|         0.0|      2.0| 3.0|  1.0| 1.0|   1.0| 2.0|   2.0| 3.0|1.0|
+------------+---------+----+-----+----+------+----+------+----+---+
```


## Celda 10 (markdown)

Features
====================


## Celda 11 (código)

```python
val featureCols = Array("thickness", "size", "shape", "madh", "epsize","bnuc", "bchrom", "nNuc", "mit")
val assembler = new VectorAssembler().setInputCols(featureCols).setOutputCol("features")
val df2 = assembler.transform(cancerDF)
df2.show()
+------------+---------+----+-----+----+------+----+------+----+---+--------------------+
|cancer_class|thickness|size|shape|madh|epsize|bnuc|bchrom|nNuc|mit|            features|
+------------+---------+----+-----+----+------+----+------+----+---+--------------------+
|         0.0|      2.0| 5.0|  1.0| 1.0|   1.0| 2.0|   1.0| 3.0|1.0|[2.0,5.0,1.0,1.0,...|
|         0.0|      2.0| 5.0|  4.0| 4.0|   5.0| 7.0|  10.0| 3.0|2.0|[2.0,5.0,4.0,4.0,...|
|         0.0|      2.0| 3.0|  1.0| 1.0|   1.0| 2.0|   2.0| 3.0|1.0|[2.0,3.0,1.0,1.0,...|
+------------+---------+----+-----+----+------+----+------+----+---+--------------------+
```


## Celda 12 (markdown)

Label
==================


## Celda 13 (código)

```python
val labelIndexer = new StringIndexer().setInputCol("cancer_class").setOutputCol("label")
val df3 = labelIndexer.fit(df2).transform(df2)
```


## Celda 14 (código)

```python
df3.show()
+------------+---------+----+-----+----+------+----+------+----+---+--------------------+-----+
|cancer_class|thickness|size|shape|madh|epsize|bnuc|bchrom|nNuc|mit|            features|label|
+------------+---------+----+-----+----+------+----+------+----+---+--------------------+-----+
|         0.0|      2.0| 5.0|  1.0| 1.0|   1.0| 2.0|   1.0| 3.0|1.0|[2.0,5.0,1.0,1.0,...|  0.0|
|         0.0|      2.0| 5.0|  4.0| 4.0|   5.0| 7.0|  10.0| 3.0|2.0|[2.0,5.0,4.0,4.0,...|  0.0|
|         0.0|      2.0| 3.0|  1.0| 1.0|   1.0| 2.0|   2.0| 3.0|1.0|[2.0,3.0,1.0,1.0,...|  0.0|
+------------+---------+----+-----+----+------+----+------+----+---+--------------------+-----+
```


## Celda 15 (código)

```python
val splitSeed = 1234567
val Array(trainingData, testData) = df3.randomSplit(Array(0.7, 0.3),splitSeed)
```


## Celda 16 (código)

```python
val lr = new LogisticRegression().setMaxIter(50).setRegParam(0.01).setElasticNetParam(0.01)
```


## Celda 17 (código)

```python
val model = lr.fit(trainingData)
```


## Celda 18 (código)

```python
val predictions = model.transform(testData)
```


## Celda 19 (código)

```python
predictions.show()
+------------+---------+----+-----+----+------+----+------+----+---+--------------------+-----+--------------------+--------------------+----------+
|cancer_class|thickness|size|shape|madh|epsize|bnuc|bchrom|nNuc|mit|            features|label|       rawPrediction|         probability|prediction|
+------------+---------+----+-----+----+------+----+------+----+---+--------------------+-----+--------------------+--------------------+----------+
|         0.0|      2.0| 1.0|  1.0| 1.0|   1.0| 1.0|   1.0| 1.0|3.0|[2.0,1.0,1.0,1.0,...|  0.0|[5.51617669166599...|[0.99599491238032...|       0.0|
|         0.0|      2.0| 1.0|  1.0| 1.0|   1.0| 1.0|   1.0| 2.0|1.0|[2.0,1.0,1.0,1.0,...|  0.0|[5.84971096675312...|[0.99712754311251...|       0.0|
|         0.0|      2.0| 1.0|  1.0| 1.0|   1.0| 1.0|   1.0| 3.0|1.0|[2.0,1.0,1.0,1.0,...|  0.0|[5.87771435355448...|[0.99720664422179...|       0.0|
+------------+---------+----+-----+----+------+----+------+----+---+--------------------+-----+--------------------+--------------------+----------+

```


## Celda 20 (código)

```python
val trainingSummary = model.summary
val objectiveHistory = trainingSummary.objectiveHistory
objectiveHistory.foreach(loss => println(loss))
```


## Celda 21 (código)

```python
val binarySummary = trainingSummary.asInstanceOf[BinaryLogisticRegressionSummary]
val roc = binarySummary.roc
roc.show()
println("Area Under ROC: " + binarySummary.areaUnderROC)
```


## Celda 22 (código)

```python
val lp = predictions.select("label", "prediction")
val counttotal = predictions.count()
val correct = lp.filter($"label" === $"prediction").count()
val wrong = lp.filter(not($"label" === $"prediction")).count()
val truep = lp.filter($"prediction" === 0.0).filter($"label" === $"prediction").count()
val falseN = lp.filter($"prediction" === 0.0).filter(not($"label" === $"prediction")).count()
val falseP = lp.filter($"prediction" === 1.0).filter(not($"label" === $"prediction")).count()
val ratioWrong = wrong.toDouble / counttotal.toDouble
val ratioCorrect = correct.toDouble / counttotal.toDouble
```


## Celda 23 (código)

```python
println("Total Count: " + counttotal)
println("Correctly Predicted: " + correct)
println("Wrongly Identified: " + wrong)
println("True Positive: " + truep)
println("False Negative: " + falseN)
println("False Positive: " + falseP)
println("ratioWrong: " + ratioWrong)
println("ratioCorrect: " + ratioCorrect)
```


## Celda 24 (código)

```python
val fMeasure = binarySummary.fMeasureByThreshold
val fm = fMeasure.col("F-Measure")
val maxFMeasure = fMeasure.select(max("F-Measure")).head().getDouble(0)
val bestThreshold = fMeasure.where($"F-Measure" ===
maxFMeasure).select("threshold").head().getDouble(0)
model.setThreshold(bestThreshold)
```


## Celda 25 (código)

```python
val evaluator = new BinaryClassificationEvaluator().setLabelCol("label")
val accuracy = evaluator.evaluate(predictions)
println("Accuracy: " + accuracy)
```
