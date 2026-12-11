"""H10 y H14b · Automaticidad por construcción: autómatas explícitos y comprobación exhaustiva.

Una sucesión a(n) es b-automática si hay un autómata finito determinista con salida (DFAO) que,
leyendo las cifras de n en base b, termina en un estado cuya salida es a(n), y esa salida no cambia
al añadir ceros a la izquierda (definición de lectura por la cifra más significativa). Aquí se
lee siempre desde la cifra más significativa, así que la prueba no depende de la equivalencia
entre los dos sentidos de lectura. Esa equivalencia es estándar, pero la ficha del libro de
Allouche–Shallit no se ha leído, y por eso no se cita un número de teorema. Con m = b − 1:

(A) H10, primera parte: g_k(n) = RB⁺(S_k(n)) con k ≥ 1. Estados (s, z) ∈ Z_m × {0, 1}.
    Transición: δ((s, z), d) = ((s + d^k) mod m, z ∨ [d ≠ 0]).
    Salida: τ(s, 0) = 0; τ(s, 1) = s si s ≠ 0, y m si s = 0.
    Invariante, por inducción en la longitud: tras leer n, s ≡ S_k(n) (mod m) y z = [n ≠ 0].
    Como S_k(n) = 0 ⇔ n = 0 (k ≥ 1) y RB⁺(x) = 1 + (x − 1) mod m si x ≥ 1, τ da g_k(n).
    Un 0 a la izquierda no cambia el estado (0^k = 0). La construcción usa 2m estados, pero
    m − 1 de ellos, los (s, 0) con s ≠ 0, son inalcanzables: el autómata mínimo tiene m + 1 = b
    estados (verificador, minimización de Moore, b = 2..16). Como
    RB⁺(exp_k(n)) = RB⁺(S_k(n)) (docstring de scripts/simetrias/cifras.py), vale también para
    RB⁺∘exp_k.
(B) H14b: RB⁻. Estados {I} ∪ {0, …, m}.
    Transiciones: δ(I, 0) = I; δ(I, d) = d si d ≠ 0; δ(r, d) = r − d, y se suma m mientras sea
    negativo (es el bucle de rb_10_subtraction).
    Salida: τ(I) = 0 y τ(r) = r.
    Es el algoritmo del notebook con un estado inicial que absorbe los ceros a la izquierda:
    b + 1 estados.
    RB⁻∘exp_k: al leer la cifra d se aplican seguidas las transiciones de las cifras de d^k en
    base b (una cadena fija para cada d). Usa los mismos estados: b + 1 es una cota superior, y
    el mínimo suele ser b (2 estados con b = 3 y k = 2, 3).
(C) Producto de cifras, RB⁺∘P (apoya H18(c)). Estados {I, Z} ∪ Z_m.
    Transiciones: δ(I, 0) = I; δ(I, d) = d mod m; δ(r, 0) = Z; δ(r, d) = r·d mod m; δ(Z, ·) = Z.
    Salida: τ(I) = τ(Z) = 0; τ(r) = r si r ≠ 0, y m si r = 0.
    P(n) = 0 ⇔ n = 0 o n tiene un 0 después de la primera cifra; m + 2 estados.
(D) H10, segunda parte (matrices 2D): con n0 = 0 y w = h = b^e, M_e[i][j] = g_k(i·b^e + j).
    Como S_k es q-aditiva, M_e[i][j] = RB⁺(S_k(i) + S_k(j)) (con 0 si i = j = 0). No depende
    de e, así que M_e es la esquina superior izquierda de M_{e+1}. La calcula un autómata que lee
    los pares (cifra de i, cifra de j), rellenados a la misma longitud, con estado (s, z) y
    s += i_r^k + j_r^k. Los pares (0, 0) a la izquierda no cambian nada: es una sucesión
    2D b-automática (Salon). Lo mismo vale para RB⁻: para i ≥ 1, RB⁻(i·b^e + j) solo depende
    de RB⁻(i), de S(j) mod m y de [j ≠ 0], y para i = 0 vale RB⁻(j); en ambos casos no depende
    de e. El producto NO cumple esto: los ceros de relleno de j cambian P(n).
    Cada celda se calcula en O(número de cifras) = O(log n).

Comprobación exhaustiva: n < b^L en las bases 2..16, k ∈ {1, 2, 3}, frente a las funciones del
motor (rb_suma, rb_resta, exp_k, producto). También se comprueba que los ceros a la izquierda no
cambian la salida, y que M_e es la esquina de M_{e+1} con e = 1, 2. Sin aleatoriedad.
Salida: datos/p12_automatas_h10_h14b.csv
"""

from __future__ import annotations

import csv
from collections.abc import Callable
from pathlib import Path

from scripts.simetrias.cifras import digitos, exp_k, producto, rb_resta, rb_suma

RAIZ = Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "datos" / "p12_automatas_h10_h14b.csv"
BASES = range(2, 17)
KS = (1, 2, 3)
TOPE = 60_000  # n < b^L con b^L ≤ TOPE·b
INI, CERO = -1, -2  # estados especiales I (inicial) y Z (cero)

