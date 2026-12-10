"""Operaciones sobre cifras en base b (b >= 2).

Formulación
-----------
Sea ``n = Σ_{i=0}^{L-1} d_i · b^{L-1-i}`` con ``d_0 ≠ 0`` (salvo ``n = 0``, cuyas cifras son
``[0]``). Las cifras se devuelven con la más significativa primero, igual que ``str(n)`` en
base 10.

* Raíz digital por suma (``rb_suma``): se suman las cifras hasta que queda una sola cifra.
  Como ``b ≡ 1 (mod b-1)``, la suma de cifras conserva el resto módulo ``b-1`` y se cumple
  la forma cerrada ``rb_suma(0) = 0`` y ``rb_suma(n) = 1 + (n-1) mod (b-1)`` si ``n > 0``.
  Es el mismo convenio que ``rb_10_addition`` del notebook (resultado en 1..9 si n > 0).
* Raíz por resta (``rb_resta``): réplica del algoritmo ``rb_10_subtraction``: se parte de la
  primera cifra, se restan las siguientes y, tras cada resta, se suma ``b-1`` mientras el
  valor sea negativo. Resultado en ``0..b-1``. Forma cerrada (demostrada en
  ``rb_resta_cerrada``): ``b-1`` si ``n = (b-1)·b^m`` y ``(d_0 - Σ_{i>0} d_i) mod (b-1)`` en
  otro caso; por tanto ``rb_resta(n) ≡ 2·d_0 - n (mod b-1)``.
* ``exp_k(n, k, b)``: concatena las cifras en base b de cada ``d_i^k``.
* ``suma_potencias(n, k, b) = Σ d_i^k`` y ``producto(n, b) = Π d_i``.

Teorema usado en la vía vectorizada (``rb_suma_exp_k_vec``)
---------------------------------------------------------
``rb_suma(exp_k(n, k, b), b) = rb_suma(suma_potencias(n, k, b), b)``.
Demostración: ``exp_k`` es ``C = Σ_i B_i · b^{e_i}`` con ``B_i = d_i^k`` y ``e_i ≥ 0``; como
``b^{e} ≡ 1 (mod b-1)``, ``C ≡ Σ B_i = S (mod b-1)``. Además ``C = 0 ⇔ todos los B_i = 0 ⇔
S = 0`` (S es suma de términos no negativos). ``rb_suma(x)`` solo depende de ``x = 0`` y de
``x mod (b-1)``, luego ambos lados coinciden. Esto evita construir C, que tiene hasta
``L · ⌈k·log_b(b-1)⌉`` cifras.

Coste: las funciones escalares son O(L) (O(L²) en enteros enormes por la aritmética de
Python); las vectorizadas son O(N·L) con operaciones numpy sobre int64.
"""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike, NDArray

_INT64_MAX = int(np.iinfo(np.int64).max)


def _validar(n: int, b: int) -> None:
    if b < 2:
        raise ValueError(f"la base debe ser >= 2 (b = {b})")
    if n < 0:
        raise ValueError(f"n debe ser >= 0 (n = {n})")


def digitos(n: int, b: int) -> list[int]:
    """Cifras de ``n`` en base ``b``, la más significativa primero (``digitos(0, b) = [0]``)."""
    _validar(n, b)
    if n == 0:
        return [0]
    if b == 10:  # atajo exacto: str() de CPython es subcuadrático en enteros grandes
        return [int(c) for c in str(n)]
    ds: list[int] = []
    while n:
        n, d = divmod(n, b)
        ds.append(d)
    ds.reverse()
    return ds


def desde_digitos(ds: list[int], b: int) -> int:
    """Inversa de :func:`digitos` (esquema de Horner): ``Σ d_i · b^{L-1-i}``."""
    n = 0
    for d in ds:
        n = n * b + d
    return n


def rb_suma_iterativa(n: int, b: int) -> int:
    """Definición literal: sumar cifras hasta que quede una sola (referencia para tests)."""
    _validar(n, b)
    s = sum(digitos(n, b))
    while s >= b:
        s = sum(digitos(s, b))
    return s


