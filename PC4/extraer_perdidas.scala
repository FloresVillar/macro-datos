// Extrae las curvas de pérdida reales (XGBoost y MLP manual) a .txt para graficar.
// spark-shell -i PC4/extraer_perdidas.scala

import org.apache.spark.sql.SparkSession
import org.apache.spark.sql.functions._
import org.apache.spark.ml.feature.VectorAssembler
import org.apache.spark.ml.regression.LinearRegression
import ml.dmlc.xgboost4j.scala.spark.XGBoostRegressor
import java.io.PrintWriter

val spark = SparkSession.builder().appName("PC4-perdidas").master("local[*]").getOrCreate()
spark.sparkContext.setLogLevel("WARN")
spark.conf.set("spark.sql.shuffle.partitions", "4")

val df = spark.read.option("header", "true").option("inferSchema", "true").csv("PC4/IGP_Magnetometro_2023-2026_dataset.csv")
val data = df.sample(0.05, seed = 42)
val conHora = data.withColumn("hora", (col("HORA_UTC") / 10000).cast("int"))
val asm = new VectorAssembler().setInputCols(Array("D", "H", "HORA_UTC", "ANIO")).setOutputCol("fr")
val datos = asm.transform(conHora).select("fr", "Z").withColumnRenamed("Z", "labR")
val Array(tr, te) = datos.randomSplit(Array(0.7, 0.3), seed = 11)

// --- XGBoost: pérdida por ronda ---
val xgb = new XGBoostRegressor().setFeaturesCol("fr").setLabelCol("labR").setNumRound(30).setMaxDepth(4)
val xm = xgb.fit(tr)
val xh = xm.summary.trainObjectiveHistory
val w1 = new PrintWriter("PC4/perdida_xgboost.txt", "UTF-8")
xh.foreach(v => w1.println(v))
w1.close()
println(s"XGBoost: ${xh.length} rondas escritas")

// --- MLP manual: pérdida (MSE) por época ---
val trArr = tr.collect().map(r => (r.getAs[org.apache.spark.ml.linalg.Vector](0).toArray, r.getDouble(1)))
val nF = 4
val means = new Array[Double](nF); val stds = new Array[Double](nF)
for (i <- 0 until nF) {
  val v = trArr.map(_._1(i)); val m = v.sum / v.length
  val sd = math.sqrt(v.map(x => (x - m) * (x - m)).sum / v.length)
  means(i) = m; stds(i) = if (sd == 0) 1.0 else sd
}
def norm(x: Array[Double]) = x.indices.map(i => (x(i) - means(i)) / stds(i)).toArray
val trN = trArr.map { case (x, y) => (norm(x), y) }

val rnd = new scala.util.Random(7)
val nHid = 6
val W1 = Array.fill(nHid, nF)((rnd.nextDouble() - 0.5) * 0.1)
val b1 = Array.fill(nHid)(0.0)
val W2 = Array.fill(1, nHid)((rnd.nextDouble() - 0.5) * 0.1)
var b2 = 0.0
def forward(x: Array[Double]): (Array[Double], Double) = {
  val h = new Array[Double](nHid)
  for (j <- 0 until nHid) { var s = b1(j); for (i <- 0 until nF) s += W1(j)(i) * x(i); h(j) = math.tanh(s) }
  var o = b2; for (j <- 0 until nHid) o += W2(0)(j) * h(j)
  (h, o)
}
val lr = 0.05
val epochs = 120
val w2 = new PrintWriter("PC4/perdida_mlp.txt", "UTF-8")
for (ep <- 0 until epochs) {
  var sse = 0.0
  for ((x, y) <- trN) {
    val (h, o) = forward(x)
    val e = o - y; sse += e * e
    val dOut = e
    val dH = new Array[Double](nHid)
    for (j <- 0 until nHid) dH(j) = dOut * W2(0)(j) * (1 - h(j) * h(j))
    for (j <- 0 until nHid) {
      W2(0)(j) -= lr * dOut * h(j)
      for (i <- 0 until nF) W1(j)(i) -= lr * dH(j) * x(i)
      b1(j) -= lr * dH(j)
    }
    b2 -= lr * dOut
  }
  if (ep % 5 == 0) { val mse = sse / trN.length; w2.println(mse); println(s"epoca $ep mse=$mse") }
}
w2.close()

spark.stop()
System.exit(0)
