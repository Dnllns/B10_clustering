import sys; sys.path.insert(0,'.')
from nucleo import *
from itertools import combinations
import time
t0=time.time()
def emb(h, n, e):
    P = pari('lift')(h)
    X = pari(f"Mod(x, polcyclo({n}))")**e
    return pari('subst')(P, 'x', X)
casos=fallos=0; ctrl_detect=ctrl_tot=0
for n in range(4, 61):
    for e in divs(n):
        if e < 2 or n//e < 2: continue
        np_ = n//e
        P=[p for p in fac(e) if np_ % p]
        for s in range(np_):
            izq = H_exacto(n, e*s % n)
            der = pari(0); der_bad = pari(0)
            for k in range(len(P)+1):
                for fs in combinations(P,k):
                    f=1
                    for p in fs: f*=p
                    fb = pow(f,-1,np_)
                    der += (-1)**k * Fraction(e,f).numerator * pari(1)/Fraction(e,f).denominator * emb(H_exacto(np_, fb*s % np_), n, e)
                    # control: usar f en vez de f^-1
                    der_bad += (-1)**k * pari(e)/f * emb(H_exacto(np_, f*s % np_), n, e)
            casos+=1
            if izq != der: fallos+=1; print('FALLO', n,e,s)
            if P and any(pow(f,-1,np_)!=f%np_ for f in P):
                ctrl_tot+=1; ctrl_detect += (izq != der_bad)
print('LDg casos', casos, 'fallos', fallos, 'control (f en vez de fbar) detectado', ctrl_detect,'/',ctrl_tot, round(time.time()-t0,1),'s')