def rb_suma(n: int, b: int) -> int:
    """Raíz digital en base ``b``: 0 si ``n = 0``; si no, ``1 + (n-1) mod (b-1)`` ∈ 1..b-1."""
    _validar(n, b)
    return 0 if n == 0 else 1 + (n - 1) % (b - 1)


def rb_resta(n: int, b: int) -> int:
    """Réplica exacta de ``rb_10_subtraction`` del notebook, generalizada a base ``b``.

    ``rb = d_0``; para cada cifra siguiente ``rb -= d`` y, mientras ``rb < 0``, ``rb += b-1``.
    En b = 10 suma 9, como el original. Resultado en ``0..b-1`` (0 y b-1 son la misma clase
    módulo b-1: el convenio no es canónico, ver ``rb_resta_cerrada``).
    """
    ds = digitos(n, b)
    rb = ds[0]
    for d in ds[1:]:
        rb -= d
        while rb < 0:
            rb += b - 1
    return rb


def rb_resta_cerrada(n: int, b: int) -> int:
    """Forma cerrada de :func:`rb_resta`.

    Demostración: tras cada paso el estado está en ``[0, b-1]`` (si ``rb < d``, una sola suma
    de ``b-1`` basta porque ``d ≤ b-1``). El estado solo vale ``b-1`` si ya valía ``b-1`` y la
    cifra es 0 (``rb-d+(b-1) ≤ b-2`` cuando ``rb < d``). Partiendo de ``d_0``, el resultado es
    ``b-1`` exactamente cuando ``d_0 = b-1`` y el resto de cifras son 0, es decir
    ``n = (b-1)·b^m``. En otro caso el valor está en ``[0, b-2]`` y es la clase de
    ``d_0 - Σ_{i>0} d_i`` módulo ``b-1``.
    """
    ds = digitos(n, b)
    if ds[0] == b - 1 and not any(ds[1:]):
        return b - 1
    return (ds[0] - sum(ds[1:])) % (b - 1)


def exp_k(n: int, k: int, b: int) -> int:
    """Concatena (en base ``b``) las cifras de cada ``d_i^k``. Entero exacto de Python.

    En b = 10 equivale a ``int("".join(str(d**k) for d in str(n)))`` del notebook.
    """
    if k < 0:
        raise ValueError(f"k debe ser >= 0 (k = {k})")
    z = 0
    for d in digitos(n, b):
        p = d**k
        z = z * b ** len(digitos(p, b)) + p
    return z


def producto(n: int, b: int) -> int:
    """Producto de las cifras de ``n`` en base ``b`` (``producto(0, b) = 0``)."""
    z = 1
    for d in digitos(n, b):
        z *= d
    return z


def suma_potencias(n: int, k: int, b: int) -> int:
    """``Σ d_i^k`` sobre las cifras de ``n`` en base ``b``."""
    if k < 0:
        raise ValueError(f"k debe ser >= 0 (k = {k})")
    return sum(d**k for d in digitos(n, b))


# ---------------------------------------------------------------------------
# Versiones vectorizadas (numpy int64). Mismo resultado que las escalares en su dominio.
# ---------------------------------------------------------------------------


def _como_int64(ns: ArrayLike, b: int) -> NDArray[np.int64]:
    if b < 2:
        raise ValueError(f"la base debe ser >= 2 (b = {b})")
    arr = np.asarray(ns, dtype=np.int64)
    if arr.size and int(arr.min()) < 0:
        raise ValueError("todos los n deben ser >= 0")
    return arr


def digitos_vec(ns: ArrayLike, b: int) -> tuple[NDArray[np.int64], NDArray[np.bool_]]:
    """Cifras de un array de enteros, alineadas por la MENOS significativa.

    Devuelve ``(D, V)`` de forma ``(L,) + ns.shape``: ``D[p]`` es la cifra de peso ``b^p`` y
    ``V[p]`` indica si esa posición existe (``p == 0`` o ``n ≥ b^p``). ``L`` es el número de
    cifras del mayor ``n``. Las posiciones no válidas valen 0 en ``D``.
    """
    arr = _como_int64(ns, b)
    max_n = int(arr.max()) if arr.size else 0
    num = len(digitos(max_n, b))
    resto = arr.copy()
    filas: list[NDArray[np.int64]] = []
    validas: list[NDArray[np.bool_]] = []
    potencia = 1
    for p in range(num):
        filas.append(resto % b)
        validas.append(arr >= potencia if p else np.ones(arr.shape, dtype=np.bool_))
        resto //= b
        potencia *= b
    return np.stack(filas), np.stack(validas)


