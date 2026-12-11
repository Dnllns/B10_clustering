"""Bordes fuera del dominio declarado (informativo): b = 3, 4; n0 = 1; offset = b² + 1; w = h = b²."""
import sys
from fractions import Fraction

sys.argv = ["x", "/tmp/claude-1000/s/558474956139/scratchpad/verificador_h19/copia"]
src = open("h19_indep.py").read().replace('if __name__ == "__main__":\n    main()', "")
exec(src)


def caso_gen(b, W, n0, w, off):
    m = b - 1
    A = (m + 2) * m * (m - 1) // 2
    rb = lambda x: rb_menos(x, b)  # noqa: E731
    cl = gen_matrix_list(lambda n: n, rb, n0, w, w, W * W, off)
    SM = build_supermatrix(W, W, cl)
    vi = vl = 0
    hist = {}
    for I in range(W):
        for J in range(W):
            c = I * W + J
            sig, R = reduce_matrix_con_suma(SM[I][J], rb)
            T = rb(c)
            tau = 2 * m if c == 0 else T
            vi += sig != A + tau
            if b % 2:
                pred = (m - 2 - T) % m
            else:
                pred = (m - 1 - T) % m if tau >= (m - 1) // 2 else (m - 3 - T) % m
            vl += R != pred
            hist[(T % m, R % m)] = hist.get((T % m, R % m), 0) + 1
    fits = {(a, be): sum(v for (t, r), v in hist.items() if (a * t + be) % m == r)
            for a in range(m) for be in range(m)}
    best = max(fits.values())
    return vi, vl, Fraction(best, W * W), sorted(k for k, v in fits.items() if v == best)[:3]


for b in (3, 4):
    for W in (b, 2 * b):
        print(f"b={b} W={W} (fuera: b ≤ 4):", caso_gen(b, W, 0, b, b * b))
for b in (15, 16):
    print(f"b={b} W={b} n0=1:", caso_gen(b, b, 1, b, b * b))
    print(f"b={b} W={b} offset=b²+1:", caso_gen(b, b, 0, b, b * b + 1))
for b in (7, 8):
    print(f"b={b} W={b} w=h=b², offset=b⁴:", caso_gen(b, b, 0, b * b, b**4))
