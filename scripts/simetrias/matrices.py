"""Matrices y supermatrices de una sucesión reducida por una raíz digital.

Formulación
-----------
Dada una sucesión ``f: ℕ → ℕ`` y una reducción ``rb: ℕ → {0..b-1}``:

* ``matriz``: ``M ∈ ℤ^{h×w}``, ``M[i, j] = rb(f(n0 + i·w + j))`` (equivale a ``gen_matrix``).
* ``supermatriz``: ``S ∈ ℤ^{mh×mw×h×w}``,
  ``S[p, q, i, j] = rb(f(n0 + (p·mw + q)·offset + i·w + j))`` (equivale a
  ``build_supermatrix(mw, mh, gen_matrix_list(..., count=mw·mh, offset))``).
* ``reducir``: ``rb(Σ_{i,j} rb(M[i, j]))`` (equivale a ``reduce_matrix``).

Dos vías:

* exacta (``matriz``, ``supermatriz``): ``f`` y ``rb`` son funciones escalares sobre ``int`` de
  Python, sin límite de tamaño. Se evalúa una sola vez cada ``n`` distinto (``np.unique``), lo
  que ahorra trabajo cuando ``offset < w·h`` y los bloques se solapan.
* vectorizada (``matriz_vectorizada``, ``supermatriz_vectorizada``): ``g`` recibe el array de
  índices ``n`` (int64) y devuelve el array reducido; p. ej. ``rb_suma_exp_k_vec``.

Coste: O(mh·mw·h·w) evaluaciones; memoria O(mh·mw·h·w) int64.
"""

from __future__ import annotations

from collections.abc import Callable

import numpy as np
from numpy.typing import ArrayLike, NDArray

FuncionEntera = Callable[[int], int]
FuncionVector = Callable[[NDArray[np.int64]], NDArray[np.int64]]


def _desplazamientos_matriz(w: int, h: int) -> NDArray[np.int64]:
    if w < 1 or h < 1:
        raise ValueError(f"w y h deben ser >= 1 (w = {w}, h = {h})")
    return np.arange(h * w, dtype=np.int64).reshape(h, w)


def _desplazamientos_super(w: int, h: int, mw: int, mh: int, offset: int) -> NDArray[np.int64]:
    if mw < 1 or mh < 1:
        raise ValueError(f"mw y mh deben ser >= 1 (mw = {mw}, mh = {mh})")
    local = _desplazamientos_matriz(w, h)  # (h, w)
    bloque = np.arange(mh * mw, dtype=np.int64).reshape(mh, mw) * offset  # (mh, mw)
    # Difusión (broadcasting): (mh, mw, 1, 1) + (1, 1, h, w) → (mh, mw, h, w), sin bucles.
    return bloque[:, :, None, None] + local[None, None, :, :]


def _evaluar(
    f: FuncionEntera, rb: FuncionEntera, n0: int, rel: NDArray[np.int64]
) -> NDArray[np.int64]:
    """Evalúa ``rb(f(n0 + r))`` para cada r de ``rel`` con aritmética entera exacta."""
    unicos, inversa = np.unique(rel, return_inverse=True)
    if n0 + int(unicos[0]) < 0:
        raise ValueError("todos los n = n0 + desplazamiento deben ser >= 0")
    valores = np.fromiter((rb(f(n0 + int(r))) for r in unicos), dtype=np.int64, count=unicos.size)
    return valores[inversa.reshape(rel.shape)]


def matriz(f: FuncionEntera, rb: FuncionEntera, n0: int, w: int, h: int) -> NDArray[np.int64]:
    """Matriz ``(h, w)`` con ``M[i, j] = rb(f(n0 + i·w + j))`` (vía exacta)."""
    return _evaluar(f, rb, n0, _desplazamientos_matriz(w, h))


def supermatriz(
    f: FuncionEntera,
    rb: FuncionEntera,
    n0: int,
    w: int,
    h: int,
    mw: int,
    mh: int,
    offset: int,
) -> NDArray[np.int64]:
    """Supermatriz ``(mh, mw, h, w)``; el bloque ``(p, q)`` empieza en ``n0 + (p·mw+q)·offset``."""
    return _evaluar(f, rb, n0, _desplazamientos_super(w, h, mw, mh, offset))


def matriz_vectorizada(g: FuncionVector, n0: int, w: int, h: int) -> NDArray[np.int64]:
    """Como :func:`matriz`, con ``g = rb∘f`` vectorizada sobre un array int64 de índices."""
    ns = n0 + _desplazamientos_matriz(w, h)
    return np.asarray(g(ns), dtype=np.int64)


def supermatriz_vectorizada(
    g: FuncionVector, n0: int, w: int, h: int, mw: int, mh: int, offset: int
) -> NDArray[np.int64]:
    """Como :func:`supermatriz`, con ``g = rb∘f`` vectorizada."""
    ns = n0 + _desplazamientos_super(w, h, mw, mh, offset)
    return np.asarray(g(ns), dtype=np.int64)


def ensamblar(s: ArrayLike) -> NDArray[np.int64]:
    """Convierte una supermatriz ``(mh, mw, h, w)`` en la imagen ``(mh·h, mw·w)``.

    ``R[p·h + i, q·w + j] = S[p, q, i, j]``: se reordenan los ejes a ``(mh, h, mw, w)`` y se
    aplanan. ``transpose`` solo cambia los *strides*; ``reshape`` hace la única copia.
    """
    arr = np.asarray(s, dtype=np.int64)
    if arr.ndim != 4:
        raise ValueError(f"se esperaba un array 4D, no {arr.ndim}D")
    mh, mw, h, w = arr.shape
    return arr.transpose(0, 2, 1, 3).reshape(mh * h, mw * w)


def reducir(m: ArrayLike, rb: FuncionEntera) -> int:
    """``rb(Σ rb(M[i, j]))``, igual que ``reduce_matrix`` del notebook (enteros exactos)."""
    arr = np.asarray(m)
    total = sum(rb(int(x)) for x in arr.flat)
    return rb(total)
