#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Simulación de la formulación interpretativa de OntoRank (Sec. V-B del artículo).

IMPORTANTE: esto NO reproduce el sistema de Databricks; su algoritmo no es público.
El grafo es sintético y los parámetros (d, beta, c, vida media) son arbitrarios;
por eso el script también mide la sensibilidad de los resultados a ellos.

Experimentos:
  E0  Control negativo: la adaptación ingenua no reacciona a la frecuencia ni al
      envejecimiento uniforme de las aristas; la formulación propuesta sí.
  E1  Personalización: solapamiento del top-10 entre un usuario de Finanzas y uno de
      Ingeniería al variar beta.
  E2  Permisos: ranking global con filtro posterior frente a ranking sobre el
      subgrafo visible; fuga de información desde el subgrafo oculto.
  E3  Consulta errónea popular: número de usuarios n* que necesita un fragmento
      erróneo para superar a uno certificado, con y sin mitigaciones.

Uso:   python3 -I simulacion_ontorank.py
Salida: ./resultados/ (JSON, figura PDF/PNG y filas de tablas LaTeX)
Requisitos: numpy, matplotlib.
"""
from __future__ import annotations

import json
import math
import pathlib
from dataclasses import dataclass, field

import numpy as np

AQUI = pathlib.Path(__file__).resolve().parent
OUT = AQUI / "resultados"

DEPTOS = ("Finanzas", "Ingenieria", "Ventas")
SEMILLAS = list(range(30))
BASE = dict(d=0.85, beta=0.5, c=5.0, vida_media=60.0)   # parámetros por defecto
N_MAX = 40                                               # usuarios máximos de S_bad en E3


# ---------------------------------------------------------------------------
# Grafo empresarial sintético
# ---------------------------------------------------------------------------
@dataclass
class Grafo:
    tipo: list = field(default_factory=list)        # 'persona' | 'fragmento' | 'activo'
    depto: list = field(default_factory=list)
    rol: list = field(default_factory=list)         # personas: 'jefe' | 'lider' | 'ic'
    certificado: list = field(default_factory=list)
    autor: dict = field(default_factory=dict)       # fragmento -> persona
    usos: dict = field(default_factory=dict)        # (persona, fragmento) -> edades en días
    estructura: dict = field(default_factory=dict)  # (s, v) -> peso fijo

    def nuevo(self, tipo, depto, rol="", cert=False):
        self.tipo.append(tipo)
        self.depto.append(depto)
        self.rol.append(rol)
        self.certificado.append(cert)
        return len(self.tipo) - 1

    @property
    def n(self):
        return len(self.tipo)

    def es(self, tipo):
        return np.array([t == tipo for t in self.tipo])

    def poner_autor(self, f, a):
        """Autoría en dos sentidos: el fragmento acredita al autor y el autor respalda el fragmento."""
        if f in self.autor:
            viejo = self.autor[f]
            self.estructura.pop((f, viejo), None)
            self.estructura.pop((viejo, f), None)
        self.autor[f] = a
        self.estructura[(f, a)] = 1.0
        self.estructura[(a, f)] = 1.0

    def copiar(self):
        g = Grafo(list(self.tipo), list(self.depto), list(self.rol), list(self.certificado),
                  dict(self.autor), {k: v.copy() for k, v in self.usos.items()},
                  dict(self.estructura))
        return g


def construir_empresa(rng):
    """3 departamentos x (1 jefe, 2 líderes, 12 ICs), 18 activos y 20 fragmentos por departamento.
    Los fragmentos de Finanzas y sus activos son restringidos: solo los ve Finanzas."""
    G = Grafo()
    personas, fragmentos = {}, {}
    for dep in DEPTOS:
        ps = ([G.nuevo("persona", dep, "jefe")] + [G.nuevo("persona", dep, "lider") for _ in range(2)]
              + [G.nuevo("persona", dep, "ic") for _ in range(12)])
        activos = [G.nuevo("activo", dep) for _ in range(18)]
        autores = [ps[0]] * 2 + [ps[1]] * 4 + [ps[2]] * 4 + [int(x) for x in rng.choice(ps[3:], 10)]
        frs = []
        for a in autores:
            f = G.nuevo("fragmento", dep)
            frs.append(f)
            for t in rng.choice(activos, size=int(rng.integers(1, 4)), replace=False):
                G.estructura[(f, int(t))] = 1.0          # el fragmento referencia el activo
            G.poner_autor(f, a)
        senior = [f for f in frs if G.rol[G.autor[f]] != "ic"]
        for f in rng.choice(senior, size=3, replace=False):
            G.certificado[int(f)] = True
        personas[dep], fragmentos[dep] = ps, frs

    # Popularidad tipo Zipf en orden aleatorio; los fragmentos de jefes y líderes valen x2.
    pop = {}
    for dep in DEPTOS:
        frs = fragmentos[dep]
        for rango, i in enumerate(rng.permutation(len(frs)), start=1):
            f = frs[i]
            pop[f] = rango ** -0.8 * (2.0 if G.rol[G.autor[f]] != "ic" else 1.0)

    # Usos: 80 % en el propio departamento; nadie fuera de Finanzas usa lo de Finanzas.
    for dep in DEPTOS:
        otros = [x for x in DEPTOS if x != dep and x != "Finanzas"]
        for p in personas[dep]:
            for _ in range(1 + int(rng.poisson(7))):
                dd = dep if rng.random() < 0.8 else otros[int(rng.integers(len(otros)))]
                frs = fragmentos[dd]
                w = np.array([pop[f] for f in frs])
                f = int(rng.choice(frs, p=w / w.sum()))
                edades = rng.uniform(0, 365, size=1 + int(rng.poisson(2)))
                G.usos[(p, f)] = np.concatenate([G.usos.get((p, f), np.empty(0)), edades])
    return G, personas, fragmentos


def visibles(G, usuario, permisos=True):
    m = np.ones(G.n, bool)
    if permisos and G.depto[usuario] != "Finanzas":
        for i in range(G.n):
            if G.depto[i] == "Finanzas" and G.tipo[i] != "persona":
                m[i] = False                 # el directorio de personas es visible para todos
    return m


def lam_de(vida_media):
    return 0.0 if vida_media is None else math.log(2) / vida_media


def matriz_pesos(G, lam, excluir=frozenset()):
    W = np.zeros((G.n, G.n))
    for (s, v), w in G.estructura.items():
        W[s, v] += w
    for (p, f), edades in G.usos.items():
        if (p, f) not in excluir:
            W[p, f] += np.exp(-lam * edades).sum()
    return W


# ---------------------------------------------------------------------------
# Rankings
# ---------------------------------------------------------------------------
def ontorank(W, es_persona, vis, p, d, c):
    """Formulación propuesta: PageRank personalizado sobre G[V_u]. Las personas normalizan por max(W, c):
    lo que falta para c, y toda la masa de los nodos colgantes, vuelve al salto según p.
    Como el coeficiente del salto es un escalar, R es proporcional a (I - d M^T)^-1 p."""
    Wv = W * vis[:, None] * vis[None, :]
    salida = Wv.sum(axis=1)
    den = np.where(es_persona, np.maximum(salida, c), salida)
    M = np.divide(Wv, den[:, None], out=np.zeros_like(Wv), where=den[:, None] > 0)
    x = np.linalg.solve(np.eye(len(p)) - d * M.T, p)
    return x / x.sum()


def ontorank_borrador(W, vis, p, d):
    """Adaptación ingenua (primer borrador): normalización w/W_u(s), colgantes sin redistribuir."""
    Wv = W * vis[:, None] * vis[None, :]
    salida = Wv.sum(axis=1)
    M = np.divide(Wv, salida[:, None], out=np.zeros_like(Wv), where=salida[:, None] > 0)
    return (1 - d) * np.linalg.solve(np.eye(len(p)) - d * M.T, p)


def personalizacion(G, u, vis, beta, prior_cert):
    unif = vis.astype(float) / vis.sum()
    entorno = np.array([G.tipo[i] == "persona" and G.depto[i] == G.depto[u] for i in range(G.n)], float)
    entorno *= vis
    q = entorno / entorno.sum()
    if prior_cert:
        cert = np.array(G.certificado, float) * vis
        q = 0.5 * q + 0.5 * cert / cert.sum()
    return beta * unif + (1 - beta) * q


def top_k(R, candidatos, k=10):
    idx = np.flatnonzero(candidatos)
    return set(idx[np.argsort(-R[idx], kind="stable")[:k]].tolist())


def jaccard(a, b):
    return len(a & b) / len(a | b)


def media_de(xs):
    xs = np.asarray(xs, float)
    return float(xs.mean()), float(xs.std(ddof=1)) if len(xs) > 1 else 0.0


# ---------------------------------------------------------------------------
# E0 - control negativo sobre un grafo de juguete
# ---------------------------------------------------------------------------
def e0():
    # nodos: 0=q1, 1=q2 (consultas/personas), 2=tA, 3=tB (tablas, colgantes)
    es_persona = np.array([True, True, False, False])
    vis = np.ones(4, bool)
    p = np.full(4, 0.25)
    lam = lam_de(BASE["vida_media"])
    casos = [
        ("1 y 1", 1, 1, 0.0),
        ("1000 y 1", 1000, 1, 0.0),
        ("1000 y 1, edad 180 d", 1000, 1, 180.0),
    ]
    filas = []
    for nombre, wa, wb, edad in casos:
        W = np.zeros((4, 4))
        W[0, 2] = wa * math.exp(-lam * edad)
        W[1, 3] = wb * math.exp(-lam * edad)
        Rb = ontorank_borrador(W, vis, p, BASE["d"])
        Rc = ontorank(W, es_persona, vis, p, BASE["d"], BASE["c"])
        filas.append(dict(caso=nombre, borrador_ratio=float(Rb[2] / Rb[3]), borrador_suma=float(Rb.sum()),
                          corregida_ratio=float(Rc[2] / Rc[3])))
    return filas


# ---------------------------------------------------------------------------
# E1 - personalización
# ---------------------------------------------------------------------------
def e1():
    betas = [1.0, 0.8, 0.5, 0.2, 0.0]
    res = {b: [] for b in betas}
    for s in SEMILLAS:
        rng = np.random.default_rng(1000 + s)
        G, personas, _ = construir_empresa(rng)
        u_f = int(rng.choice(personas["Finanzas"][3:]))
        u_e = int(rng.choice(personas["Ingenieria"][3:]))
        vis = np.ones(G.n, bool)                       # permisos apagados: se aísla la personalización
        W = matriz_pesos(G, lam_de(BASE["vida_media"]))
        frag = G.es("fragmento")
        persona = G.es("persona")
        for b in betas:
            Rf = ontorank(W, persona, vis, personalizacion(G, u_f, vis, b, False), BASE["d"], BASE["c"])
            Re = ontorank(W, persona, vis, personalizacion(G, u_e, vis, b, False), BASE["d"], BASE["c"])
            res[b].append(jaccard(top_k(Rf, frag), top_k(Re, frag)))
    return [dict(beta=b, jaccard=media_de(v)) for b, v in res.items()]


# ---------------------------------------------------------------------------
# E2 - permisos: global + filtro frente a subgrafo visible, y fuga
# ---------------------------------------------------------------------------
def perturbar_finanzas(G, personas, fragmentos, rng):
    """Cambia SOLO aristas que tocan nodos ocultos (fragmentos de Finanzas):
    triplica los usos de la mitad de Finanzas y reasigna autorías dentro de Finanzas."""
    H = G.copiar()
    frs = set(fragmentos["Finanzas"])
    mitad = set(int(x) for x in rng.choice(personas["Finanzas"], size=7, replace=False))
    for (p, f), edades in list(H.usos.items()):
        if f in frs and p in mitad:
            H.usos[(p, f)] = np.concatenate([edades, edades, edades])
    for f in fragmentos["Finanzas"]:
        H.poner_autor(f, int(rng.choice(personas["Finanzas"])))
    return H


def e2():
    jac, fuga_a, fuga_b, cambia_top = [], [], [], []
    for s in SEMILLAS:
        rng = np.random.default_rng(2000 + s)
        G, personas, fragmentos = construir_empresa(rng)
        u = int(rng.choice(personas["Ingenieria"][3:]))
        vis_u = visibles(G, u, True)
        vis_all = np.ones(G.n, bool)
        lam = lam_de(BASE["vida_media"])
        persona = G.es("persona")
        frag_vis = G.es("fragmento") & vis_u

        def ambos(H):
            W = matriz_pesos(H, lam)
            Ra = ontorank(W, persona, vis_all, vis_all / vis_all.sum(), BASE["d"], BASE["c"])
            Ra = np.where(vis_u, Ra, 0.0)
            Ra /= Ra.sum()                               # (a) global + filtro posterior
            Rb = ontorank(W, persona, vis_u, vis_u / vis_u.sum(), BASE["d"], BASE["c"])  # (b) G[V_u]
            return Ra, Rb

        Ra, Rb = ambos(G)
        jac.append(jaccard(top_k(Ra, frag_vis), top_k(Rb, frag_vis)))
        Ra2, Rb2 = ambos(perturbar_finanzas(G, personas, fragmentos, rng))
        fuga_a.append(float(np.abs(Ra - Ra2).sum()))
        fuga_b.append(float(np.abs(Rb - Rb2).sum()))
        cambia_top.append(top_k(Ra, frag_vis) != top_k(Ra2, frag_vis))
    return dict(jaccard_a_vs_b=media_de(jac), fuga_global_filtro=media_de(fuga_a),
                fuga_subgrafo=media_de(fuga_b), fuga_subgrafo_max=float(max(fuga_b)),
                frac_top10_cambia_global=float(np.mean(cambia_top)))


# ---------------------------------------------------------------------------
# E3 - consulta errónea popular
# ---------------------------------------------------------------------------
VARIANTES = [
    # nombre, tipo, usa_decaimiento, prior_cert, feedback_neg
    ("B0", "conteo", False, False, False),
    ("B1", "conteo", True, False, False),
    ("V1", "ppr", False, False, False),
    ("V2", "ppr", False, True, False),
    ("V3", "ppr", False, False, True),
    ("V4", "ppr", True, False, False),
    ("V5", "ppr", True, True, True),
]
ETIQUETAS = {
    "B0": "Conteo bruto de usos",
    "B1": "Conteo ponderado por recencia",
    "V1": "Formulación propuesta, sin mitigaciones",
    "V2": "+ prior de certificación",
    "V3": "+ retroalimentación negativa",
    "V4": "+ decaimiento temporal",
    "V5": "+ las tres mitigaciones",
}


def escenario_e3(seed):
    rng = np.random.default_rng(3000 + seed)
    G, personas, _ = construir_empresa(rng)
    ventas = personas["Ventas"]
    lider = ventas[1]
    ic_autor = int(rng.choice(ventas[3:]))
    activo = next(i for i in range(G.n) if G.tipo[i] == "activo" and G.depto[i] == "Ventas")
    s_good = G.nuevo("fragmento", "Ventas", cert=True)    # definición nueva, certificada, de un líder
    s_bad = G.nuevo("fragmento", "Ventas")                # definición antigua, de un IC, muy copiada
    for f, a in ((s_good, lider), (s_bad, ic_autor)):
        G.estructura[(f, activo)] = 1.0
        G.poner_autor(f, a)
    candidatos = [p for p in ventas if p not in (lider, ic_autor)]
    for p in rng.choice(candidatos, size=3, replace=False):
        G.usos[(int(p), s_good)] = rng.uniform(0, 30, size=2)          # usos recientes
    resto = [p for v in DEPTOS for p in personas[v] if v != "Ventas"]
    orden = list(rng.permutation(candidatos)) + list(rng.permutation(resto))
    usuarios_bad = [int(p) for p in orden[:N_MAX]]
    edades_bad = {p: rng.uniform(120, 365, size=2) for p in usuarios_bad}  # usos antiguos
    marca_neg = {p: bool(rng.random() < 0.3) for p in usuarios_bad}
    evaluador = int(rng.choice([p for p in ventas[3:] if p != ic_autor]))
    return G, s_good, s_bad, usuarios_bad, edades_bad, marca_neg, evaluador


def correr_e3(params, variantes=VARIANTES, curvas=False):
    lam = lam_de(params["vida_media"])
    n_star = {v[0]: [] for v in variantes}
    ratios = {v[0]: [] for v in variantes}
    for s in SEMILLAS:
        G, s_good, s_bad, usuarios, edades, marca, u = escenario_e3(s)
        vis = visibles(G, u, True)
        persona = G.es("persona")
        bases = {l: matriz_pesos(G, l) for l in {0.0, lam}}
        for nombre, tipo, decae, cert, neg in variantes:
            l = lam if decae else 0.0
            p = personalizacion(G, u, vis, params["beta"], cert) if tipo == "ppr" else None
            W = bases[l].copy()
            serie, cruce = [], None
            for n in range(N_MAX + 1):
                if n > 0:
                    q = usuarios[n - 1]
                    if not (neg and marca[q]):
                        W[q, s_bad] += np.exp(-l * edades[q]).sum()
                if tipo == "conteo":
                    sg, sb = W[:, s_good][persona].sum(), W[:, s_bad][persona].sum()
                else:
                    R = ontorank(W, persona, vis, p, params["d"], params["c"])
                    sg, sb = R[s_good], R[s_bad]
                serie.append(sb / sg)
                if cruce is None and sb > sg:
                    cruce = n
            n_star[nombre].append(cruce)
            ratios[nombre].append(serie)
    resumen = {}
    for nombre in n_star:
        # n* es un dato censurado (puede no cruzar antes de N_MAX): se resume con cuantiles,
        # tratando "sin cruce" como +inf, y sin interpolar entre semillas.
        arr = np.array([np.inf if x is None else x for x in n_star[nombre]], float)
        p25, med, p75 = np.percentile(arr, [25, 50, 75], method="inverted_cdf")
        resumen[nombre] = dict(mediana=float(med), p25=float(p25), p75=float(p75),
                               sin_cruce=int(np.isinf(arr).sum()), n_semillas=len(arr),
                               valores=[None if np.isinf(v) else int(v) for v in arr])
    if curvas:
        return resumen, {k: np.array(v) for k, v in ratios.items()}
    return resumen


def sensibilidad_e3():
    cambios = [("d", 0.75), ("d", 0.95), ("beta", 0.2), ("beta", 0.8),
               ("c", 2.0), ("c", 10.0), ("vida_media", 30.0), ("vida_media", 120.0)]
    sub = [v for v in VARIANTES if v[0] in ("V1", "V2", "V5")]
    filas = []
    for clave, valor in cambios:
        params = dict(BASE, **{clave: valor})
        filas.append(dict(parametro=clave, valor=valor, res=correr_e3(params, sub)))
    return filas


# ---------------------------------------------------------------------------
# Figura y tablas
# ---------------------------------------------------------------------------
def figura_e3(ratios):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import matplotlib.ticker

    plt.rcParams.update({"font.family": "serif", "font.size": 7.5, "axes.linewidth": 0.6,
                         "pdf.fonttype": 42})
    # Paleta categórica de referencia (orden fijo, validada en modo claro); B0 es la línea base gris.
    estilo = {
        "B0": dict(color="#8a8a8a", ls=(0, (4, 2)), lw=1.3),
        "V1": dict(color="#257de0", ls="-", lw=1.5),
        "V2": dict(color="#f47230", ls=(0, (1, 1.2)), lw=1.7),
        "V4": dict(color="#00b894", ls=(0, (6, 1.5, 1, 1.5)), lw=1.5),
        "V3": dict(color="#f2a600", ls=(0, (3, 1)), lw=1.5),
    }
    nombres_cortos = {"B0": "Conteo bruto", "V1": "Propuesta", "V2": "+ certificación",
                      "V3": "+ retroalim. neg.", "V4": "+ decaimiento"}
    # Desde n = 1: con n = 0 el conteo bruto vale 0 y no existe en escala logarítmica.
    x = np.arange(1, N_MAX + 1)
    fig, ax = plt.subplots(figsize=(3.45, 2.75), constrained_layout=True)
    ax.axhline(1.0, color="#4d4d4d", lw=0.7)
    ax.text(21, 1.06, "empate", ha="left", va="bottom", fontsize=6.5, color="#4d4d4d")
    orden = ("B0", "V1", "V3", "V2", "V4")          # el orden de la leyenda sigue al de las curvas
    for k in orden:
        med = np.median(ratios[k][:, 1:], axis=0)
        ax.plot(x, med, **estilo[k], label=nombres_cortos[k], solid_capstyle="round")
        if k == "V1":
            lo, hi = np.percentile(ratios[k][:, 1:], [25, 75], axis=0)
            ax.fill_between(x, lo, hi, color=estilo[k]["color"], alpha=0.15, lw=0)
    ax.set_yscale("log")
    marcas = [0.2, 0.5, 1, 2, 5, 10]
    ax.set_yticks(marcas)
    ax.set_yticklabels([f"{m:g}" for m in marcas])
    ax.yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    ax.set_ylim(0.12, 16)
    ax.set_xlim(1, N_MAX)
    ax.set_xlabel("usuarios que usan el fragmento erróneo ($n$)")
    ax.set_ylabel(r"puntuación de $S_{\mathrm{mal}}$ / puntuación de $S_{\mathrm{bien}}$")
    ax.grid(True, which="major", color="#e6e6e6", lw=0.5)
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)
    ax.text(0.02, 0.97, "datos sintéticos: simulación,\n30 semillas, mediana", transform=ax.transAxes,
            ha="left", va="top", fontsize=6.3, color="#4d4d4d")
    ax.legend(loc="lower left", bbox_to_anchor=(0.0, 1.01, 1.0, 0.2), mode="expand", ncol=2,
              fontsize=6.5, frameon=False, handlelength=2.6, borderaxespad=0.0)
    fig.savefig(OUT / "figura_e3.pdf")
    fig.savefig(OUT / "figura_e3.png", dpi=200)
    plt.close(fig)


def fmt_n(v):
    return f"$>{N_MAX}$" if math.isinf(v) else f"{v:.0f}"


def fmt_nstar(r):
    """Mediana (p25--p75) de n*; "sin cruce" = semillas donde S_mal no supera a S_bien con n <= N_MAX."""
    if math.isinf(r["mediana"]):
        return f"$>{N_MAX}$"
    return f"{fmt_n(r['mediana'])} ({fmt_n(r['p25'])}--{fmt_n(r['p75'])})"


def main():
    OUT.mkdir(exist_ok=True)
    print("E0 ...")
    r0 = e0()
    print("E1 ...")
    r1 = e1()
    print("E2 ...")
    r2 = e2()
    print("E3 ...")
    r3, ratios = correr_e3(BASE, curvas=True)
    print("Sensibilidad ...")
    rs = sensibilidad_e3()
    figura_e3(ratios)
    # Curvas de la figura (n = 1..N_MAX) para redibujarla con pgfplots dentro del .tex.
    curvas = {k: [float(v) for v in np.median(ratios[k][:, 1:], axis=0)]
              for k in ("B0", "V1", "V2", "V3", "V4")}
    lo, hi = np.percentile(ratios["V1"][:, 1:], [25, 75], axis=0)
    curvas["V1_p25"], curvas["V1_p75"] = [float(v) for v in lo], [float(v) for v in hi]
    with open(OUT / "curvas_e3.json", "w", encoding="utf-8") as fh:
        json.dump(curvas, fh, indent=1)

    with open(OUT / "resultados.json", "w", encoding="utf-8") as fh:
        json.dump(dict(parametros=BASE, semillas=len(SEMILLAS), e0=r0, e1=r1, e2=r2, e3=r3,
                       sensibilidad=rs), fh, ensure_ascii=False, indent=2)

    # Filas de tablas LaTeX (el encabezado y el pie viven en el .tex del artículo)
    with open(OUT / "tabla_e0.tex", "w", encoding="utf-8") as fh:
        for f in r0:
            fh.write(f"{f['caso']} & {f['borrador_ratio']:.2f} & {f['borrador_suma']:.2f} & "
                     f"{f['corregida_ratio']:.2f} \\\\\n")
    with open(OUT / "tabla_e1.tex", "w", encoding="utf-8") as fh:
        for f in r1:
            m, sd = f["jaccard"]
            fh.write(f"{f['beta']:.1f} & {m:.2f} $\\pm$ {sd:.2f} \\\\\n")
    with open(OUT / "tabla_e3.tex", "w", encoding="utf-8") as fh:
        for nombre, *_ in VARIANTES:
            fh.write(f"{nombre} & {ETIQUETAS[nombre]} & {fmt_nstar(r3[nombre])} & "
                     f"{r3[nombre]['sin_cruce']}/{r3[nombre]['n_semillas']} \\\\\n")
    with open(OUT / "tabla_sensibilidad.tex", "w", encoding="utf-8") as fh:
        nombres = {"d": "$d = {}$", "beta": r"$\beta = {}$", "c": "$c = {}$",
                   "vida_media": "vida media $= {}$ d"}
        fh.write(f"base & {fmt_nstar(r3['V1'])} & {fmt_nstar(r3['V2'])} & {fmt_nstar(r3['V5'])} \\\\\n")
        for f in rs:
            etiqueta = nombres[f["parametro"]].format(f"{f['valor']:g}")
            fh.write(f"{etiqueta} & {fmt_nstar(f['res']['V1'])} & {fmt_nstar(f['res']['V2'])} & "
                     f"{fmt_nstar(f['res']['V5'])} \\\\\n")

    print(json.dumps(dict(e0=r0, e1=r1, e2=r2, e3={k: {x: y for x, y in v.items() if x != "valores"}
                                                     for k, v in r3.items()}),
                     ensure_ascii=False, indent=1))
    for f in rs:
        print(f["parametro"], f["valor"], f["res"])


if __name__ == "__main__":
    main()
