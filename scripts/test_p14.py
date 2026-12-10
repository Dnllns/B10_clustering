from scripts.p14_rb_resta_h14 import prediccion
from scripts.simetrias.cifras import exp_k, rb_resta


def _observado(b: int, e: int, k: int) -> int:
    w = b**e
    v = [rb_resta(exp_k(n, k, b), b) for n in range(w * w)]
    return sum(v[i * w + j] == v[j * w + i] for i in range(w) for j in range(w))


def test_referencias_verificadas_con_wolfram():
    assert prediccion(7, 2, 5) == 1249
    assert prediccion(16, 1, 6) == 66
    assert prediccion(9, 2, 2) == 2361
    assert prediccion(10, 2, 2) == 1772  # el 17,72 % de P1


def test_formula_igual_a_observado():
    for b, e, k in [(7, 2, 5), (16, 1, 6), (10, 2, 3)]:
        assert _observado(b, e, k) == prediccion(b, e, k)


def test_k0_fuera_de_dominio():
    assert _observado(5, 1, 0) == 17 != prediccion(5, 1, 0)
