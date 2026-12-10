"""Tests de ``scripts.simetrias.tensores`` y de ``rb_suma_exp_k_mod_vec``.

1. Tres vías (exacta, por índices y por ejes) dan el mismo tensor.
2. El tensor aplanado es la matriz o la supermatriz del motor (L = 2 y L = 4).
3. La acción de B_L reproduce D4 en los aplanados y cumple las leyes de grupo.
4. Casos conocidos: costuras de los ceros a la izquierda en el producto.
"""

from __future__ import annotations

import itertools
from functools import partial

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from scripts.simetrias import (
    discrepancias,
    ensamblar,
    exp_k,
    indices_tensor,
    matriz,
    producto,
    producto_vec,
    rb_suma,
    rb_suma_exp_k_mod_vec,
    rb_suma_exp_k_vec,
    rb_suma_vec,
    reflexion_horizontal,
    reflexion_vertical,
    rotacion_90,
    rotacion_180,
    supermatriz,
    tensor,
    tensor_rb_exp_k,
    tensor_rb_producto,
    tensor_vectorizado,
    transformar_tensor,
    transpuesta,
)


def _exp(b: int, k: int):
    return partial(exp_k, k=k, b=b), partial(rb_suma, b=b)


def _prod(b: int):
    return partial(producto, b=b), partial(rb_suma, b=b)


# ---------------------------------------------------------------------------
# rb_suma_exp_k_mod_vec: exacta para cualquier k
# ---------------------------------------------------------------------------


@settings(max_examples=60)
@given(
    ns=st.lists(st.integers(0, 10**12), min_size=1, max_size=30),
    k=st.integers(0, 120),
    b=st.integers(2, 36),
)
def test_mod_vec_igual_a_escalar(ns: list[int], k: int, b: int) -> None:
    arr = np.array(ns, dtype=np.int64)
    esperado = [rb_suma(exp_k(n, k, b), b) for n in ns]
    assert rb_suma_exp_k_mod_vec(arr, k, b).tolist() == esperado


@settings(max_examples=40)
@given(ns=st.lists(st.integers(0, 10**9), min_size=1, max_size=30), k=st.integers(0, 6))
def test_mod_vec_igual_a_vec(ns: list[int], k: int) -> None:
    arr = np.array(ns, dtype=np.int64)
    for b in (3, 10, 16, 36):
        assert np.array_equal(rb_suma_exp_k_mod_vec(arr, k, b), rb_suma_exp_k_vec(arr, k, b))


# ---------------------------------------------------------------------------
# 1. Las tres vías coinciden
# ---------------------------------------------------------------------------


def test_indices_tensor_es_notacion_posicional() -> None:
    n = indices_tensor(7, 3)
    assert n.shape == (7, 7, 7)
    for d in itertools.product(range(7), repeat=3):
        assert n[d] == d[0] * 49 + d[1] * 7 + d[2]


@settings(max_examples=30, deadline=None)
@given(b=st.integers(2, 7), L=st.integers(1, 4), k=st.integers(0, 6))
def test_tres_vias_exp_k(b: int, L: int, k: int) -> None:
    exacto = tensor(*_exp(b, k), b, L)
    assert exacto.shape == (b,) * L
    por_indices = tensor_vectorizado(lambda ns: rb_suma_exp_k_mod_vec(ns, k, b), b, L)
    assert np.array_equal(exacto, por_indices)
    assert np.array_equal(exacto, tensor_rb_exp_k(k, b, L))


@settings(max_examples=30, deadline=None)
@given(b=st.integers(2, 9), L=st.integers(1, 4))
def test_tres_vias_producto(b: int, L: int) -> None:
    exacto = tensor(*_prod(b), b, L)
    por_indices = tensor_vectorizado(lambda ns: rb_suma_vec(producto_vec(ns, b), b), b, L)
    assert np.array_equal(exacto, por_indices)
    assert np.array_equal(exacto, tensor_rb_producto(b, L))


def test_costuras_ceros_a_la_izquierda() -> None:
    """producto(0c) = c y no 0; la cifra 0 interior sí anula."""
    t = tensor_rb_producto(10, 3)
    assert t[0, 0, 0] == 0  # producto(0) = 0
    assert t[0, 0, 7] == 7  # n = 7
    assert t[0, 3, 4] == rb_suma(12, 10) == 3  # n = 34
    assert t[3, 0, 4] == 0  # n = 304: cero interior
    assert t[0, 5, 0] == 0  # n = 50: cero final
    # Sin la corrección se obtendría 0 en toda la fila 0: el test lo detectaría.
    assert np.count_nonzero(t[0, 0, 1:]) == 9


