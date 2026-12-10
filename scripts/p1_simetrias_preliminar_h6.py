"""P1/H6 (preliminar): coincidencia entre M y T(M) para las 7 transformaciones geométricas.

Formulación
-----------
M = M(f, RB, n0, w, h), M[i, j] = RB(f(n0 + i*w + j)), 0 <= i < h, 0 <= j < w.
Aquí f = exp_k,b (concatenación de d^k en base b) y RB = RB+_b (raíz digital), salvo que se
indique RB-_10. Para matrices cuadradas (w = h = N):
  transpuesta     T(M)[i,j] = M[j,i]
  antitranspuesta T(M)[i,j] = M[N-1-j, N-1-i]
  refl_h (eje horizontal, filas invertidas, np.flipud)   T(M)[i,j] = M[N-1-i, j]
  refl_v (eje vertical, columnas invertidas, np.fliplr)  T(M)[i,j] = M[i, N-1-j]
  rot90 (antihorario, np.rot90)  T(M)[i,j] = M[j, N-1-i]
  rot180                          T(M)[i,j] = M[N-1-i, N-1-j]
  rot270                          T(M)[i,j] = M[N-1-j, i]
Coincidencia c(M, T) = #{(i,j): M[i,j] = T(M)[i,j]} / (N*N), en [0, 1].
Referencia "al azar": c0 = sum_v p_v^2 (valores independientes con la distribución empírica de M).

Predicciones de H6 (ver informes/definiciones-formales.md, sección H6), con N = b^e, n0 ≡ 0
(mod b^(2e)): RB+(exp_k(n)) depende solo de S_k(c) + S_k(i) + S_k(j) mod (b-1) (salvo n = 0):
  * transpuesta: 100 % (excepto nada; n=0 está en la diagonal);
  * refl_h, refl_v, rot*, antitranspuesta con k par: 100 % salvo la celda n = 0 (si n0 = 0)
    y su imagen; con k impar: refl_v coincide en las columnas j con 2 S_k(j) ≡ 0 (mod b-1).
El script compara estas predicciones con el cálculo directo. Enteros exactos: sin redondeo.

Uso: .venv/bin/python scripts/p1_simetrias_preliminar_h6.py
"""

from __future__ import annotations

from collections.abc import Callable

import numpy as np
from numpy.typing import NDArray

SEED = 0  # sin aleatoriedad; convención del proyecto

Matriz = NDArray[np.int64]


def cifras(n: int, b: int) -> list[int]:
    if n == 0:
        return [0]
    out: list[int] = []
    while n:
        n, r = divmod(n, b)
        out.append(r)
    return out[::-1]


def de_cifras(ds: list[int], b: int) -> int:
    v = 0
    for d in ds:
        v = v * b + d
    return v


def exp_k(n: int, k: int, b: int) -> int:
    trozos: list[int] = []
    for d in cifras(n, b):
        trozos.extend(cifras(d**k, b))
    return de_cifras(trozos, b)


def rb_mas(n: int, b: int) -> int:
    return 0 if n == 0 else 1 + (n - 1) % (b - 1)


def rb_menos_10(n: int) -> int:
    rb, first = 0, True
    for c in str(n):
        if first:
            rb, first = int(c), False
            continue
        rb -= int(c)
        while rb < 0:
            rb += 9
    return rb


def matriz(rb: Callable[[int], int], f: Callable[[int], int], n0: int, w: int, h: int) -> Matriz:
    return np.array([[rb(f(n0 + i * w + j)) for j in range(w)] for i in range(h)], dtype=np.int64)


TRANSFORMACIONES: dict[str, Callable[[Matriz], Matriz]] = {
    "transp": lambda a: a.T,
    "antitr": lambda a: a[::-1, ::-1].T,
    "refl_h": lambda a: a[::-1, :],
    "refl_v": lambda a: a[:, ::-1],
    "rot90": lambda a: np.rot90(a, 1),
    "rot180": lambda a: np.rot90(a, 2),
    "rot270": lambda a: np.rot90(a, 3),
}


