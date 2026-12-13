"""Controles negativos de los tests nuevos de test_p19.py (ffc233a), con mutaciones EN MEMORIA.
Para la guarda se usa un centinela que salta ANTES de cualquier cálculo: no se calcula n = 61."""
import sys
sys.path.insert(0, "/home/dnllns/proyectos/B10_clustering")
import scripts.p19_exploracion as M
import scripts.test_p19 as T
from _pytest.outcomes import Failed

orig_nh, orig_nj = M.nh, M.nj
res = []


def corre(nombre, f, *a):
    try:
        f(*a)
        res.append(f"{nombre}: PASA (no detecta)")
    except (AssertionError, Failed):
        res.append(f"{nombre}: falla (detecta)")
    except Exception as e:  # noqa
        res.append(f"{nombre}: error {type(e).__name__}: {str(e)[:80]}")


def swap(fn, n0, k_of):
    """Sustituye el valor en s por el valor en k_of(s) para el nivel n0."""
    def g(n):
        d = fn(n)
        if n != n0:
            return d
        return {s: d[k_of(s) % n] for s in d}
    return g

# LJ4 exacto: J_13(s) := J_13(2s) (mantiene v = 4 pero cambia el coeficiente s²)
M.nj = swap(orig_nj, 13, lambda s: 2 * s); corre("test_lj4_exacto(13) con J_13(s)→J_13(2s)", T.test_lj4_exacto, 13); M.nj = orig_nj
# LJ4 exacto: J_11(3) + 1
def mas1(fn, n0, s0, delta):
    def g(n):
        d = dict(fn(n))
        if n == n0:
            v = list(d[s0]); v[0] += delta; d[s0] = tuple(v)
        return d
    return g
M.nj = mas1(orig_nj, 11, 3, 22); corre("test_lj4_exacto(11) con J_11(3)+1", T.test_lj4_exacto, 11); M.nj = orig_nj
# LJ4 formal: 480 → 240 en la salida
orig_cf = M.coeficientes_formales_J
T.coeficientes_formales_J = lambda: [dict(f, menos_CT=f["menos_CT"].replace("480", "240")) for f in orig_cf()]
corre("test_lj4_formal con −s²/240", T.test_lj4_formal); T.coeficientes_formales_J = orig_cf
# SA-v (a): H_25(r) → H_25(2r) (cambia r mod p)
M.nh = swap(orig_nh, 25, lambda r: 2 * r); corre("test_sa_v(5) con H_25(r)→H_25(2r)", T.test_sa_v, 5); M.nh = orig_nh
# SA-v (a): H_25(r) → H_25(r+5) (misma clase mod p): (a) NO debe detectarlo; (c) sí lo detectaría
M.nh = swap(orig_nh, 25, lambda r: r + 5); corre("test_sa_v(5) con H_25(r)→H_25(r+5) [solo afecta a (c)]", T.test_sa_v, 5); M.nh = orig_nh
# fórmula cerrada: H_9(2) + 1
M.nh = mas1(orig_nh, 9, 2, 9); corre("test_sa_v_formula_cerrada con H_9(2)+1", T.test_sa_v_formula_cerrada); M.nh = orig_nh
# Wilson: constantes alteradas (k1 desplazado)
orig_cs = M.constantes_sa_v
T.constantes_sa_v = lambda ps: [dict(f, **{"esperado_k1=p-2_b1=-1/2": 0}) if f["p"] == 13 else f for f in orig_cs(ps)]
corre("test_sa_v_constantes_wilson con p=13 alterado", T.test_sa_v_constantes_wilson); T.constantes_sa_v = orig_cs
# E𝔓 con p = 3: H_15(1) + 1
M.nh = mas1(orig_nh, 15, 1, 15); corre("test_ep_falla_con_p3(15) con H_15(1)+1", T.test_ep_falla_con_p3, 15, 9); M.nh = orig_nh
# control LD₂ sin resta: si nj(15) cumpliera la relación sin resta, el test debe fallar
import numpy as np
def nj_fake(n):
    d = dict(orig_nj(n))
    if n == 15:
        for s in range(1, 5):
            d[3 * s % 15] = M.reducir(15, 27 * M.emb(15, 5, orig_nj(5)[s]))
    return d
T.nj = nj_fake; corre("test_ld2_control_sin_resta con J_15 falseado", T.test_ld2_control_sin_resta); T.nj = orig_nj
# control de FFT: h_fft devolviendo H(−r)
orig_fft = T.h_fft
T.h_fft = lambda n: orig_fft(n)[(-np.arange(n)) % n]; corre("test_fft_directa_ld(7) con h_fft invertida", T.test_fft_directa_ld, 7); T.h_fft = orig_fft
# control valores distintos: n = 5 sin coincidencias
T.nh = lambda n: ({r: (r,) for r in range(5)} if n == 5 else orig_nh(n)); corre("test_valores_distintos con H_5 sin coincidencias", T.test_valores_distintos_n_coprimo_30); T.nh = orig_nh

# Guarda: _dominio anulado + centinela en unidades()/pari() que salta antes de calcular nada
class Centinela(Exception):
    pass
orig_dom, orig_un, orig_pari = M._dominio, M.unidades, M.pari
M._dominio = lambda n: None
def un(n):
    if n > 60:
        raise Centinela("llegó a calcular")
    return orig_un(n)
M.unidades = un
def pa():
    raise Centinela("llegó a PARI")
M.pari = pa
for i, fn in enumerate([M.h_fft, M.h_directa, M.h_ld, lambda n: M.h_pari(n, 1)]):
    corre(f"test_guarda_en_todas_las_vias[{['h_fft','h_directa','h_ld','h_pari'][i]}] sin guarda", T.test_guarda_en_todas_las_vias, fn)
M._dominio, M.unidades, M.pari = orig_dom, orig_un, orig_pari
print("\n".join(res))
