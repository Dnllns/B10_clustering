import gmpy2, cypari2, flint
pari=cypari2.Pari()
L=10**6
isp=bytearray([1])*(L+1); isp[0]=isp[1]=0
i=2
while i*i<=L:
    if isp[i]: isp[i*i::i]=bytearray(len(isp[i*i::i]))
    i+=1
# cross-check primality with gmpy2 and PARI on full range
assert all(bool(isp[n])==bool(gmpy2.is_prime(n)) for n in range(L+1))
assert sum(isp)==int(pari.primepi(L))==78498
print('criba = gmpy2 en [0,1e6], pi(1e6)=PARI=',sum(isp), [sum(isp[:N+1]) for N in (10**4,10**5)], [int(pari.primepi(N)) for N in (10**4,10**5)])
T={
 '(ab)(cd)(ef)->(cd)(ab)(ef)':lambda s:s[2:4]+s[0:2]+s[4:6],
 '->(ef)(cd)(ab)':lambda s:s[4:6]+s[2:4]+s[0:2],
 '->(ab)(ef)(cd)':lambda s:s[0:2]+s[4:6]+s[2:4],
 '->(cd)(ef)(ab)':lambda s:s[2:]+s[:2],
 '->(ef)(ab)(cd)':lambda s:s[4:]+s[:4],
 'abc.def->def.abc':lambda s:s[3:]+s[:3],
 'rev6':lambda s:s[::-1],
 'swap adyacentes':lambda s:s[1]+s[0]+s[3]+s[2]+s[5]+s[4],
 'rev5 unid fija':lambda s:s[4::-1]+s[5],
 '9-d salvo unid':lambda s:''.join(str(9-int(c)) for c in s[:5])+s[5],
 'd->d^2 mod10':lambda s:''.join(str(int(c)**2%10) for c in s),
}
for name,f in T.items():
    out=[]
    for N in (10**4,10**5,10**6):
        A=Ap=0
        for p in range(2,N+1):
            if not isp[p]: continue
            t=int(f(f"{p:06d}"))
            if isp[t]:
                A+=1
                if t!=p: Ap+=1
        out.append((A,Ap))
    print(f'{name:30s}',out)
out=[]
for N in (10**4,10**5,10**6):
    A=Ap=0
    for p in range(2,N+1):
        if isp[p]:
            t=int(str(p)[::-1])
            if isp[t]:
                A+=1; Ap+= t!=p
    out.append((A,Ap))
print('rev sin relleno (A, emirps)',out)
# spot check rev-no-pad with flint
import flint
e6=sum(1 for p in range(2,10**6+1) if flint.fmpz(p).is_prime() and flint.fmpz(int(str(p)[::-1])).is_prime() and int(str(p)[::-1])!=p)
print('emirps<=1e6 via flint:',e6)
# congruences exhaustive
s6=lambda n:f"{n:06d}"
assert all(int(T['(ab)(cd)(ef)->(cd)(ab)(ef)'](s6(n)))%99==n%99 for n in range(L))
for name,r in (('->(cd)(ef)(ab)',2),('->(ef)(ab)(cd)',4),('abc.def->def.abc',3)):
    assert all((int(T[name](s6(n)))-pow(10,r)*n)%999999==0 for n in range(L)),name
for name in ('->(ef)(cd)(ab)','->(ab)(ef)(cd)'):
    assert all(int(T[name](s6(n)))%99==n%99 for n in range(L))
assert all(int(s6(n)[::-1])%3==n%3 and (int(s6(n)[::-1])+ (n if False else 0))%11 in ((n%11),(-n)%11) for n in range(L))
print('congruencias ok; 999999 =',pari.factor(999999))
