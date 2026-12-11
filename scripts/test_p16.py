from fractions import Fraction

from scripts.p16_filtro_potencias import fraccion_residuos, raices_posibles


def test_base_10_cuadrados_y_cubos():
    assert raices_posibles(10, 2) == [1, 4, 7, 9]
    assert raices_posibles(10, 3) == [1, 8, 9]


def test_fracciones_exactas():
    assert Fraction(fraccion_residuos(9, 2)).limit_denominator(1000) == Fraction(4, 9)
    assert Fraction(fraccion_residuos(256, 2)).limit_denominator(1000) == Fraction(44, 256)


def test_gmp_32_bits_99_25():
    a = fraccion_residuos(256, 2)
    r = (1 - a) + a * (1 - fraccion_residuos(9 * 5 * 7 * 13 * 17, 2))
    assert round(r, 4) == 0.9925
