import sys; sys.path.insert(0,'.')
from teoria import N_HR, familias
from nucleo import sigma, fac, phi
from aritmetica import enD
import time
t0=time.time()
noσ=[]
for m in range(2,6001):
    if enD(m):
        n,rac=N_HR(m)
        if n!=sigma(m): noσ.append((m,sigma(m)-n))
print('D″, m<=6000, N_HR != sigma (formula, sin F):', noσ, round(time.time()-t0,1),'s')
for m in (5929,14161,6517,9317,20111,22477):
    n,rac=N_HR(m)
    fam=[(f['g'],f['h'],f['L0'],f['S'],len(f['K']),f['rac']) for f in familias(m) if f['L0']>=3 and len(f['K'])>1]
    B=[v for v in rac.values() if len(v)>1]
    print(m, dict(fac(m)), 'sigma',sigma(m),'N_HR',n,'sigma-N',sigma(m)-n,'familias',fam,'B',B)
