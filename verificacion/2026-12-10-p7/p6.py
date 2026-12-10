import sys, random, numpy as np
sys.path.insert(0,'/home/dnllns/proyectos/B10_clustering')
from scripts.simetrias import rb_suma_exp_k_mod_vec
AL="0123456789abcdefghijklmnopqrstuvwxyz"
def tostr(n,b):
    if n==0: return "0"
    s=[]
    while n: n,d=divmod(n,b); s.append(AL[d])
    return "".join(reversed(s))
def exacto(n,k,b):
    x=int("".join(tostr(AL.index(c)**k,b) for c in tostr(n,b)),b)
    return 0 if x==0 else 1+(x-1)%(b-1)
rng=random.Random(20261210)
for (k,b,hi) in [(91,32,2**62),(91,32,32**4),(0,32,32**4),(1,10,10**12),(200,36,36**8)]:
    ns=[0,1,b-1,b,hi-1]+[rng.randrange(hi) for _ in range(200)]
    v=rb_suma_exp_k_mod_vec(np.array(ns,dtype=np.int64),k,b).tolist()
    e=[exacto(n,k,b) for n in ns]
    print(k,b,hi,'iguales',sum(a==c for a,c in zip(v,e)),'/',len(ns))
