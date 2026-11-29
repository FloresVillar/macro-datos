"""Ejecuta tesis/scripts/pdf_to_md.py reutilizando su logica tal cual.

El script original depende de poppler-utils (`pdfimages` y `pdftoppm`), que no
estan instalados en esta maquina. Aqui se importa el modulo original y se
sustituyen SOLO las tres funciones que invocan esos binarios por equivalentes
basados en PyMuPDF. El resto (extraccion de lineas con pdfplumber, deteccion de
encabezados, ensamblado de parrafos, fences SQL/XML, DOP, carry de JSON) se usa
sin tocar.

Uso:
    python .pdf2md_boot.py [archivo.pdf ...]
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / ".pylibs"))
sys.path.insert(0, r"C:\Users\USUARIO\OneDrive\Desktop\tesis\scripts")

import pymupdf  # noqa: E402

import pdf_to_md as engine  # noqa: E402

try:
    import PIL  # noqa: F401
    HAY_PIL = True
except Exception:
    HAY_PIL = False


def check_tools():
    """poppler no hace falta: no se valida su presencia."""
    return None


def extract_embedded_images(pdf_path, out_dir, n_pages):
    """Equivalente a `pdfimages -png -p`: una PNG por imagen incrustada,
    nombrada img-<pagina:03d>-<indice:03d>.png (mismo esquema que el original)."""
    by_page = {n: [] for n in range(1, n_pages + 1)}
    doc = pymupdf.open(str(pdf_path))
    try:
        for pno in range(n_pages):
            page = doc[pno]
            for idx, info in enumerate(page.get_images(full=True), start=1):
                xref = info[0]
                try:
                    pix = pymupdf.Pixmap(doc, xref)
                    # CMYK / con mascara -> se normaliza a RGB para PNG
                    if pix.colorspace is None:
                        continue
                    if pix.colorspace.n not in (1, 3):
                        pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
                    out_dir.mkdir(parents=True, exist_ok=True)
                    dest = out_dir / f"img-{pno + 1:03d}-{idx:03d}.png"
                    if pix.alpha:
                        pix.save(str(dest))
                    else:
                        pix.save(str(dest))
                    by_page.setdefault(pno + 1, []).append(dest)
                except Exception:
                    continue
    finally:
        doc.close()
    return by_page


def render_page(pdf_path, page_num, out_dir):
    """Equivalente a `pdftoppm -png -r 150 -f N -l N`: pagina completa a PNG.
    Se respeta el nombre `page{N}-*.png` que espera el resto del script."""
    out_dir.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open(str(pdf_path))
    try:
        pix = doc[page_num - 1].get_pixmap(dpi=150)
        dest = out_dir / f"page{page_num}-001.png"
        pix.save(str(dest))
        return dest
    finally:
        doc.close()


engine.check_tools = check_tools
engine.extract_embedded_images = extract_embedded_images
engine.render_page = render_page


def main():
    pdfs = [Path(a) for a in sys.argv[1:]]
    if not pdfs:
        print("Uso: python .pdf2md_boot.py archivo.pdf [...]", file=sys.stderr)
        return 1
    ok = 0
    for p in pdfs:
        try:
            md = engine.pdf_to_md(p)
            rel = md.relative_to(ROOT) if str(md).startswith(str(ROOT)) else md
            print(f"OK   {rel}")
            ok += 1
        except Exception as exc:
            print(f"ERR  {p} -> {type(exc).__name__}: {exc}", file=sys.stderr)
    print(f"\nConvertidos: {ok}/{len(pdfs)}")
    return 0 if ok == len(pdfs) else 1


if __name__ == "__main__":
    sys.exit(main())
