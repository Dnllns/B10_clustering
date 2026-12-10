"""P14 · Exploración (SOLO base 10) de las simetrías de RB⁻ en el bloque n = w·i + j, w = b^e.

Teoría a contrastar (derivada antes de mirar):
  RB⁻(exp_k(n)) ≡ 2·f_k(L(n)) − S_k(n) (mod m), donde L(n) es la cifra más significativa y
  f_k(L) la cifra más significativa de L^k en base b. Para i, j ≥ 1: L(w·i + j) = L(i) y
  S_k = S_k(i) + S_k(j), así que M[i][j] = M[j][i] ⇔ m | 2·(f_k(L(i)) − f_k(L(j))).
  La fila y la columna 0 son simétricas (exp_k(w·j) = exp_k(j) seguido de ceros, k ≥ 1).
  Cada L ∈ 1..m aparece c = (w−1)/m veces en 1..w−1.
  ⇒ T(b, e, k) = (2w − 1) + c²·#{(L, L′) ∈ [1, m]²: m | 2(f_k(L) − f_k(L′))}.
Uso: .venv/bin/python -m scripts.p14_rb_resta_exploracion
"""

from __future__ import annotations

import numpy as np

from scripts.simetrias.cifras import digitos, exp_k, rb_resta


def lider(x: int, b: int) -> int:
    return digitos(x, b)[0]


def prediccion_transpuesta(b: int, e: int, k: int) -> int:
    m, w = b - 1, b**e
    c = (w - 1) // m
    f = [lider(L**k, b) for L in range(1, b)]
    pares = sum(1 for x in f for y in f if (2 * (x - y)) % m == 0)
    return (2 * w - 1) + c * c * pares


def matriz(b: int, e: int, k: int) -> np.ndarray:
    w = b**e
    v = np.array([rb_resta(exp_k(n, k, b), b) for n in range(w * w)], dtype=np.int64)
    return v.reshape(w, w)


def main() -> None:
    b = 10
    for e in (1, 2, 3):
        for k in (1, 2, 3, 4, 5):
            M = matriz(b, e, k)
            obs = int((M == M.T).sum())
            pred = prediccion_transpuesta(b, e, k)
            print(
                f"b={b} e={e} k={k}: transpuesta {obs}/{M.size} ({obs / M.size:.4%}) pred={pred}"
                f" {'OK' if obs == pred else 'DIFIERE'}"
            )


if __name__ == "__main__":
    main()
