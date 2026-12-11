"""Tests de P12: reducción por bloques (H18, H19) y autómatas (H10, H14b)."""

from __future__ import annotations

import numpy as np
import pytest

from scripts.p12_automatas_h10_h14b import (
    correr,
    dfa_h10,
    dfa_producto,
    dfa_rb_resta,
    dfa_rb_resta_exp,
)
from scripts.p12_h18_reduccion import _reducir_vec, cajas_pred, caso_d
from scripts.p12_h19_rb_resta_paridad import bloque, tau
from scripts.simetrias.cifras import (
    digitos,
    exp_k,
    producto,
    producto_vec,
    rb_resta,
    rb_suma,
    rb_suma_exp_k_mod_vec,
    rb_suma_vec,
)
from scripts.simetrias.matrices import reducir, supermatriz_vectorizada


@pytest.mark.parametrize("b", [4, 5])
def test_reduccion_vectorizada_igual_a_celda_a_celda(b: int) -> None:
    W = b * b
    S = supermatriz_vectorizada(lambda ns: rb_suma_exp_k_mod_vec(ns, 2, b), 0, b, b, W, W, b * b)
    R = _reducir_vec(S, b)
    for p in range(W):
        for q in range(W):
            assert reducir(S[p, q], lambda x: rb_suma(x, b)) == R[p, q]


@pytest.mark.parametrize("b", [4, 5])
def test_h18_d_recuentos_de_cajas(b: int) -> None:
    assert caso_d(b) == cajas_pred(b)


@pytest.mark.parametrize("b", [4, 5, 6, 7])
def test_h18_c_celda_cero(b: int) -> None:
    """En c = 0 no hay relleno: R(0) = m/2 si b ≡ 1 (mod 4) y m en otro caso (verificador P12)."""
    m, W = b - 1, b * b
    S = supermatriz_vectorizada(
        lambda ns: rb_suma_vec(producto_vec(ns, b), b), 0, b, b, W, W, b * b
    )
    r0 = int(_reducir_vec(S, b)[0, 0])
    assert r0 == (m // 2 if b % 4 == 1 else m)


@pytest.mark.parametrize("b", [5, 6])
def test_h19_forma_cerrada_de_sigma(b: int) -> None:
    m = b - 1
    A = (m + 2) * m * (m - 1) // 2
    for c in range(b * b):
        assert bloque(c, b)[0] == A + tau(c, b)


@pytest.mark.parametrize("b", [3, 10])
def test_automatas_igual_a_funciones_directas(b: int) -> None:
    for n in range(b**4):
        ds = digitos(n, b)
        assert correr(dfa_h10(b, 2), ds) == rb_suma(exp_k(n, 2, b), b)
        assert correr(dfa_rb_resta(b), ds) == rb_resta(n, b)
        assert correr(dfa_rb_resta_exp(b, 3), ds) == rb_resta(exp_k(n, 3, b), b)
        assert correr(dfa_producto(b), ds) == rb_suma(producto(n, b), b)
        assert correr(dfa_rb_resta(b), [0, 0, *ds]) == rb_resta(n, b)


def test_producto_no_es_independiente_de_e() -> None:
    """M_e es la esquina de M_{e+1} para RB⁺∘S_k, pero no para el producto (ceros de relleno)."""
    b = 10
    M1 = np.array([[rb_suma(producto(i * 10 + j, b), b) for j in range(10)] for i in range(10)])
    M2 = np.array([[rb_suma(producto(i * 100 + j, b), b) for j in range(10)] for i in range(10)])
    assert not np.array_equal(M1, M2)
