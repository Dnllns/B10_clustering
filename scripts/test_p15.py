"""Tests de las implementaciones de referencia (no tocan los datos del experimento)."""

from scripts.p15_digitos_control import luhn, rb_resta_cadena, verhoeff
from scripts.simetrias.cifras import rb_resta


def test_luhn_ejemplo_estandar():
    assert luhn("7992739871") == 3


def test_verhoeff_ejemplos_estandar():
    assert verhoeff("236") == 3
    assert verhoeff("12345") == 1


def test_rb_resta_cadena_igual_al_motor_sin_ceros_iniciales():
    for n in range(1000, 10000):
        assert rb_resta_cadena(str(n)) == rb_resta(n, 10)
