"""Bordes fuera del dominio (informativo): b = 3, 4, 10 (bases de prueba del código), b = 31 (m = 30)
y b = 65 (m = 64 = 2^6), con la misma regla de rejilla (b^k >= 10^7) y, para ver la sensibilidad
al tamaño, b = 7 con b^k >= 10^3. Recuento con la criba propia; predicción con li propia."""
import sys, math
from fractions import Fraction
from math import gcd
import numpy as np
import mpmath as mp
sys.path.insert(0, sys.argv[1])
from v2_recuentos import criba_impares

def phi(m): return sum(1 for a in range(1, m + 1) if gcd(a, m) == 1)
def c(L, r, m): return 1 if gcd((2 * L - r) % m, m) == 1 else 0

def rejilla(b, bmin):
    k = 0
    while b**k < bmin: k += 1
    B = b**k
    return [int(Fraction(2 + i, 2) * B) for i in range(2 * b - 2)]

def prim(n, b):
    while n >= b: n //= b
    return n

def pred(b, N):
    m = b - 1; w = [mp.mpf(0)] * (m + 1); j = 1
    while b**j <= N:
        for L in range(1, m + 1):
            lo, hi = L * b**j, min((L + 1) * b**j, N + 1)
            if hi > lo: w[L] += mp.li(hi) - mp.li(lo)
        j += 1
    tot = sum(w); ph = phi(m)
    return [float(sum(w[L] / tot * c(L, r, m) for L in range(1, m + 1)) / ph) for r in range(m)]

mp.mp.dps = 30
casos = [(3, 10**7), (4, 10**7), (10, 10**7), (31, 10**7), (65, 10**7), (7, 10**3), (7, 10**4), (6, 10**3)]
nmax = max(rejilla(b, bm)[-1] for b, bm in casos)
data = {}
for b, bm in casos:
    rej = np.array(rejilla(b, bm), dtype=np.int64)
    pot = np.array([b**j for j in range(0, 64) if b**j <= 4 * int(rej[-1]) * b], dtype=np.int64)
    data[(b, bm)] = (rej, pot, np.zeros((len(rej), b, b - 1), dtype=np.int64))
for ps in criba_impares(nmax):
    for (b, bm), (rej, pot, T) in data.items():
        m = b - 1
        q = ps[(ps > m) & (ps <= rej[-1])]
        if q.size == 0: continue
        L = q // pot[np.searchsorted(pot, q, side='right') - 1]
        r = (2 * L - q % m) % m
        i = np.searchsorted(rej, q, side='left')
        np.add.at(T, (i, L, r), 1)
for (b, bm), (rej, pot, T) in data.items():
    m, ph = b - 1, phi(b - 1)
    T = np.cumsum(T, axis=0)
    # comprobación de la primera cifra con una vía escalar en 2000 primos
    fr = [T[i].sum(axis=0) / T[i].sum() for i in range(len(rej))]
    P = [pred(b, int(N)) for N in rej]
    ratio = max(abs(fr[i][r] - P[i][r]) / max(0.002, 2.5 / math.sqrt(T[i].sum()))
                for i in range(len(rej)) for r in range(m))
    Aobs = max(max(f[r] for f in fr) - min(f[r] for f in fr) for r in range(m))
    Apred = max(max(p[r] for p in P) - min(p[r] for p in P) for r in range(m))
    tab = T[-1]
    p4 = all((tab[L, r] > 0) == (c(L, r, m) == 1) for L in range(1, b) for r in range(m))
    p1 = max(abs(tab[L, r] / tab[L].sum() - c(L, r, m) / ph) / max(0.002, 5 / math.sqrt(ph * tab[L].sum()))
             for L in range(1, b) for r in range(m))
    print(f'b={b:2d} m={m:2d} (2^a: {m & (m-1) == 0}) b^k>={bm:.0e} Nmax={rej[-1]} pi*={T[-1].sum()} | '
          f'A_obs={Aobs:.6f} A_pred={Apred:.6f} | P2 máx d/eps={ratio:.3f} | P1 máx d/eps={p1:.3f} | P4={p4}')
