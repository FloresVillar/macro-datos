// xgb_test.scala — verifica que XGBoostRegressor carga y entrena.
// Uso: spark-shell --packages ml.dmlc:xgboost4j-spark_2.12:1.7.6 -i xgb_test.scala

import org.apache.spark.sql.SparkSession
import org.apache.spark.ml.Pipeline
import org.apache.spark.ml.feature.VectorAssembler
import org.apache.spark.ml.evaluation.RegressionEvaluator
import ml.dmlc.xgboost4j.scala.spark.XGBoostRegressor

val spark = SparkSession.builder().appName("xgb-test").master("local[*]").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")
import spark.implicits._

val datos = (1 to 500).map { i =>
  val x1 = (i % 17).toDouble
  val x2 = (i % 7).toDouble * 1.5
  val x3 = (i % 5).toDouble * 0.7
  val objetivo = 2.0 * x1 + 3.0 * x2 - x3 + (i % 3)
  (x1, x2, x3, objetivo)
}.toDF("x1", "x2", "x3", "objetivo")

val ensamblador = new VectorAssembler()
  .setInputCols(Array("x1", "x2", "x3"))
  .setOutputCol("features")

val particiones = datos.randomSplit(Array(0.7, 0.3), seed = 42)

val xgb = new XGBoostRegressor()
  .setFeaturesCol("features")
  .setLabelCol("objetivo")
  .setNumRound(30)
  .setMaxDepth(3)

val pipe = new Pipeline().setStages(Array(ensamblador, xgb))
val modelo = pipe.fit(particiones(0))
val pred = modelo.transform(particiones(1))

val rmse = new RegressionEvaluator()
  .setLabelCol("objetivo").setPredictionCol("prediction").setMetricName("rmse")
  .evaluate(pred)
println(f"=== XGBoost OK | RMSE ${rmse}%f ===")

// curva de perdida real de XGBoost: trainObjectiveHistory (una entrada por ronda)
val xgbModel = modelo.stages.last.asInstanceOf[ml.dmlc.xgboost4j.scala.spark.XGBoostRegressionModel]
val sum = xgbModel.summary
val hist = sum.trainObjectiveHistory
println("=== trainObjectiveHistory (curva de perdida) ===")
hist match {
  case a: Array[_] =>
    println(s"  rondas: ${a.length}")
    a.take(8).foreach(r => println("   " + r))
  case otro => println("  " + otro)
}

spark.stop()
System.exit(0)