Delta = Callable[[int, int], int]


def dfa_h10(b: int, k: int) -> tuple[tuple[int, int], Callable, Callable]:
    m = b - 1
    pot = [pow(d, k, m) if m > 1 else 0 for d in range(b)]

    def delta(e: tuple[int, int], d: int) -> tuple[int, int]:
        return ((e[0] + pot[d]) % m, e[1] or int(d != 0))

    def tau(e: tuple[int, int]) -> int:
        return 0 if not e[1] else (e[0] if e[0] else m)

    return (0, 0), delta, tau


def dfa_rb_resta(b: int) -> tuple[int, Delta, Callable[[int], int]]:
    m = b - 1

    def delta(r: int, d: int) -> int:
        if r == INI:
            return INI if d == 0 else d
        r -= d
        while r < 0:
            r += m
        return r

    return INI, delta, lambda r: 0 if r == INI else r


def dfa_rb_resta_exp(b: int, k: int) -> tuple[int, Delta, Callable[[int], int]]:
    ini, d0, tau = dfa_rb_resta(b)
    cad = [digitos(d**k, b) for d in range(b)]

    def delta(r: int, d: int) -> int:
        for x in cad[d]:
            r = d0(r, x)
        return r

    return ini, delta, tau


def dfa_producto(b: int) -> tuple[int, Delta, Callable[[int], int]]:
    m = b - 1

    def delta(e: int, d: int) -> int:
        if e == INI:
            return INI if d == 0 else d % m
        return CERO if e == CERO or d == 0 else (e * d) % m

    return INI, delta, lambda e: 0 if e in (INI, CERO) else (e if e else m)


def correr(dfa: tuple, ds: list[int]) -> int:
    e, delta, tau = dfa
    for d in ds:
        e = delta(e, d)
    return tau(e)


def comprobar_1d(nombre: str, dfa: tuple, directa: Callable[[int], int], b: int) -> dict:
    L = 1
    while b ** (L + 1) <= TOPE * b:
        L += 1
    fallos = ceros = 0
    for n in range(b**L):
        ds = digitos(n, b)
        v = correr(dfa, ds)
        fallos += v != directa(n)
        ceros += v != correr(dfa, [0, 0] + ds)
    return {"funcion": nombre, "b": b, "L": L, "casos": b**L, "fallos": fallos,
            "fallos_ceros_izq": ceros}  # fmt: skip


def comprobar_2d(b: int, k: int) -> dict:
    """M_e[i][j] por pares de cifras frente a g_k(i·b^e + j), y M_e = esquina de M_{e+1}."""
    _, delta, tau = dfa_h10(b, k)
    fallos = esquina = 0
    for e in (1, 2):
        w = b**e
        for i in range(w):
            for j in range(w):
                di, dj = digitos(i, b), digitos(j, b)
                lon = max(len(di), len(dj))
                di, dj = [0] * (lon - len(di)) + di, [0] * (lon - len(dj)) + dj
                est = (0, 0)
                for x, y in zip(di, dj, strict=True):
                    est = delta(delta(est, x), y)
                v = tau(est)
                fallos += v != rb_suma(exp_k(i * w + j, k, b), b)
                esquina += v != rb_suma(exp_k(i * w * b + j, k, b), b)  # celda de M_{e+1}
    return {"funcion": f"H10-2D k={k}", "b": b, "L": 2, "casos": b**2 + b**4,
            "fallos": fallos, "fallos_ceros_izq": esquina}  # fmt: skip


def main() -> None:
    filas = []
    for b in BASES:
        for k in KS:

            def h10(n: int, k: int = k, b: int = b) -> int:
                return rb_suma(exp_k(n, k, b), b)

            def h14b_exp(n: int, k: int = k, b: int = b) -> int:
                return rb_resta(exp_k(n, k, b), b)

            filas.append(comprobar_1d(f"H10 RB+∘exp_{k}", dfa_h10(b, k), h10, b))
            filas.append(comprobar_1d(f"H14b RB-∘exp_{k}", dfa_rb_resta_exp(b, k), h14b_exp, b))
            filas.append(comprobar_2d(b, k))

        def h14b(n: int, b: int = b) -> int:
            return rb_resta(n, b)

        def prod(n: int, b: int = b) -> int:
            return rb_suma(producto(n, b), b)

        filas.append(comprobar_1d("H14b RB-", dfa_rb_resta(b), h14b, b))
        filas.append(comprobar_1d("C RB+∘P", dfa_producto(b), prod, b))
    with SALIDA.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)
    malas = [f for f in filas if f["fallos"] or f["fallos_ceros_izq"]]
    total = sum(int(f["casos"]) for f in filas)
    print(f"{len(filas)} comprobaciones, {total} casos; fallos: {malas or 'ninguno'}")


if __name__ == "__main__":
    main()
