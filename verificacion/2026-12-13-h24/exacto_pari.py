import sys, time; sys.path.insert(0, '.')
import numpy as np, cypari2
from math import gcd
from sympy import divisors, divisor_sigma
from nucleo_v import vec_exacto
pari = cypari2.Pari(); pari.allocatemem(4*10**9)
def rep(m, g, t):
    # par (g, g*t) realiza la clase (g, t); compruebo
    a, c = g % m, (g * t) % m
    gg = gcd(gcd(a, c), m); n0 = m // gg
    assert gg == g and ((a // gg) * (c // gg)) % n0 == t % n0
    return a, c
for m in map(int, sys.argv[1:]):
    t0 = time.time(); phi = pari.polcyclo(m); valores = {}; ceros = []
    cls = [(g, t) for g in divisors(m) for t in range(m // g)]
    assert len(cls) == divisor_sigma(m)
    for g, t in cls:
        a, c = rep(m, g, t)
        k = str(pari.lift(pari.Mod(pari.Polrev([int(x) for x in vec_exacto(m, a, c)]), phi)))
        valores.setdefault(k, []).append((g, t))
        if k == '0': ceros.append((g, t))
    col = [v for v in valores.values() if len(v) > 1]
    print(m, 'sigma', len(cls), 'valores exactos', len(valores), 'ceros', ceros, 'colisiones', col, f'{time.time()-t0:.0f}s', flush=True)
