import sys, numpy as np, cypari2, sympy
from sympy.functions.combinatorial.numbers import reduced_totient
pari=cypari2.Pari()
AL="0123456789abcdefghijklmnopqrstuvwxyz"
def tostr(n,b):
    if n==0: return "0"
    s=[]
    while n: n,d=divmod(n,b); s.append(AL[d])
    return "".join(reversed(s))
def fromstr(s,b): return int(s,b) if b<=36 else None
def rb(x,b): return 0 if x==0 else 1+(x-1)%(b-1)
def M_literal(b,k):  # exp_k literal: concatenar cadenas de d^k en base b, luego rb
    out=[]
    for n in range(b**4):
        s="".join(tostr(int(AL.index(c,0))**k,b) for c in tostr(n,b))
        out.append(rb(int(s,b),b))
    return tuple(out)
def M_fast(b,k,D):  # D: digitos (via cadenas) para cada n; usa pow(d,k,m)
    m=b-1; tab=np.array([pow(d,k,m) if d<m else (0) for d in range(b)],dtype=np.int64)
    # cuidado: d=m da d^k ≡0 pero no nulo; rb solo depende de n==0
    S=tab[D].sum(axis=1)%m
    r=np.where(S==0,m,S); r[0]=0
    return r.astype(np.uint8).tobytes()
def pred(b):
    m=b-1
    lam_s=int(reduced_totient(m)); 
    zs=pari.znstar(m); lam_p=int(pari('lcm')(list(zs[1])) if len(zs[1]) else 1) if m>1 else 1
    lam_p = int(pari(f"my(z=znstar({m}));if(#z.cyc,lcm(z.cyc),1)"))
    k0 = max([1]+[int(e) for e in pari.factor(m)[1]]) if m>1 else 1
    return lam_s,lam_p,k0
def rho(seq):
    first={}
    for k,x in enumerate(seq,1):
        if x in first: return first[x],k-first[x]
        first[x]=k
for b in [int(x) for x in sys.argv[1:]]:
    ls,lp,k0=pred(b); K=3*max(ls,1)+k0
    D=np.array([[AL.index(c) for c in tostr(n,b).rjust(4,'0')] for n in range(b**4)],dtype=np.int64)
    seq=[M_fast(b,k,D) for k in range(1,K+1)]
    r=rho(seq)
    # estructura completa
    ok=all((seq[i]==seq[j])==((i+1)>=k0 and (j-i)%ls==0) for i in range(K) for j in range(i+1,K))
    lit=""
    if b**4*K<=1.5e6:
        L=[M_literal(b,k) for k in range(1,K+1)]
        same=all(np.frombuffer(seq[i],np.uint8).tolist()==list(L[i]) for i in range(K))
        lit=f" literal_cadenas_igual={same} rho_literal={rho(L)}"
    print(f"b={b} lam_sympy={ls} lam_pari={lp} k0={k0} K={K} rho(k0,p)={r} estructura={ok}{lit}")
