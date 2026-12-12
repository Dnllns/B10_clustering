"""Tests de P18: teoremas de §14 (T1, LD, R, P3p y P5q) en módulos pequeños, de forma exacta."""

from math import gcd

import numpy as np
import pytest
from sympy import mobius

from scripts.p18_nucleo import (
    clase,
    clases,
    coincidencias,
    constancia,
    es_cero,
    f_bruto,
    formula_coincide,
    reducir,
    sigma,
    valores_por_clase,
)


def F(m: int, a: int, c: int):
    return reducir(m, f_bruto(m, a, c))


@pytest.mark.parametrize("m", range(1, 41))
def test_numero_de_clases_es_sigma(m):
    assert len(clases(m)) == sigma(m)
    assert {clase(m, a, c) for a in range(m) for c in range(m)} == set(clases(m))


@pytest.mark.parametrize("m", [2, 6, 9, 10, 12, 15, 16])
def test_t1_formula_y_constancia(m):
    vals = valores_por_clase(m)
    assert formula_coincide(m, vals) == 0
    assert constancia(m, vals, None) == 0


def test_t1_clases_mas_gruesas_que_g():
    # (0, 1) y (2, 5) no están relacionados por (u·a, u⁻¹·c) ni por el intercambio, pero
    # son la misma clase (1, 0) y tienen el mismo valor.
    assert clase(10, 0, 1) == clase(10, 2, 5) == (1, 0)
    assert F(10, 0, 1) == F(10, 2, 5)


@pytest.mark.parametrize("m", [7, 10, 14, 35, 49])
def test_genericos_de_la_exploracion(m):
    vals = valores_por_clase(m)
    assert len(set(vals.values())) == sigma(m)
    assert not any(es_cero(e) for e in vals.values())


@pytest.mark.parametrize("m", [8, 12, 18, 20, 50])
def test_r_par_no_libre_de_cuadrados(m):
    """F(1, m/2 − t) = F(1, t) + m·μ(m) para t ∈ U_m; con μ(m) = 0, coincidencia."""
    for t in range(1, m):
        if gcd(t, m) == 1:
            assert F(m, 1, (m // 2 - t) % m) == F(m, 1, t)


@pytest.mark.parametrize("m", [10, 14, 30])
def test_r_par_libre_de_cuadrados_desplaza_m_mu(m):
    uno = reducir(m, np.eye(1, m, 0, dtype=np.int64)[0])  # el elemento 1 de Z[ζ_m]
    mu = int(mobius(m))
    for t in range(1, m):
        if gcd(t, m) == 1:
            a, b = F(m, 1, (m // 2 - t) % m), F(m, 1, t)
            assert a == tuple(x + m * mu * y for x, y in zip(b, uno, strict=True))


@pytest.mark.parametrize("m", [12, 18, 20])
def test_r_antiperiodicidad(m):
    for t in range(m):
        assert F(m, 1, (t + m // 2) % m) == tuple(-x for x in F(m, 1, t))


@pytest.mark.parametrize("p", [5, 7, 11, 13])
def test_p3p(p):
    m = 3 * p
    if p % 3 == 1:
        assert es_cero(F(m, p, 2 * p)) and es_cero(F(m, 1, 2 * p))
    else:
        tres_p2 = (3 * p * p,) + (0,) * (len(F(m, 1, p)) - 1)
        assert F(m, p, 2 * p) == F(m, 1, p) == tres_p2


@pytest.mark.parametrize("q,hereda", [(11, True), (7, False), (2, False)])
def test_p5q(q, hereda):
    m = 5 * q
    pares = [((q, q), (q, 2 * q)), ((q, 3 * q), (q, 4 * q)), ((1, q), (1, 2 * q))]
    pares.append(((1, 3 * q), (1, 4 * q)))
    iguales = [F(m, *x) == F(m, *y) for x, y in pares]
    assert all(iguales) if hereda else not any(iguales)


def test_p5q_excepcion_base():
    assert F(5, 1, 1) == F(5, 1, 2) and F(5, 1, 3) == F(5, 1, 4)


def test_coincidencias_m55_exactas():
    grupos = sorted(sorted(cls) for _, cls in coincidencias(valores_por_clase(55)))
    assert grupos == [
        [(1, 11), (1, 22)],
        [(1, 33), (1, 44)],
        [(11, 1), (11, 2)],
        [(11, 3), (11, 4)],
    ]
