"""Tests de H22 (scripts/p17_h22_rb_resta_primos.py): forma cerrada, criba y acumulación.

Los pidió la verificación de 2026-12-12 (informes/2026-12-12-verificacion-h22.md). Usan bases y
rangos pequeños, fuera del dominio de prueba de H22 (b = 3, 4, 8, 10 y 12, N ≤ 10⁵).
"""

import numpy as np
import pytest
from sympy import primepi, primerange

from scripts.p17_h22_rb_resta_primos import acumular, criba, rb_resta_cerrada
from scripts.simetrias.cifras import rb_resta


@pytest.mark.parametrize("b", [3, 4, 8, 10, 12])
def test_forma_cerrada_frente_a_literal(b):
    for n in range(0, 20_000):
        assert rb_resta_cerrada(n, b) == rb_resta(n, b)


@pytest.mark.parametrize("b", [3, 10, 12])
def test_excepciones_m_por_potencia(b):
    """La forma (2L − n) mod m falla justo en n = m·b^j, donde RB⁻ = m."""
    m = b - 1
    for j in range(6):
        n = m * b**j
        assert rb_resta(n, b) == m
        L = n // b**j
        assert (2 * L - n) % m == 0 != m


@pytest.mark.parametrize("n_max", [1, 2, 3, 97, 10**5])
def test_criba_frente_a_primepi(n_max):
    ps = np.concatenate(list(criba(n_max, seg=1 << 12)))
    assert ps.size == int(primepi(n_max))
    assert np.all(ps == np.array(list(primerange(2, n_max + 1)), dtype=np.int64)[: ps.size])


@pytest.mark.parametrize("b", [4, 10])
def test_acumular_frente_a_fuerza_bruta(b):
    m = b - 1
    rej = np.array([500, 2_000, 9_999], dtype=np.int64)
    cuentas = np.zeros(len(rej) * b * m, dtype=np.int64)
    acumular(np.concatenate(list(criba(int(rej[-1])))), b, rej, cuentas)
    obs = np.cumsum(cuentas.reshape(len(rej), b, m), axis=0)
    esp = np.zeros_like(obs)
    for p in primerange(m + 1, int(rej[-1]) + 1):
        L = int(p)
        while L >= b:
            L //= b
        i = int(np.searchsorted(rej, p, side="left"))
        esp[i:, L, rb_resta(int(p), b)] += 1
    assert np.array_equal(obs, esp)
