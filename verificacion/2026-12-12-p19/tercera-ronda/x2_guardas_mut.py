"""Guardas nuevas (hdir en PARI, kloosterman_exps, plegar) y mutaciones en memoria de los tests de
1813e1a. Ninguna llamada llega a calcular H_n ni J_n con n > 60 (centinelas antes de calcular)."""
import sys
sys.path.insert(0, "/home/dnllns/proyectos/B10_clustering")
import numpy as np
import cypari2
import scripts.p19_exploracion as M
import scripts.test_p19 as T
from _pytest.outcomes import Failed

res = []


def corre(nombre, f, *a):
    try:
        f(*a); res.append(f"{nombre}: PASA (no detecta)")
    except (AssertionError, Failed):
        res.append(f"{nombre}: falla (detecta)")
    except Exception as e:  # noqa
        res.append(f"{nombre}: error {type(e).__name__}: {str(e)[:70]}")

# 1) Guardas reales: lanzan con n = 61 (y con n = 1 en hdir)
for nombre, f in [("hdir(61)", lambda: M.pari()("hdir(61,1)")), ("hdir(1)", lambda: M.pari()("hdir(1,0)")),
                  ("kloosterman_exps(61)", lambda: M.kloosterman_exps(61, 1, 1)),
                  ("plegar(61)", lambda: M.plegar(61, np.array([1]), 1)), ("nj(61)", lambda: M.nj(61))]:
    try:
        f(); res.append(f"{nombre}: NO lanza")
    except (ValueError, cypari2.PariError) as e:
        res.append(f"{nombre}: lanza {type(e).__name__} ({str(e).strip()[:60]})")
res.append(f"hdir(60,1) sigue funcionando: {M.pari()('hdir(60,1)') == M.h_pari(60, 1)}")

orig_nh, orig_nj = M.nh, M.nj


def swap(fn, n0, k_of):
    def g(n):
        d = fn(n)
        return d if n != n0 else {s: d[k_of(s) % n] for s in d}
    return g


def mas1(fn, n0, s0, delta):
    def g(n):
        d = dict(fn(n))
        if n == n0:
            v = list(d[s0]); v[0] += delta; d[s0] = tuple(v)
        return d
    return g

# 2) Mutación r → r + p (la que antes pasaba): ahora debe detectarla test_sa_v_pares_b_c
for p in (3, 5, 7):
    M.nh = swap(orig_nh, p * p, lambda r, p=p: r + p)
    corre(f"test_sa_v_pares_b_c({p}) con H_{p*p}(r)→H_{p*p}(r+{p})", T.test_sa_v_pares_b_c, p)
    corre(f"test_sa_v({p}) con H_{p*p}(r)→H_{p*p}(r+{p}) [solo (a): no debe detectar]", T.test_sa_v, p)
    M.nh = orig_nh
# 3) Repetición de w3 (segunda ronda) sobre los tests actuales
M.nj = swap(orig_nj, 13, lambda s: 2 * s); corre("test_lj4_exacto(13) J(s)→J(2s)", T.test_lj4_exacto, 13); M.nj = orig_nj
M.nj = mas1(orig_nj, 11, 3, 22); corre("test_lj4_exacto(11) J_11(3)+1", T.test_lj4_exacto, 11); M.nj = orig_nj
M.nh = swap(orig_nh, 25, lambda r: 2 * r); corre("test_sa_v(5) H_25(r)→H_25(2r)", T.test_sa_v, 5); M.nh = orig_nh
M.nh = mas1(orig_nh, 9, 2, 9); corre("test_sa_v_formula_cerrada H_9(2)+1", T.test_sa_v_formula_cerrada); M.nh = orig_nh
# 4) SA-v (e): mutaciones
M.nh = swap(orig_nh, 49, lambda r: 14 if r == 7 else r); corre("test_sa_v_e(7) con H_49(7):=H_49(14)", T.test_sa_v_e_todos_distintos, 7, 49); M.nh = orig_nh
M.nh = mas1(orig_nh, 49, 21, 49); corre("test_sa_v_e(7) con H_49(21)+1 (rompe LD)", T.test_sa_v_e_todos_distintos, 7, 49); M.nh = orig_nh
M.nh = swap(orig_nh, 5, lambda s: s); corre("test_sa_v_e(5) control intacto", T.test_sa_v_e_todos_distintos, 5, 23); M.nh = orig_nh
def h5_sin(n):
    d = dict(orig_nh(n))
    if n == 25:
        v = list(d[10]); v[0] += 25; d[10] = tuple(v)
    return d
M.nh = h5_sin; corre("test_sa_v_e(5) con la coincidencia 5–10 rota", T.test_sa_v_e_todos_distintos, 5, 23); M.nh = orig_nh
# 5) Guardas: test de mensaje con hdir sustituido por un error distinto (sin calcular nada)
P = M.pari()
P('hdir(n,r)=error("centinela")')
corre("test_guarda_hdir_pari con hdir sin el mensaje de dominio", T.test_guarda_hdir_pari)
P('hdir(n,r)=if(n<2||n>60,error("P19: n fuera del dominio 2..60"));my(T=polcyclo(n));lift(sum(u=1,n-1,if(gcd(u,n)==1,Mod(x^((-r*lift(Mod(u,n)^-1))%n),T)/Mod(x^((-u)%n)-1,T),0)))')
# kloosterman_exps sin guarda: centinela en unidades() antes de calcular
class Centinela(Exception):
    pass
od, ou = M._dominio, M.unidades
M._dominio = lambda n: None
def un(n):
    if n > 60:
        raise Centinela("llegó a calcular")
    return ou(n)
M.unidades = un
corre("test_guarda_en_todas_las_vias[kloosterman_exps] sin guarda", T.test_guarda_en_todas_las_vias, lambda n: M.kloosterman_exps(n, 1, 1))
corre("test_guarda_en_todas_las_vias[plegar] sin guarda", T.test_guarda_en_todas_las_vias, lambda n: M.plegar(n, np.array([1]), 1))
M._dominio, M.unidades = od, ou
print("\n".join(res))
