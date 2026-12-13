import sys; sys.path.insert(0,'.')
from usados import *
from teoria import valor_A, valor_Q, vp
from nucleo import divs, mu, guarda, PROHIBIDOS, fac
from fractions import Fraction
from math import gcd
def ram(n,k):
    g=gcd(n,k) if k else n
    return sum(mu(n//d)*d for d in divs(g))
def F_g0(m,g):
    guarda(m)
    if g==m:
        return Fraction(m,2)*(m*m - sum(gcd(i,m) for i in range(m)))
    return -Fraction(m,2)*sum(d*ram(m//d,g) for d in divs(m))
print('modulos usados', len(USADOS), 'interseccion con prohibidos', set(USADOS)&PROHIBIDOS)
nA=nQ=fallA=fallQ=0; ctrl=0
for m in USADOS:
    if m>200000: continue
    for g in divs(m):
        v=F_g0(m,g)
        if g!=m:
            nA+=1; fallA += v!=valor_A(m,g)
            # control negativo: A_l(v_l(m)) = v + l/(l-1) cambiado por v+1
        nQ+=1; fallQ += v!=valor_Q(m,g,0)
print('clases [g,0] (g!=m) comprobadas con formula A:', nA, 'fallos', fallA)
print('clases [g,0] (todas) con valor_Q de HR(b):', nQ, 'fallos', fallQ)
# 8281
m=8281
print('8281: F[7,0]', F_g0(m,7), 'F[13,0]', F_g0(m,13), 'iguales', F_g0(m,7)==F_g0(m,13))
# control negativo de la formula A: alterar A en exponente completo
def valor_A_mal(m,g):
    from nucleo import phi
    psi=Fraction(phi(m),m); pr=Fraction(1)
    for l,a in fac(m).items():
        gam=vp(g,l); pr*= (gam+1) if gam<a else (a+1)
    return -Fraction(m*m,2)*psi*pr
bad=sum(F_g0(m,g)!=valor_A_mal(m,g) for m in [1183,8281,75,392] for g in divs(m) if g!=m)
print('control negativo (A_l(a)=a+1) discrepancias:', bad)
