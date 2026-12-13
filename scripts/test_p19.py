"""Tests de P19 (exploración, n ≤ 60): lema K, Galois, reflexión general, trazas, PSLQ,
multiplicatividad (K torcida y triángulo), expansión E𝔓, lema J, LD₂, Salié y FFT.

Los tests que afirman una identidad llevan un control negativo que debe fallar (en el mismo test
o en uno contiguo). No lo llevan los de enumeración o valores de referencia: órbitas, trazas de
Wolfram, guardas de dominio e identidades simbólicas."""

from fractions import Fraction
from math import gcd

import numpy as np
import pytest

from scripts.p19_exploracion import (
    _dominio,
    a_pari,
    coeficientes_formales_J,
    comprobar_lj4,
    comprobar_sa_v,
    constantes_sa_v,
    cotas_s2,
    emb,
    expansion_min_v,
    fallos_ep_p3,
    galois,
    h_directa,
    h_fft,
    h_ld,
    h_pari,
    identidades_simbolicas,
    kloosterman_exps,
    mobius,
    nf,
    nh,
    nj,
    orbitas_cuadrados,
    orbitas_formula,
    pares_sa_v,
    pari,
    plegar,
    ramanujan,
    reducir,
    tarea1,
    tarea3_pslq,
    tarea4,
    todos_distintos_p2,
    traza,
    unidades,
    val,
)


def test_dominio_guarda():
    with pytest.raises(ValueError):
        _dominio(61)
    with pytest.raises(ValueError):
        nh(61)


@pytest.mark.parametrize(
    "fn",
    [
        nh,
        nj,
        h_fft,
        h_directa,
        h_ld,
        lambda n: h_pari(n, 1),
        lambda n: pari()(f"hdir({n}, 1)"),  # guarda dentro de la función PARI
        lambda n: kloosterman_exps(n, 1, 1),
        lambda n: plegar(n, np.array([1]), 1),
    ],
    ids=["nh", "nj", "h_fft", "h_directa", "h_ld", "h_pari", "hdir", "kloosterman_exps", "plegar"],
)
def test_guarda_en_todas_las_vias(fn):
    import cypari2

    with pytest.raises((ValueError, cypari2.PariError), match="fuera del dominio"):
        fn(61)


def test_identidades_simbolicas():
    assert all(identidades_simbolicas().values())


@pytest.mark.parametrize("n", [2, 3, 4, 7, 9, 12, 15])
def test_lema_k_tres_vias(n):
    (f,) = tarea1([n])
    assert f["discrepancias_via_A_vs_B"] == 0
    assert float(f["error_max_via_C_float64"]) < 1e-12


def test_lema_k_control_signo():
    # con la convención opuesta saldría H_n(−r): distinto salvo si H_n(r) = −c_n(r)/2
    h = nh(13)
    assert sum(h[r] != h[(-r) % 13] for r in range(13)) == 12


@pytest.mark.parametrize("n", [5, 8, 12, 13, 21])
def test_galois_k2(n):
    h = nh(n)
    for r in range(n):
        for k in unidades(n):
            assert galois(n, h[r], k) == h[k * k * r % n]


def test_galois_control_negativo():
    h = nh(13)
    assert galois(13, h[1], 2) != h[2]  # σ_k(H(r)) = H(k·r) es falso


@pytest.mark.parametrize("n", [6, 9, 10, 12, 15, 16])
def test_reflexion_general(n):
    h = nh(n)
    for r in range(n):
        suma = tuple(a + b for a, b in zip(h[r], h[(-r) % n], strict=True))
        assert suma == reducir(n, [-n * ramanujan(n, r)])
        # control: con −μ(n) en vez de −c_n(r) falla en algún r no unidad
    assert any(
        tuple(a + b for a, b in zip(h[r], h[(-r) % n], strict=True)) != reducir(n, [-n * mobius(n)])
        for r in range(n)
    )


@pytest.mark.parametrize("n", range(2, 31))
def test_orbitas(n):
    assert len(orbitas_cuadrados(n)) == orbitas_formula(n)


def test_r2_menos1():
    # 2² ≡ −1 (mod 5): H_5(2) + H_5(3) = −μ(5) = 1; 5² ≡ −1 (mod 13)
    for n, r in ((5, 2), (13, 5)):
        h = nh(n)
        s = tuple(a + b for a, b in zip(h[r], h[pow(r, -1, n)], strict=True))
        assert s == reducir(n, [-n * mobius(n)])


def test_trazas_primos_wolfram():
    # Wolfram: Tr H_7(1) = 10 y Tr H_7(3) = −4 (h(−7) = 1)
    assert Fraction(traza(7, nh(7)[1]), 7) == 10
    assert Fraction(traza(7, nh(7)[3]), 7) == -4
    # p ≡ 1 (mod 4): traza constante (p − 1)/2
    assert all(Fraction(traza(13, nh(13)[r]), 13) == 6 for r in range(1, 13))


