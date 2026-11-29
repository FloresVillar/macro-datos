// smoke_ml.scala — prueba de humo de Spark 3.3.2 + MLlib en esta maquina.
// Se ejecuta con:  spark-shell -i smoke_ml.scala
// Verifica: SparkSession, DataFrame, VectorAssembler, Pipeline, un clasificador,
// un regresor, los evaluadores de metricas y la carga de XGBoost.

import org.apache.spark.sql.SparkSession
import org.apache.spark.ml.Pipeline
import org.apache.spark.ml.feature.VectorAssembler
import org.apache.spark.ml.classification.{LogisticRegression, RandomForestClassifier}
import org.apache.spark.ml.regression.LinearRegression
import org.apache.spark.ml.evaluation.{MulticlassClassificationEvaluator, RegressionEvaluator}

val spark = SparkSession.builder().appName("smoke-ml").master("local[*]").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")
import spark.implicits._

println("=== Spark " + spark.version + " | Scala " + scala.util.Properties.versionNumberString + " ===")

// Dataset sintetico: 3 features + etiqueta binaria + objetivo continuo
val datos = (1 to 400).map { i =>
  val x1 = (i % 17).toDouble
  val x2 = (i % 7).toDouble * 1.5
  val x3 = (i % 5).toDouble * 0.7
  val etiqueta = if (x1 + x2 > 12) 1.0 else 0.0
  val objetivo = 2.0 * x1 + 3.0 * x2 - x3 + (i % 3)
  (x1, x2, x3, etiqueta, objetivo)
}.toDF("x1", "x2", "x3", "label", "objetivo")

val ensamblador = new VectorAssembler()
  .setInputCols(Array("x1", "x2", "x3"))
  .setOutputCol("features")

val particiones = datos.randomSplit(Array(0.7, 0.3), seed = 42)
val train = particiones(0)
val test = particiones(1)

// --- Clasificacion ---
val lr = new LogisticRegression().setFeaturesCol("features").setLabelCol("label").setMaxIter(50)
val pipeClf = new Pipeline().setStages(Array(ensamblador, lr))
val modeloClf = pipeClf.fit(train)
val predClf = modeloClf.transform(test)

val evalClf = new MulticlassClassificationEvaluator()
  .setLabelCol("label").setPredictionCol("prediction")
println("--- Clasificacion (Regresion Logistica) ---")
for (m <- Seq("accuracy", "weightedPrecision", "weightedRecall", "f1")) {
  println(f"  $m%-20s ${evalClf.setMetricName(m).evaluate(predClf)}%.4f")
}

val rf = new RandomForestClassifier().setFeaturesCol("features").setLabelCol("label").setNumTrees(20)
val predRf = new Pipeline().setStages(Array(ensamblador, rf)).fit(train).transform(test)
println(f"  RandomForest accuracy ${evalClf.setMetricName("accuracy").evaluate(predRf)}%.4f")

// --- Regresion ---
val lreg = new LinearRegression().setFeaturesCol("features").setLabelCol("objetivo").setMaxIter(50)
val modeloReg = new Pipeline().setStages(Array(ensamblador, lreg)).fit(train)
val predReg = modeloReg.transform(test)
val evalReg = new RegressionEvaluator().setLabelCol("objetivo").setPredictionCol("prediction")
println("--- Regresion (Lineal) ---")
for (m <- Seq("rmse", "mse", "mae", "r2")) {
  println(f"  $m%-8s ${evalReg.setMetricName(m).evaluate(predReg)}%.4f")
}
println("  objectiveHistory (curva de perdida): " +
  modeloReg.stages.last.asInstanceOf[org.apache.spark.ml.regression.LinearRegressionModel]
    .summary.objectiveHistory.take(5).mkString(", ") + " ...")

// --- XGBoost disponible? ---
try {
  val cls = Class.forName("ml.dmlc.xgboost4j.scala.spark.XGBoostRegressor")
  println("=== XGBoost DISPONIBLE: " + cls.getName + " ===")
} catch {
  case _: ClassNotFoundException =>
    println("=== XGBoost NO cargado (hay que abrir spark-shell con --packages) ===")
}

println("=== SMOKE TEST OK ===")
spark.stop()
System.exit(0)
