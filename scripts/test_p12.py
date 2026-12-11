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


def _ley_h19(c: int, b: int) -> int:
    """R(c) predicho por H19 (ii) y (iii) a partir de T = RB⁻(c) y τ(c)."""
    m, t, ta = b - 1, rb_resta(c, b), tau(c, b)
    if b % 2:
        return (m - 2 - t) % m
    return (m - 1 - t) % m if ta >= (m - 1) // 2 else (m - 3 - t) % m


@pytest.mark.parametrize("b", [5, 6, 7, 8])
def test_h19_ley_por_celda(b: int) -> None:
    """Las leyes (ii) y (iii) de H19 valen celda a celda para todo c < b² (bases ya usadas)."""
    for c in range(b * b):
        assert bloque(c, b)[1] == _ley_h19(c, b), (b, c)


def _ajuste_q(b: int, W: int) -> tuple[float, list[tuple[int, int]]]:
    m = b - 1
    pares = [(rb_resta(c, b), _ley_h19(c, b)) for c in range(W * W)]
    aj = {
        (a, be): sum((a * t + be) % m == r % m for t, r in pares) / (W * W)
        for a in range(m)
        for be in range(m)
    }
    mejor = max(aj.values())
    return mejor, sorted(k for k, v in aj.items() if v == mejor)


def test_h19_clausula_q_falla_con_w_menor_que_b() -> None:
    """Contraejemplos del verificador: con b = 16, W = 10 empata y W = 11 gana otra recta."""
    b, m = 16, 15
    mejor10, arg10 = _ajuste_q(b, 10)
    assert (m - 1, m - 1) in arg10 and len(arg10) > 1
    mejor11, arg11 = _ajuste_q(b, 11)
    assert (m - 1, m - 1) not in arg11 and mejor11 == 61 / 121


def test_rb_resta_2d_independiente_de_e() -> None:
    """2D de RB⁻: M_e (w = h = b^e, n0 = 0) es la esquina superior izquierda de M_{e+1}."""
    for b in (3, 7):
        m1 = [[rb_resta(i * b + j, b) for j in range(b)] for i in range(b)]
        m2 = [[rb_resta(i * b * b + j, b) for j in range(b * b)] for i in range(b * b)]
        assert all(m1[i][j] == m2[i][j] for i in range(b) for j in range(b))
