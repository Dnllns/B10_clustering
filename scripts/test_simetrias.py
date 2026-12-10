"""Tests del motor ``scripts.simetrias``.

1. Dorados: se extraen del notebook (solo las definiciones de funciones de las celdas clave)
   y se comparan con el motor en base 10.
2. Propiedades con hypothesis.
3. Casos conocidos.
"""

from __future__ import annotations

import ast
import json
import operator
from functools import partial, reduce
from pathlib import Path
from typing import Any

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from scripts.simetrias import (
    TRANSFORMACIONES,
    coincidencia,
    desde_digitos,
    digitos,
    digitos_vec,
    ensamblar,
    exp_k,
    identidad,
    informe_simetrias,
    matriz,
    matriz_vectorizada,
    producto,
    producto_vec,
    rb_resta,
    rb_resta_cerrada,
    rb_suma,
    rb_suma_exp_k_vec,
    rb_suma_iterativa,
    rb_suma_vec,
    reducir,
    reflexion_horizontal,
    reflexion_vertical,
    rotacion_90,
    rotacion_180,
    rotacion_270,
    suma_potencias,
    suma_potencias_vec,
    supermatriz,
    supermatriz_vectorizada,
    transpuesta,
)

NOTEBOOK = Path(__file__).resolve().parent.parent / "B10_clustering.ipynb"
CELDAS = (5, 9, 12, 16, 23, 30, 59, 66, 73, 120)
SEMILLA = 20261210


# ---------------------------------------------------------------------------
# 1. Tests dorados frente al notebook
# ---------------------------------------------------------------------------


@pytest.fixture(scope="module")
def nb() -> dict[str, Any]:
    """Namespace aislado con SOLO las funciones definidas en las celdas clave."""
    if not NOTEBOOK.exists():
        pytest.skip("no está B10_clustering.ipynb")
    celdas = json.loads(NOTEBOOK.read_text(encoding="utf-8"))["cells"]
    ns: dict[str, Any] = {"reduce": reduce, "operator": operator}  # importes de la celda 21
    for i in CELDAS:
        arbol = ast.parse("".join(celdas[i]["source"]))
        defs: list[ast.stmt] = [n for n in arbol.body if isinstance(n, ast.FunctionDef)]
        assert defs, f"la celda {i} no define funciones"
        exec(compile(ast.Module(body=defs, type_ignores=[]), f"<celda {i}>", "exec"), ns)
    return ns


def _muestra_n() -> list[int]:
    rng = np.random.default_rng(SEMILLA)
    grandes = [int(x) for x in rng.integers(10**5, 10**15, size=500)]
    return list(range(0, 5000)) + grandes + [10**40 + 12345, 9 * 10**30]


def test_dorado_rb(nb: dict[str, Any]) -> None:
    for n in _muestra_n():
        assert rb_suma(n, 10) == nb["rb_10_addition"](n), n
        assert rb_resta(n, 10) == nb["rb_10_subtraction"](n), n
        assert rb_suma(n, 10) == nb["RB_10"](n, "+")
        assert rb_resta(n, 10) == nb["RB_10"](n, "-")


def test_dorado_sucesiones(nb: dict[str, Any]) -> None:
    for n in _muestra_n():
        assert producto(n, 10) == nb["producto"](n), n
        for k in (0, 1, 2, 3, 4, 7):
            assert exp_k(n, k, 10) == nb["exp_k"](n, [k]), (n, k)


@pytest.mark.parametrize(
    ("n0", "w", "h"), [(0, 10, 10), (0, 100, 100), (137, 7, 13), (10**6, 31, 5)]
)
@pytest.mark.parametrize("metodo", ["+", "-"])
@pytest.mark.parametrize("k", [None, 1, 2, 3, 4])
def test_dorado_matriz(nb: dict[str, Any], n0: int, w: int, h: int, metodo: str, k: int | None):
    rb = partial(rb_suma, b=10) if metodo == "+" else partial(rb_resta, b=10)
    if k is None:
        ref = nb["gen_matrix"](nb["producto"], metodo, n0, w, h)
        m = matriz(partial(producto, b=10), rb, n0, w, h)
    else:
        ref = nb["gen_matrix"](nb["exp_k"], metodo, n0, w, h, [k])
        m = matriz(partial(exp_k, k=k, b=10), rb, n0, w, h)
    assert m.shape == (h, w)
    np.testing.assert_array_equal(m, np.array(ref))
    if metodo == "+" and k is not None:
        mv = matriz_vectorizada(partial(rb_suma_exp_k_vec, k=k, b=10), n0, w, h)
        np.testing.assert_array_equal(mv, m)


