# Guía de ejecución — PC4: Magnetómetro de Jicamarca (IGP)

Reproduce la **Práctica Calificada 04** (CC531 A) de principio a fin: descarga del
dataset, ejecución de los 8 modelos, regeneración de gráficas, presentación y zip.

## 0. Estado

| Componente | Estado |
|---|---|
| Spark 3.3.2 (`C:\spark`), Scala 2.12.15, JDK 8 (`C:\java`) | ✅ instalado |
| XGBoost 1.7.6 en `C:\spark\jars` | ✅ (no hace falta `--packages`) |
| Dataset `IGP_Magnetometro_2023-2026_dataset.csv` en `PC4/` | ✅ descargado |
| Análisis (`pc4_analisis.scala`) ejecutado | ✅ |
| Gráficas, informe, presentación y zip | ✅ generados |

> PostgreSQL **no se usa** en esta PC4: el análisis es Spark local sobre CSV.

## 1. Obtener el dataset

> ⚠️ **El CSV no está en el repositorio** (pesa 156 MB y está en `.gitignore`).
> Hay que **descargarlo** de la PNDA antes de ejecutar el análisis.

- Fuente: https://www.datosabiertos.gob.pe/dataset/datos-de-magnetómetro-reportados-de-la-estación-magnética-de-jicamarca-instituto-geofísico
- **CSV (obligatorio, descargar):**
  `https://www.datosabiertos.gob.pe/sites/default/files/IGP_Magnetometro_2023-2026_dataset.csv`
  → guardar como `PC4/IGP_Magnetometro_2023-2026_dataset.csv`
- Diccionario (opcional, ya incluido en el repo):
  `https://www.datosabiertos.gob.pe/sites/default/files/DiccionarioDatosMagnetometro.xlsx`
  → `PC4/DiccionarioDatosMagnetometro.xlsx`

Sin el CSV, `pc4_analisis.scala` falla al leer `PC4/IGP_Magnetometro_2023-2026_dataset.csv`.

## 2. Ejecutar el análisis (los 8 modelos)

```powershell
cd C:\Users\USUARIO\OneDrive\Desktop\macro-datos
spark-shell -i PC4/pc4_analisis.scala
```

Qué hace, en orden:

1. Lee el CSV y **muestrea al 5%** (82 611 filas) para que el grid search corra en minutos.
2. Deriva la etiqueta de clasificación `periodo` (madrugada/mañana/tarde/noche) desde `HORA_UTC`.
3. Construye el **pipeline**: `StringIndexer` + `VectorAssembler` (+ `MinMaxScaler` para Naive Bayes).
4. **Clasificación** (features `D,H,Z,I,F` → label `periodo`): Decision Tree, Random Forest (grid search), Regresión Logística multiclase, Naive Bayes. Imprime Accuracy/Precision/Recall/F1.
5. **Regresión** (features `D,H,HORA_UTC,ANIO` → target `Z`): Lineal (grid search), MLP (implementado a mano), SVR (Huber+ε), XGBoost. Imprime RMSE/MSE/MAE/R².
6. Escribe todo en `PC4/resultados_metricas.txt`.

Al terminar el script, `spark-shell` se cierra solo (hay un `System.exit(0)` al final).

## 3. Resultados esperados

**Clasificación**

| Modelo | Accuracy | F1 |
|---|---|---|
| Decision Tree | 0.5412 | 0.5385 |
| Random Forest (GS) | 0.6064 | 0.6051 |
| Regresión Logística multiclase | 0.4095 | 0.3990 |
| Naive Bayes | 0.3141 | 0.2117 |

**Regresión**

| Modelo | RMSE | MAE | R² |
|---|---|---|---|
| Regresión Lineal (GS) | 28.326 | 23.122 | 0.9168 |
| MLP (manual) | 59.822 | 54.008 | 0.6289 |
| SVR (Huber+ε) | 28.324 | 23.107 | 0.9168 |
| XGBoost | 12.341 | 8.121 | 0.9842 |

## 4. Regenerar las curvas de pérdida

```powershell
spark-shell -i PC4/extraer_perdidas.scala   # genera perdida_xgboost.txt y perdida_mlp.txt
python PC4/graficar.py                       # genera los dos .png
```

Requiere Python con **Pillow** (`from PIL import Image, ImageDraw, ImageFont`).

## 5. Regenerar la presentación

```powershell
python PC4/hacer_presentacion.py             # genera PRESENTACION_PC4.pptx
```

Requiere Python con **python-pptx**.

## 6. Armar el zip de entrega

```powershell
python PC4/verificar_y_empaquetar.py         # genera PC4_Entrega.zip en la raíz del repo
```

Incluye código, resultados, gráficas, informe, presentación, diccionario y el dataset.

## 7. Notas técnicas (para el informe)

1. **SVR:** Spark ML no trae `LinearSVR` (solo `LinearSVC` de clasificación). Se usa la
   aproximación estándar: regresión robusta de Huber con zona ε-insensible.
2. **MLP regresor:** Spark solo trae `MultilayerPerceptronClassifier`; el regresor se
   implementó a mano (4→6→1, backprop, 120 épocas).
3. **One-hot / nulos:** las columnas geográficas son constantes (LIMA/LURIGANCHO) y no
   hay nulos; el indexado se aplica sobre la etiqueta derivada `periodo`.
4. **Muestreo al 5%** para que grid search corra en minutos en `local[*]`.
