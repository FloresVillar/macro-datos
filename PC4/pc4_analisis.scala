// ============================================================================
// PC4 — CC531 Análisis en Macrodatos
// Dataset: magnetómetro de la estación magnética de Jicamarca (IGP), PNDA
// Spark 3.3.2 · Scala 2.12.15 · JDK 8 · XGBoost 1.7.6
// Ejecutar: spark-shell -i PC4/pc4_analisis.scala
// ============================================================================

import org.apache.spark.sql.SparkSession
import org.apache.spark.sql.functions._
import org.apache.spark.ml.Pipeline
import org.apache.spark.ml.feature.{VectorAssembler, StringIndexer, MinMaxScaler}
import org.apache.spark.ml.classification.{DecisionTreeClassifier, RandomForestClassifier, RandomForestClassificationModel, LogisticRegression, NaiveBayes}
import org.apache.spark.ml.regression.{LinearRegression, LinearRegressionModel}
import org.apache.spark.ml.evaluation.{MulticlassClassificationEvaluator, RegressionEvaluator}
import org.apache.spark.ml.tuning.{ParamGridBuilder, TrainValidationSplit}
import ml.dmlc.xgboost4j.scala.spark.XGBoostRegressor
import java.io.PrintWriter

val spark = SparkSession.builder().appName("PC4-Jicamarca").master("local[*]").getOrCreate()
spark.sparkContext.setLogLevel("WARN")
spark.conf.set("spark.sql.shuffle.partitions", "4")

val log = new StringBuilder
def p(s: String): Unit = { println(s); log.append(s + "\n") }

p("=" * 78)
p("PC4 — Magnetómetro de Jicamarca (IGP)")
p("=" * 78)

// 1. Lectura + muestra
val ruta = "PC4/IGP_Magnetometro_2023-2026_dataset.csv"
val df = spark.read.option("header", "true").option("inferSchema", "true").csv(ruta)
val data = df.sample(0.05, seed = 42).cache()
p(s"Filas totales: ${df.count()}  ·  filas muestreadas: ${data.count()}")

val conHora = data.withColumn("hora", (col("HORA_UTC") / 10000).cast("int"))

// 2. Etiqueta de clasificación derivada: periodo del día (4 clases)
val conPeriodo = conHora.withColumn("periodo",
  when(col("hora") < 6,  "madrugada")
    .when(col("hora") < 12, "manana")
    .when(col("hora") < 18, "tarde")
    .otherwise("noche"))

// 3. Pipeline clasificación
val asmClf = new VectorAssembler().setInputCols(Array("D", "H", "Z", "I", "F")).setOutputCol("feat_raw")
val idx    = new StringIndexer().setInputCol("periodo").setOutputCol("label")
val datosClf = new Pipeline().setStages(Array(asmClf, idx)).fit(conPeriodo).transform(conPeriodo)
val Array(trClf, teClf) = datosClf.randomSplit(Array(0.7, 0.3), seed = 7)

def metricasClf(preds: org.apache.spark.sql.DataFrame): Array[Double] = {
  val e = new MulticlassClassificationEvaluator().setLabelCol("label").setPredictionCol("prediction")
  Array("accuracy", "weightedPrecision", "weightedRecall", "f1").map(m => e.setMetricName(m).evaluate(preds))
}
def tablaClf(nombre: String, m: Array[Double]): Unit =
  p("%-32s acc=%.4f prec=%.4f rec=%.4f f1=%.4f".format(nombre, m(0), m(1), m(2), m(3)))

p("")
p("=" * 78)
p("CLASIFICACIÓN  (label = periodo: madrugada/manana/tarde/noche)")
p("=" * 78)
p("%-32s %-8s %-8s %-8s %-8s".format("modelo", "acc", "prec", "rec", "f1"))

// Decision Tree
val dt = new DecisionTreeClassifier().setFeaturesCol("feat_raw").setLabelCol("label").setMaxDepth(6)
tablaClf("DecisionTree", metricasClf(dt.fit(trClf).transform(teClf)))

