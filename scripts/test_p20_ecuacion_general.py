"""Tests de la ecuación general de P20 (exploración, p ≤ 13)."""

import numpy as np
import pytest

from scripts.p20_ecuacion_general import f_por_fft, f_por_formula, h_dirichlet, legendre


@pytest.mark.parametrize(("p", "d"), [(5, 3), (7, 2), (7, 3), (11, 2), (13, 3)])
def test_formula_igual_a_fft(p: int, d: int) -> None:
    F = f_por_fft(p, d)
    for t in range(1, p):
        a = (t,) + (1,) * (d - 1)
        assert abs(complex(F[a]) - f_por_formula(p, d, t)) < 1e-9 * max(1.0, abs(F[a]))


def test_control_negativo_exponente_equivocado() -> None:
    # Con g^(d+1) en lugar de g^d la fórmula debe fallar: la comprobación puede fallar.
    p, d = 7, 2
    F = f_por_fft(p, d)
    assert abs(complex(F[(3, 1)]) - f_por_formula(p, d + 1, 3)) > 1.0


@pytest.mark.parametrize(("p", "d"), [(7, 1), (7, 2), (11, 3), (19, 2)])
def test_modo_cuadratico_da_numero_de_clases(p: int, d: int) -> None:
    F = f_por_fft(p, d)
    proy = sum(legendre(t, p) * complex(F[(t,) + (1,) * (d - 1)]) for t in range(1, p))
    pred = -p * h_dirichlet(p) * (-1j * np.sqrt(p)) ** d
    assert abs(proy - pred) < 1e-9 * abs(pred)


def test_h_dirichlet() -> None:
    assert [h_dirichlet(p) for p in (7, 11, 19, 23, 31, 47)] == [1, 1, 1, 3, 3, 5]
