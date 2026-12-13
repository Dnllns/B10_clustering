"""Tests de scripts/p19_fallo_1183.py. Solo usan módulos ya usados (m ≤ 60, 1183, 8281) y H_n con
n ≤ 60; la guarda se comprueba con módulos no usados y salta antes de calcular."""

from fractions import Fraction

import pytest
import sympy as sp

from scripts import p19_fallo_1183 as f


@pytest.mark.parametrize("m", [3000, 2366, 2059])
def test_guarda_bloquea_modulos_no_usados(m):
    for fn in (f.particion_libre, f.n_formula, f.familias, f.condiciones):
        with pytest.raises(PermissionError):
            fn(m)
    with pytest.raises(PermissionError):
        f.valor_racional(m, 1, 0)
    with pytest.raises(PermissionError):
        f.h_exacto(61, 1)


def test_1183_familia_colapsa_en_184548():
    exprs = {f.expresion_libre(1183, 13, 13 * j) for j in range(1, 7)}
    assert exprs == {(((0, 0), Fraction(12, 91)),)}
    assert 1183**2 * f.valor_racional(1183, 13, 13) == f.VALOR_FALLO == 1183 * 13 * 12
    assert all(f.formula_verificador(1183, 13, j) == f.VALOR_FALLO for j in range(1, 7))
    n, colapsan, coinc = f.n_formula(1183)
    assert n == len(f.particion_libre(1183)) == f.sigma(1183) - 5 == 1459
    assert [(c["g"], c["h"], c["L"], c["S"]) for c in colapsan] == [(13, 13, 7, (13,))]
    assert not coinc
    assert (13, 7, 2) in f.condiciones(1183)["HR"]  # type: ignore[operator]


def test_8281_mecanismo_b():
    n, _, coinc = f.n_formula(8281)
    assert n == len(f.particion_libre(8281)) == f.sigma(8281) - 11
    assert list(coinc.values()) == [[(7, 0), (13, 0)]]


@pytest.mark.parametrize("r", [2, 3, 4, 5, 6])
def test_lema_norma(r):
    p = sp.symbols("p", positive=True)

    def P(gamma):
        c = [sp.Integer(0)] * r
        for d in range(gamma + 1):
            c[d % r] += 1
            c[(d - 1) % r] -= 1 / p
        return c

    for gamma in (r - 1, 2 * r - 1, 3 * r - 1):
        esperado = (gamma + 1) * (p - 1) / (p * r)
        assert all(sp.simplify(x - esperado) == 0 for x in P(gamma))
    no = P(r)  # γ ≢ −1 (mod r): no es múltiplo de la norma
    assert any(sp.simplify(no[0] - x) != 0 for x in no[1:])


def test_kappa_factoriza():
    p = sp.symbols("p")
    assert sp.expand(p**3 + p**2 - p - 1 - (p - 1) * (p + 1) ** 2) == 0
    assert f.kappa(13, 7) == 0 and f.kappa(29, 7) == 0 and f.kappa(3, 7) != 0


@pytest.mark.parametrize("n", [12, 36, 45, 60])
def test_ldg_exacta(n):
    assert all(f.ldg_exacta(n, e, s) for e in f.divisores(n) if 1 < e < n for s in range(n // e))


@pytest.mark.parametrize("m", [12, 36, 56])
def test_hr_exacto(m):
    r = f.comprobar_hr_exacto(m)
    assert r["familias_colapsan"]
    assert r["fallos_HR_a"] == r["fallos_HR_b"] == r["fallos_valor_racional"] == 0


def test_56_colapso_parcial_orden_3():
    fams = [x for x in f.familias(56) if x["L"] == 7 and x["S"]]
    assert fams == [{"g": 4, "h": 2, "L": 7, "S": (2,), "K": 3, "racional": False, "v": 2}]


@pytest.mark.parametrize(("q", "p", "valores"), [(7, 13, 1), (7, 29, 6), (7, 3, 6), (11, 43, 1)])
def test_qadico(q, p, valores):
    r = f.qadico(q, p)
    r["control_v"] = f.qadico(q, p, delta_kappa=1)["v_resto_min"]
    assert r["valores"] == valores
    assert f.qadico_ok(r)


def test_modelo_libre_igual_a_lo_observado_en_dominio_pequeno():
    obs = f._observados()
    for m in range(7, 61):
        if f.en_dominio_c1(m):
            assert len(f.particion_libre(m)) == obs[m][1] == f.n_formula(m)[0], m
