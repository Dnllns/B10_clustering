import sys; sys.path.insert(0,'.')
from nucleo import *
from teoria import *
from mecB import F_g0
from fractions import Fraction
import itertools, random
# 1) ruta Ramanujan vs definicion directa
bad=0
for m in range(2,61):
    for g in divs(m):
        v=F_clase(m,g,0); bad += (not es_racional(v)) or Fraction(v[0])!=F_g0(m,g)
print('F_g0 (Ramanujan) vs directo m<=60, discrepancias:', bad)
# 2) Lema N y N_A N_B en grupos reales U_L, con Fractions
def P_p(p,L,alpha,gam):
    c={}
    for d in range(gam+1):
        k=pow(p,d,L); c[k]=c.get(k,0)+Fraction(1)
        if alpha+d>=1:
            k2=pow(p,d-1,L) if d>=1 else pow(p,-1,L)
            c[k2]=c.get(k2,0)-Fraction(1,p)
    return c
def es_mult_norma(c, H, L):
    # c multiplo escalar de N_H
    vals=[c.get(x,0) for x in H]
    fuera=[v for k,v in c.items() if k not in H and v!=0]
    return len(set(vals))==1 and not fuera, vals[0]
ok=tot=ctrl=ctot=0
for L in range(3,80):
    for p in sp.primerange(2,60):
        if L%p==0: continue
        r=orden(p,L)
        if r<2: continue
        H=subgrupo([p%L],L)
        for gam in range(0,3*r+1):
            c=P_p(p,L,1,gam)
            em,val=es_mult_norma(c,H,L)
            if gam%r==r-1:
                tot+=1; ok+= em and val==Fraction((gam+1)*(p-1),p*r)
            else:
                ctot+=1; ctrl+= (not em)
print('Lema N: casos', tot,'ok',ok,'; gamma no = -1 mod r: casos',ctot,'no multiplos', ctrl)
# alpha=0: nunca multiplo (informacion)
c0=sum(1 for L in range(3,40) for p in sp.primerange(2,30) if L%p and orden(p,L)>=2 for gam in range(1,6) if es_mult_norma(P_p(p,L,0,gam),subgrupo([p%L],L),L)[0])
print('alpha=0 y multiplo de la norma (deberia ser 0):', c0)
# N_A N_B = |A∩B| N_AB
def conv(a,b,L):
    out={}
    for x,u in a.items():
        for y,v in b.items():
            k=x*y%L; out[k]=out.get(k,0)+u*v
    return out
bad=0; n=0
for L in range(3,60):
    U=[u for u in range(1,L) if gcd(u,L)==1]
    for a,b in itertools.combinations(U,2):
        A=subgrupo([a],L); B=subgrupo([b],L); AB=subgrupo([a,b],L)
        lhs=conv({x:1 for x in A},{x:1 for x in B},L)
        rhs={x:len(A&B) for x in AB}
        n+=1; bad+= lhs!=rhs
print('N_A N_B = |A∩B| N_AB: casos',n,'fallos',bad)
