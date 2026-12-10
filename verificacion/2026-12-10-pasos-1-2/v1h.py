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