# ---------------------------------------------------------------------------
# 2. Aplanados: matriz (L = 2, L = 4) y supermatriz (L = 4)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("b", [3, 5, 7])
@pytest.mark.parametrize("k", [1, 2, 3])
def test_aplanados(b: int, k: int) -> None:
    f, rb = _exp(b, k)
    t2 = tensor(f, rb, b, 2)
    assert np.array_equal(t2, matriz(f, rb, 0, b, b))
    t4 = tensor_rb_exp_k(k, b, 4)
    assert np.array_equal(t4.reshape(b * b, b * b), matriz(f, rb, 0, b * b, b * b))
    s = supermatriz(f, rb, 0, b, b, b, b, b * b)  # (mh, mw, h, w) = (d1, d2, d3, d4)
    assert np.array_equal(s, t4)
    # La imagen de la supermatriz intercala ejes: filas (d1, d3) y columnas (d2, d4).
    assert np.array_equal(ensamblar(s), t4.transpose(0, 2, 1, 3).reshape(b * b, b * b))


def test_aplanado_producto() -> None:
    f, rb = _prod(10)
    assert np.array_equal(tensor_rb_producto(10, 2), matriz(f, rb, 0, 10, 10))
    assert np.array_equal(tensor_rb_producto(10, 4).reshape(100, 100), matriz(f, rb, 0, 100, 100))


# ---------------------------------------------------------------------------
# 3. Acción de B_L
# ---------------------------------------------------------------------------

tensores = st.tuples(st.integers(2, 5), st.integers(1, 4), st.integers(0, 2**32)).map(
    lambda t: np.random.default_rng(t[2]).integers(0, 9, size=(t[0],) * t[1])
)


@given(t=tensores, datos=st.data())
def test_leyes_de_grupo(t: np.ndarray, datos: st.DataObject) -> None:
    L = t.ndim
    sigma = datos.draw(st.permutations(list(range(L))))
    a = datos.draw(st.sets(st.integers(0, L - 1)))
    u = transformar_tensor(t, sigma, a)
    # Inversa: deshacer el complemento (involución) y luego la permutación inversa.
    inversa = list(np.argsort(sigma))
    assert np.array_equal(transformar_tensor(transformar_tensor(u, None, a), inversa), t)
    assert np.array_equal(transformar_tensor(transformar_tensor(t, None, a), None, a), t)
    assert discrepancias(t, transformar_tensor(t)) == 0
    # La acción conserva el multiconjunto de valores (es una permutación de celdas).
    assert np.array_equal(np.sort(u, axis=None), np.sort(t, axis=None))


@given(t=tensores.filter(lambda x: x.ndim == 2))
def test_d4_en_l2(t: np.ndarray) -> None:
    assert np.array_equal(transformar_tensor(t, (1, 0)), transpuesta(t))
    assert np.array_equal(transformar_tensor(t, None, (0,)), reflexion_horizontal(t))
    assert np.array_equal(transformar_tensor(t, None, (1,)), reflexion_vertical(t))
    assert np.array_equal(transformar_tensor(t, None, (0, 1)), rotacion_180(t))
    # rot90 antihoraria: U[i][j] = T[j][N-1-i] = transponer y luego invertir el eje 0.
    assert np.array_equal(transformar_tensor(t, (1, 0), (0,)), rotacion_90(t))


@given(t=tensores.filter(lambda x: x.ndim == 4))
def test_d4_en_el_aplanado_l4(t: np.ndarray) -> None:
    """Sobre la matriz b²×b² (filas d1d2, columnas d3d4), D4 actúa como elementos de B_4."""
    b = t.shape[0]
    m = t.reshape(b * b, b * b)
    assert np.array_equal(transformar_tensor(t, (2, 3, 0, 1)).reshape(m.shape), transpuesta(m))
    assert np.array_equal(
        transformar_tensor(t, None, (0, 1)).reshape(m.shape), reflexion_horizontal(m)
    )


def test_entradas_invalidas() -> None:
    with pytest.raises(ValueError):
        indices_tensor(1, 2)
    with pytest.raises(ValueError):
        indices_tensor(3, 0)
    with pytest.raises(OverflowError):
        indices_tensor(10, 19)
    with pytest.raises(ValueError):
        transformar_tensor(np.zeros((2, 2)), None, (2,))
    with pytest.raises(ValueError):
        discrepancias(np.zeros((2, 2)), np.zeros((2, 3)))
    with pytest.raises(ValueError):
        rb_suma_exp_k_mod_vec([1], -1, 10)
