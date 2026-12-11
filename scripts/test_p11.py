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


def test_c1_prima_y_generalizacion_m_pequeno():
    """C1′: todas las comprobaciones del script de demostraciones con m ≤ 12."""
    from scripts.p11_demostraciones_c1_c2 import comprobar_c1

    for m in range(1, 13):
        assert all(f["ok"] for f in comprobar_c1(m)), m


def _b_coefs(p: int, t: int) -> list[int]:
    from scripts.p11_demostraciones_c1_c2 import base_pi, coef_f, reducir

    w = [2 * c for c in reducir(coef_f(p, t), p)]
    w[0] -= p
    return base_pi(w, p)


def _congruencia_c2_prima(p: int, t: int) -> bool:
    q, b = p * p, _b_coefs(p, t)
    return (
        b[0] % q == 0
        and b[1] % q == 0
        and (b[2] + p * t * pow(6, -1, p)) % q == 0
        and all(x % p == 0 for x in b[3:])
    )


def test_c2_prima_en_p7_y_p13():
    for p in (7, 13):
        assert all(_congruencia_c2_prima(p, t) for t in range(1, p))


def test_c2_prima_falla_en_p5():
    """En p = 5 la congruencia de C2′ no vale (empate de ω y ω⁻¹): es la excepción de H17-C2."""
    assert not all(_congruencia_c2_prima(5, t) for t in range(1, 5))
