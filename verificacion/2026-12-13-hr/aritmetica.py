import sys; sys.path.insert(0,'.')
from teoria import N_HR, familias, vp
from nucleo import fac, divs, sigma, orden, phi
from math import gcd
def enD(m):
    if m>1 and gcd(m,30)==1: return True
    k=m//2
    return m%2==0 and k%2==1 and gcd(k,15)==1 and k>=7 and all(a==1 for a in fac(k).values())
def hr_cond(m):
    """testigos (p,a,L,r) con L|m/p^a, L>=3, r=ord_L(p) en [2,a] (existe gamma=-1 mod r con alpha>=1)."""
    out=[]
    for p,a in fac(m).items():
        if a<2: continue
        for L in divs(m//p**a):
            if L>=3:
                r=orden(p,L)
                if 2<=r<=a: out.append((p,a,L,r))
    return out
def b0(m): return sum(1 for a in fac(m).values() if a>=2)>=2
# (i) D″ ∩ [2049,4000]: casos HR / B0 (solo aritmetica)
print('D″ ∩ [2049,4000] con condicion HR:', [(m,hr_cond(m)) for m in range(2049,4001) if enD(m) and hr_cond(m)])
print('D″ ∩ [2049,4000] con B0:', [m for m in range(2049,4001) if enD(m) and b0(m)])
print('multiplos de 1183 en [2049,4000]:', [(m, enD(m)) for m in range(2049,4001) if m%1183==0])
print('cualquier m (fuera o dentro de D″) en [2049,4000] con HR r=2 tipo 1183:', [m for m in range(2049,4001) if any(L>=3 for (p,a,L,r) in hr_cond(m))][:40])
# (ii) primeros m en D″ con r>=3 y con B0; y todos los casos HR/B0 hasta 25000
r3=[m for m in range(2,30000) if enD(m) and any(r>=3 for (_,_,_,r) in hr_cond(m))]
print('primeros D″ con r>=3:', r3[:6])
print('primeros D″ con B0:', [m for m in range(2,30000) if enD(m) and b0(m)][:6])
print('D″ con HR en [4001,25000]:', [(m,hr_cond(m)) for m in range(4001,25001) if enD(m) and hr_cond(m)])