def comprobar_convenciones() -> None:
    a = np.arange(9, dtype=np.int64).reshape(3, 3)
    n = 3
    for i in range(n):
        for j in range(n):
            assert TRANSFORMACIONES["antitr"](a)[i, j] == a[n - 1 - j, n - 1 - i]
            assert TRANSFORMACIONES["rot90"](a)[i, j] == a[j, n - 1 - i]
            assert TRANSFORMACIONES["rot270"](a)[i, j] == a[n - 1 - j, i]
            assert TRANSFORMACIONES["rot180"](a)[i, j] == a[n - 1 - i, n - 1 - j]


def coincidencias(m: Matriz) -> dict[str, float]:
    return {nombre: float(np.mean(m == t(m))) for nombre, t in TRANSFORMACIONES.items()}


def referencia_azar(m: Matriz) -> float:
    _, cuentas = np.unique(m, return_counts=True)
    p = cuentas / m.size
    return float(np.sum(p**2))


def prediccion_refl_v(b: int, k: int, e: int, n0: int) -> float:
    """Predicción teórica de refl_v para N=b^e, n0 ≡ 0 (mod b^(2e))."""
    big_n = b**e
    mod = b - 1
    sk = [sum(d**k for d in cifras(j, b)) for j in range(big_n)]
    if k % 2 == 0:
        malas = 2 if n0 == 0 else 0  # celda n=0 y su imagen (0, N-1)
        return 1 - malas / big_n**2
    cols = sum(1 for j in range(big_n) if (2 * sk[j]) % mod == 0)
    # con n0 = 0 la celda n = 0 (RB+ = 0, no b-1) rompe además una o dos coincidencias;
    # la predicción exacta solo se exige para n0 != 0
    return cols / big_n


def main() -> None:
    comprobar_convenciones()
    casos: list[tuple[int, int, int, int]] = []  # (b, k, e, n0)
    for b in (8, 10, 12, 16):
        for k in (1, 2, 3, 4):
            casos.append((b, k, 1, 0))
            casos.append((b, k, 1, b**2))
            casos.append((b, k, 1, 1))
    for k in (1, 2, 3, 4):
        for n0 in (0, 1, 10**4, 5 * 10**4, 100, 12345):
            casos.append((10, k, 2, n0))

    cab = (
        "  b  k   N      n0 | "
        + " ".join(f"{t:>6s}" for t in TRANSFORMACIONES)
        + " |  azar | pred_v"
    )
    print(cab)
    for b, k, e, n0 in casos:
        big_n = b**e
        m = matriz(
            lambda x, b=b: rb_mas(x, b), lambda x, k=k, b=b: exp_k(x, k, b), n0, big_n, big_n
        )
        c = coincidencias(m)
        alineado = n0 % b ** (2 * e) == 0
        pred = prediccion_refl_v(b, k, e, n0) if alineado else float("nan")
        if alineado and (k % 2 == 0 or n0 != 0):
            assert abs(c["refl_v"] - pred) < 1e-12, (b, k, e, n0, c["refl_v"], pred)
        if alineado:
            assert c["transp"] == 1.0, (b, k, e, n0)
        print(
            f"{b:3d} {k:2d} {big_n:4d} {n0:7d} | "
            + " ".join(f"{100 * v:6.2f}" for v in c.values())
            + f" | {100 * referencia_azar(m):5.2f} | {100 * pred:6.2f}"
        )

    print("\nRB-_10 sobre exp_k (base 10, N=100):")
    for k in (1, 2, 3):
        for n0 in (0, 1, 10**4):
            m = matriz(rb_menos_10, lambda x, k=k: exp_k(x, k, 10), n0, 100, 100)
            c = coincidencias(m)
            print(
                f" 10 {k:2d}  100 {n0:7d} | "
                + " ".join(f"{100 * v:6.2f}" for v in c.values())
                + f" | {100 * referencia_azar(m):5.2f}"
            )

    print("\nk=1 con w ≡ 1 (mod 9) no potencia de 10 (RB+ es función de n mod 9 => simétrica):")
    for w in (19, 28, 37):
        for n0 in (0, 5):
            m = matriz(lambda x: rb_mas(x, 10), lambda x: exp_k(x, 1, 10), n0, w, w)
            print(f"  w=h={w}, n0={n0}: transp {100 * coincidencias(m)['transp']:.2f} %")


if __name__ == "__main__":
    main()