def test_pslq_sin_relacion_y_control():
    (f,) = tarea3_pslq([(11, 7)])
    assert f["dim_relaciones_exacta"] == 0 and f["pslq"] == "sin_relacion"
    (g,) = tarea3_pslq([(5, 2)])  # 2² ≡ −1 (mod 5): relación real H_5(2) + H_5(3) = 1
    assert g["pslq"] == "exacta" and g["dim_relaciones_exacta"] >= 1


def test_multiplicatividad_triangulo_y_k():
    filas, k = tarea4([15, 21])
    assert k["fallos_K_torcida"] == 0
    assert all(f["fallos_triangulo"] == 0 for f in filas)
    assert all(f["control_triangulo_sin_torsion_rechazado"] > 0 for f in filas)
    assert all(f["producto_ingenuo_exacto"] < len(unidades(f["n"])) for f in filas)


@pytest.mark.parametrize(("n", "p"), [(14, 7), (15, 5), (21, 7), (35, 5), (35, 7)])
def test_expansion_E(n, p):
    vmin, ctrl = expansion_min_v(n, p)
    assert vmin >= 3
    assert ctrl <= 2  # sin el término π² la congruencia falla


@pytest.mark.parametrize("p", [7, 11, 13])
def test_lema_J(p):
    P = pari()
    pr = P.idealprimedec(nf(p), p)[0]
    T = P(f"polcyclo({p})")
    assert a_pari(nj(p)[0], 2 * p) == P(f"-({p}^2-1)/12")
    for s in range(p):
        x = P.lift(P.Mod(a_pari(nj(p)[s], 2 * p) - P("1/12"), T))
        assert val(p, x, pr) >= 1


def test_lema_J_control_p5():
    assert not any(nj(5)[1])  # J_5(1) = 0: el lema exige p ≥ 7


@pytest.mark.parametrize("n", [12, 15, 20, 25, 30])
def test_ld2(n):
    for q in {d for d in range(2, n + 1) if n % d == 0 and all(d % e for e in range(2, d))}:
        npr = n // q
        if npr == 1:
            continue
        for s in range(npr):
            v = q**3 * emb(n, npr, nj(npr)[s])
            if npr % q:
                v = v - q * emb(n, npr, nj(npr)[pow(q, -1, npr) * s % npr])
            assert reducir(n, v) == nj(n)[q * s % n]


def test_ld2_control_sin_resta():
    # control: sin restar J_{n′}(q̄·s) (q ∤ n′) la relación falla
    n, q, npr = 15, 3, 5
    fallos = sum(
        reducir(n, q**3 * emb(n, npr, nj(npr)[s])) != nj(n)[q * s % n] for s in range(1, npr)
    )
    assert fallos > 0


@pytest.mark.parametrize(("p", "ok"), [(3, True), (5, True), (7, True), (2, False)])
def test_salie_p2(p, ok):
    n = p * p
    h = nh(n)
    ls = np.array(unidades(n), dtype=np.int64)
    res = []
    for r in unidades(n):
        v = p * plegar(n, (-2 * ls) % n, (ls * ls * pow(r, -1, n)) % n)
        res.append(reducir(n, v) == h[r])
    assert all(res) if ok else not all(res)


@pytest.mark.parametrize("n", [7, 12, 30, 59])
def test_fft_directa_ld(n):
    ref = np.array(
        [
            complex(
                np.dot(
                    np.array(nh(n)[r], dtype=float),
                    np.exp(2j * np.pi * np.arange(len(nh(n)[r])) / n),
                )
                / n
            )
            for r in range(n)
        ]
    )
    for fn in (h_fft, h_directa, h_ld):
        assert np.max(np.abs(fn(n) - ref)) < 1e-10
    # control: la convención contraria (H_n(−r) en lugar de H_n(r)) no coincide
    assert np.max(np.abs(h_fft(n)[(-np.arange(n)) % n] - ref)) > 1e-3


def test_valores_distintos_n_coprimo_30():
    # exploración: en n ≤ 60 con mcd(n, 30) = 1 los n valores H_n(r) son distintos
    for n in range(7, 61):
        if gcd(n, 30) == 1:
            assert len(set(nh(n).values())) == n
    assert len(set(nh(5).values())) < 5  # control: n = 5 (mcd 5) tiene coincidencias


def test_lj4_formal():
    filas = {f["e"]: f for f in coeficientes_formales_J()}
    assert all(filas[e]["menos_CT"] == "0" for e in range(-1, 4))
    assert filas[4]["menos_CT"] == "-s**2/480"
    assert max(max(-f["exp_Y_min"], f["exp_Y_max"]) for f in filas.values()) == 8
    assert all(
        set(f["primos_denominadores"].split()) <= {"2", "3", "5", "-"} for f in filas.values()
    )


