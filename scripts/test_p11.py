"""Polinomios característicos y rangos de la exploración de P11 (verificados con PARI y Wolfram)."""

import flint
import sympy as sp


def _mat(m: int, cero_como_m: bool) -> flint.fmpz_mat:
    vals = [((i * j) % m) or (m if cero_como_m else 0) for i in range(m) for j in range(m)]
    return flint.fmpz_mat(m, m, vals)


def _charpoly(M: flint.fmpz_mat) -> sp.Expr:
    x = sp.Symbol("x")
    coefs = [int(c) for c in M.charpoly().coeffs()]
    return sp.expand(sum(c * x**k for k, c in enumerate(coefs)))


def test_charpoly_v0_m11():
    x = sp.Symbol("x")
    esperado = x**5 * (x - 55) * (x + 11) * (x**4 - 352 * x**2 + 21296)
    assert sp.expand(_charpoly(_mat(11, False)) - esperado) == 0


def test_charpoly_vm_m9():
    x = sp.Symbol("x")
    esperado = x**2 * (x**2 - 108) * (x**2 + 3 * x - 27) * (x**3 - 54 * x**2 + 2187)
    assert sp.expand(_charpoly(_mat(9, True)) - esperado) == 0


def test_rangos():
    for m in (9, 11):
        assert _mat(m, False).rank() == 6
        assert _mat(m, True).rank() == 7
