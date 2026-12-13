"""Tests del preregistro H24 (scripts/p19_h24_c1_nuevo.py). Ningún test calcula F, H_n ni la FFT
en un m del dominio de prueba ni en un m con un divisor reservado: solo se cuentan el dominio, los
parámetros (ℓ, r) y los teoremas aplicables, y se comprueba con un centinela que la guarda salta
ANTES de calcular. Las funciones de cálculo de p18_nucleo (sin guarda propia) se usan solo a
través del fixture `nucleo`, que les antepone la guarda de H24."""

from math import gcd
from types import SimpleNamespace

import numpy as np
import pytest

from scripts import p18_nucleo
from scripts import p19_h24_c1_nuevo as h
from scripts.p18_nucleo import clase

H_MOD_ORIGINAL = h.h_mod


@pytest.fixture
def nucleo():
    """f_bruto, reducir y valores_por_clase de p18_nucleo con la guarda de H24 delante."""

    def f_bruto(m, a, c):
        h._guarda(m)
        return p18_nucleo.f_bruto(m, a, c)

    def valores_por_clase(m):
        h._guarda(m)
        return p18_nucleo.valores_por_clase(m)

    def reducir(m, v):
        h._guarda(m)
        return p18_nucleo.reducir(m, v)

    return SimpleNamespace(f_bruto=f_bruto, valores_por_clase=valores_por_clase, reducir=reducir)


class CalculoProhibido(AssertionError):
    pass


@pytest.fixture
def centinela(monkeypatch):
    """Sustituye toda pieza de cálculo por un centinela que falla si se llega a llamar."""

    def prohibido(*_a, **_k):
        raise CalculoProhibido("se ha empezado a calcular antes de que salte la guarda")

    for nombre in ("v0", "matmul_mod", "mapa_clases", "reducciones", "unidades", "h_mod"):
        monkeypatch.setattr(h, nombre, prohibido)
    monkeypatch.setattr(h.np.fft, "fft2", prohibido)
    monkeypatch.setattr(h.np, "bincount", prohibido)
    monkeypatch.setattr(p18_nucleo, "f_bruto", prohibido)


# ---------------------------------------------------------------- dominio y teoremas (sin F)


def test_dominio_recuento_y_propiedades():
    d1, d2 = h.comprobar_dominio()
    assert (len(d1), len(d2)) == (h.N_D1, h.N_D2) == (195, 195)
    assert h.M_MAX == 2047 and min(d1 + d2) == 502 and max(d1 + d2) == 2047 < 2**11
    assert not {539, 1001, 1309} & set(d1) and 2002 not in d2
    assert {529, 841, 961, 1331, 1849} <= set(d1) and 1089 not in d1  # 33² tiene el factor 3
    assert (sum(d1), sum(d2)) == (254811, 246922)  # Wolfram
    assert all(h.reservado(m) for m in d1 + d2)
    assert not any(h.reservado(m) for m in (497, 539, 1001, 1309, 2002, 25, 77))


