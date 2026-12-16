# -*- coding: utf-8 -*-
# OCR a los PDFs (imagen) de la documentación de Databricks.
# Uso: python ocr_docs.py [genie.pdf genie_code.pdf ...]
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(ROOT), ".pylibs"))

import pymupdf
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
pdfs = sys.argv[1:] or ["genie.pdf"]

for name in pdfs:
    path = os.path.join(ROOT, name)
    if not os.path.exists(path):
        print(f"NO EXISTE: {name}")
        continue
    doc = pymupdf.open(path)
    npages = len(doc)
    out = []
    for i, page in enumerate(doc, 1):
        pix = page.get_pixmap(dpi=220)
        tmp = os.path.join(ROOT, f".tmp_ocr_{os.getpid()}_{i}.png")
        pix.save(tmp)
        try:
            res, _ = engine(tmp)
            lines = [r[1] for r in res] if res else []
        except Exception as e:
            lines = [f"[error OCR p{i}: {e}]"]
        out.append(f"\n===== Página {i} =====\n")
        out.extend(lines)
        if os.path.exists(tmp):
            os.remove(tmp)
    doc.close()
    dest = os.path.join(ROOT, name.replace(".pdf", ".ocr.txt"))
    with open(dest, "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    print(f"{name}: {npages} págs -> {dest}")
