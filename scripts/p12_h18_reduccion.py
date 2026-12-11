"""H18 · Reducción por bloques de la supermatriz: autosemejanza exacta y esqueleto fractal.

Origen: intuición del usuario (fuentes/aporte-usuario-reduccion-fractal-2026-12-11.md).
Exploración previa SOLO en b = 10 (scripts/p12_reduccion_bloques_exploracion.py).

Definiciones (RB = RB⁺; m = b−1):
  supermatriz S[P][Q][i][j] = RB(f(n0 + (P·W + Q)·offset + i·w + j));
  reducción R[P][Q] = RB(Σ_{i,j} S[P][Q][i][j]), que es `reducir` del motor;
  c = P·W + Q es el índice del bloque.
  Aquí se calcula vectorizado; en los primeros bloques se comprueba que coincide con `reducir`.

PREDICCIONES (exactas; lectura literal; dominio: b ∈ {4, 5, 6, 7, 8, 9, 11, 12, 13}):
  (a) Autosemejanza con exp_k, k ∈ {1, 2, 3}. Bloques alineados: w = h = b, offset = b²,
      n0 = 0, W = H = b².
      - Nivel 1: R1[P][Q] ≡ T1[P][Q] + K_k (mod m) en TODAS las celdas, con
        T1[P][Q] = RB(exp_k(P·b² + Q)) y K_k = 2·Σ_{d=0}^{b−1} d^k mod m.
      - Nivel 2: se reducen los bloques b×b de R1. R2[P][Q] ≡ T2[P][Q] + 2·K_k (mod m), con
        T2[P][Q] = RB(exp_k(P·b + Q)).
      Observable: celdas que violan la congruencia. Predicción: 0.
  (b) f = id con disposición arbitraria. R[P][Q] ≡ α·c + β (mod m) en todas las celdas, con
      α = w·h·offset mod m y β = (w·h·n0 + w·h·(w·h−1)/2) mod m.
      Disposiciones (w, h, offset, n0), con W = H = 2b: (b, b, b², 0), (b+2, b+2, (b+2)², 0),
      (b, b, b²+1, 0) y (3, 5, 17, 7). Predicción: 0 violaciones.
  (c) Producto de cifras, misma disposición que (a). Para todo c ≥ 1:
      R ≡ P(c)·(m(m+1)/2)² (mod m), y además R = 0 ⇔ P(c) = 0.
      (La celda c = 0 queda excluida: no lleva ceros de relleno.)
      Predicción: 0 violaciones.
  (d) Esqueleto fractal {P(c) ≠ 0} en la rejilla b³×b³, con c = i·b³ + j. Número de cajas no
      vacías:
        N(1)  = (m + m² + m³)·(m³ + 1)
        N(b)  = (m + m²)·m² + 1 + m + m²
        N(b²) = m² + b
      Predicción: igualdad exacta.
      Consecuencia, sin prueba aparte: la dimensión por nivel tiende a 2·log(m)/log(b) < 2.
  Descriptivo (sin predicción): con RB⁻ y f = id alineada (W = H = b), el mejor ajuste afín
  entre R y T.
  Coherencia: (a) con k = 1 y (b) con la disposición alineada dan lo mismo (K_1 ≡ 0 ≡ β y
  α ≡ 1). (c) y (d) son objetos distintos. Ninguna cláusula contradice a otra.
  Refutación: cualquier violación en (a), (b) o (c), o cualquier recuento distinto en (d).

Uso: --preregistrar (solo guarda las predicciones en el grafo) | --ejecutar (commit exp, posterior).
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import numpy as np

SESION = "2026-12-11"
HID = "hipotesis:h18-reduccion-bloques-autosemejanza"
BASES = [4, 5, 6, 7, 8, 9, 11, 12, 13]
KS = [1, 2, 3]
RAIZ = Path(__file__).resolve().parent.parent


def K(b: int, k: int) -> int:
    return (2 * sum(pow(d, k) for d in range(b))) % (b - 1)


def disposiciones(b: int) -> list[tuple[int, int, int, int]]:
    return [(b, b, b * b, 0), (b + 2, b + 2, (b + 2) ** 2, 0), (b, b, b * b + 1, 0), (3, 5, 17, 7)]


def alfa_beta(b: int, w: int, h: int, off: int, n0: int) -> tuple[int, int]:
    m, wh = b - 1, w * h
    return (wh * off) % m, (wh * n0 + wh * (wh - 1) // 2) % m


def cajas_pred(b: int) -> list[int]:
    m = b - 1
    return [(m + m**2 + m**3) * (m**3 + 1), (m + m**2) * m**2 + 1 + m + m**2, m**2 + b]


# --------------------------------------------------------------------------- cálculo
def _reducir_vec(S: np.ndarray, b: int) -> np.ndarray:
    from scripts.simetrias.cifras import rb_suma_vec

    return rb_suma_vec(S.sum(axis=(2, 3)), b)


def _comprobar_motor(S: np.ndarray, R: np.ndarray, b: int) -> None:
    from scripts.simetrias.cifras import rb_suma
    from scripts.simetrias.matrices import reducir

    for q in range(min(3, S.shape[1])):
        assert reducir(S[0, q], lambda x: rb_suma(x, b)) == R[0, q]


def caso_a(b: int, k: int) -> tuple[int, int]:
    from scripts.simetrias.cifras import rb_suma_exp_k_mod_vec
    from scripts.simetrias.matrices import supermatriz_vectorizada

    m, W = b - 1, b * b
    S = supermatriz_vectorizada(lambda ns: rb_suma_exp_k_mod_vec(ns, k, b), 0, b, b, W, W, b * b)
    R1 = _reducir_vec(S, b)
    _comprobar_motor(S, R1, b)
    c1 = np.arange(W * W, dtype=np.int64).reshape(W, W)
    T1 = rb_suma_exp_k_mod_vec(c1.ravel(), k, b).reshape(W, W)
    v1 = int(((R1 - T1 - K(b, k)) % m != 0).sum())
    S2 = R1.reshape(b, b, b, b).transpose(0, 2, 1, 3)
    R2 = _reducir_vec(S2, b)
    c2 = np.arange(b * b, dtype=np.int64).reshape(b, b)
    T2 = rb_suma_exp_k_mod_vec(c2.ravel(), k, b).reshape(b, b)
    v2 = int(((R2 - T2 - 2 * K(b, k)) % m != 0).sum())
    return v1, v2


def caso_b(b: int, w: int, h: int, off: int, n0: int) -> int:
    from scripts.simetrias.cifras import rb_suma_vec
    from scripts.simetrias.matrices import supermatriz_vectorizada

    m, W = b - 1, 2 * b
    S = supermatriz_vectorizada(lambda ns: rb_suma_vec(ns, b), n0, w, h, W, W, off)
    R = _reducir_vec(S, b)
    _comprobar_motor(S, R, b)
    a, be = alfa_beta(b, w, h, off, n0)
    c = np.arange(W * W, dtype=np.int64).reshape(W, W)
    return int(((R - a * c - be) % m != 0).sum())


def caso_c(b: int) -> int:
    from scripts.simetrias.cifras import producto_vec, rb_suma_vec
    from scripts.simetrias.matrices import supermatriz_vectorizada

    m, W = b - 1, b * b
    S = supermatriz_vectorizada(
        lambda ns: rb_suma_vec(producto_vec(ns, b), b), 0, b, b, W, W, b * b
    )
    R = _reducir_vec(S, b)
    _comprobar_motor(S, R, b)
    c = np.arange(W * W, dtype=np.int64)
    P = producto_vec(c, b).reshape(W, W)
    coef = pow(m * (m + 1) // 2, 2, m)
    viol = ((R - P * coef) % m != 0) | ((R == 0) != (P == 0))
    viol[0, 0] = False  # c = 0 excluida (sin ceros de relleno)
    return int(viol.sum())


def caso_d(b: int) -> list[int]:
    from scripts.simetrias.cifras import producto_vec

    n = b**3
    idx = np.arange(n, dtype=np.int64)
    esq = producto_vec((idx[:, None] * n + idx[None, :]).ravel(), b).reshape(n, n) != 0
    return [int(esq.reshape(n // s, s, n // s, s).any(axis=(1, 3)).sum()) for s in (1, b, b * b)]


def descriptivo_rb_resta(b: int) -> float:
    from scripts.simetrias.cifras import rb_resta
    from scripts.simetrias.matrices import reducir, supermatriz

    m = b - 1
    S = supermatriz(lambda n: n, lambda n: rb_resta(n, b), 0, b, b, b, b, b * b)
    R = np.array([[reducir(S[p, q], lambda x: rb_resta(x, b)) for q in range(b)] for p in range(b)])
    T = np.array([[rb_resta(p * b + q, b) for q in range(b)] for p in range(b)])
    return max(float(((a * (T % m) + c) % m == R % m).mean()) for a in range(m) for c in range(m))


# --------------------------------------------------------------------------- acciones
def preregistrar() -> None:
    from scripts.grafo import Grafo

    g = Grafo.cargar()
    if HID in g.G:
        raise SystemExit(f"{HID} ya existe: un preregistro no se sobrescribe")
    pred = {
        "a_violaciones": 0,
        "a_K": {str(b): {str(k): K(b, k) for k in KS} for b in BASES},
        "b_violaciones": 0,
        "b_alfa_beta": {str(b): [list(alfa_beta(b, *d)) for d in disposiciones(b)] for b in BASES},
        "c_violaciones": 0,
        "d_cajas": {str(b): cajas_pred(b) for b in BASES},
    }
    g.nodo(
        HID,
        "hipotesis",
        "H18. Reducción por bloques: autosemejanza exacta (R ≡ T + K, iterable) con RB⁺ "
        "y esqueleto fractal {P ≠ 0} del producto con dimensión 2·log(m)/log(b)",
        False,
        origen="intuición del usuario + exploración b=10; scripts/p12_h18_reduccion.py",
        estado="preregistrada",
        prediccion=pred,
        criterio_refutacion="alguna violación en (a), (b) o (c), o algún recuento de cajas "
        "distinto en (d)",
        dominio="b ∈ {4,5,6,7,8,9,11,12,13}; RB⁺; k ∈ {1,2,3}; disposiciones fijadas",
        sesion=SESION,
    )
    fid = "fuente:aporte-usuario-reduccion-fractal"
    if fid not in g.G:
        g.nodo(fid, "fuente", "Aporte usuario: reducción por bloques y fractales", False,
               url="fuentes/aporte-usuario-reduccion-fractal-2026-12-11.md", fiabilidad="bajo",
               nota="origen de hipótesis", sesion=SESION)  # fmt: skip
    g.arista(HID, fid, "cita")
    g.arista(HID, "concepto:sucesiones-automaticas", "depende_de")
    g.arista(HID, "concepto:aritmetica-modular-grupos-ciclicos", "depende_de")
    print("Problemas:", g.guardar() or "ninguno")


def ejecutar() -> None:
    from scripts.grafo import Grafo

    pred = Grafo.cargar().G.nodes[HID]["prediccion"]
    filas, fallos = [], []
    for b in BASES:
        for k in KS:
            v1, v2 = caso_a(b, k)
            filas.append({"parte": "a", "b": b, "caso": f"k={k}", "obs": f"{v1},{v2}",
                          "pred": "0,0", "ok": v1 == 0 and v2 == 0})  # fmt: skip
        for d, ab in zip(disposiciones(b), pred["b_alfa_beta"][str(b)], strict=True):
            v = caso_b(b, *d)
            filas.append({"parte": "b", "b": b, "caso": f"disp={d},alfa_beta={ab}", "obs": v,
                          "pred": 0, "ok": v == 0})  # fmt: skip
        v = caso_c(b)
        filas.append({"parte": "c", "b": b, "caso": "producto", "obs": v, "pred": 0,
                      "ok": v == 0})  # fmt: skip
        cs = caso_d(b)
        pd = pred["d_cajas"][str(b)]
        filas.append({"parte": "d", "b": b, "caso": "cajas N(1),N(b),N(b²)", "obs": cs,
                      "pred": pd, "ok": cs == pd})  # fmt: skip
        filas.append({"parte": "descriptivo", "b": b, "caso": "RB⁻ mejor afín",
                      "obs": round(descriptivo_rb_resta(b), 4), "pred": "", "ok": ""})  # fmt: skip
    for r in filas:
        if r["ok"] is False:
            fallos.append(r)
    with (RAIZ / "datos" / "p12_h18_reduccion.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)
    for r in filas:
        print(r)
    total = sum(1 for r in filas if r["ok"] != "")
    print(f"Cumplen: {total - len(fallos)}/{total} | fallos: {fallos or 'ninguno'}")
    print("Resultado:", "CONFIRMADA" if not fallos else "REFUTADA")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    gr = ap.add_mutually_exclusive_group(required=True)
    gr.add_argument("--preregistrar", action="store_true")
    gr.add_argument("--ejecutar", action="store_true")
    preregistrar() if ap.parse_args().preregistrar else ejecutar()
