"""H14 · Las simetrías de RB⁻ son predecibles: fórmula exacta de la transpuesta.

Teoría (derivada a mano; explorada SOLO en b = 10 con scripts/p14_rb_resta_exploracion.py):
  RB⁻(x) ≡ 2·L(x) − S_1(x) (mod m), m = b−1, L = cifra más significativa. Con x = exp_k(n),
  L(x) = f_k(L(n)) := cifra más significativa de L(n)^k y S_1(x) ≡ S_k(n). En el bloque
  n = w·i + j (0 ≤ i, j < w = b^e):
    - para i, j ≥ 1: M[i][j] = M[j][i] ⇔ m | 2·(f_k(L(i)) − f_k(L(j)));
    - la fila 0 y la columna 0 coinciden siempre (2w − 1 celdas);
    - cada L ∈ 1..m aparece c = (w−1)/m veces en 1..w−1.
  PREDICCIÓN: T(b, e, k) = (2w − 1) + c²·#{(L, L′) ∈ [1, m]²: m | 2(f_k(L) − f_k(L′))}.
  Consecuencia: RB⁻ también es b-automática (autómata con estado (L, S mod m)) y sus
  simetrías se siguen de la estadística de la primera cifra de L^k.

LECTURA LITERAL Y VARIABLES FIJADAS (antes de ejecutar nada):
  - Bases de confirmación: 5, 6, 7, 8, 9, 11, 12, 13, 16 (la 10 se usó para explorar).
  - e ∈ {1, 2, 3} con b^e ≤ 729. k ∈ {1, 2, 3, 5, 6}.
  - Matriz: M[i][j] = rb_resta(exp_k(w·i + j, k, b), b), motor de scripts.simetrias.
  - Observable: número EXACTO de celdas con M == Mᵀ.
  - Refutación: cualquier (b, e, k) con número observado ≠ predicho.
  - Las predicciones son coherentes entre sí: una sola fórmula, sin cláusulas solapadas.

Uso: --preregistrar (solo teoría, guarda en el grafo) | --ejecutar (posterior, commit exp).
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

SESION = "2026-12-10"
HID = "hipotesis:h14-rb-resta-transpuesta"
BASES = [5, 6, 7, 8, 9, 11, 12, 13, 16]
KS = [1, 2, 3, 5, 6]
CASOS = [(b, e) for b in BASES for e in (1, 2, 3) if b**e <= 729]
RAIZ = Path(__file__).resolve().parent.parent


def _lider(x: int, b: int) -> int:
    while x >= b:
        x //= b
    return x


def prediccion(b: int, e: int, k: int) -> int:
    m, w = b - 1, b**e
    c = (w - 1) // m
    f = [_lider(L**k, b) for L in range(1, b)]
    pares = sum(1 for x in f for y in f if (2 * (x - y)) % m == 0)
    return (2 * w - 1) + c * c * pares


def preregistrar() -> None:
    from scripts.grafo import Grafo

    g = Grafo.cargar()
    if HID in g.G:
        raise SystemExit(f"{HID} ya existe: un preregistro no se sobrescribe")
    pred = {f"{b},{e},{k}": prediccion(b, e, k) for b, e in CASOS for k in KS}
    g.nodo(
        HID,
        "hipotesis",
        "H14. RB⁻ es predecible: coincidencias de la transpuesta en el bloque w = b^e = "
        "(2w−1) + c²·#{(L,L′): m | 2(f_k(L) − f_k(L′))}",
        False,
        origen="exploración en b=10 (15/15 exactos); scripts/p14_rb_resta_h14.py",
        estado="preregistrada",
        prediccion=pred,
        criterio_refutacion="cualquier (b, e, k) de confirmación con número observado ≠ predicho",
        bases_exploradas=[10],
        bases_confirmacion=BASES,
        ks=KS,
        sesion=SESION,
    )
    g.arista(HID, "pregunta:p8-novedad", "deriva_de")
    print(f"{len(pred)} predicciones exactas guardadas")
    print("Problemas:", g.guardar() or "ninguno")


def ejecutar() -> None:
    import numpy as np

    from scripts.grafo import Grafo
    from scripts.simetrias.cifras import exp_k, rb_resta

    pred = Grafo.cargar().G.nodes[HID]["prediccion"]
    filas, fallos = [], []
    for b, e in CASOS:
        w = b**e
        for k in KS:
            v = np.array([rb_resta(exp_k(n, k, b), b) for n in range(w * w)], dtype=np.int64)
            M = v.reshape(w, w)
            obs, p = int((M == M.T).sum()), pred[f"{b},{e},{k}"]
            filas.append({"b": b, "e": e, "k": k, "observado": obs, "predicho": p, "ok": obs == p})
            if obs != p:
                fallos.append((b, e, k, obs, p))
    with (RAIZ / "datos" / "p14_rb_resta_h14.csv").open("w", newline="", encoding="utf-8") as f:
        wr = csv.DictWriter(f, fieldnames=list(filas[0]))
        wr.writeheader()
        wr.writerows(filas)
    print(f"Casos que cumplen: {len(filas) - len(fallos)}/{len(filas)}")
    print("Fallos:", fallos or "ninguno")
    print("Resultado:", "CONFIRMADA" if not fallos else "REFUTADA")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    gr = ap.add_mutually_exclusive_group(required=True)
    gr.add_argument("--preregistrar", action="store_true")
    gr.add_argument("--ejecutar", action="store_true")
    preregistrar() if ap.parse_args().preregistrar else ejecutar()
