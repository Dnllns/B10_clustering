import sys
sys.path.insert(0, "/home/dnllns/proyectos/B10_clustering")
import scripts.p19_exploracion as M
import scripts.test_p19 as T
from _pytest.outcomes import Failed
orig = M.nh
for r0 in range(15):
    def g(n, r0=r0):
        d = dict(orig(n))
        if n == 15:
            v = list(d[r0]); v[0] += 15; d[r0] = tuple(v)
        return d
    M.nh = g
    try:
        T.test_ep_falla_con_p3(15, 9); print(r0, "PASA")
    except (AssertionError, Failed):
        print(r0, "detecta")
M.nh = orig