@pytest.mark.parametrize(
    ("n0", "w", "h", "mw", "mh", "offset"),
    [(0, 10, 10, 10, 10, 100), (5, 4, 3, 3, 2, 7), (0, 6, 6, 4, 5, 50), (20, 5, 5, 2, 2, 0)],
)
@pytest.mark.parametrize("metodo", ["+", "-"])
def test_dorado_supermatriz(
    nb: dict[str, Any], n0: int, w: int, h: int, mw: int, mh: int, offset: int, metodo: str
) -> None:
    lista = nb["gen_matrix_list"](nb["exp_k"], metodo, n0, w, h, mw * mh, offset, [2])
    ref = np.array(nb["build_supermatrix"](mw, mh, lista))
    rb = partial(rb_suma, b=10) if metodo == "+" else partial(rb_resta, b=10)
    s = supermatriz(partial(exp_k, k=2, b=10), rb, n0, w, h, mw, mh, offset)
    assert s.shape == (mh, mw, h, w)
    np.testing.assert_array_equal(s, ref)
    if metodo == "+":
        sv = supermatriz_vectorizada(
            partial(rb_suma_exp_k_vec, k=2, b=10), n0, w, h, mw, mh, offset
        )
        np.testing.assert_array_equal(sv, s)


@pytest.mark.parametrize("metodo", ["+", "-"])
def test_dorado_reducir(nb: dict[str, Any], metodo: str) -> None:
    rng = np.random.default_rng(SEMILLA)
    rb = partial(rb_suma, b=10) if metodo == "+" else partial(rb_resta, b=10)
    for _ in range(50):
        m = rng.integers(0, 10**6, size=(int(rng.integers(1, 8)), int(rng.integers(1, 8))))
        assert reducir(m, rb) == nb["reduce_matrix"](m.tolist(), metodo)


# ---------------------------------------------------------------------------
# 2. Propiedades
# ---------------------------------------------------------------------------

bases = st.integers(min_value=2, max_value=36)
naturales = st.integers(min_value=0, max_value=10**30)


@given(n=st.integers(min_value=1, max_value=10**30), b=bases)
def test_rb_suma_congruencia(n: int, b: int) -> None:
    r = rb_suma(n, b)
    assert 1 <= r <= b - 1
    assert (r - n) % (b - 1) == 0


@given(n=naturales, b=bases)
def test_rb_suma_forma_cerrada_igual_a_iterativa(n: int, b: int) -> None:
    assert rb_suma(n, b) == rb_suma_iterativa(n, b)


@given(n=naturales, b=bases)
def test_rb_resta_forma_cerrada(n: int, b: int) -> None:
    r = rb_resta(n, b)
    assert r == rb_resta_cerrada(n, b)
    assert 0 <= r <= b - 1
    assert (r - (2 * digitos(n, b)[0] - n)) % (b - 1) == 0


@given(n=naturales, b=bases)
def test_digitos_reconstruye(n: int, b: int) -> None:
    ds = digitos(n, b)
    assert all(0 <= d < b for d in ds)
    assert ds[0] != 0 or n == 0
    assert desde_digitos(ds, b) == n


@given(n=naturales, k=st.integers(0, 6), b=bases)
def test_rb_de_exp_k_es_rb_de_suma_potencias(n: int, k: int, b: int) -> None:
    """Teorema de la vía vectorizada: rb_suma(exp_k(n)) = rb_suma(Σ d^k)."""
    assert rb_suma(exp_k(n, k, b), b) == rb_suma(suma_potencias(n, k, b), b)


