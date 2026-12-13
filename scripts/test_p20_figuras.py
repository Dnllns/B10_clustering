"""Tests de P20: el TCR fusiona los cubos de colores y la rueda de tonos está bien construida."""

from __future__ import annotations

import numpy as np
import pytest

from scripts.p20_fig_daltonismo import validar_blanco
from scripts.p20_nucleo import (
    C_RUEDA,
    H0_GRADOS,
    L_RUEDA,
    de_vecinos_oklab,
    exponentes,
    fuera_de_gama,
    kron_torcido,
    oklch_a_lineal,
    permutacion_tcr,
    reordenar,
    sombras,
    tonos_modulo,
    zeta,
)


@pytest.mark.parametrize(("m1", "m2"), [(7, 9), (4, 9), (5, 8)])
@pytest.mark.parametrize("dim", [2, 3])
def test_tcr_es_kronecker_torcido(m1: int, m2: int, dim: int) -> None:
    """C_d(m1·m2) en orden TCR = ⊗ de ζ_{m1}^{u·i⋯} y ζ_{m2}^{v·i⋯}, con error ≤ 1e−12."""
    m = m1 * m2
    directo = reordenar(zeta(exponentes(m, dim), m), permutacion_tcr(m1, m2))
    assert np.abs(directo - kron_torcido(m1, m2, dim)).max() <= 1e-12


def test_permutacion_tcr_es_biyeccion() -> None:
    perm = permutacion_tcr(7, 9)
    assert sorted(perm.tolist()) == list(range(63))
    assert all(
        perm[a * 9 + b] % 7 == a and perm[a * 9 + b] % 9 == b for a in range(7) for b in range(9)
    )


def test_bloque_es_cuadrado_de_9_por_fase_de_7() -> None:
    """El bloque (a, c) es ζ_7^{u·ac} por el cuadrado ζ_9^{v·bd} (u = v = 4)."""
    z = reordenar(zeta(exponentes(63, 2), 63), permutacion_tcr(7, 9))
    z9 = zeta((4 * exponentes(9, 2)) % 9, 9)
    for a in range(7):
        for c in range(7):
            bloque = z[a * 9 : (a + 1) * 9, c * 9 : (c + 1) * 9]
            assert np.abs(bloque - zeta(np.array(4 * a * c), 7) * z9).max() <= 1e-12


def test_producto_suma_angulos() -> None:
    """Las sombras (mod 9 y mod 7), con los giros 7·4 y 9·4, suman sus ángulos en ζ_63^{xy}."""
    s9, s7 = sombras(7, 9)
    e = exponentes(63, 2)
    assert np.array_equal((28 * s9 + 36 * s7) % 63, e)
    assert np.array_equal(s9, e % 9) and np.array_equal(s7, e % 7)


def test_rueda_sin_fuera_de_gama_y_uniforme() -> None:
    h = H0_GRADOS + np.linspace(0, 360, 3600, endpoint=False)
    n, exceso = fuera_de_gama(oklch_a_lineal(L_RUEDA, C_RUEDA, h))
    assert n == 0 and exceso == 0.0
    for m in (7, 9, 63):
        d = de_vecinos_oklab(tonos_modulo(m))
        esperado = 2 * C_RUEDA * np.sin(np.pi / m) * 100
        assert np.allclose(d, esperado, rtol=1e-3)  # uniforme por construcción en OKLab


def test_blanco_d65_con_matriz_derivada() -> None:
    assert validar_blanco() < 1e-9
