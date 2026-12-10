import csv
from collections import Counter
AL="0123456789abcdefghijklmnopqrstuvwxyz"
def tostr(n,b):
    if n==0: return "0"
    s=[]
    while n: n,d=divmod(n,b); s.append(AL[d])
    return "".join(reversed(s))
def rb(x,b): return 0 if x==0 else 1+(x-1)%(b-1)
def expk(n,k,b): return int("".join(tostr(AL.index(c)**k,b) for c in tostr(n,b)),b)
def M(b,k):
    N=b*b; return [[rb(expk(i*N+j,k,b),b) for j in range(N)] for i in range(N)]
def d4(A):
    N=len(A); r=N-1
    T={'identidad':lambda i,j:A[i][j],'transpuesta':lambda i,j:A[j][i],
       'antitranspuesta':lambda i,j:A[r-j][r-i],'reflexion_horizontal':lambda i,j:A[r-i][j],
       'reflexion_vertical':lambda i,j:A[i][r-j],'rotacion_90':lambda i,j:A[j][r-i],
       'rotacion_180':lambda i,j:A[r-i][r-j],'rotacion_270':lambda i,j:A[r-j][i]}
    return {n:sum(A[i][j]==f(i,j) for i in range(N) for j in range(N)) for n,f in T.items()}
csvrows={(int(r['b']),int(r['k'])):r for r in csv.DictReader(open('/home/dnllns/proyectos/B10_clustering/datos/p3_barrido_h8_h9.csv'))}
for b,k in [(6,3),(11,3),(18,5),(20,7),(5,3),(13,3),(21,3),(29,5)]:
    if b*b>500 : pass
    A1,Ak=M(b,1),M(b,k); c1,ck=d4(A1),d4(Ak)
    r=csvrows[(b,k)]
    csv_ok=all(int(r['coinc_'+n])==ck[n] and int(r['coinc_'+n+'_k1'])==c1[n] for n in ck)
    print(b,k,'iguales_k1=',c1==ck,'Mk!=M1=',A1!=Ak,'csv_coincide=',csv_ok, ck)
