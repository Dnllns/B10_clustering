import json, sys
sys.path.insert(0, sys.argv[1])
from verif import *
nb = json.load(open("/home/dnllns/proyectos/B10_clustering/B10_clustering.ipynb"))
src = next("".join(c["source"]) for c in nb["cells"] if c["cell_type"]=="code" and "def rb_10_subtraction" in "".join(c["source"]))
src = src.split("for i in range")[0]
ns = {}; exec(src, ns)
print("notebook == literal propio (n<2e5):", all(ns["rb_10_subtraction"](n) == rb_resta_literal(str(n), 10) for n in range(200000)))
# b=10 exploración
print("b=10:", [(e,k,obs(10,10**e,k),pred(10,e,k)) for e in (1,2) for k in (1,2,3,4,5)])
# predicciones triviales (= w^2)?
P = json.load(open(f"{sys.argv[1]}/pred.json"))
triv = [kk for kk,v in P.items() if v == (lambda b,e: (b**e)**2)(*map(int,kk.split(",")[:2]))]
print("predicciones = w² (100 %):", len(triv), triv)
# k = 0
print("k=0:", [(b,e,obs(b,b**e,0),pred(b,e,0)) for b in (5,7,10) for e in (1,2)])
# offsets
for b,e,k in [(7,2,2),(10,2,2),(5,2,3)]:
    w=b**e
    print("n0", b,e,k, {n0: obs(b,w,k,n0) for n0 in (0,1,w,w*w,3*w*w)}, "pred", pred(b,e,k), "w²", w*w)
# w != b^e: fórmula con c=(w-1)//m no aplica; compara con conteo
for b,k in [(10,2),(7,2)]:
    for w in (12, 20, 30, 49 if b==7 else 100):
        print("w", b,k,w, obs(b,w,k))
