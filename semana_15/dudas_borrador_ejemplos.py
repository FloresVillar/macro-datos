"""Ejemplos numéricos de dudas_borrador.md (duda 1: PageRank y OntoRank interpretativo).

Ejecutar: python dudas_borrador_ejemplos.py  (solo necesita NumPy).
La función ontorank() es la misma que la de experimento_ontorank/simulacion_ontorank.py (Ec. 3)."""
import math
import numpy as np

np.set_printoptions(precision=4, suppress=True)


def tabla(nombres, v):
    return {k: round(float(x), 4) for k, x in zip(nombres, v)}

d = 0.85

# ---------------------------------------------------------------- Ej. A: PageRank, 4 páginas
nombres = ["Wikipedia", "Municipalidad", "Blog de Rosa", "Foro"]
W, M, B, F = range(4)
enlaces = {B: [W, M], F: [W, B], W: [M], M: [W]}
N = 4
A = np.zeros((N, N))
for s, ds in enlaces.items():
    for t in ds:
        A[s, t] = 1 / len(ds)
print("== Ej. A: iteración de potencias con la Ec. 1 de Brin y Page (suma N) ==")
r = np.ones(N)
for k in range(0, 61):
    if k in (0, 1, 2, 3, 5, 10, 20, 60):
        print(k, tabla(nombres, r), "suma", round(float(r.sum()), 4))
    r = (1 - d) + d * A.T @ r
exacto = np.linalg.solve(np.eye(N) - d * A.T, np.full(N, 1 - d))
print("exacto", tabla(nombres, exacto), "suma", round(float(exacto.sum()), 4))

# surfista aleatorio: fracción del tiempo en cada página (= PR / N)
rng = np.random.default_rng(7)
pasos = 1_000_000
pos = 0
cuenta = np.zeros(N)
for _ in range(pasos):
    cuenta[pos] += 1
    if rng.random() < d and enlaces.get(pos):
        pos = int(rng.choice(enlaces[pos]))
    else:
        pos = int(rng.integers(N))
print("surfista 1e6 pasos, fracción", tabla(nombres, cuenta / pasos), "| PR/N", tabla(nombres, exacto / N))

# personalizado: el salto va siempre al Blog de Rosa (reparto en % del total)
p = np.zeros(N); p[B] = 1
pers = np.linalg.solve(np.eye(N) - d * A.T, p)
print("personalizado (salto al Blog), % del total", tabla(nombres, 100 * pers / pers.sum()))

# nodo colgante: el Foro enlaza también a un PDF que no enlaza a nada (5 páginas)
N5 = 5
A5 = np.zeros((N5, N5))
enl5 = {B: [W, M], F: [W, B, 4], W: [M], M: [W]}
for s_, ds in enl5.items():
    for t in ds:
        A5[s_, t] = 1 / len(ds)
r5 = np.linalg.solve(np.eye(N5) - d * A5.T, np.full(N5, 1 - d))
print("con PDF colgante (5 páginas), suma", round(float(r5.sum()), 4), "en vez de", N5)


# efecto de d (sección 1.4): mismo grafo, Ec. 1, varios valores de d
print("\n== Ej. A con distintos d ==")
for dd in (0, 0.5, 0.85, 0.95, 0.99):
    rd = np.linalg.solve(np.eye(N) - dd * A.T, np.full(N, 1 - dd))
    iters = round(math.log(1e-6) / math.log(dd)) if dd > 0 else 1
    print(dd, tabla(nombres, rd), "Wiki/Foro", round(float(rd[W] / rd[F]), 1), "iteraciones para 1e-6:", iters,
          "enlaces seguidos en promedio:", round(dd / (1 - dd), 1))
r1 = np.ones(N)
for k in range(1, 5):
    r1 = A.T @ r1
    print("d=1, iteración", k, tabla(nombres, r1))
print("d^k:", {k: round(0.85 ** k, 2) for k in (1, 2, 5, 14)})


# ---------------------------------------------------------------- OntoRank (Ec. 3)
def ontorank(Wm, es_persona, vis, p, d, c):
    Wv = Wm * vis[:, None] * vis[None, :]
    salida = Wv.sum(axis=1)
    den = np.where(es_persona, np.maximum(salida, c), salida)
    Mm = np.divide(Wv, den[:, None], out=np.zeros_like(Wv), where=den[:, None] > 0)
    x = np.linalg.solve(np.eye(len(p)) - d * Mm.T, p)
    return x / x.sum(), Mm


