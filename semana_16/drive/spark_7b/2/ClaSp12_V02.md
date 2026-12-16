# ClaSp12_V02.ipynb

kernel: Python 3 | celdas: 32


## Celda 1 (markdown)

Credit Card German Case


## Celda 2 (markdown)

Creditability
Account Balance	Duration of Credit (month)
Payment Status of Previous Credit
Purpose	Credit Amount
Value Savings/Stocks
Length of current employment
Instalment per cent
Sex & Marital Status
Guarantors
Duration in Current address
Most valuable available asset
Age (years)
Concurrent Credits
Type of apartment
No of Credits at this Bank
Occupation
No of dependents
Telephone
Foreign Worker


## Celda 3 (código)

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
import org.apache.spark.mllib.evaluation.RegressionMetrics
import spark.implicits._
```


## Celda 4 (código)

```python
val spark = SparkSession.builder().appName("Spark SQL ejemplo basico").config("spark.some.config.option", "some-value").getOrCreate()
```


## Celda 5 (código)

```python
case class Credit(
creditability: Double,balance: Double, duration: Double, history: Double, purpose: Double,
amount: Double, savings: Double, employment: Double, instPercent: Double, sexMarried:
Double, guarantors: Double,residenceDuration: Double, assets: Double, age: Double, concCredit: Double,
apartment: Double, credits: Double, occupation: Double, dependents: Double, hasPhone: Double,
foreign: Double)
```


## Celda 6 (código)

```python
def parseCredit(line: Array[Double]): Credit = {
Credit (
line(0), line(1) - 1, line(2), line(3), line(4), line(5),
line(6) - 1, line(7) - 1, line(8), line(9) - 1, line(10) - 1,
line(11) - 1, line(12) - 1, line(13), line(14) - 1, line(15) - 1,
line(16) - 1, line(17) - 1, line(18) - 1, line(19) - 1, line(20) - 1)
}
```


## Celda 7 (código)

```python
def parseRDD(rdd: RDD[String]): RDD[Array[Double]] = {rdd.map(_.split(",")).map(_.map(_.toDouble))}
```


## Celda 8 (código)

```python
val creditRDD = parseRDD(sc.textFile("germancredit06.csv")).map(parseCredit)
creditRDD
```


## Celda 9 (código)

```python
val creditDF = creditRDD.toDF().cache()
creditDF
```


## Celda 10 (código)

```python
creditDF.show()