// Random Forest + Grid Search
val rf = new RandomForestClassifier().setFeaturesCol("feat_raw").setLabelCol("label")
val tvsRf = new TrainValidationSplit()
  .setEstimator(rf)
  .setEvaluator(new MulticlassClassificationEvaluator().setLabelCol("label").setPredictionCol("prediction").setMetricName("accuracy"))
  .setEstimatorParamMaps(new ParamGridBuilder()
    .addGrid(rf.numTrees, Array(10, 20))
    .addGrid(rf.maxDepth, Array(5, 8)).build())
  .setTrainRatio(0.8)
val rfBest = tvsRf.fit(trClf).bestModel
tablaClf("RandomForest (Grid Search)", metricasClf(rfBest.transform(teClf)))
p("   Grid Search RF: numTrees {10,20}, maxDepth {5,8} -> " +
  s"numTrees=${rfBest.asInstanceOf[RandomForestClassificationModel].getNumTrees}")

// Regresión Logística Multiclase
val lr = new LogisticRegression().setFeaturesCol("feat_raw").setLabelCol("label")
  .setFamily("multinomial").setMaxIter(200)
tablaClf("LogisticRegression (multiclase)", metricasClf(lr.fit(trClf).transform(teClf)))

// Naive Bayes (multinomial exige features >= 0 -> MinMaxScaler a [0,1],
// ajustado sobre la muestra completa para que train y test queden en rango)
val scaler = new MinMaxScaler().setInputCol("feat_raw").setOutputCol("feat_pos").fit(datosClf)
val nb = new NaiveBayes().setFeaturesCol("feat_pos").setLabelCol("label").setModelType("multinomial")
tablaClf("NaiveBayes (MinMaxScaler)", metricasClf(nb.fit(scaler.transform(trClf)).transform(scaler.transform(teClf))))

// 4. Regresión (target Z; features D, H, HORA_UTC, ANIO)
val asmReg = new VectorAssembler().setInputCols(Array("D", "H", "HORA_UTC", "ANIO")).setOutputCol("fr")
val datosReg = asmReg.transform(conHora).select("fr", "Z").withColumnRenamed("Z", "labR")
val Array(trReg, teReg) = datosReg.randomSplit(Array(0.7, 0.3), seed = 11)

def metricasReg(preds: org.apache.spark.sql.DataFrame): Array[Double] = {
  val e = new RegressionEvaluator().setLabelCol("labR").setPredictionCol("prediction")
  Array("rmse", "mse", "mae", "r2").map(m => e.setMetricName(m).evaluate(preds))
}
def tablaReg(nombre: String, m: Array[Double]): Unit =
  p("%-30s rmse=%.3f mse=%.3f mae=%.3f r2=%.4f".format(nombre, m(0), m(1), m(2), m(3)))

p("")
p("=" * 78)
p("REGRESIÓN  (target Z en nT)")
p("=" * 78)
p("%-30s %-9s %-10s %-8s %-8s".format("modelo", "rmse", "mse", "mae", "r2"))

// Regresión Lineal + Grid Search
val lrReg = new LinearRegression().setFeaturesCol("fr").setLabelCol("labR").setMaxIter(200)
val tvsLr = new TrainValidationSplit()
  .setEstimator(lrReg)
  .setEvaluator(new RegressionEvaluator().setLabelCol("labR").setPredictionCol("prediction").setMetricName("rmse"))
  .setEstimatorParamMaps(new ParamGridBuilder()
    .addGrid(lrReg.regParam, Array(0.0, 0.01, 0.1))
    .addGrid(lrReg.elasticNetParam, Array(0.0, 0.5)).build())
  .setTrainRatio(0.8)
val lrModel = tvsLr.fit(trReg).bestModel.asInstanceOf[LinearRegressionModel]
tablaReg("LinearRegression (Grid Search)", metricasReg(lrModel.transform(teReg)))
p("   Grid Search LR: regParam {0,0.01,0.1}, elasticNetParam {0,0.5}")
p("   Curva de pérdida (objectiveHistory): " + lrModel.summary.objectiveHistory.take(5).mkString(", "))

