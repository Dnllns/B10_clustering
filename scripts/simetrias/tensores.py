"""Tensores de cifras: una matriz de cifras es el aplanado 2D de un tensor con un eje por cifra.

Formulación
-----------
Para una base ``b`` y ``L`` cifras, ``T ∈ {0..b-1}^{b×…×b}`` (``L`` ejes) con

    ``T[d_1, …, d_L] = rb(f(n))``,  ``n = Σ_{i=1}^{L} d_i · b^{L-i}``

(``d_1`` es la cifra MÁS significativa). Clave de la vectorización: el orden C de numpy
(último eje el más rápido) es exactamente la notación posicional, así que
``np.arange(b**L).reshape((b,)*L)`` ES el tensor de los ``n`` sin calcular ninguna cifra:
``T`` es ``rb∘f`` aplicado a ese array. Por la misma razón, ``T.reshape(b^r, b^(L-r))`` es la
matriz de ``n0 = 0`` y ``w = b^(L-r)``, y una supermatriz con bloques ``b^e × b^e``,
``mw = mh = b`` y ``offset = b^(2e)`` es ``T`` agrupando ejes (ver tests).

Tres vías de construcción (deben coincidir; se contrastan en los tests):

* ``tensor`` (exacta): ``f`` y ``rb`` escalares sobre ``int``; O(b^L) llamadas Python.
* ``tensor_vectorizado``: ``g = rb∘f`` vectorizada sobre el array de índices ``n``.
* "por ejes" (``tensor_rb_exp_k``, ``tensor_rb_producto``): no usa ``n``; combina por difusión
  (broadcasting) una tabla 1D por eje. Es una vía independiente de las cifras de ``n``.

Ceros a la izquierda ("costuras")
---------------------------------
En el tensor todas las posiciones tienen ``L`` cifras, pero ``n`` NO tiene ceros a la
izquierda. Para ``Σ d^k`` con ``k ≥ 1`` da igual (``0^k = 0``), pero para el producto no:
``producto(0c) = c``, no ``0·c``. La vía por ejes multiplica solo las cifras a partir de la
primera no nula (y siempre la última, porque ``producto(0) = 0``).

Grupo hiperoctaédrico B_L
-------------------------
``transformar_tensor(T, σ, A)`` = permutar los ejes según ``σ`` (``np.transpose``) y después
complementar (``d → b-1-d``, es decir, invertir) los ejes ``A`` del resultado. Las 2^L·L!
combinaciones forman B_L; las ocho de D4 sobre un aplanado son casos particulares.
Todo son vistas de numpy (solo cambian los *strides*): no se copia el tensor.
"""

from __future__ import annotations

from collections.abc import Callable, Iterable, Sequence

import numpy as np
from numpy.typing import ArrayLike, NDArray

from scripts.simetrias.cifras import rb_suma_vec

FuncionEntera = Callable[[int], int]
FuncionVector = Callable[[NDArray[np.int64]], NDArray[np.int64]]
_INT64_MAX = int(np.iinfo(np.int64).max)


def _validar(b: int, L: int) -> None:
    if b < 2:
        raise ValueError(f"la base debe ser >= 2 (b = {b})")
    if L < 1:
        raise ValueError(f"L debe ser >= 1 (L = {L})")
    if b**L > _INT64_MAX:
        raise OverflowError(f"b^L = {b}^{L} no cabe en int64")


def indices_tensor(b: int, L: int) -> NDArray[np.int64]:
    """Tensor ``(b,)*L`` con ``N[d_1..d_L] = Σ d_i·b^(L-i)`` (orden C = notación posicional)."""
    _validar(b, L)
    return np.arange(b**L, dtype=np.int64).reshape((b,) * L)


def tensor(f: FuncionEntera, rb: FuncionEntera, b: int, L: int) -> NDArray[np.int64]:
    """Tensor ``(b,)*L`` con ``T[d_1..d_L] = rb(f(n))`` (vía exacta, enteros de Python)."""
    ns = indices_tensor(b, L)
    valores = np.fromiter((rb(f(int(n))) for n in ns.flat), dtype=np.int64, count=ns.size)
    return valores.reshape(ns.shape)


def tensor_vectorizado(g: FuncionVector, b: int, L: int) -> NDArray[np.int64]:
    """Como :func:`tensor`, con ``g = rb∘f`` vectorizada sobre el array int64 de los ``n``."""
    return np.asarray(g(indices_tensor(b, L)), dtype=np.int64)