+-------------+-------+--------+-------+-------+------+-------+----------+-----------+----------+----------+-----------------+------+----+----------+---------+-------+----------+----------+--------+-------+
|creditability|balance|duration|history|purpose|amount|savings|employment|instPercent|sexMarried|guarantors|residenceDuration|assets| age|concCredit|apartment|credits|occupation|dependents|hasPhone|foreign|
+-------------+-------+--------+-------+-------+------+-------+----------+-----------+----------+----------+-----------------+------+----+----------+---------+-------+----------+----------+--------+-------+
|          1.0|    0.0|    18.0|    4.0|    2.0|1049.0|    0.0|       1.0|        4.0|       1.0|       0.0|              3.0|   1.0|21.0|       2.0|      0.0|    0.0|       2.0|       0.0|     0.0|    0.0|
|          1.0|    0.0|     9.0|    4.0|    0.0|2799.0|    0.0|       2.0|        2.0|       2.0|       0.0|              1.0|   0.0|36.0|       2.0|      0.0|    1.0|       2.0|       1.0|     0.0|    0.0|
|          1.0|    1.0|    12.0|    2.0|    9.0| 841.0|    1.0|       3.0|        2.0|       1.0|       0.0|              3.0|   0.0|23.0|       2.0|      0.0|    0.0|       1.0|       0.0|     0.0|    0.0|
+-------------+-------+--------+-------+-------+------+-------+----------+-----------+----------+----------+-----------------+------+----+----------+---------+-------+----------+----------+--------+-------+
```


## Celda 11 (código)

```python
creditDF.describe("balance").show
creditDF.groupBy("creditability").avg("balance").show
```


## Celda 12 (markdown)

Feature
=================================


## Celda 13 (código)

```python
val featureCols = Array("balance", "duration", "history", "purpose","amount", "savings", "employment", "instPercent", "sexMarried","guarantors", "residenceDuration", "assets", "age", "concCredit","apartment", "credits", "occupation", "dependents", "hasPhone","foreign")
val assembler = new VectorAssembler().setInputCols(featureCols).setOutputCol("features")
assembler
```


## Celda 14 (código)

```python
val df2 = assembler.transform(creditDF)
df2
df2.select("features").show
+--------------------+
|            features|
+--------------------+
|(20,[1,2,3,4,6,7,...|
|(20,[1,2,4,6,7,8,...|
|[1.0,12.0,2.0,9.0...|
+--------------------+
```


## Celda 15 (código)

```python
df2.show
+-------------+-------+--------+-------+-------+------+-------+----------+-----------+----------+----------+-----------------+------+----+----------+---------+-------+----------+----------+--------+-------+--------------------+
|creditability|balance|duration|history|purpose|amount|savings|employment|instPercent|sexMarried|guarantors|residenceDuration|assets| age|concCredit|apartment|credits|occupation|dependents|hasPhone|foreign|            features|
+-------------+-------+--------+-------+-------+------+-------+----------+-----------+----------+----------+-----------------+------+----+----------+---------+-------+----------+----------+--------+-------+--------------------+
|          1.0|    0.0|    18.0|    4.0|    2.0|1049.0|    0.0|       1.0|        4.0|       1.0|       0.0|              3.0|   1.0|21.0|       2.0|      0.0|    0.0|       2.0|       0.0|     0.0|    0.0|(20,[1,2,3,4,6,7,...|
|          1.0|    0.0|     9.0|    4.0|    0.0|2799.0|    0.0|       2.0|        2.0|       2.0|       0.0|              1.0|   0.0|36.0|       2.0|      0.0|    1.0|       2.0|       1.0|     0.0|    0.0|(20,[1,2,4,6,7,8,...|
|          1.0|    1.0|    12.0|    2.0|    9.0| 841.0|    1.0|       3.0|        2.0|       1.0|       0.0|              3.0|   0.0|23.0|       2.0|      0.0|    0.0|       1.0|       0.0|     0.0|    0.0|[1.0,12.0,2.0,9.0...|
+-------------+-------+--------+-------+-------+------+-------+----------+-----------+----------+----------+-----------------+------+----+----------+---------+-------+----------+----------+--------+-------+--------------------+
```


## Celda 16 (código)

```python
df2.select("features").collect
```


## Celda 17 (markdown)

Array[org.apache.spark.sql.Row] = Array(
[(20,[1,2,3,4,6,7,8,10,11,12,13,16],[18.0,4.0,2.0,1049.0,1.0,4.0,1.0,3.0,1.0,21.0,2.0,2.0])],
[(20,[1,2,4,6,7,8,10,12,13,15,16,17],[9.0,4.0,2799.0,2.0,2.0,2.0,1.0,36.0,2.0,1.0,2.0,1.0])],
[[1.0,12.0,2.0,9.0,841.0,1.0,3.0,2.0,1.0,0.0,3.0,0.0,23.0,2.0,0.0,0.0,1.0,0.0,0.0,0.0]],


## Celda 18 (markdown)


Label
=====================================


## Celda 19 (código)

```python
val labelIndexer = new StringIndexer().setInputCol("creditability").setOutputCol("label")
val df3 = labelIndexer.fit(df2).transform(df2)
```


## Celda 20 (código)

```python
df3.select("label").show
+-----+
|label|
+-----+
|  0.0|
|  0.0|
|  0.0|
+-----+
```


## Celda 21 (código)

```python
df3.select("label", "features").show
+-----+--------------------+
|label|            features|
+-----+--------------------+
|  0.0|(20,[1,2,3,4,6,7,...|
|  0.0|(20,[1,2,4,6,7,8,...|
|  0.0|[1.0,12.0,2.0,9.0...|
+-----+--------------------+
```


## Celda 22 (código)

```python
df3.select("label").collect
```


## Celda 23 (markdown)

Array[org.apache.spark.sql.Row] = Array(
[0.0],
[0.0],
[0.0],
df3.select("label", "features").collect
Array[org.apache.spark.sql.Row] = Array(
[0.0,(20,[1,2,3,4,6,7,8,10,11,12,13,16],[18.0,4.0,2.0,1049.0,1.0,4.0,1.0,3.0,1.0,21.0,2.0,2.0])],
[0.0,(20,[1,2,4,6,7,8,10,12,13,15,16,17],[9.0,4.0,2799.0,2.0,2.0,2.0,1.0,36.0,2.0,1.0,2.0,1.0])],
[0.0,[1.0,12.0,2.0,9.0,841.0,1.0,3.0,2.0,1.0,0.0,3.0,0.0,23.0,2.0,0.0,0.0,1.0,0.0,0.0,0.0]],



## Celda 24 (código)

```python
df3.select("label", "features").count
val splitSeed = 5043
```


## Celda 25 (código)

```python
val Array(trainingData, testData) = df3.randomSplit(Array(0.80, 0.20),splitSeed)
val classifier = new RandomForestClassifier().setImpurity("gini").setMaxDepth(30).setNumTrees(30).setFeatureSubsetStrategy("auto").setSeed(1234567).setMaxBins(40).setMinInfoGain(0.001)
```


## Celda 26 (markdown)




## Celda 27 (código)

```python
val model = classifier.fit(trainingData)
val predictions = model.transform(testData)
```


## Celda 28 (código)

```python
predictions.show
+-------------+-------+--------+-------+-------+------+-------+----------+-----------+----------+----------+-----------------+------+----+----------+---------+-------+----------+----------+--------+-------+--------------------+-----+--------------------+--------------------+----------+
|creditability|balance|duration|history|purpose|amount|savings|employment|instPercent|sexMarried|guarantors|residenceDuration|assets| age|concCredit|apartment|credits|occupation|dependents|hasPhone|foreign|            features|label|       rawPrediction|         probability|prediction|
+-------------+-------+--------+-------+-------+------+-------+----------+-----------+----------+----------+-----------------+------+----+----------+---------+-------+----------+----------+--------+-------+--------------------+-----+--------------------+--------------------+----------+
|          0.0|    1.0|     9.0|    2.0|    2.0| 918.0|    0.0|       2.0|        4.0|       1.0|       0.0|              0.0|   1.0|30.0|       2.0|      1.0|    0.0|       2.0|       0.0|     0.0|    0.0|[1.0,9.0,2.0,2.0,...|  1.0|          [20.9,9.1]|[0.69666666666666...|       0.0|
|          1.0|    0.0|     6.0|    4.0|    0.0|1361.0|    0.0|       1.0|        2.0|       2.0|       0.0|              3.0|   0.0|40.0|       2.0|      1.0|    0.0|       1.0|       1.0|     0.0|    1.0|[0.0,6.0,4.0,0.0,...|  0.0|[28.9868421052631...|[0.96622807017543...|       0.0|
|          1.0|    0.0|    12.0|    4.0|    0.0|2171.0|    0.0|       2.0|        4.0|       2.0|       0.0|              3.0|   1.0|38.0|       0.0|      1.0|    1.0|       1.0|       0.0|     0.0|    1.0|[0.0,12.0,4.0,0.0...|  0.0|         [18.0,12.0]|           [0.6,0.4]|       0.0|
|          1.0|    0.0|    12.0|    4.0|    1.0|1409.0|    0.0|       4.0|        4.0|       2.0|       0.0|              2.0|   0.0|54.0|       2.0|      1.0|    0.0|       2.0|       0.0|     0.0|    0.0|(20,[1,2,3,4,6,7,...|  0.0|[23.9873417721519...|[0.79957805907173...|       0.0|
|          1.0|    0.0|    12.0|    4.0|    3.0| 385.0|    0.0|       3.0|        4.0|       1.0|       0.0|              2.0|   0.0|58.0|       2.0|      1.0|    3.0|       1.0|       0.0|     1.0|    0.0|[0.0,12.0,4.0,3.0...|  0.0|[24.6540084388185...|[0.82180028129395...|       0.0|
|          1.0|    0.0|    15.0|    2.0|    0.0|1721.0|    0.0|       1.0|        2.0|       2.0|       0.0|              2.0|   0.0|36.0|       2.0|      1.0|    0.0|       2.0|       0.0|     0.0|    0.0|(20,[1,2,4,6,7,8,...|  0.0|[22.9868421052631...|[0.76622807017543...|       0.0|
|          1.0|    0.0|    15.0|    2.0|    3.0|1053.0|    0.0|       1.0|        4.0|       3.0|       0.0|              1.0|   0.0|27.0|       2.0|      1.0|    0.0|       2.0|       0.0|     0.0|    1.0|[0.0,15.0,2.0,3.0...|  0.0|[14.5952380952380...|[0.48650793650793...|       1.0|
|          1.0|    0.0|    20.0|    2.0|    2.0|2212.0|    4.0|       3.0|        4.0|       2.0|       0.0|              3.0|   2.0|39.0|       2.0|      1.0|    0.0|       2.0|       0.0|     1.0|    0.0|[0.0,20.0,2.0,2.0...|  0.0|[17.8638133315855...|[0.59546044438618...|       0.0|
|          1.0|    0.0|    21.0|    2.0|    0.0|3763.0|    4.0|       3.0|        2.0|       2.0|       1.0|              1.0|   0.0|24.0|       2.0|      1.0|    0.0|       1.0|       0.0|     0.0|    1.0|[0.0,21.0,2.0,0.0...|  0.0|[23.9684210526315...|[0.79894736842105...|       0.0|
|          1.0|    0.0|    21.0|    2.0|    2.0|3599.0|    0.0|       3.0|        1.0|       1.0|       0.0|              3.0|   2.0|26.0|       2.0|      0.0|    0.0|       1.0|       0.0|     0.0|    0.0|(20,[1,2,3,4,6,7,...|  0.0|          [25.0,5.0]|[0.83333333333333...|       0.0|
|          1.0|    0.0|    21.0|    2.0|    3.0|3357.0|    3.0|       1.0|        4.0|       1.0|       0.0|              1.0|   2.0|29.0|       0.0|      1.0|    0.0|       2.0|       0.0|     0.0|    0.0|[0.0,21.0,2.0,3.0...|  0.0|[15.9444444444444...|[0.53148148148148...|       0.0|
|          1.0|    1.0|     6.0|    2.0|    3.0|2063.0|    0.0|       1.0|        4.0|       3.0|       0.0|              2.0|   2.0|30.0|       2.0|      0.0|    0.0|       3.0|       0.0|     1.0|    0.0|[1.0,6.0,2.0,3.0,...|  0.0|[22.9259259259259...|[0.76419753086419...|       0.0|
|          1.0|    1.0|     9.0|    2.0|    2.0|2030.0|    4.0|       3.0|        2.0|       2.0|       0.0|              0.0|   2.0|24.0|       2.0|      1.0|    0.0|       2.0|       0.0|     1.0|    0.0|[1.0,9.0,2.0,2.0,...|  0.0|[22.9486422749787...|[0.76495474249929...|       0.0|
|          1.0|    1.0|     9.0|    2.0|    3.0| 458.0|    0.0|       2.0|        4.0|       2.0|       0.0|              2.0|   0.0|24.0|       2.0|      1.0|    0.0|       2.0|       0.0|     0.0|    0.0|[1.0,9.0,2.0,3.0,...|  0.0|       [17.75,12.25]|[0.59166666666666...|       0.0|
|          1.0|    1.0|     9.0|    4.0|    3.0|1154.0|    0.0|       4.0|        2.0|       2.0|       0.0|              3.0|   0.0|37.0|       2.0|      1.0|    2.0|       1.0|       0.0|     0.0|    0.0|[1.0,9.0,4.0,3.0,...|  0.0|[27.9631948664260...|[0.93210649554753...|       0.0|
|          1.0|    1.0|    12.0|    2.0|    9.0|1037.0|    1.0|       3.0|        3.0|       2.0|       0.0|              3.0|   0.0|39.0|       2.0|      1.0|    0.0|       1.0|       0.0|     0.0|    0.0|[1.0,12.0,2.0,9.0...|  0.0|          [21.0,9.0]|           [0.7,0.3]|       0.0|
|          1.0|    1.0|    15.0|    4.0|    9.0|2326.0|    2.0|       2.0|        2.0|       2.0|       0.0|              3.0|   2.0|27.0|       0.0|      1.0|    0.0|       2.0|       0.0|     0.0|    0.0|[1.0,15.0,4.0,9.0...|  0.0|          [24.0,6.0]|           [0.8,0.2]|       0.0|
|          1.0|    1.0|    18.0|    2.0|    5.0|3872.0|    0.0|       0.0|        2.0|       1.0|       0.0|              3.0|   2.0|67.0|       2.0|      1.0|    0.0|       2.0|       0.0|     1.0|    0.0|[1.0,18.0,2.0,5.0...|  0.0|[15.9130434782608...|[0.53043478260869...|       0.0|
+-------------+-------+--------+-------+-------+------+-------+----------+-----------+----------+----------+-----------------+------+----+----------+---------+-------+----------+----------+--------+-------+--------------------+-----+--------------------+--------------------+----------+
```


## Celda 29 (código)

```python
predictions.select("label","rawPrediction", "probability","prediction").show()
+-----+--------------------+--------------------+----------+
|label|       rawPrediction|         probability|prediction|
+-----+--------------------+--------------------+----------+
|  1.0|          [20.9,9.1]|[0.69666666666666...|       0.0|
|  0.0|[28.9868421052631...|[0.96622807017543...|       0.0|
|  0.0|         [18.0,12.0]|           [0.6,0.4]|       0.0|
|  0.0|[23.9873417721519...|[0.79957805907173...|       0.0|
|  0.0|[24.6540084388185...|[0.82180028129395...|       0.0|
|  0.0|[22.9868421052631...|[0.76622807017543...|       0.0|
|  0.0|[14.5952380952380...|[0.48650793650793...|       1.0|
|  0.0|[17.8638133315855...|[0.59546044438618...|       0.0|
|  0.0|[23.9684210526315...|[0.79894736842105...|       0.0|
+-----+--------------------+--------------------+----------+
```


## Celda 30 (código)

```python
val binaryClassificationEvaluator = new BinaryClassificationEvaluator().setLabelCol("label").setRawPredictionCol("rawPrediction")
val accuracy = binaryClassificationEvaluator.evaluate(predictions)
println("The accuracy before pipeline fitting: " + accuracy)

```


## Celda 31 (código)

```python
def printlnMetric(metricName: String): Double = {
val metrics = binaryClassificationEvaluator.setMetricName(metricName).evaluate(predictions)
metrics
}
```


## Celda 32 (código)

```python
println("Area Under ROC before tuning: " + printlnMetric("areaUnderROC"))
println("Area Under PRC before tuning: "+ printlnMetric("areaUnderPR"))
```
