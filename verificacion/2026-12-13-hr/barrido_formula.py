import sys; sys.path.insert(0,'.')
from teoria import N_HR, familias
from nucleo import sigma, fac
from aritmetica import enD, hr_cond, b0
out=[]
for m in range(2,30001):
    if not enD(m): continue
    n,rac=N_HR(m)
    if n!=sigma(m):
        B=[v for v in rac.values() if len(v)>1]
        out.append((m,dict(fac(m)),sigma(m)-n,'HR' if hr_cond(m) else '-', 'B0' if b0(m) else '-', B))
for o in out: print(o)
