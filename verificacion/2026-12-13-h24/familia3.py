import numpy as np
from math import gcd
from functools import lru_cache
@lru_cache(None)
def unid(n):
    u = np.array([x for x in range(1, n) if gcd(x, n) == 1], dtype=np.int64)
    ub = np.array([pow(int(x), -1, n) for x in u], dtype=np.int64)
    return ub, 1/(np.exp(-2j*np.pi*u/n) - 1)
def H(n, r):
    ub, den = unid(n); return complex(np.sum(np.exp(-2j*np.pi*((r*ub) % n)/n)*den))
def F(m, g, t):
    n0 = m//g; s = 0
    for n in range(n0, m+1, n0):
        if m % n == 0 and n > 1: s += H(n, t*(n//n0)**2 % n)/n
    return (m*m*s).real
m = 7*13**3
for g in (13, 169):
    n0 = m//g
    for mult in (13, 169):
        if n0 % mult: continue
        ts = sorted({mult*j % n0 for j in range(1, n0) if gcd(j, 7) == 1 and (mult*j) % n0})
        vals = sorted((round(F(m, g, t), 3), t) for t in ts)
        grupos = {}
        for v, t in vals: grupos.setdefault(round(v, 1), []).append(t)
        rep = [ (v, ts_) for v, ts_ in grupos.items() if len(ts_) > 1]
        print(f'm={m} g={g} t∈{mult}·j: {len(ts)} clases, {len(grupos)} valores; grupos repetidos (hasta 3):', rep[:3])
