import sys; sys.path.insert(0,'.')
from huellas import contar
from teoria import N_HR
from nucleo import sigma, fac
import time
for m in (36,75,392,5819,5887,8281,11767,13013,15379,20339):
    t0=time.time()
    n,n1,n2,gr,ls=contar(m)
    nh,rac=N_HR(m)
    print(m, dict(fac(m)), 'sigma',sigma(m),'observado(huellas)',n,'N_HR',nh,'igual',n==nh, 'B:',[v for v in rac.values() if len(v)>1], round(time.time()-t0,1),'s', flush=True)
