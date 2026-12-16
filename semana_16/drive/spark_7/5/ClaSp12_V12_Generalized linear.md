# ClaSp12_V12_Generalized linear.ipynb

kernel: Python 3 | celdas: 5


## Celda 1 (markdown)

Generalized linear regression Gaussian
======================================


## Celda 2 (código)

```python
import org.apache.spark.ml.regression.GeneralizedLinearRegression
val dataset = spark.read.format("libsvm").load("sample_linear_regression_data.txt")
```


## Celda 3 (código)

```python
dataset.show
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
val glr = new GeneralizedLinearRegression().setFamily("gaussian").setLink("identity").setMaxIter(10).setRegParam(0.3)
val model = glr.fit(dataset)
```


## Celda 5 (código)

```python
model.coefficients
model.intercept
println(s"Coefficients: ${model.coefficients}")
println(s"Intercept: ${model.intercept}")
val summary = model.summary
println(s"Coefficient Standard Errors: ${summary.coefficientStandardErrors.mkString(",")}")
println(s"T Values: ${summary.tValues.mkString(",")}")
println(s"P Values: ${summary.pValues.mkString(",")}")
println(s"Dispersion: ${summary.dispersion}")
println(s"Null Deviance: ${summary.nullDeviance}")
println(s"Residual Degree Of Freedom Null: ${summary.residualDegreeOfFreedomNull}")
println(s"Deviance: ${summary.deviance}")
println(s"Residual Degree Of Freedom: ${summary.residualDegreeOfFreedom}")
println(s"AIC: ${summary.aic}")
println("Deviance Residuals: ")
summary.residuals().show()
```
