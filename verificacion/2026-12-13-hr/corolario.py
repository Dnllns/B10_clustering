import sys; sys.path.insert(0,'.')
from nucleo import *
from huellas import huellas, primo_l
from mecB import ram
def pred(m,p,j):
    n=m//(p*p); return -m*p*(p-1)*ram(n,j % n)
for m,p in ((36,3),(75,5),(392,7),(1183,13)):
    n=m//(p*p); bad=0
    for j in range(n):
        v=F_clase(m,p,p*j % (p*n))
        bad += (not es_racional(v)) or v[0]!=pred(m,p,j)
    print('directo', m, 'n′',n, 'j=0..n′-1 discrepancias', bad)
for m,p in ((11767,41),(20339,43)):
    n=m//(p*p); bad=0
    for l in (primo_l(m,2**30//m+1), primo_l(m,2**30//m+999)):
        h=huellas(m,l)
        for j in range(n):
            bad += h[(p,p*j % (p*n))] != pred(m,p,j) % l
    print('huellas', m, 'n′',n,'discrepancias', bad)