@pytest.mark.parametrize("p", [11, 13, 17])
def test_lj4_exacto(p):
    (f,) = comprobar_lj4([p])
    assert f["v_min_resto_s2/480"] >= 5
    assert f["v_min_J(s)-J(0)"] == f["v_max_J(s)-J(0)"] == 4
    assert f["control_240_v_max"] < 5  # control: otro coeficiente no sirve


def test_lj4_falla_en_p7():
    (f,) = comprobar_lj4([7])
    assert f["v_min_J(s)-J(0)"] == 2  # p − 1 = 6 ≤ 8: fuera del dominio de LJ4


@pytest.mark.parametrize("p", [3, 5, 7])
def test_sa_v(p):
    (f,) = comprobar_sa_v([p])
    assert f["v_H_unidades"] == str(p * p - p - 2)
    assert f["v_min_resto"] >= p * p - p - 1
    # control: r en lugar de r̄ baja a p² − p − 2 (con p = 3, r ≡ r̄ mod 3: no puede fallar)
    if p > 3:
        assert f["control_r_en_vez_de_rinv_v_min"] == p * p - p - 2


def test_cotas_s2_wolfram_y_control():
    filas = {f["p"]: f for f in cotas_s2([7, 11, 13, 17, 19, 23, 29, 31])}
    # Wolfram: NextPrime[Max[Σ Csc[Pi u/p], (p^2-1)/12]]
    esperado = {7: 11, 11: 19, 13: 23, 17: 37, 19: 41, 23: 53, 29: 71, 31: 83}
    assert {p: f["q_min"] for p, f in filas.items()} == esperado
    assert filas[7]["C_p"].startswith("9.21905948384994602")
    assert all(float(f["dif_dos_vias_C_p"]) < 1e-40 for f in filas.values())
    # control negativo: el primo anterior a q_min no supera el umbral
    assert not any(f["control_anterior_cumple"] for f in filas.values())
    with pytest.raises(ValueError):
        cotas_s2([5])


def test_sa_v_constantes_wilson():
    filas = constantes_sa_v([3, 5, 7, 11, 13, 29, 59])
    assert all(f["esperado_k1=p-2_b1=-1/2"] and f["esperado_k2=p-3_b2=1/2"] for f in filas)
    # control: con C(a, k) en lugar de C(2a, k) el primer k no nulo es otro valor
    from math import comb

    p = 11
    b1 = [sum(a * comb(a, k) for a in range(1, p)) % p for k in range(p)]
    assert next(k for k, x in enumerate(b1) if x) != p - 2 or b1[p - 2] != (-pow(2, -1, p)) % p


def test_sa_v_formula_cerrada():
    assert all(f["fallos_formula_cerrada"] == 0 for f in comprobar_sa_v([3, 5]))


@pytest.mark.parametrize(("n", "esperado"), [(6, 2), (15, 9)])
def test_ep_falla_con_p3(n, esperado):
    # la hipótesis p ≥ 5 de E𝔓 es necesaria: con p = 3 la congruencia falla módulo 𝔓³
    assert fallos_ep_p3(n) == esperado


def test_guarda_hdir_pari():
    import cypari2

    with pytest.raises(cypari2.PariError, match="fuera del dominio"):
        pari()("hdir(61, 1)")


@pytest.mark.parametrize("p", [3, 5, 7])
def test_sa_v_pares_b_c(p):
    # (b) v = p² − p − 2 si r₁ ≢ r₂ (mod p); (c) v = p² − 3 si r₁ ≡ r₂ (mod p), r₁ ≠ r₂;
    # r₁ = r₂ da +∞ al cruzar las vías B (nh) y A (hdir): detecta la mutación r → r + p
    f = pares_sa_v(p)
    assert f["fallos"] == 0
    assert f["igual"] == p * (p - 1)
    assert f["mod_p"] == p * (p - 1) * (p - 1)
    assert f["distinto_mod_p"] == p * (p - 1) * p * (p - 2)


@pytest.mark.parametrize(("p", "distintos"), [(3, 9), (7, 49), (5, 23)])
def test_sa_v_e_todos_distintos(p, distintos):
    # (e): p = 3 y p ≥ 7, los p² valores son distintos; control p = 5: H_5(1) = H_5(2)
    f = todos_distintos_p2(p)
    assert f["valores_distintos"] == distintos
    assert f["fallos_LD"] == 0
    if p == 7:
        assert f["v_no_unidades"] == "42" and f["v_unidades"] == "40"
    if p == 5:
        assert f["pares_coincidentes"] == "5-10 15-20"
