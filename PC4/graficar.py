# Dibuja las curvas de pérdida con Pillow (sin matplotlib).
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
FONT = r"C:\Windows\Fonts\arial.ttf"


def leer(nombre):
    with open(os.path.join(ROOT, nombre), "r") as f:
        return [float(l) for l in f if l.strip()]


def dibujar(valores, titulo, xlabel, ylabel, salida):
    W, H = 1200, 720
    margen = 90
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    f_titulo = ImageFont.truetype(FONT, 34)
    f_eje = ImageFont.truetype(FONT, 24)
    f_pt = ImageFont.truetype(FONT, 16)

    n = len(valores)
    ymin, ymax = min(valores), max(valores)
    rango = (ymax - ymin) or 1.0
    ymin -= rango * 0.08
    ymax += rango * 0.08

    def px(i):
        return margen + i * (W - 2 * margen) / (n - 1)

    def py(v):
        return H - margen - (v - ymin) / (ymax - ymin) * (H - 2 * margen)

    # ejes
    d.line([(margen, H - margen), (W - margen, H - margen)], fill="black", width=3)
    d.line([(margen, margen), (margen, H - margen)], fill="black", width=3)

    # rejilla y etiquetas del eje Y
    for k in range(6):
        v = ymin + (ymax - ymin) * k / 5
        y = py(v)
        d.line([(margen, y), (W - margen, y)], fill="#dddddd", width=1)
        d.text((10, y - 12), f"{v:.1f}", fill="black", font=f_pt)

    # etiquetas del eje X (5 marcas)
    for k in range(6):
        i = int(k * (n - 1) / 5)
        d.text((px(i) - 18, H - margen + 12), str(i), fill="black", font=f_pt)

    # línea
    puntos = [(px(i), py(v)) for i, v in enumerate(valores)]
    d.line(puntos, fill="#c0392b", width=4)
    for p in puntos[::max(1, n // 30)]:
        d.ellipse([p[0] - 4, p[1] - 4, p[0] + 4, p[1] + 4], fill="#c0392b")

    d.text((margen, 24), titulo, fill="black", font=f_titulo)
    d.text((W // 2 - 60, H - 60), xlabel, fill="black", font=f_eje)
    # ylabel rotado
    img.save(os.path.join(ROOT, salida))
    print("OK", salida)


dibujar(leer("perdida_xgboost.txt"), "Pérdida XGBoost (RMSE por ronda)", "ronda", "RMSE (nT)", "grafica_perdida_xgboost.png")
dibujar(leer("perdida_mlp.txt"), "Pérdida MLP (MSE por época, muestreo cada 5)", "época", "MSE (nT²)", "grafica_perdida_mlp.png")
