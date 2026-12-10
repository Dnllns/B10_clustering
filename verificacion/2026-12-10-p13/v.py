import csv, json, subprocess, ast
import cypari2
from sympy import isprime, primitive_root, n_order
pari = cypari2.Pari()
P="/home/dnllns/proyectos/B10_clustering"
def digits(n,b):
    d=[]
    while n: d.append(n%b); n//=b
    return d
def rd(n,b):
    while n>=b: n=sum(digits(n,b))
    return n
def orbit(b):
    xs=[1]; seen={1:0}
    while True:
        x=rd(2*xs[-1],b)
        if x in seen:
            t=len(xs); return seen[x], t-seen[x], sorted(set(xs)), xs
        seen[x]=len(xs); xs.append(x)
# graph prediction at prereg tag
g=json.loads(subprocess.check_output(["git","-C",P,"show","prereg/h13:grafo/grafo_conocimiento.json"]))
gh=json.loads(subprocess.check_output(["git","-C",P,"show","HEAD:grafo/grafo_conocimiento.json"]))
def node(g):
    for n in g["nodes"]:
        if n["id"]=="hipotesis:h13-duplicar-base": return n
n0,n1=node(g),node(gh)
print("pred igual:",n0.get("prediccion")==n1.get("prediccion"),"crit igual:",n0.get("criterio_refutacion")==n1.get("criterio_refutacion"))
print("bases_conf:",n0.get("bases_confirmacion"), "expl:",n0.get("bases_exploradas"))
pred=n0["prediccion"]
if isinstance(pred,str): pred=json.loads(pred)
print("c predicha:",pred["c_lista_recorre_todos"])
rows={int(r["b"]):r for r in csv.DictReader(open(P+"/datos/p13_duplicar_base.csv"))}
bad=0
for b in range(3,37):
    pre,per,vis,_=orbit(b); m=b-1
    exc=sorted(set(range(1,m+1))-set(vis))
    a=(m & -m).bit_length()-1; mp=m>>a
    perP = 1 if mp==1 else int(pari.znorder(pari.Mod(2,mp)))
    assert pre==a and per==perP, b
    if b in rows:
        r=rows[b]
        ok = (int(r["obs_preperiodo"]),int(r["obs_periodo"]),ast.literal_eval(r["obs_visitados"]),ast.literal_eval(r["obs_excluidos"]))==(pre,per,vis,exc)
        p=pred["por_base"][str(b)]
        okp=(p["preperiodo"],p["periodo"],p["visitados"],p["excluidos"])==(pre,per,vis,exc)
        if not(ok and okp): bad+=1; print("DISCREPANCIA",b)
    else:
        print("no en CSV:",b,pre,per,vis,exc)
print("discrepancias:",bad,"filas CSV:",len(rows))
def todos(b):
    vis=orbit(b)[2]; return set(range(1,b-1))<=set(vis)
def teo_pari(b):
    m=b-1
    return m%2==1 and bool(pari.isprime(m)) and int(pari.znorder(pari.Mod(2,m)))==m-1
def teo_sympy(b):
    m=b-1
    return m%2==1 and isprime(m) and n_order(2,m)==m-1
def teo_proot(b):  # vía znprimroot: 2 es raíz primitiva si 2 = g^k con gcd(k,m-1)=1
    m=b-1
    if m%2==0 or not pari.isprime(m): return False
    g=pari.znprimroot(m); k=int(pari.znlog(2,g))
    from math import gcd; return gcd(k,m-1)==1
for N in (36,200):
    L=[b for b in range(4,N+1) if todos(b)]
    T1=[b for b in range(4,N+1) if teo_pari(b)]; T2=[b for b in range(4,N+1) if teo_sympy(b)]; T3=[b for b in range(4,N+1) if teo_proot(b)]
    print(N,L==T1==T2==T3,L)
Lc=[b for b in range(4,37) if b not in (10,12) and todos(b)]
print("c conf obs propia:",Lc, Lc==pred["c_lista_recorre_todos"])
print("b=10:",orbit(10)[3], "excl",sorted(set(range(1,10))-set(orbit(10)[2])))
print("b=12:",orbit(12)[3])
print("b=3:",orbit(3))
