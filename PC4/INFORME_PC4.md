# Informe — Práctica Calificada 04 (PC4)

**Curso:** CC531 A Análisis en Macrodatos — 2026-1
**Tema:** Datos de magnetómetro de la estación magnética de Jicamarca (IGP)
**Spark:** 3.3.2 · Scala 2.12.15 · JDK 8 · XGBoost 1.7.6
**Grupo / integrantes:** _(completar)_

---

## 1. Búsqueda de la base de datos (Punto 1)

| Dato | Valor |
|---|---|
| Plataforma | Plataforma Nacional de Datos Abiertos (PNDA) |
| Categoría | **Ciencia, tecnología e innovación** |
| Organismo | Instituto Geofísico del Perú (IGP) |
| URL | https://www.datosabiertos.gob.pe/dataset/datos-de-magnetómetro-reportados-de-la-estación-magnética-de-jicamarca-instituto-geofísico |
| Licencia | Open Data Commons Attribution (ODC-By) |
| Cobertura | 2023-01-01 a 2026-04-30, resolución de 1 minuto |
| Archivo | `IGP_Magnetometro_2023-2026_dataset.csv` (163.9 MB, 1 655 530 registros) |

Verificación de no repetición: en la pestaña PC4 de la hoja de grupos del curso, los temas ya registrados pertenecen a la categoría **Energía** (OSINERGMIN, EGEMSA, GLP, gas natural). Este dataset es de **Ciencia y tecnología**, por lo que no está repetido.

---

## 2. Descripción de la base de datos (Punto 2)

**Rubro de la organización.** El IGP opera la red de magnetómetros del Perú; la estación del Radio Observatorio de Jicamarca (Lima) registra el campo geomagnético en tiempo real.

**Teoría que implica los datos.** El campo magnético terrestre varía en el tiempo por corrientes ionosféricas (variación diurna *Sq*), tormentas geomagnéticas y actividad solar. Un magnetómetro *fluxgate* de 3 ejes mide ese campo. Las magnitudes tienen relaciones físicas conocidas:

- `F = √(H² + Z²)` (intensidad total)
- `I = atan(Z / H)` (inclinación magnética)

Por eso `F` e `I` son **derivadas** de `H` y `Z`, y se eligió `Z` como variable objetivo de regresión (para que no sea una relación trivial).

**Campos** (13 columnas):

| Columna | Tipo | Descripción |
|---|---|---|
| `FECHA_CORTE` | numérico | día en que se generó el dataset (aaaammdd) |
| `UBIGEO` | texto | código de ubicación |
| `ANIO` | numérico | año (2023–2026) |
| `DEPARTAMENTO` | texto | LIMA |
| `PROVINCIA` | texto | LIMA |
| `DISTRITO` | texto | LURIGANCHO |
| `FECHA_UTC` | numérico | fecha (aaaammdd) |
| `HORA_UTC` | numérico | hora en formato HHMMSS |
| `D` | numérico | declinación magnética (grados) |
| `H` | numérico | intensidad hacia el norte magnético (nT) |
| `Z` | numérico | intensidad vertical (nT) |
| `I` | numérico | inclinación magnética (grados) |
| `F` | numérico | fuerza total (nT) |

**Reglas / características de los datos.**

- Una fila por minuto (resolución 1 minuto).
- **Sin valores nulos** en ninguna columna numérica (verificado sobre los 1.65 M de registros).
- `DEPARTAMENTO`, `PROVINCIA` y `DISTRITO` son **constantes** (LIMA / LIMA / LURIGANCHO): no aportan a la predicción.
- `HORA_UTC` se codifica como entero HHMMSS (`0`, `100`, …, `235900`).

**Información que se puede obtener.** Monitoreo de la variación diurna del campo, detección de perturbaciones/tormentas geomagnéticas, y — como se hace aquí — modelado predictivo (clasificación del periodo del día y regresión de la componente vertical).

---

## 3. Modelos de Machine Learning con Spark ML (Punto 3)

### 3.1 Pipeline de preparación

1. **Lectura** con `spark.read.csv` (header + inferSchema).
2. **Muestreo** al 5% (82 611 filas) para que el *grid search* corra en minutos.
3. **Limpieza de nulos:** se comprobó que no hay nulos; el paso de imputación/eliminación queda documentado pero no elimina filas.
4. **Etiqueta derivada** para clasificación: `periodo` ∈ {madrugada, mañana, tarde, noche} a partir de `HORA_UTC`.
5. **`StringIndexer`** sobre `periodo` (one-hot sobre la columna derivada, ya que las geográficas son constantes).
6. **`VectorAssembler`** para construir el vector de características.
7. **`MinMaxScaler`** a [0,1] solo para Naive Bayes (exige features no negativas).
8. División **entrenamiento/prueba 70/30** con semilla fija.