def ingenua(Wm, vis, p, d):
    Wv = Wm * vis[:, None] * vis[None, :]
    salida = Wv.sum(axis=1)
    Mm = np.divide(Wv, salida[:, None], out=np.zeros_like(Wv), where=salida[:, None] > 0)
    return (1 - d) * np.linalg.solve(np.eye(len(p)) - d * Mm.T, p)


vida = 60
lam = math.log(2) / vida
print("\n== peso de un uso según su edad (vida media 60 d) ==")
for a in (0, 30, 60, 120, 180, 365):
    print(a, "días ->", round(math.exp(-lam * a), 4))

# ---------------------------------------------------------------- Ej. D: empresa de juguete
nodos = ["Carla (líder Fin.)", "Ana (analista Fin.)", "Bruno (analista Fin.)", "Diego (Ventas)",
         "S1 ingresos=netas-devol.", "S2 ingresos=brutas", "S3 margen bruto",
         "T1 tabla ventas_netas", "T2 tabla ventas_brutas", "D1 panel del CFO"]
CA, AN, BR, DI, S1, S2, S3, T1, T2, D1 = range(10)
n = len(nodos)
tipo = ["p"] * 4 + ["f"] * 3 + ["a"] * 3
depto = ["Fin", "Fin", "Fin", "Ven", "Fin", "Ven", "Fin", "Fin", "Ven", "Fin"]
es_persona = np.array([t == "p" for t in tipo])
usos = {(AN, S1): [5, 10, 20], (BR, S1): [200], (BR, S3): [3, 7], (CA, S3): [15],
        (DI, S2): [250, 280, 300, 310, 330, 360]}
estructura = {(S1, T1): 1, (S2, T2): 1, (S3, T1): 1, (S3, D1): 1}
autor = {S1: CA, S2: DI, S3: CA}
Wm = np.zeros((n, n))
for (s, v), w in estructura.items():
    Wm[s, v] += w
for f, a in autor.items():
    Wm[f, a] += 1; Wm[a, f] += 1
for (pp, f), edades in usos.items():
    Wm[pp, f] += sum(math.exp(-lam * e) for e in edades)
c = 5
print("\n== Ej. D: peso saliente de cada persona y fracción que transmite (c=5) ==")
for i in range(4):
    Wi = Wm[i].sum()
    print(nodos[i], "W=", round(float(Wi), 3), "transmite", round(float(min(1, Wi / c)), 3),
          {nodos[j]: round(float(Wm[i, j]), 3) for j in np.flatnonzero(Wm[i])})


def p_de(u, beta, vis):
    unif = vis / vis.sum()
    q = np.array([es_persona[i] and depto[i] == depto[u] for i in range(n)], float) * vis
    q /= q.sum()
    return beta * unif + (1 - beta) * q


vis = np.ones(n)
for u in (AN, DI):
    R, Mm = ontorank(Wm, es_persona, vis, p_de(u, 0.5, vis), d, c)
    orden = sorted(range(n), key=lambda i: -R[i])
    print(f"\nOntoRank para {nodos[u]} (beta=0.5):")
    for i in orden:
        print(f"  {nodos[i]:26s} {R[i]:.4f}")
    print("  S1/S2 =", round(float(R[S1] / R[S2]), 2))

# conteo bruto para comparar
conteo = {f: sum(len(e) for (pp, ff), e in usos.items() if ff == f) for f in (S1, S2, S3)}
print("\nconteo bruto de usos:", {nodos[f]: v for f, v in conteo.items()})

# misma empresa sin c (c=0) para ver el efecto del umbral
R0, _ = ontorank(Wm, es_persona, vis, p_de(AN, 0.5, vis), d, 0)
print("c=0, Ana: S1", round(float(R0[S1]), 4), "S2", round(float(R0[S2]), 4), "S3", round(float(R0[S3]), 4))

# naive Ec. 2 en la misma empresa
Rn = ingenua(Wm, vis, p_de(AN, 0.5, vis), d)
print("Ec.2 ingenua, Ana: suma", round(float(Rn.sum()), 4), "S1", round(float(Rn[S1]), 4), "S2", round(float(Rn[S2]), 4))

# permisos: Diego no ve Finanzas (fragmentos/activos), sí el directorio
vis_d = np.array([0 if (depto[i] == "Fin" and tipo[i] != "p") else 1 for i in range(n)], float)
Rd, _ = ontorank(Wm, es_persona, vis_d, p_de(DI, 0.5, vis_d), d, c)
print("\nDiego con permisos:", {nodos[i]: round(float(Rd[i]), 4) for i in np.flatnonzero(vis_d)})
