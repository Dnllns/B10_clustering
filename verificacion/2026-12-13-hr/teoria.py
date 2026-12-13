"""Implementacion propia de HR a partir del texto de §15.9."""
from fractions import Fraction
from math import gcd
from nucleo import fac, divs, phi, mu, orden

def vp(n, p):
    k=0
    while n % p == 0 and n: n//=p; k+=1
    return k

def subgrupo(gens, L):
    H={1}; fr=[1]
    while fr:
        x=fr.pop()
        for g in gens:
            y=x*g%L
            if y not in H: H.add(y); fr.append(y)
    return H

def familias(m):
    out=[]
    for g in divs(m):
        n0=m//g
        for h in divs(n0):
            L0=n0//h
            if L0<=2:
                out.append(dict(g=g,h=h,L0=L0,S=[],K={1},rac=True)); continue
            S=[]
            for p in fac(m):
                if L0 % p == 0: continue
                a=vp(n0,p); gam=vp(g,p); r=orden(p,L0)
                if a>=1 and r>=2 and gam % r == r-1: S.append(p)
            K=subgrupo([p%L0 for p in S], L0)
            out.append(dict(g=g,h=h,L0=L0,S=S,K=K,rac=(L0-1) in K))
    return out

def clases_familia(m,f):
    g,h,L0=f['g'],f['h'],f['L0']; n0=m//g
    if L0==1: return [(g,0)]
    return [(g, h*x % n0) for x in range(1,L0) if gcd(x,L0)==1]

def valor_Q(m,g,t):
    """m^2 * sum T_d^Q + [g=m] m^2 (m-1)/2 (texto de HR (b))."""
    n0=m//g; v=Fraction(0)
    if g==m: v+=Fraction(m*m*(m-1),2)
    for d in divs(g):
        n=n0*d
        if n==1: continue
        e=gcd(t*d*d % n, n) if (t*d*d)%n else n
        L=n//e
        if L==1: v+= m*m*Fraction(-phi(n),2*n); continue
        pr=Fraction(1)
        for l in fac(e):
            if L % l: pr*=Fraction(l-1,l)
        v+= m*m*Fraction(-mu(L),2*L)*pr
    return v

def valor_A(m,g):
    """Mecanismo B: F[g,0] = -(m^2 psi(m)/2) prod A_l(gamma_l), g != m."""
    psi=Fraction(phi(m),m); pr=Fraction(1)
    for l,a in fac(m).items():
        gam=vp(g,l)
        pr*= (gam+1) if gam<a else (a+Fraction(l,l-1))
    return -Fraction(m*m,2)*psi*pr

def N_HR(m):
    tot=0; rac={}
    for f in familias(m):
        if f['rac']:
            for (g,t) in clases_familia(m,f)[:1]:
                rac.setdefault(valor_Q(m,g,t),[]).append((g,t))
        else:
            tot+= phi(f['L0'])//len(f['K'])
    return tot+len(rac), rac
