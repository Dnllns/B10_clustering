"""Controles negativos de scripts/test_p19.py: se altera un dato EN MEMORIA y se mira si el test falla.
No escribe en el proyecto (PYTHONDONTWRITEBYTECODE=1)."""
import sys
sys.path.insert(0, "/home/dnllns/proyectos/B10_clustering")
import scripts.p19_exploracion as M
import scripts.test_p19 as T

orig_nh, orig_nj = M.nh, M.nj


def mut(fn, n_obj, key, delta_const):
    def g(n):
        d = dict(fn(n))
        if n == n_obj:
            v = list(d[key]); v[0] += delta_const; d[key] = tuple(v)
        return d
    return g


def corre(nombre, f, *a):
    try:
        f(*a)
        return f"{nombre}: PASA (el test NO detecta la alteración)"
    except (AssertionError, __import__("_pytest.outcomes").outcomes.Failed):
        return f"{nombre}: falla (detecta)"
    except Exception as e:  # noqa
        return f"{nombre}: error {type(e).__name__}: {e}"

res = []
# 1) lema J: J_7(3) + 1  (2p·J → +14)
T.nj = mut(orig_nj, 7, 3, 14); res.append(corre("test_lema_J(7) con J_7(3)+1", T.test_lema_J, 7)); T.nj = orig_nj
# 2) E𝔓: J_5(2) + 1 dentro de expansion_min_v (n = 35, p = 7)
M.nj = mut(orig_nj, 5, 2, 10); res.append(corre("test_expansion_E(35,7) con J_5(2)+1", T.test_expansion_E, 35, 7)); M.nj = orig_nj
# 2b) E𝔓: H_7(1) + 1 (n = 35, p = 5)
M.nh = mut(orig_nh, 7, 1, 7); res.append(corre("test_expansion_E(35,5) con H_7(1)+1", T.test_expansion_E, 35, 5)); M.nh = orig_nh
# 3) LD₂: J_5(1) + 1 (n = 15 y 25 lo usan; test con n = 25)
T.nj = mut(orig_nj, 5, 1, 10); res.append(corre("test_ld2(25) con J_5(1)+1", T.test_ld2, 25)); T.nj = orig_nj
# 4) valores distintos: H_49(3) := H_49(2)
def dup(n):
    d = dict(orig_nh(n))
    if n == 49:
        d[3] = d[2]
    return d
T.nh = dup; res.append(corre("test_valores_distintos con H_49(3)=H_49(2)", T.test_valores_distintos_n_coprimo_30)); T.nh = orig_nh
# 5) control p = 5: J_5(1) := 1
T.nj = mut(orig_nj, 5, 1, 10); res.append(corre("test_lema_J_control_p5 con J_5(1)=1", T.test_lema_J_control_p5)); T.nj = orig_nj
# 6) triángulo: H_15(4) + 1 (tarea4 compara con nh del módulo)
M.nh = mut(orig_nh, 15, 4, 15); res.append(corre("test_multiplicatividad con H_15(4)+1", T.test_multiplicatividad_triangulo_y_k)); M.nh = orig_nh
# 7) Salié: H_25(7) + 1
T.nh = mut(orig_nh, 25, 7, 25); res.append(corre("test_salie_p2(5) con H_25(7)+1", T.test_salie_p2, 5, True)); T.nh = orig_nh
# 8) guarda: _dominio sin efecto
orig_dom = T._dominio
T._dominio = lambda n: None; res.append(corre("test_dominio_guarda con _dominio vacío", T.test_dominio_guarda)); T._dominio = orig_dom
# 9) guarda real: nj(61) y nh(61) deben lanzar ANTES de calcular
for f in (M.nh, M.nj):
    try:
        f(61); res.append(f"{f.__name__}(61): NO lanza")
    except ValueError as e:
        res.append(f"{f.__name__}(61): lanza ValueError ({e})")
# 10) qué funciones que calculan H no pasan por la guarda (inspección, sin llamarlas con n > 60)
import inspect
for nombre in ("h_fft", "h_directa", "h_ld", "tarea6", "tarea1"):
    src = inspect.getsource(getattr(M, nombre))
    res.append(f"{nombre}: {'llama a _dominio/nh' if ('_dominio' in src or 'nh(' in src) else 'SIN guarda'}")
print("\n".join(res))