### 3.2 Clasificación (features `D,H,Z,I,F` → label `periodo`, 4 clases)

| Modelo | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| Decision Tree | 0.5412 | 0.5620 | 0.5412 | 0.5385 |
| Random Forest (Grid Search) | **0.6064** | 0.6147 | 0.6064 | 0.6051 |
| Regresión Logística multiclase | 0.4095 | 0.3983 | 0.4095 | 0.3990 |
| Naive Bayes (MinMaxScaler) | 0.3141 | 0.1597 | 0.3141 | 0.2117 |

**Interpretación.** Predecir la hora del día solo a partir del campo magnético es intrínsecamente difícil (la variación diurna existe pero convive con otras señales), por eso la exactitud es moderada. El mejor clasificador es **Random Forest** (0.61, muy por encima del azar = 0.25 para 4 clases). Naive Bayes asume independencia entre features, supuesto que no se cumple en magnitudes físicas correlacionadas.

### 3.3 Regresión (features `D,H,HORA_UTC,ANIO` → target `Z`)

| Modelo | RMSE | MSE | MAE | R² |
|---|---|---|---|---|
| Regresión Lineal (Grid Search) | 28.326 | 802.375 | 23.122 | 0.9168 |
| Multilayer Perceptron (manual) | 59.822 | 3578.707 | 54.008 | 0.6289 |
| SVR (Huber + ε) | 28.324 | 802.274 | 23.107 | 0.9168 |
| **XGBoost** | **12.341** | **152.288** | **8.121** | **0.9842** |

**Interpretación.** La componente vertical `Z` se modela muy bien: **XGBoost alcanza R² = 0.9842** (RMSE ≈ 12 nT sobre un rango de ~−693 a −238 nT). Los modelos lineales llegan a R² ≈ 0.92; el MLP manual (0.63) requeriría más épocas/regularización.

### 3.4 Grid Search

- **RandomForest:** `numTrees ∈ {10,20}`, `maxDepth ∈ {5,8}` → mejor **numTrees=20**.
- **Regresión Lineal:** `regParam ∈ {0, 0.01, 0.1}`, `elasticNetParam ∈ {0, 0.5}`.
- Se usó `TrainValidationSplit` (búsqueda exhaustiva sobre la grilla con conjunto de validación).

### 3.5 Gráficas de pérdida

- Pérdida de **XGBoost** por ronda (30 rondas): `PC4/grafica_perdida_xgboost.png`
- Pérdida de **MLP** por época (MSE, de ≈278 a ≈120): `PC4/grafica_perdida_mlp.png`

La regresión lineal converge en una iteración (por eso su historial es un solo valor); las curvas reales corresponden a los modelos iterativos (XGBoost y MLP).

### 3.6 Ejemplos de prueba

Todos los modelos se evaluaron sobre un **conjunto de prueba independiente** (30 % del muestreo, nunca visto en entrenamiento). Ejemplo concreto de la salida de clasificación: la fila `(D=-2.98, H=24685.5, Z=-379.0, I=-0.8796, F=24688.4)` se asigna al periodo correspondiente a su hora.

### 3.7 Versión de Spark y librerías

`Spark 3.3.2` (bin-hadoop3) · `Scala 2.12.15` · `OpenJDK 8 (1.8.0_512)` · `spark.ml` (Pipeline) · `XGBoost4J-Spark 1.7.6` · `postgresql-42.7.6.jar`.

---

## 4. Notas técnicas (justificaciones)

1. **SVR:** Spark ML no incluye `LinearSVR` (solo `LinearSVC` de clasificación). Se usa la aproximación estándar: regresión robusta de Huber con zona épsilon-insensible (`loss="huber"`, `epsilon=2.0`).
2. **MLP regresor:** Spark ML solo trae `MultilayerPerceptronClassifier`. El regresor se implementó a mano (capas 4→6→1, tangente hiperbólica, backprop, 120 épocas).
3. **One-hot / nulos:** las columnas categóricas geográficas son constantes y no hay nulos; el `StringIndexer`/escalado se aplican sobre la etiqueta derivada.

## 5. Entregables (Punto 5)

- `pc4_analisis.scala` — código Spark completo.
- `resultados_metricas.txt` — métricas y curvas.
- `grafica_perdida_xgboost.png`, `grafica_perdida_mlp.png` — gráficas de pérdida.
- `IGP_Magnetometro_2023-2026_dataset.csv` — dataset utilizado.
- Informe y presentación.
