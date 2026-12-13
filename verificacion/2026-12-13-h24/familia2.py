import numpy as np
from math import gcd
def Htab(n, rs):
    u = np.array([x for x in range(1, n) if gcd(x, n) == 1], dtype=np.int64)
    ub = np.array([pow(int(x), -1, n) for x in u], dtype=np.int64)
    den = 1/(np.exp(-2j*np.pi*u/n) - 1)
    return {r: complex(np.sum(np.exp(-2j*np.pi*((r*ub) % n)/n)*den)) for r in rs}
def clase_p(np_, p):
    m = np_*p*p
    js = [j for j in range(1, np_) if gcd(j, np_) == 1]
    A = Htab(p*np_, [(p*j) % (p*np_) for j in js]); B = Htab(m, [(p**3*j) % m for j in js])
    return m, {j: (m*m*(A[(p*j) % (p*np_)]/(p*np_) + B[(p**3*j) % m]/m)).real for j in js}
for np_, p in [(77, 43), (7, 29), (11, 23)]:
    m, v = clase_p(np_, p)
    vals = np.array(list(v.values()))
    srt = np.sort(vals); d = np.diff(srt)
    print(m, f"n'={np_} p={p} p mod n'={p%np_} p^2 mod n'={p*p%np_}", 'clases', len(vals), 'valores distintos (tol 1e-3·|F|·1e-9):', int(np.sum(d > 1e-9*abs(srt).max()))+1, 'dif min', d.min())
    if np_ == 77:
        j = 2; print('  ej.: F[p,p·2] =', v[2], ' F[p,p·(2p mod 77)] =', v[(2*p) % 77])
