# ClaSp12_V11_Linear Regression.ipynb

kernel: Python 3 | celdas: 6


## Celda 1 (markdown)

Linear Regression 
=================


## Celda 2 (código)

```python
import org.apache.spark.ml.regression.LinearRegression
val training = spark.read.format("libsvm").load("sample_linear_regression_data.txt")
```


## Celda 3 (código)

```python
training.show
+-------------------+--------------------+
|              label|            features|
+-------------------+--------------------+
| -9.490009878824548|(10,[0,1,2,3,4,5,...|
| 0.2577820163584905|(10,[0,1,2,3,4,5,...|
| -4.438869807456516|(10,[0,1,2,3,4,5,...|
+-------------------+--------------------+
```


## Celda 4 (código)

```python
val lr = new LinearRegression().setMaxIter(10).setRegParam(0.3).setElasticNetParam(0.8)
```


## Celda 5 (código)

```python
val lrModel = lr.fit(training)
```


## Celda 6 (código)

```python
lrModel.intercept
lrModel.coefficients
val trainingSummary = lrModel.summary
println(s"numIterations: ${trainingSummary.totalIterations}")
println(s"objectiveHistory: [${trainingSummary.objectiveHistory.mkString(",")}]")
trainingSummary.residuals.show()
println(s"RMSE: ${trainingSummary.rootMeanSquaredError}")
println(s"r2: ${trainingSummary.r2}")
```
