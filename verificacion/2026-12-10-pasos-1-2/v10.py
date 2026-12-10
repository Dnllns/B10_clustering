import numpy as np, gmpy2, cypari2
pari=cypari2.Pari()
L=10**7
s=np.ones(L+1,bool); s[:2]=False
for i in range(2,int(L**.5)+1):
    if s[i]: s[i*i::i]=False
ps=np.nonzero(s)[0]
print('pi(1e7)=',len(ps), int(pari.primepi(L)))
c={10**4:0,10**5:0,10**6:0,10**7:0}; pal={k:0 for k in c}
for p in ps.tolist():
    r=int(str(p)[::-1])
    if s[r]:
        assert gmpy2.is_prime(r) and pari.isprime(r)
        for N in c:
            if p<=N:
                if r!=p: c[N]+=1
                else: pal[N]+=1
print('emirps',c,'palindromos primos',pal)
