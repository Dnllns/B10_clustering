from math import sqrt, exp
import cypari2, sympy, mpmath
from scipy.stats import binomtest
pari=cypari2.Pari()
def wilson(x,n,z=1.959963984540054):
    p=x/n; d=1+z*z/n; c=(p+z*z/(2*n))/d; h=z*sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return c-h,c+h
ref6=(78498-2)/(0.4*10**6)
for N,x,n in ((10**4,237,1229),(10**5,1862,9592),(10**6,15560,78498)):
    pi=int(pari.primepi(N)); assert pi==sympy.primepi(N)
    rN=(pi-2)/(0.4*N)
    lo,hi=wilson(x,n)
    pv=binomtest(x,n,ref6).pvalue
    print(f'N={N}: (pi-2)/(0.4N)={rN:.4%}; usuario {x/n:.4%} IC95 Wilson [{lo:.4%},{hi:.4%}]; contiene 19.62%? {lo<=ref6<=hi}; contiene ref(N)? {lo<=rN<=hi}; p binom vs 19.62% = {pv:.3f}')
print('control 1e6 table 15539/78498 IC',[f'{v:.4%}' for v in wilson(15539,78498)])
# R11
from fractions import Fraction as F
def surv(ps):
    P=1
    for p in ps:P*=p
    return F(sum(1 for i in range(P) if all(i%p for p in ps)),P)
for ps in ([2,3],[2,3,5],[2,3,5,7]): print(ps,surv(ps))
for ps in ([7,2,3],[3,2,5,11],[11,2,3,13],[3,5,2,17]): print(ps, float(surv(ps)))
g=mpmath.euler; print('e^-gamma',mpmath.exp(-g), 'pari', pari('exp(-Euler)'))
# Mertens convergence
for x in (10**3,10**5,10**7):
    pr=1.0
    for p in sympy.primerange(2,x+1): pr*=1-1/p
    print(x, pr*mpmath.log(x))