@settings(max_examples=50)
@given(
    ns=st.lists(st.integers(0, 10**12), min_size=1, max_size=40),
    k=st.integers(0, 5),
    b=st.integers(2, 20),
)
def test_vectorizadas_igual_a_escalares(ns: list[int], k: int, b: int) -> None:
    arr = np.array(ns, dtype=np.int64)
    d, v = digitos_vec(arr, b)
    for col, n in enumerate(ns):
        assert d[v[:, col], col][::-1].tolist() == digitos(n, b)
    assert rb_suma_vec(arr, b).tolist() == [rb_suma(n, b) for n in ns]
    assert suma_potencias_vec(arr, k, b).tolist() == [suma_potencias(n, k, b) for n in ns]
    assert rb_suma_exp_k_vec(arr, k, b).tolist() == [rb_suma(exp_k(n, k, b), b) for n in ns]
    assert producto_vec(arr, b).tolist() == [producto(n, b) for n in ns]


matrices = st.tuples(st.integers(1, 12), st.integers(1, 12), st.integers(0, 2**32)).map(
    lambda t: np.random.default_rng(t[2]).integers(0, 4, size=(t[0], t[1]))
)
cuadradas = st.tuples(st.integers(1, 12), st.integers(0, 2**32)).map(
    lambda t: np.random.default_rng(t[1]).integers(0, 4, size=(t[0], t[0]))
)


@given(m=matrices)
def test_identidad_coincide_totalmente(m: np.ndarray) -> None:
    assert coincidencia(m, identidad) == 1.0


@given(m=matrices)
def test_reflexiones_involutivas(m: np.ndarray) -> None:
    for t in (reflexion_horizontal, reflexion_vertical, rotacion_180):
        np.testing.assert_array_equal(t(t(m)), m)


@given(m=matrices)
def test_transpuesta_involutiva(m: np.ndarray) -> None:
    np.testing.assert_array_equal(transpuesta(transpuesta(m)), m)


@given(m=cuadradas)
def test_relaciones_del_grupo_diedrico(m: np.ndarray) -> None:
    np.testing.assert_array_equal(rotacion_90(rotacion_270(m)), m)
    np.testing.assert_array_equal(rotacion_90(rotacion_90(m)), rotacion_180(m))
    np.testing.assert_array_equal(reflexion_vertical(reflexion_horizontal(m)), rotacion_180(m))
    n = m.shape[0]
    a = TRANSFORMACIONES["antitranspuesta"][0](m)
    i, j = np.indices(m.shape)
    np.testing.assert_array_equal(a, m[n - 1 - j, n - 1 - i])
    inf = informe_simetrias(m)
    assert inf["rotacion_90"] == inf["rotacion_270"]


def test_coincidencia_exige_cuadrada() -> None:
    m = np.arange(6).reshape(2, 3)
    with pytest.raises(ValueError):
        coincidencia(m, transpuesta)
    inf = informe_simetrias(m)
    assert np.isnan(inf["transpuesta"]) and inf["identidad"] == 1.0


def test_ensamblar() -> None:
    s = supermatriz_vectorizada(lambda x: x, 0, 3, 2, 4, 5, 6)
    r = ensamblar(s)
    assert r.shape == (5 * 2, 4 * 3)
    for p, q, i, j in np.ndindex(s.shape):
        assert r[p * 2 + i, q * 3 + j] == s[p, q, i, j]


# ---------------------------------------------------------------------------
# 3. Casos conocidos y errores
# ---------------------------------------------------------------------------


def test_casos_conocidos() -> None:
    assert rb_suma(19, 10) == 1
    assert rb_resta(19, 10) == 1
    assert rb_suma(15, 10) == 6
    assert rb_suma(0, 10) == 0
    assert rb_resta(90, 10) == 9 and rb_resta(99, 10) == 0  # 0 y 9: misma clase mod 9
    assert digitos(255, 16) == [15, 15]
    assert exp_k(255, 2, 16) == 0xE1E1  # 15² = 225 = 0xE1
    assert exp_k(12, 2, 10) == 14 and exp_k(30, 3, 10) == 270


def test_entradas_invalidas() -> None:
    with pytest.raises(ValueError):
        digitos(-1, 10)
    with pytest.raises(ValueError):
        rb_suma(5, 1)
    with pytest.raises(ValueError):
        exp_k(5, -1, 10)
    with pytest.raises(OverflowError):
        suma_potencias_vec(np.array([10**17]), 40, 10)
