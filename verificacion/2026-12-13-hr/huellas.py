import sys; sys.path.insert(0,'.')
import numpy as np, sympy as sp
from nucleo import divs, guarda
from math import gcd
def primo_l(m, k0):
    k=k0
    while True:
        l=k*m+1
        if l>2**30 and sp.isprime(l): return l
        k+=1
def raiz(m,l):
    g=sp.primitive_root(l); return pow(g,(l-1)//m,l)
def tabla_H(n, wn, l):
    if n==1: return None
    P=np.array([pow(wn,k,l) for k in range(n)],dtype=np.int64)
    us=[u for u in range(1,n) if gcd(u,n)==1]
    vs=np.array(us,dtype=np.int64)
    # A[v] = 1/(w^{vbar}-1)
    A=np.array([pow((pow(wn,pow(v,-1,n),l)-1)%l, l-2, l) for v in us],dtype=np.int64)
    H=np.zeros(n,dtype=np.int64)
    for r0 in range(0,n,400):
        rs=np.arange(r0,min(n,r0+400),dtype=np.int64)[:,None]
        M=P[(rs*vs[None,:])%n]
        H[r0:r0+len(rs)]=((M*A[None,:])%l).sum(axis=1)%l
    return H
def huellas(m, l):
    guarda(m)
    w=raiz(m,l)
    Hs={n:tabla_H(n,pow(w,m//n,l),l) for n in divs(m) if n>1}
    inv2=pow(2,-1,l); out={}
    for g in divs(m):
        n0=m//g
        for t in range(n0):
            s=0
            for n in divs(m):
                if n%n0 or n==1: continue
                r=t*(n//n0)**2 % n
                s=(s+int(Hs[n][r])*pow(n,-1,l))%l
            s=s*m*m%l
            if g==m: s=(s+m*m*(m-1)*inv2)%l
            out[(g,t)]=s
    return out
def contar(m):
    l1=primo_l(m,2**30//m+1); l2=primo_l(m, 2**30//m+12345)
    h1=huellas(m,l1); h2=huellas(m,l2)
    par={c:(h1[c],h2[c]) for c in h1}
    grupos={}
    for c,v in par.items(): grupos.setdefault(v,[]).append(c)
    n1=len(set(h1.values())); n2=len(set(h2.values()))
    return len(grupos), n1, n2, [g for g in grupos.values() if len(g)>1], (l1,l2)
if __name__=='__main__':
    for m in map(int,sys.argv[1:]):
        n,n1,n2,gr,ls=contar(m)
        print(m,'sigma',sp.divisor_sigma(m),'valores(par de huellas)',n,'por primo',n1,n2,'primos',ls)
        print('  grupos con >1 clase:',gr)