def _ejes(b: int, L: int) -> list[NDArray[np.int64]]:
    """``L`` vistas de ``arange(b)``, la ``i``-ésima con forma ``(1,…,b,…,1)`` (b en el eje i)."""
    d = np.arange(b, dtype=np.int64)
    return [d.reshape((1,) * i + (b,) + (1,) * (L - 1 - i)) for i in range(L)]


def tensor_rb_exp_k(k: int, b: int, L: int) -> NDArray[np.int64]:
    """``rb_suma(exp_k(n))`` por ejes: ``R(Σ_i t_k[d_i])`` con ``t_k[d] = d^k mod (b-1)``.

    Difusión: la suma de ``L`` arrays de formas ``(b,1,…)``, ``(1,b,1,…)``… da el tensor
    completo sin bucles por celda. ``Σ d_i^k = 0`` solo en el origen (``k ≥ 1``); con
    ``k = 0`` la suma real es el número de cifras de ``n``, que nunca es 0.
    """
    _validar(b, L)
    if k < 0:
        raise ValueError(f"k debe ser >= 0 (k = {k})")
    m = b - 1
    tabla = np.array([pow(c, k, m) for c in range(b)], dtype=np.int64)
    ejes = _ejes(b, L)
    s = np.zeros((1,) * L, dtype=np.int64)
    iniciado = np.zeros((1,) * L, dtype=np.bool_)
    for i, d in enumerate(ejes):
        # Con k = 0 el cero a la izquierda NO aporta 0^0 = 1: solo cuentan cifras reales.
        iniciado = iniciado | (d != 0) | (i == L - 1)
        s = s + (np.where(iniciado, tabla[d], 0) if k == 0 else tabla[d])
    nula = np.zeros(s.shape, dtype=np.bool_)
    if k >= 1:
        nula = np.all(np.broadcast_arrays(*[d == 0 for d in ejes]), axis=0)
    return np.where(nula, 0, 1 + (s - 1) % m).astype(np.int64)


def tensor_rb_producto(b: int, L: int) -> NDArray[np.int64]:
    """``rb_suma(producto(n))`` por ejes, respetando los ceros a la izquierda.

    ``P(d_1..d_L) = Π_i (d_i si i ≥ i₀ si no 1)``, con ``i₀`` la primera cifra no nula (o
    ``L`` si todas son 0, porque ``producto(0) = 0``). Así ``P(0,c) = c`` y no ``0·c``.
    """
    _validar(b, L)
    if (b - 1) ** L > _INT64_MAX:
        raise OverflowError("Π d podría desbordar int64")
    p = np.ones((1,) * L, dtype=np.int64)
    iniciado = np.zeros((1,) * L, dtype=np.bool_)
    for i, d in enumerate(_ejes(b, L)):
        iniciado = iniciado | (d != 0) | (i == L - 1)
        p = p * np.where(iniciado, d, 1)
    return rb_suma_vec(p, b)


def transformar_tensor(
    t: ArrayLike, permutacion: Sequence[int] | None = None, complementar: Iterable[int] = ()
) -> NDArray[np.int64]:
    """Acción de B_L: ``U = flip_A(transpose(T, σ))`` (vista sin copia).

    ``transpose``: ``U[i_0..i_{L-1}] = T[j]`` con ``j_{σ[a]} = i_a``. Después, para cada eje
    ``a ∈ A`` del resultado se sustituye ``i_a`` por ``b-1-i_a`` (complemento de la cifra).
    Ejemplos en L = 2: ``σ = (1, 0)`` es la transpuesta; ``A = {0}`` la reflexión horizontal;
    ``A = {1}`` la vertical; ``A = {0, 1}`` la rotación de 180°.
    """
    arr = np.asarray(t)
    u = arr if permutacion is None else np.transpose(arr, tuple(permutacion))
    eje = tuple(sorted(set(complementar)))
    if any(a < 0 or a >= arr.ndim for a in eje):
        raise ValueError(f"ejes fuera de rango para un tensor {arr.ndim}D: {eje}")
    return np.flip(u, axis=eje) if eje else u


def discrepancias(t: ArrayLike, u: ArrayLike) -> int:
    """Número de celdas en que ``T`` y ``U`` difieren (exige la misma forma)."""
    a, c = np.asarray(t), np.asarray(u)
    if a.shape != c.shape:
        raise ValueError(f"formas distintas: {a.shape} y {c.shape}")
    return int(np.count_nonzero(a != c))
