"""Tests de scripts/p20_cubos_color.py (P20, exploración). Solo usan m ≤ 30; la guarda se comprueba
con módulos reservados (61..200 para P20 y los de H25) y salta antes de calcular."""

from math import gcd

import numpy as np
import pytest
from sympy import divisor_sigma, divisors

from scripts import p20_cubos_color as P


def _r(m, v):
    return P.reducir(m, v)


@pytest.mark.parametrize("m", [61, 100, 200, 4459, 3000])
def test_guarda_bloquea_reservados(m):
    for fn in (
        lambda: P.f_d(m, (1, 1)),
        lambda: P.espectro_cubo(m, (1, 1, 1)),
        lambda: P.clases_d(m, 3),
        lambda: P.kloosterman(m, m, 1, 1),
        lambda: P.hiper_kloosterman(m, [1, 1]),
        lambda: P.claves_clase(m, np.zeros((1, 3), dtype=np.int64)),
        lambda: P.comprobar_fusion(m // gcd(m, 2) if m % 2 else 2, m // 2 if m % 2 == 0 else 1, 2),
        lambda: P.reduccion_bloques(m, 2, 2, 0),
    ):
        with pytest.raises(PermissionError):
            fn()


@pytest.mark.parametrize("m", range(1, 40))
def test_sigma_d_formulas(m):
    assert P.sigma_d(2, m) == P.sigma_d_alternativa(2, m) == divisor_sigma(m)
    assert (
        P.sigma_d(3, m) == P.sigma_d_alternativa(3, m) == sum(divisor_sigma(e) for e in divisors(m))
    )
    assert P.sigma_d(1, m) == m


@pytest.mark.parametrize(("m", "d"), [(6, 3), (8, 3), (12, 3), (9, 2), (10, 4)])
def test_clases_realizacion_y_recuento(m, d):
    cl = P.clases_d(m, d)
    assert len(cl) == P.sigma_d(d, m)
    rep = np.array([P.representante_d(m, c) for c in cl])
    kr = set(P.claves_clase(m, rep).tolist())
    assert len(kr) == len(cl)
    assert set(P.claves_clase(m, P.todas_las_coordenadas(m, d)).tolist()) == kr


def test_clases_d2_son_las_de_t1():
    from scripts.p18_nucleo import clase

    for m in (10, 12, 18, 30):
        todas = P.todas_las_coordenadas(m, 2)
        k = P.claves_clase(m, todas)
        pares = {}
        for (a, c), kk in zip(todas.tolist(), k.tolist(), strict=True):
            pares.setdefault(clase(m, a, c), set()).add(kk)
        assert all(len(s) == 1 for s in pares.values())
        assert len({next(iter(s)) for s in pares.values()}) == len(pares)


@pytest.mark.parametrize(("m1", "m2", "d"), [(2, 3, 2), (2, 5, 3), (3, 4, 3), (4, 5, 2), (2, 3, 4)])
def test_fusion_tcr(m1, m2, d):
    r = P.comprobar_fusion(m1, m2, d)
    assert r["fallos_tcr_girado"] == 0 and r["fallos_good_sin_giro"] == 0
    assert r["control_tcr_sin_giro"] > 0


@pytest.mark.parametrize(("m", "n"), [(4, 2), (8, 4), (9, 3), (12, 6), (27, 9)])
def test_fusion_parcial(m, n):
    for d in (2, 3):
        r = P.comprobar_fusion_parcial(m, n, d)
        assert r["fallos"] == 0 and r["control_sin_gradiente"] > 0
    rng = np.random.default_rng(1)
    assert P.comprobar_fp_espectral(m, n, 3, rng)["fallos"] == 0


@pytest.mark.parametrize("p", [3, 5])
def test_rango_despliegue(p):
    r = P.rango_despliegue(p, 3)
    assert r["rango_svd"] == r["gradientes_distintos"] == P.rango_predicho_p2_d3(p)
    assert P.rango_despliegue(p, 2)["rango_svd"] == p**2


def test_entradas_de_p2_no_factorizan():
    """C(p²) contiene raíces p²-ésimas primitivas: no es producto de dos cubos de nivel p."""
    e = P.exponentes_cubo(25, 3)
    assert np.any(e % 5 != 0)


@pytest.mark.parametrize(("m", "s"), [(15, 3), (15, 5), (12, 4), (21, 7), (10, 2)])
def test_rb_proyecta_sobre_el_cofactor(m, s):
    for d in (2, 3):
        for o in (0, 1):
            r = P.comprobar_rb(m, s, d, o)
            assert r["fallos_forma_cerrada"] == 0
            assert r["fallos_mod_s_constante"] == 0 and r["fallos_proyeccion_mod_M"] == 0


def test_rb_colapsa_en_p2():
    for d in (2, 3):
        assert P.comprobar_rb(9, 3, d, 0)["valores_distintos"] == 1
        assert P.comprobar_rb(25, 5, d, 0)["valores_distintos"] == 1


@pytest.mark.parametrize("m", [2, 4, 6, 8, 9])
def test_e3_exhaustivo_exacto(m):
    import itertools

    for t in itertools.product(range(m), repeat=3):
        assert _r(m, P.espectro_cubo(m, t)) == _r(m, P.formula_e3(m, *t))


def test_e3_control_falla_sin_terminos_degenerados():
    m = 12
    a, b, c = 1, 4, 6
    solo1 = m * P.kloosterman(m, m, a, (-b * c) % m)
    assert _r(m, P.espectro_cubo(m, (a, b, c))) != _r(m, solo1)


@pytest.mark.parametrize("m", [5, 6, 9, 12, 16])
def test_ntt_e3_ed_sombra(m):
    r = P.comprobar_e3_ntt(m)
    assert r["fallos_e3"] == 0 and r["fallos_sombra_2d"] == 0 and r["control_sin_e_mayor"] > 0
    assert P.comprobar_ed_ntt(m, 2)["fallos_ed"] == 0
    r4 = P.comprobar_ed_ntt(m, 4)
    assert r4["fallos_ed"] == 0 and r4["fallos_sombra_d_menos_1"] == 0


@pytest.mark.parametrize(("m", "d"), [(7, 4), (9, 4), (10, 4), (5, 5)])
def test_ed_exacto(m, d):
    assert P.comprobar_ed_exacto(m, d, np.random.default_rng(2))["fallos"] == 0


def test_ed_d2_es_chirp():
    m = 10
    for a in range(m):
        for b in P.unidades(m):
            assert _r(m, P.espectro_cubo(m, (a, b))) == _r(m, P.formula_ed(m, (a, b)))


@pytest.mark.parametrize("m", [6, 12, 15, 20])
def test_sombra_exacta_y_contra_p18(m):
    r = P.comprobar_sombra_exacta(m)
    assert r["fallos"] == 0 and r["fallos_contra_p18"] == 0


@pytest.mark.parametrize(("m", "d"), [(6, 3), (9, 3), (8, 2), (4, 4)])
def test_t1d(m, d):
    assert P.comprobar_t1d(m, d, np.random.default_rng(3))["fallos"] == 0


def test_hd_unidades():
    assert P.comprobar_hd_unidades(7, 3)["fallos"] == 0
    assert P.comprobar_hd_unidades(8, 4)["fallos"] == 0


def test_an_y_ceros():
    for m, esperado in ((9, 3), (25, 5), (27, 12), (4, 2)):
        cl = P.clases_d(m, 3)
        an = [c for c in cl if P.anulacion_predicha(m, P.representante_d(m, c))]
        assert len(an) == esperado
        for c in an:
            r = P.representante_d(m, c)
            assert not any(_r(m, P.f_d(m, r)))
    assert not any(P.anulacion_predicha(9, (1, x)) for x in range(9))  # d = 2: nunca
    assert not P.anulacion_predicha(15, (1, 1, 3))  # sin p² | m: nunca


@pytest.mark.parametrize("m", [5, 7, 9, 10, 12])
def test_rd_parte_real(m):
    for t in P.unidades(m):
        z = P.numerico(m, P.f_d(m, (1, 1, t)))
        assert abs(z.real + m * P.mu(m) ** 2 / 2) < 1e-6
        suma = P.f_d(m, (1, 1, t)) + P.f_d(m, (1, 1, (-t) % m))
        assert _r(m, suma) == _r(m, -m * P.mu(m) ** 2 * P.vec_exp(m, [0]))


@pytest.mark.parametrize(("m", "d"), [(6, 3), (10, 3), (6, 4), (18, 2)])
def test_paridad_2adica(m, d):
    assert P.comprobar_paridad(m, d)["fallos"] == 0


@pytest.mark.parametrize("m", [3, 5, 6, 15, 25])
def test_explorar_y_prediccion_d3(m):
    res = P.explorar_clases(m, 3, np.random.default_rng(4))
    f = res["fila"]
    assert f["realizacion"] and f["fallos_constancia_ntt"] == 0
    assert f["constancia_exacta_fallos_valor"] == 0 and f["Gd_fallos"] == 0 and f["Rd_fallos"] == 0
    assert f["AN_sin_N_nula"] == 0
    assert P.en_dominio_d3(m)
    assert f["valores"] == P.nu3_predicho(m)
    assert f["ceros_F"] == P.ceros_an_formula(m) == P.ceros_an_predichos(m)


def test_m2_excluido_trivial():
    res = P.explorar_clases(2, 3, np.random.default_rng(5))
    assert res["fila"]["valores"] == 2 != P.nu3_predicho(2)


def test_primos_ntt():
    for m in (12, 60):
        for ell, w in P.primos_ntt(m):
            assert (ell - 1) % m == 0 and pow(w, m, ell) == 1
            assert all(pow(w, m // q, ell) != 1 for q in (2, 3, 5) if m % q == 0)


def test_an_d4_minimo_repetido():
    """Con d = 4 basta que las valoraciones de las otras coordenadas no sean todas iguales."""
    for m, a in ((9, (1, 1, 1, 3)), (8, (1, 2, 2, 4)), (27, (1, 3, 3, 9))):
        assert P.anulacion_predicha(m, a)
        assert not any(_r(m, P.f_d(m, a)))
    assert not P.anulacion_predicha(27, (1, 9, 9, 9))  # valoraciones iguales: no aplica


def test_cero_2adico_fuera_de_an_observado():
    """Observado (sin demostrar): en 16, [2|2|8] anula Γ sin coordenada unidad; en 8, [2|2|4] no."""
    assert not P.anulacion_predicha(16, (2, 2, 8))
    cero = tuple(tuple(0 for _ in range(P.phi(16))) for _ in range(16))
    assert P.n_espectral(16, (2, 2, 8)) == cero
    assert any(_r(8, P.f_d(8, (2, 2, 4))))


def test_descenso_no_es_an_de_nivel_inferior():
    """(1, 1, 3) es AN en 9, pero F₃(27)(3, 3, 9) ≠ 0: el descenso no es «AN en p^{k−1}»."""
    assert P.anulacion_predicha(9, (1, 1, 3))
    assert any(_r(27, P.f_d(27, (3, 3, 9))))
