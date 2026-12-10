import itertools, csv
AL="0123456789abcdefghijklmnopqrstuvwxyz"
def tostr(n,b):
    if n==0: return "0"
    s=[]
    while n: n,d=divmod(n,b); s.append(AL[d])
    return "".join(reversed(s))
def rb(x,b): return 0 if x==0 else 1+(x-1)%(b-1)
def expk(n,k,b): return int("".join(tostr(AL.index(c)**k,b) for c in tostr(n,b)),b)
def T(b,L,k):
    out={}
    for x in itertools.product(range(b),repeat=L):
        n=0
        for d in x: n=n*b+d
        out[x]=rb(expk(n,k,b),b)
    return out
def g(t,b,L,sigma,A):  # U[i] = T[j] con j_{sigma[a]}=i_a, luego complementar ejes A de U
    U={}
    for i in t:
        ii=tuple(b-1-i[a] if a in A else i[a] for a in range(L))
        j=[0]*L
        for a in range(L): j[sigma[a]]=ii[a]
        U[i]=t[tuple(j)]
    return U
def disc(t,u): return {x for x in t if t[x]!=u[x]}
rows=list(csv.DictReader(open('/home/dnllns/proyectos/B10_clustering/datos/p7_h12.csv')))
print(rows[0].keys())
L=3
for b in (7,5,8,10):
  for k in (1,2,3,4):
    t=T(b,L,k); m=b-1; o=(0,)*L
    pa=max(len(disc(t,g(t,b,L,s,()))) for s in itertools.permutations(range(L)))
    line=f"b={b} k={k} a_max_disc={pa}"
    if k%2==0:
        bad=[]
        for r in range(1,L+1):
            for A in itertools.combinations(range(L),r):
                d=disc(t,g(t,b,L,tuple(range(L)),A)); img=tuple(m if a in A else 0 for a in range(L))
                if d!={o,img}: bad.append((A,d))
        line+=f" b_subconjuntos=7 fallos={bad}"
    else:
        u=g(t,b,L,tuple(range(L)),tuple(range(L)))
        c1=sum((t[x]+u[x])%m!=0 for x in t if x not in (o,(m,)*L))
        S={x:sum(pow(d,k,m) for d in x)%m for x in t}
        n0=sum((2*S[x])%m==0 for x in t); obs=len(disc(t,u))
        line+=f" c1_malas={c1} disc_obs={obs} pred_literal={b**L-n0} exceso={obs-(b**L-n0)} malas_extra={disc(t,u)-{x for x in t if (2*S[x])%m!=0}}"
    print(line)
