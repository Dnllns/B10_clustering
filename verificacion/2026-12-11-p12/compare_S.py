"""S celda a celda: vía del script (teorema S_k mod m, tabla) frente a exp_k literal + RB⁺ literal.
También producto: rb_suma_vec(producto_vec) frente a literal. Todos los n < b^6."""
import sys
from multiprocessing import Pool

import numpy as np

sys.path.insert(0, sys.argv[1])  # copia/ (código de prereg/h18)
sys.path.insert(0, sys.argv[2])  # verificador_p12/ (indep.py)
from indep import exp_k, prod, rb_plus  # noqa: E402
from scripts.simetrias.cifras import producto_vec, rb_suma_exp_k_mod_vec, rb_suma_vec  # noqa: E402


def trozo(args):
    b, k, lo, hi = args
    ns = np.arange(lo, hi, dtype=np.int64)
    if k == 0:  # producto
        v = rb_suma_vec(producto_vec(ns, b), b).tolist()
        lit = [rb_plus(prod(n, b), b) for n in range(lo, hi)]
    else:
        v = rb_suma_exp_k_mod_vec(ns, k, b).tolist()
        lit = [rb_plus(exp_k(n, k, b), b) for n in range(lo, hi)]
    return (b, k, sum(x != y for x, y in zip(v, lit, strict=True)), hi - lo)


if __name__ == "__main__":
    tareas = []
    for b in [4, 5, 6, 7, 8, 9, 11, 12, 13]:
        N = b**6
        paso = 400_000
        for k in (0, 1, 2, 3):
            for lo in range(0, N, paso):
                tareas.append((b, k, lo, min(N, lo + paso)))
    with Pool(12) as p:
        res = p.map(trozo, tareas, chunksize=1)
    agg = {}
    for b, k, bad, n in res:
        a = agg.setdefault((b, k), [0, 0])
        a[0] += bad
        a[1] += n
    for (b, k), (bad, n) in sorted(agg.items()):
        print(f"b={b} {'producto' if k == 0 else 'exp_'+str(k)}: discrepancias {bad} de {n}")
    print("TOTAL discrepancias:", sum(v[0] for v in agg.values()), "de", sum(v[1] for v in agg.values()))
