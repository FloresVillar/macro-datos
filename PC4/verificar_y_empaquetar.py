# -*- coding: utf-8 -*-
# Verifica la presentación (estructura) y arma el zip de entrega.
import os
import zipfile

ROOT = os.path.dirname(os.path.abspath(__file__))

# --- 1) verificación estructural del pptx ---
from pptx import Presentation
prs = Presentation(os.path.join(ROOT, "PRESENTACION_PC4.pptx"))
print(f"PPTX: {len(prs.slides._sldIdLst)} slides")
for i, slide in enumerate(prs.slides, 1):
    textos = []
    for sh in slide.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip():
            textos.append(sh.text_frame.text.strip().split("\n")[0])
    print(f"  slide {i}: {textos[0][:60] if textos else '(imagen)'}")

# --- 2) zip de entrega ---
entregables = [
    "pc4_analisis.scala",
    "extraer_perdidas.scala",
    "resultados_metricas.txt",
    "perdida_xgboost.txt",
    "perdida_mlp.txt",
    "grafica_perdida_xgboost.png",
    "grafica_perdida_mlp.png",
    "INFORME_PC4.md",
    "PRESENTACION_PC4.pptx",
    "DiccionarioDatosMagnetometro.xlsx",
    "IGP_Magnetometro_2023-2026_dataset.csv",
]
zip_path = os.path.join(os.path.dirname(ROOT), "PC4_Entrega.zip")
print("\nEmpaquetando en", zip_path)
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
    for name in entregables:
        full = os.path.join(ROOT, name)
        if os.path.exists(full):
            z.write(full, arcname="PC4/" + name)
            print(f"  + {name} ({os.path.getsize(full):,} B)")
        else:
            print(f"  ! falta {name}")
print("ZIP:", os.path.getsize(zip_path), "B")
