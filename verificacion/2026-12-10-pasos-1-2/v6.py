import cypari2, sympy
pari=cypari2.Pari()
def digs(n,b):
    if n==0: return [0]
    o=[]
    while n: o.append(n%b); n//=b
    return o
def is_func(b,k,lim):
    m=b-1; seen={}
    for n in range(lim):
        s=sum(d**k for d in digs(n,b))%m; r=n%m
        if seen.setdefault(r,s)!=s: return False,n
    return True,None
def condB(b,k): m=b-1; return all(pow(d,k,m)==d%m for d in range(m))
def condC(b,k):
    m=b-1
    f=[int(x) for x in pari.factor(m)[0]]; e=[int(x) for x in pari.factor(m)[1]]
    f2=sympy.factorint(m); assert dict(zip(f,e))==f2
    return all(x==1 for x in e) and all((k-1)%(q-1)==0 for q in f)
# table
for b in (8,10,12,16):
    ks=[k for k in range(1,14) if is_func(b,k,b**4)[0]]
    print(b,ks,[k for k in range(1,14) if condB(b,k)],[k for k in range(1,14) if condC(b,k)])
bad=[]
for b in range(3,37):
    lim=b**4 if b<=12 else b**3
    for k in range(1,14):
        A=is_func(b,k,lim)[0]; B=condB(b,k); C=condC(b,k)
        if not(A==B==C): bad.append((b,k,A,B,C))
print('discrepancias (b,k,func,d^k=d,Korselt):',bad)
# extend B vs C for larger k
bad2=[(b,k) for b in range(3,37) for k in range(2,61) if condB(b,k)!=condC(b,k)]
print('B vs C k in 2..60:',bad2)
