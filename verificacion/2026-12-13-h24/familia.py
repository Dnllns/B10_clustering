import numpy as np
from math import gcd
from sympy import primerange, totient, factorint
def H(n, r):
    u = np.array([x for x in range(1, n) if gcd(x, n) == 1], dtype=np.int64)
    ub = np.array([pow(int(x), -1, n) for x in u], dtype=np.int64)
    eta = lambda e: np.exp(-2j*np.pi*(e % n)/n)
    return complex(np.sum(eta(r*ub)/(eta(u)-1)))
def Fclase(m, g, t):
    """T1 numérico (g < m)."""
    n0 = m//g; s = 0
    for n in range(n0, m+1, n0):
        if m % n == 0 and n > 1:
            s += H(n, t*(n//n0)**2 % n)/n
    return m*m*s
# 1) la familia [p, p j], m = n'·p², p ≡ -1 mod n'
for (np_, p) in [(7,13),(7,41),(11,43),(13,103),(3,5),(4,3),(8,7)]:
    m = np_*p*p
    vals = [Fclase(m, p, p*j % (p*np_)) for j in range(1, np_) ]
    pred = m*m*(p-1)/(p*np_)*np.array([-(sum(np.exp(2j*np.pi*j*u/np_) for u in range(1,np_) if gcd(u,np_)==1)).real for j in range(1,np_)])
    print(m, (np_, p), 'p mod n\' =', p % np_, 'valores:', np.round(np.real(vals),4).tolist(), '| pred -(p-1)m c_n\'(j)/n\'... :', np.round(pred,4).tolist())
