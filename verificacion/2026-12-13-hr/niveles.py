import sys; sys.path.insert(0,'.')
from nucleo import divs, fac
from teoria import vp
from math import gcd
def nivel(m,g,t,d):
    n0=m//g; n=n0*d; r=t*d*d % n
    e = gcd(r,n) if r else n
    return e, n//e, (t*d*d//e) if e else None
bad1=bad2=bad3=tot=0
for m in list(range(2,121))+[392,1183]:
    for g in divs(m):
        n0=m//g
        for t in range(1,n0):
            h=gcd(t,n0); L0=n0//h
            for d in divs(g):
                if n0*d==1: continue
                e,L,s=nivel(m,g,t,d); tot+=1
                if L0 % L: bad1+=1
                for p in fac(m):
                    if L0 % p==0: continue
                    if d % p: 
                        a=vp(n0,p)
                        for delta in range(1, vp(g,p)+1):
                            e2,L2,s2=nivel(m,g,t,d*p**delta)
                            if L2!=L: bad2+=1
                            elif vp(e2,p)!=a+delta or (L>1 and (s2 - p**delta*s) % L): bad3+=1
print('casos',tot,'L_d no divide L0:',bad1,'L depende de delta:',bad2,'v_p(e) o s_d mal:',bad3)
