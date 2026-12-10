# R1-R5 independent
AL="0123456789abcdefghijklmnopqrstuvwxyz"
def rep(x,b):
    if x==0: return "0"
    s=""
    while x: s=AL[x%b]+s; x//=b
    return s
def rbp_lit(n,b):  # literal iterative, string based
    s=sum(int(c,b) for c in rep(n,b))
    while s>b-1: s=sum(int(c,b) for c in rep(s,b))
    return s
def rbm_lit(n,b):
    st=rep(n,b); r=int(st[0],b)
    for c in st[1:]:
        r-=int(c,b)
        while r<0: r+=b-1
    return r
def expk(n,k,b): return int("".join(rep(int(c,b)**k,b) for c in rep(n,b)),b)
# notebook oracle literal (base 10)
def nb_add(n):
    n=sum(int(i) for i in str(n))
    while n>9: n=sum(int(i) for i in str(n))
    return int(n)
def nb_sub(n):
    rb=0;first=True
    for i in str(n):
        if first: rb=int(i);first=False;continue
        rb-=int(i)
        while rb<0: rb+=9
    return rb
def nb_exp(n,k): return int("".join(map(str,[d**k for d in map(int,str(n))])))
# R1
for b in (8,10,12,16,3,7):
    for n in range(b**4):
        cl=0 if n==0 else 1+(n-1)%(b-1)
        assert rbp_lit(n,b)==cl and (cl-n)%(b-1)==0
for n in range(10**6): assert nb_add(n)==rbp_lit(n,10)
print("R1 ok")
# R2
for n in range(10**6):
    r=nb_sub(n); st=str(n); d0=int(st[0]); S1=sum(map(int,st))
    assert r==rbm_lit(n,10)
    assert (r-(2*d0-S1))%9==0 and 0<=r<=9
    if r==9: assert st[0]=='9' and set(st[1:])<= {'0'}, n
print("R2: RB-(99)=",nb_sub(99),"RB-(2)=",nb_sub(2),"RB-(11)=",nb_sub(11),"RB-(9),(90),(900)=",nb_sub(9),nb_sub(90),nb_sub(900),"RB-(0)=",nb_sub(0))
for b in (8,12,16):
    for n in range(b**5):
        r=rbm_lit(n,b); st=rep(n,b); d0=int(st[0],b); S1=sum(int(c,b) for c in st)
        assert (r-(2*d0-S1))%(b-1)==0 and 0<=r<=b-1
        if r==b-1: assert d0==b-1 and all(c=='0' for c in st[1:])
print("R2 bases ok")
# R3
for b in (8,10,12,16,5,7):
    for k in range(1,7):
        for n in range(b**3):
            Sk=sum(int(c,b)**k for c in rep(n,b))
            assert (rbp_lit(expk(n,k,b),b)-Sk)%(b-1)==0
for k in range(1,7):
    for n in range(20000):
        assert nb_exp(n,k)==expk(n,k,10)
        if n<5000: assert nb_add(nb_exp(n,k))==rbp_lit(expk(n,k,10),10)
print("R3 ok")