def test_teoremas_aplicables_en_el_dominio():
    d1, d2 = h.dominio()
    p2 = [m for m in d1 + d2 if "TEO_p2" in h.teoremas(m)]
    s2 = {m for m in d1 + d2 if "TEO_S2" in h.teoremas(m)}
    s3 = [m for m in d1 + d2 if "TEO_S3" in h.teoremas(m)]
    assert p2 == [529, 841, 961, 1369, 1681, 1849]
    # umbral de S2: q_min(17) = 37, q_min(19) = 41, q_min(23) = 53, q_min(29) = 71
    assert 17 * 37 in s2 and 17 * 31 not in s2
    assert 19 * 41 in s2 and 19 * 37 not in s2
    assert 23 * 53 in s2 and 23 * 47 not in s2
    assert not any(m % 29 == 0 or m % 31 == 0 for m in s2)  # 29·71 = 2059 > M_MAX
    assert all(m // 2 > 250 for m in s3) and all(m % 2 == 0 for m in s3)
    assert len(s3) == sum(1 for m in d2 if h.libre_de_cuadrados(m) and len(h.factorint(m)) == 2)
    assert (len(p2), len(s2), len(s3)) == (6, 138, 119)
    tres = [m for m in d1 if len(h.factorint(m)) >= 3]
    assert tres == [1463, 1547, 1729, 1771]


@pytest.mark.parametrize(
    ("m", "esperado"),
    [(49, {"TEO_p2"}), (77, {"TEO_S2"}), (143, set()), (194, {"TEO_S3"}), (25, set())],
)
def test_teoremas_fuera_del_dominio(m, esperado):
    assert set(h.teoremas(m)) == esperado


# ---------------------------------------------------------------- guarda


def _llamadas(m):
    lista = [(1, 0)]
    return [
        lambda: h.comprobar(m),
        lambda: h.f_fft(m),
        lambda: h.f_exacto(m, 1, 1),
        lambda: h.f_mod_todos(m, 1000000007, 1),
        lambda: h.f_t1_mod(m, 1000000007, 1, lista),
        lambda: H_MOD_ORIGINAL(m, 1000000007, 1),
    ]


@pytest.mark.parametrize("m", [527, 529, 502, 1094, 1331, 1463, 2042])
def test_guarda_bloquea_el_dominio(m, centinela):
    for llamada in _llamadas(m):
        with pytest.raises(PermissionError):
            llamada()


@pytest.mark.parametrize(("m", "divisor"), [(1004, 502), (2001, 667), (1506, 502), (1581, 527)])
def test_guarda_bloquea_divisores_reservados(m, divisor, centinela):
    """m no reservado con un divisor reservado: la guarda salta antes de calcular nada."""
    assert not h.reservado(m)
    assert divisor in h.divisores_reservados(m)
    for llamada in _llamadas(m):
        with pytest.raises(PermissionError):
            llamada()


def test_centinela_detecta_el_calculo(centinela):
    """Control del espía: en un m permitido, el cálculo llega al centinela."""
    for llamada in _llamadas(25):
        with pytest.raises(CalculoProhibido):
            llamada()


def test_guarda_deja_pasar_lo_usado():
    for m in (25, 77, 1001, 1309, 2002, 2010):
        assert h.divisores_reservados(m) == []
        h._guarda(m)


# ---------------------------------------------------------------- aritmética de la vía A


def test_matmul_mod_exacto():
    rng = np.random.default_rng(h.SEMILLA)
    ell = 1000000007
    a = rng.integers(0, ell, size=(37, 53), dtype=np.int64)
    b = rng.integers(0, ell, size=(53, 29), dtype=np.int64)
    ref = [
        [sum(int(a[i, k]) * int(b[k, j]) for k in range(53)) % ell for j in range(29)]
        for i in range(37)
    ]
    assert h.matmul_mod(a, b, ell).tolist() == ref


@pytest.mark.parametrize("m", [21, 25, 77, 154, 194])
def test_reducciones(m):
    red = h.reducciones(m)
    assert len(red) == 4 and len({e for e, _, _ in red}) == 2
    for ell, k, r in red:
        assert h.L_MIN < ell < h.L_TOPE and ell % m == 1
        assert pow(r, m, ell) == 1
        assert all(pow(r, m // q, ell) != 1 for q in h.factorint(m))
        assert gcd(k, m) == 1 and (k == 1 or k * k % m != 1)


@pytest.mark.parametrize("m", [12, 25, 30, 49, 77])
def test_mapa_de_clases_igual_a_clase(m):
    ids, lista, _, _ = h.mapa_clases(m)
    assert all(lista[int(ids[a, c])] == clase(m, a, c) for a in range(m) for c in range(m))
    assert h.realizacion(m, ids, lista)


@pytest.mark.parametrize("m", [21, 30, 35])
def test_via_a_coincide_con_p18_nucleo(m, nucleo):
    """Tercera vía: el vector exacto de p18_nucleo (f_bruto) reducido en F_ℓ = A1, par a par."""
    for ell, _, r in h.reducciones(m)[:2]:
        mat = h.f_mod_todos(m, ell, r)
        for a in range(m):
            for c in range(m):
                assert h.evaluar_mod(nucleo.f_bruto(m, a, c), ell, r) == int(mat[a, c])


@pytest.mark.parametrize("m", [25, 35, 55])
def test_particion_pari_igual_a_flint(m, nucleo):
    fila, _ = h.comprobar(m)
    vals = nucleo.valores_por_clase(m)  # flint, p18_nucleo
    assert fila["valores"] == len(set(vals.values()))
    _, lista, fa, fc = h.mapa_clases(m)
    pari_vals = [
        h.reducir_pari(m, h.f_exacto(m, int(fa[i]), int(fc[i]))) for i in range(len(lista))
    ]
    for i in range(len(lista)):
        for j in range(i):
            assert (pari_vals[i] == pari_vals[j]) == (vals[lista[i]] == vals[lista[j]])
    assert all(
        nucleo.reducir(m, nucleo.f_bruto(m, int(fa[i]), int(fc[i]))) == vals[lista[i]]
        for i in range(5)
    )


def test_fixture_nucleo_tiene_guarda(nucleo):
    for m in (527, 1004):
        with pytest.raises(PermissionError):
            nucleo.f_bruto(m, 1, 1)
        with pytest.raises(PermissionError):
            nucleo.valores_por_clase(m)


# ---------------------------------------------------------------- controles


def test_control_negativo_25():
    fila, coinc = h.comprobar(25)
    assert fila["C1_dist"] is False and fila["T1_ctrl"] is True and fila["valores"] == 27
    grupos = {str(c["clases"]) for c in coinc}
    assert {"[1,5] [1,10]", "[1,15] [1,20]"} <= grupos
    assert fila["g1_distintas_no_nulas"] is False


def test_control_negativo_55_y_98():
    f55, c55 = h.comprobar(55)
    assert f55["C1_dist"] is False and f55["valores"] == 72 - 4 and len(c55) == 4
    f98, _ = h.comprobar(98)
    assert f98["C1_dist"] is False and f98["C1_cero"] is True


def test_control_negativo_ceros_21():
    fila, _ = h.comprobar(21)
    assert fila["C1_cero"] is False and fila["ceros"] == "[1,14] [7,2]"


def test_control_negativo_unidades_32():
    fila, _ = h.comprobar(32)
    assert fila["unidades_distintas"] is False


@pytest.mark.parametrize("m", [49, 77, 121, 154, 194])
def test_controles_positivos(m):
    fila, _ = h.comprobar(m)
    assert fila["C1"] is True and fila["discrepancias_AB"] == 0
    assert all(fila[t] is True for t in h.teoremas(m))
    assert float(str(fila["err_B_exacto"])) < float(str(fila["tol_B"])) / 100
    assert float(str(fila["constancia_max_B"])) < float(str(fila["tol_B"]))


def test_mutaciones_hacen_saltar_las_comprobaciones():
    assert h.comprobar(77, "A1_par")[0]["T1_ctrl"] is False
    f = h.comprobar(77, "V0")[0]
    assert int(str(f["fallos_T1_A"])) > 0 and f["T1_ctrl"] is False
    assert int(str(h.comprobar(25, "B")[0]["discrepancias_AB"])) > 0
    f = h.comprobar(77, "huella")[0]
    assert (f["colisiones_espurias"], f["huellas_nulas"], f["ceros"], f["C1"]) == (1, 1, "", True)


def test_t1_roto_deja_teoremas_no_evaluables():
    """Con T1_ctrl roto (mutación A1_par), TEO_*, g1 y unidades quedan vacías y NO_EVALUABLE;
    control: el mismo m sin mutar da CUMPLE."""
    for m, teo in ((77, "TEO_S2"), (49, "TEO_p2"), (194, "TEO_S3")):
        f = h.comprobar(m, "A1_par")[0]
        assert f["T1_ctrl"] is False
        assert f[teo] == f["g1_distintas_no_nulas"] == f["unidades_distintas"] == ""
        v = h.veredictos([f])
        assert v[teo] == v["C1"] == v["C1_dist"] == v["C1_cero"] == "NO_EVALUABLE"
        assert h.veredictos([h.comprobar(m)[0]])[teo] == "CUMPLE"


def test_controles_completos():
    ctl = h.controles()
    assert ctl and all(c["ok"] for c in ctl)


# ---------------------------------------------------------------- veredictos y preregistro


def _fila(**kw):
    base = {
        "C1_dist": True,
        "C1_cero": True,
        "C1": True,
        "T1_ctrl": True,
        "discrepancias_AB": 0,
    }
    return {**base, **kw}


def test_veredictos_pueden_fallar():
    assert h.veredictos([_fila(), _fila()])["C1"] == "CUMPLE"
    v = h.veredictos([_fila(), _fila(C1_dist=False, C1=False)])
    assert v["C1_dist"] == "FALLA" and v["C1"] == "FALLA" and v["C1_cero"] == "CUMPLE"
    assert h.veredictos([_fila(discrepancias_AB=1)])["AB"] == "FALLA"
    assert h.veredictos([_fila(TEO_p2=False)])["TEO_p2"] == "FALLA"
    assert h.veredictos([_fila()])["TEO_S2"] == "SIN_DATOS"
    v = h.veredictos([_fila(), _fila(T1_ctrl=False, C1_dist="", C1_cero="", C1="")])
    assert v["T1_ctrl"] == "FALLA" and v["C1"] == "NO_EVALUABLE"
    v = h.veredictos([_fila(TEO_p2=True), _fila(T1_ctrl=False, TEO_p2="", C1="")])
    assert v["TEO_p2"] == "NO_EVALUABLE"
    v = h.veredictos([_fila(TEO_p2=False), _fila(T1_ctrl=False, TEO_p2="", C1="")])
    assert v["TEO_p2"] == "FALLA"  # un fallo evaluable domina


def test_tabla_de_parametros_fijada():
    d1, d2 = h.dominio()
    filas, sha = h.tabla_parametros(d1 + d2)
    assert len(filas) == 4 * 390 and sha == h.SHA256_PARAMETROS


def test_texto_del_nodo():
    t = h.texto_nodo()
    assert "(195 módulos)" in str(t["dominio"]) and str(t["dominio"]).count("195 módulos") == 2
    assert "total 390" in str(t["dominio"]) and h.SHA256_PARAMETROS in str(t["variables"])
    assert set(t) == {
        "etiqueta",
        "prediccion",
        "criterio_refutacion",
        "dominio",
        "variables",
        "observaciones",
    }
    assert "1004" in str(t["observaciones"]) and "heurística" in str(t["variables"])


def test_ejecutar_fija_los_tres_archivos():
    assert set(h.ARCHIVOS_FIJADOS) == {
        "scripts/p19_h24_c1_nuevo.py",
        "scripts/p18_nucleo.py",
        "scripts/p19_exploracion.py",
    }
    assert all((h.RAIZ / a).is_file() for a in h.ARCHIVOS_FIJADOS)
