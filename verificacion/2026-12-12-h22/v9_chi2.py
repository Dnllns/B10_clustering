"""χ² de independencia (L, r) en N_max con los recuentos propios; log10 p con mpmath (sin subdesbordamiento)."""
import sys, csv
import numpy as np
import mpmath as mp
sys.path.insert(0, sys.argv[3])
from v2_recuentos import cortes, BASES
D = np.load(sys.argv[1])
res = {int(f['base']): f for f in csv.DictReader(open(sys.argv[2]))}
mp.mp.dps = 30
for b in BASES:
    m = b - 1; rej, cs, Ls = cortes(b); M = D[f'b{b}']
    T = np.zeros((b, m))
    for s, L in enumerate(Ls):
        for a in range(m):
            T[L, (2 * L - a) % m] += M[s, a]
    t = T[1:]; t = t[:, t.sum(axis=0) > 0]
    n = t.sum(); E = np.outer(t.sum(axis=1), t.sum(axis=0)) / n
    chi = float(((t - E) ** 2 / E).sum()); gl = (t.shape[0] - 1) * (t.shape[1] - 1)
    V = (chi / (n * (min(t.shape) - 1))) ** 0.5
    lp = mp.log10(mp.gammainc(mp.mpf(gl) / 2, mp.mpf(chi) / 2, mp.inf, regularized=True))
    R = res[b]
    print(f"b={b:2d} chi2={chi:.1f} (csv {R['chi2']}) gl={gl} log10p={float(lp):.1f} (csv {R['log10_p']}) V={V:.5f} (csv {R['V_cramer']})")
