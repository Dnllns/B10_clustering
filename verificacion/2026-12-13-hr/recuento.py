import sys; sys.path.insert(0,'.')
import csv
from usados import *
from teoria import N_HR, familias
from nucleo import sigma, fac, guarda
from math import gcd
R='/home/dnllns/proyectos/B10_clustering/datos/'
def enD(m):
    if m>1 and gcd(m,30)==1: return True
    k=m//2
    return m%2==0 and k%2==1 and gcd(k,15)==1 and k>=7 and all(a==1 for a in fac(k).values())
obs={}
for r in csv.DictReader(open(R+'p18_exploracion_compuestos_resumen.csv')): obs[int(r['m'])]=('m<=60',int(r['valores_distintos']))
for r in csv.DictReader(open(R+'p18_h23_resumen.csv')): obs[int(r['m'])]=('H23',int(r['valores']))
for r in csv.DictReader(open(R+'p19_h24_c1_nuevo.csv')): obs[int(r['m'])]=('H24',int(r['valores']))
dom=[m for m in sorted(obs) if enD(m)]
from collections import Counter
print('modulos con observacion',len(obs),'en D″',len(dom), Counter(obs[m][0] for m in dom))
dif=[];hr=[];rc=[]
for m in dom:
    guarda(m)
    n,rac=N_HR(m)
    if n!=obs[m][1]: dif.append((m,n,obs[m][1]))
    if n!=sigma(m): hr.append((m,sigma(m),n))
    co=[v for v in rac.values() if len(v)>1]
    if co: rc.append((m,co))
print('N_HR != observado:',dif)
print('N_HR != sigma:',hr)
print('coincidencias racionales (B) en D″:',rc)
# comparar con CSV del matematico
mat={int(r['m']):r for r in csv.DictReader(open(R+'p19_fallo_1183_modulos.csv'))}
dd=[m for m in obs if int(mat[m]['N_formula'])!=N_HR(m)[0]]
print('mi N_HR != N_formula del CSV del matematico (498 modulos):', dd)
print('filas CSV matematico', len(mat), 'en_D True', sum(r['en_D']=='True' for r in mat.values()))
print('en D″: N_libre==obs en CSV:', all(mat[m]['libre_igual_obs']=='True' for m in dom), 'ceros_libre vacios:', all(mat[m]['ceros_libre']=='' for m in dom))
