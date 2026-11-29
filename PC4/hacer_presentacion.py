# -*- coding: utf-8 -*-
# Genera la presentación de la PC4.
import os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "PRESENTACION_PC4.pptx")

GRANATE = RGBColor(0x80, 0x1B, 0x1B)
GRIS = RGBColor(0x44, 0x44, 0x44)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]


def add_title(slide, text, left=0.6, top=0.35, w=12.1, h=0.9, size=30):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(w), Inches(h))
    tf = tb.text_frame
    p = tf.paragraphs[0]
    r = p.add_run(); r.text = text
    r.font.size = Pt(size); r.font.bold = True; r.font.color.rgb = GRANATE
    return tb


def add_bullets(slide, items, left=0.8, top=1.5, w=11.8, h=5.4, size=20):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    for i, it in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        r = p.add_run(); r.text = it
        r.font.size = Pt(size); r.font.color.rgb = GRIS
        p.space_after = Pt(10)


# 1. Portada
s = prs.slides.add_slide(BLANK)
tb = s.shapes.add_textbox(Inches(0.8), Inches(2.2), Inches(11.7), Inches(1.6))
r = tb.text_frame.paragraphs[0].add_run(); r.text = "Práctica Calificada 04"
r.font.size = Pt(54); r.font.bold = True; r.font.color.rgb = GRANATE
tb2 = s.shapes.add_textbox(Inches(0.8), Inches(3.6), Inches(11.7), Inches(1.4))
p = tb2.text_frame.paragraphs[0]; r = p.add_run()
r.text = "Análisis en Macrodatos — CC531 A\nDataset: Magnetómetro de la estación magnética de Jicamarca (IGP)"
r.font.size = Pt(24); r.font.color.rgb = GRIS
tb3 = s.shapes.add_textbox(Inches(0.8), Inches(6.2), Inches(11.7), Inches(0.8))
r = tb3.text_frame.paragraphs[0].add_run()
r.text = "Spark 3.3.2 · Scala 2.12.15 · Spark ML + XGBoost"
r.font.size = Pt(18); r.font.color.rgb = GRIS

# 2. Dataset
s = prs.slides.add_slide(BLANK)
add_title(s, "El dataset")
add_bullets(s, [
    "Fuente: Plataforma Nacional de Datos Abiertos (PNDA) — categoría Ciencia y tecnología.",
    "Organismo: Instituto Geofísico del Perú (IGP), Radio Observatorio de Jicamarca.",
    "1 655 530 registros, resolución de 1 minuto, 2023–2026 (se muestreó al 5% = 82 611 filas).",
    "5 magnitudes del campo geomagnético: D, H, Z, I, F (nT / grados).",
    "Sin valores nulos; F = √(H²+Z²) e I = atan(Z/H), por eso Z es el objetivo de regresión.",
])

# 3. Pipeline
s = prs.slides.add_slide(BLANK)
add_title(s, "Pipeline de preparación")
add_bullets(s, [
    "Lectura CSV → muestreo → comprobación de nulos.",
    "Etiqueta derivada 'periodo' (madrugada/mañana/tarde/noche) desde HORA_UTC.",
    "StringIndexer sobre 'periodo' + VectorAssembler de features.",
    "MinMaxScaler a [0,1] para Naive Bayes.",
    "División entrenamiento/prueba 70/30 con semilla fija.",
])

# 4. Clasificación (tabla)
s = prs.slides.add_slide(BLANK)
add_title(s, "Clasificación — 4 modelos (features D,H,Z,I,F)")
rows = [["Modelo", "Accuracy", "Precision", "Recall", "F1"],
        ["Decision Tree", "0.5412", "0.5620", "0.5412", "0.5385"],
        ["Random Forest (GS)", "0.6064", "0.6147", "0.6064", "0.6051"],
        ["Regresión Logística multiclase", "0.4095", "0.3983", "0.4095", "0.3990"],
        ["Naive Bayes", "0.3141", "0.1597", "0.3141", "0.2117"]]
g = s.shapes.add_table(len(rows), 5, Inches(0.9), Inches(1.6), Inches(11.5), Inches(3.4)).table
for i, row in enumerate(rows):
    for j, v in enumerate(row):
        c = g.cell(i, j); c.text = v
        c.text_frame.paragraphs[0].runs[0].font.size = Pt(16)
        if i == 0:
            c.text_frame.paragraphs[0].runs[0].font.bold = True

# 5. Regresión (tabla)
s = prs.slides.add_slide(BLANK)
add_title(s, "Regresión — 4 modelos (target Z en nT)")
rows = [["Modelo", "RMSE", "MAE", "R²"],
        ["Regresión Lineal (GS)", "28.326", "23.122", "0.9168"],
        ["Multilayer Perceptron (manual)", "59.822", "54.008", "0.6289"],
        ["SVR (Huber + ε)", "28.324", "23.107", "0.9168"],
        ["XGBoost", "12.341", "8.121", "0.9842"]]
g = s.shapes.add_table(len(rows), 4, Inches(1.6), Inches(1.6), Inches(10.1), Inches(3.4)).table
for i, row in enumerate(rows):
    for j, v in enumerate(row):
        c = g.cell(i, j); c.text = v
        c.text_frame.paragraphs[0].runs[0].font.size = Pt(16)
        if i == 0:
            c.text_frame.paragraphs[0].runs[0].font.bold = True

# 6. Grid Search
s = prs.slides.add_slide(BLANK)
add_title(s, "Grid Search")
add_bullets(s, [
    "Random Forest: numTrees ∈ {10,20}, maxDepth ∈ {5,8} → mejor numTrees=20.",
    "Regresión Lineal: regParam ∈ {0, 0.01, 0.1}, elasticNetParam ∈ {0, 0.5}.",
    "Búsqueda exhaustiva con TrainValidationSplit (conjunto de validación).",
])

# 7. Pérdida XGBoost (imagen)
s = prs.slides.add_slide(BLANK)
add_title(s, "Curva de pérdida — XGBoost (30 rondas)")
s.shapes.add_picture(os.path.join(ROOT, "grafica_perdida_xgboost.png"), Inches(1.2), Inches(1.5), width=Inches(10.9))

# 8. Pérdida MLP (imagen)
s = prs.slides.add_slide(BLANK)
add_title(s, "Curva de pérdida — MLP (por época)")
s.shapes.add_picture(os.path.join(ROOT, "grafica_perdida_mlp.png"), Inches(1.2), Inches(1.5), width=Inches(10.9))

# 9. Notas técnicas
s = prs.slides.add_slide(BLANK)
add_title(s, "Notas técnicas")
add_bullets(s, [
    "SVR: Spark ML no incluye LinearSVR → regresión de Huber con zona ε-insensible.",
    "MLP regresor: Spark solo trae MLP clasificador → regresor implementado a mano (4→6→1, backprop).",
    "One-hot / nulos: columnas geográficas constantes y sin nulos; el indexado se aplica a la etiqueta derivada.",
    "Muestreo al 5% para que el grid search corra en minutos.",
])

# 10. Entregables
s = prs.slides.add_slide(BLANK)
add_title(s, "Entregables")
add_bullets(s, [
    "pc4_analisis.scala — código completo.",
    "resultados_metricas.txt — métricas y curvas.",
    "grafica_perdida_xgboost.png y grafica_perdida_mlp.png.",
    "IGP_Magnetometro_2023-2026_dataset.csv — dataset.",
    "Informe (INFORME_PC4.md) y esta presentación.",
])

prs.save(OUT)
print("OK", OUT, "|", len(prs.slides._sldIdLst), "slides")