// Multilayer Perceptron — implementación manual (Spark ML solo trae MLP clasificador)
def mlpReg(entr: Array[(Array[Double], Double)], capas: Array[Int], iters: Int, lr: Double): (Array[Double] => Double) = {
  val rnd = new scala.util.Random(7)
  val (nIn, nHid, nOut) = (capas(0), capas(1), capas(2))
  val W1 = Array.fill(nHid, nIn)((rnd.nextDouble() - 0.5) * 0.1)
  val b1 = Array.fill(nHid)(0.0)
  val W2 = Array.fill(nOut, nHid)((rnd.nextDouble() - 0.5) * 0.1)
  val b2 = Array.fill(nOut)(0.0)
  def forward(x: Array[Double]): (Array[Double], Array[Double]) = {
    val h = new Array[Double](nHid)
    for (j <- 0 until nHid) { var s = b1(j); for (i <- 0 until nIn) s += W1(j)(i) * x(i); h(j) = math.tanh(s) }
    val o = new Array[Double](nOut)
    for (k <- 0 until nOut) { var s = b2(k); for (j <- 0 until nHid) s += W2(k)(j) * h(j); o(k) = s }
    (h, o)
  }
  for (_ <- 0 until iters) {
    for ((x, y) <- entr) {
      val (h, o) = forward(x)
      val dOut = o(0) - y
      val dH = new Array[Double](nHid)
      for (j <- 0 until nHid) dH(j) = dOut * W2(0)(j) * (1 - h(j) * h(j))
      for (j <- 0 until nHid) {
        W2(0)(j) -= lr * dOut * h(j)
        for (i <- 0 until nIn) W1(j)(i) -= lr * dH(j) * x(i)
        b1(j) -= lr * dH(j)
      }
      b2(0) -= lr * dOut
    }
  }
  (x: Array[Double]) => forward(x)._2(0)
}
def regManual(ys: Array[Double], preds: Array[Double]): Array[Double] = {
  val n = ys.length.toDouble
  var sse = 0.0; var sae = 0.0; var sst = 0.0
  val mean = ys.sum / n
  for (i <- ys.indices) { val e = preds(i) - ys(i); sse += e * e; sae += math.abs(e); sst += (ys(i) - mean) * (ys(i) - mean) }
  val mse = sse / n
  Array(math.sqrt(mse), mse, sae / n, 1 - sse / sst)
}
val trArr = trReg.collect().map(r => (r.getAs[org.apache.spark.ml.linalg.Vector](0).toArray, r.getDouble(1)))
val teArr = teReg.collect().map(r => (r.getAs[org.apache.spark.ml.linalg.Vector](0).toArray, r.getDouble(1)))
// estandarizar features (z-score) para que el MLP no diverja por escalas
val nF = trArr(0)._1.length
val means = new Array[Double](nF); val stds = new Array[Double](nF)
for (i <- 0 until nF) {
  val v = trArr.map(_._1(i)); val m = v.sum / v.length
  val sd = math.sqrt(v.map(x => (x - m) * (x - m)).sum / v.length)
  means(i) = m; stds(i) = if (sd == 0) 1.0 else sd
}
def norm(x: Array[Double]) = x.indices.map(i => (x(i) - means(i)) / stds(i)).toArray
val trN = trArr.map { case (x, y) => (norm(x), y) }
val teN = teArr.map { case (x, y) => (norm(x), y) }
val mlpPred = mlpReg(trN, Array(4, 6, 1), iters = 120, lr = 0.05)
tablaReg("MLP (Multilayer Perceptron, manual)", regManual(teN.map(_._2), teN.map(x => mlpPred(x._1))))

// SVR — Spark ML no trae LinearSVR; aproximación estándar: Huber + zona epsilon
val svr = new LinearRegression().setFeaturesCol("fr").setLabelCol("labR")
  .setLoss("huber").setEpsilon(2.0).setMaxIter(200)
tablaReg("SVR (Huber + epsilon)", metricasReg(svr.fit(trReg).transform(teReg)))

// XGBoost
val xgb = new XGBoostRegressor().setFeaturesCol("fr").setLabelCol("labR")
  .setNumRound(30).setMaxDepth(4)
val xgbModel = xgb.fit(trReg)
tablaReg("XGBoost", metricasReg(xgbModel.transform(teReg)))
val hist = xgbModel.summary.trainObjectiveHistory
p(s"   Curva de pérdida XGBoost: ${hist.length} rondas; últimas 3 = ${hist.takeRight(3).mkString(", ")}")

// 5. Salida a .txt
val pw = new PrintWriter("PC4/resultados_metricas.txt", "UTF-8")
pw.write(log.toString)
pw.close()
p("")
p("Resultados guardados en PC4/resultados_metricas.txt")

spark.stop()
System.exit(0)
