"""Fracción de primos <= N con primera cifra 1 en base 10, en N = 10^k y N = 2·10^k (k = 7, 8, 9).
Vía A: primepi de PARI. Vía B: criba propia solo-impares (v2_recuentos.criba_impares).
Vía C: aproximación con li para k grandes (tendencia hacia el límite). Sin aleatoriedad."""
import sys
import numpy as np
import cypari2, mpmath as mp
sys.path.insert(0, sys.argv[1])
from v2_recuentos import criba_impares

pari = cypari2.Pari(); pari.allocatemem(2 * 10**9, silent=True)
pp = lambda x: int(pari.primepi(x))
resA = {}
for k in (7, 8, 9):
    n1 = sum(pp(2 * 10**j - 1) - pp(10**j - 1) for j in range(k))
    t1 = n1 / pp(10**k)
    n2 = n1 + pp(2 * 10**k - 1) - pp(10**k - 1)
    t2 = n2 / pp(2 * 10**k)
    resA[k] = (n1, pp(10**k), n2, pp(2 * 10**k))
    print(f'PARI k={k}: pi_1(10^k)={n1} pi(10^k)={pp(10**k)} frac={t1:.6f} | pi_1(2·10^k)={n2} pi(2·10^k)={pp(2*10**k)} frac={t2:.6f}')

# vía B: criba propia hasta 2·10^9
cortes = sorted({10**k for k in (7, 8, 9)} | {2 * 10**k for k in (7, 8, 9)})
uno = {c: 0 for c in cortes}; tot = {c: 0 for c in cortes}
lead1 = []
for j in range(0, 10):
    lead1.append((10**j, 2 * 10**j))
for ps in criba_impares(2 * 10**9):
    # primera cifra 1  <=>  p en algún [10^j, 2·10^j)
    es1 = np.zeros(ps.size, dtype=bool)
    for lo, hi in lead1:
        es1 |= (ps >= lo) & (ps < hi)
    for cN in cortes:
        sel = ps <= cN
        tot[cN] += int(sel.sum()); uno[cN] += int((es1 & sel).sum())
for k in (7, 8, 9):
    a, b = 10**k, 2 * 10**k
    ok = (uno[a], tot[a], uno[b], tot[b]) == resA[k]
    print(f'criba k={k}: frac(10^k)={uno[a]/tot[a]:.6f} frac(2·10^k)={uno[b]/tot[b]:.6f}  igual a PARI: {ok}')

# vía C: li (aproximación de pi) para k grandes: tendencia
mp.mp.dps = 50
def frac_li(k, t):
    N = t * mp.mpf(10)**k
    num = sum(mp.li(min(2 * mp.mpf(10)**j, N)) - mp.li(mp.mpf(10)**j) for j in range(1, k + 1) if mp.mpf(10)**j < N)
    return num / (mp.li(N) - mp.li(10))
for k in (9, 12, 20, 50, 100, 1000, 10000):
    print(f'li k={k}: frac(10^k)≈{float(frac_li(k,1)):.6f}  frac(2·10^k)≈{float(frac_li(k,2)):.6f}')
print('límites propuestos: 1/9 =', 1/9, ' 5/9 =', 5/9, ' | Glunz: 1/5 = 0.2, 1/2 = 0.5')
