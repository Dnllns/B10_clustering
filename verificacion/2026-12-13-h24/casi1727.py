import sys; sys.path.insert(0, '.')
import numpy as np, scipy.fft, cypari2, mpmath as mp
from math import gcd
from nucleo_v import clase_ids, vec_exacto
pari = cypari2.Pari(); pari.allocatemem(4*10**9)
m = 1727
g, t = clase_ids(m)
key = g * 4096 + t
uk, idx = np.unique(key.ravel(), return_index=True)
ra, rc = np.divmod(idx, m)
Ff = scipy.fft.fft2(((np.arange(m)[:, None]*np.arange(m)[None, :]) % m).astype(float)).real
vb = Ff[ra, rc]; o = np.argsort(vb); d = np.diff(vb[o]); k = int(np.argmin(d))
i1, i2 = o[k], o[k+1]
c1 = (int(uk[i1]//4096), int(uk[i1] % 4096)); c2 = (int(uk[i2]//4096), int(uk[i2] % 4096))
print('par más cercano:', c1, c2, vb[i1], vb[i2], d[k])
phi = pari.polcyclo(m)
v1 = vec_exacto(m, int(ra[i1]), int(rc[i1])); v2 = vec_exacto(m, int(ra[i2]), int(rc[i2]))
dif = pari.lift(pari.Mod(pari.Polrev([int(x) for x in v1 - v2]), phi))
print('diferencia exacta es 0:', dif == 0)
with mp.workdps(60):
    val = mp.fsum(int(x)*mp.cospi(mp.mpf(2*e)/m) for e, x in enumerate(v1-v2) if x)
print('diferencia (mpmath 60 díg.):', mp.nstr(val, 20))