def rb_suma_vec(xs: ArrayLike, b: int) -> NDArray[np.int64]:
    """``rb_suma`` elemento a elemento (forma cerrada, int64)."""
    arr = _como_int64(xs, b)
    return np.where(arr == 0, 0, 1 + (arr - 1) % (b - 1)).astype(np.int64)


def suma_potencias_vec(ns: ArrayLike, k: int, b: int) -> NDArray[np.int64]:
    """``Σ d_i^k`` elemento a elemento. Lanza OverflowError si puede desbordar int64."""
    if k < 0:
        raise ValueError(f"k debe ser >= 0 (k = {k})")
    d, v = digitos_vec(ns, b)
    if d.shape[0] * (b - 1) ** k > _INT64_MAX:
        raise OverflowError("Σ d^k podría desbordar int64; usa la versión escalar exacta")
    return np.where(v, d**k, 0).sum(axis=0).astype(np.int64)


def producto_vec(ns: ArrayLike, b: int) -> NDArray[np.int64]:
    """``Π d_i`` elemento a elemento. Lanza OverflowError si puede desbordar int64."""
    d, v = digitos_vec(ns, b)
    if (b - 1) ** d.shape[0] > _INT64_MAX:
        raise OverflowError("Π d podría desbordar int64; usa la versión escalar exacta")
    return np.where(v, d, 1).prod(axis=0).astype(np.int64)


def rb_suma_exp_k_vec(ns: ArrayLike, k: int, b: int) -> NDArray[np.int64]:
    """``rb_suma(exp_k(n, k, b), b)`` sin construir el número concatenado.

    Usa el teorema del docstring del módulo: ``rb_suma(exp_k(n)) = rb_suma(Σ d_i^k)``.
    """
    return rb_suma_vec(suma_potencias_vec(ns, k, b), b)


def rb_suma_exp_k_mod_vec(ns: ArrayLike, k: int, b: int) -> NDArray[np.int64]:
    """``rb_suma(exp_k(n, k, b), b)`` exacto para CUALQUIER k (sin desbordar int64).

    Formulación: con ``m = b-1`` y ``t_k[d] = d^k mod m`` (tabla de ``b`` enteros calculada con
    ``pow(d, k, m)`` de Python, exacto), ``Σ d_i^k ≡ Σ t_k[d_i] (mod m)``. Como ``rb_suma(x)``
    solo depende de ``x mod m`` y de si ``x = 0`` (y ``Σ d_i^k = 0 ⇔ n = 0`` cuando ``k ≥ 1``),

        ``rb_suma(exp_k(n)) = 0`` si la suma real es 0; si no, ``1 + (Σ t_k[d_i] - 1) mod m``.

    Para ``k = 0`` la suma real es el número de cifras (``0^0 = 1``), nunca 0.
    Coste O(N·L) con enteros pequeños: la suma de ``t_k`` es ``< L·m``.
    """
    if k < 0:
        raise ValueError(f"k debe ser >= 0 (k = {k})")
    d, v = digitos_vec(ns, b)
    m = b - 1
    tabla = np.array([pow(c, k, m) for c in range(b)], dtype=np.int64)  # b = 2: m = 1, todo 0
    # Real = 0 solo si todas las potencias reales son 0: k ≥ 1 y todas las cifras válidas 0.
    nula = np.all(~v | (d == 0), axis=0) if k >= 1 else np.zeros(d.shape[1:], dtype=np.bool_)
    s = np.where(v, tabla[d], 0).sum(axis=0)
    return np.where(nula, 0, 1 + (s - 1) % m).astype(np.int64)
