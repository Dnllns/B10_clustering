import sys; sys.path.insert(0,'.')
from nucleo import *
from fractions import Fraction
import sympy as sp
def val_pi(z, q):
    """v_q-ideal of z in Q(eta_q), eta=Mod(x,Phi_q); via y=x-1 (Eisenstein)."""
    P=pari('lift')(z)
    Q=pari(f"lift(Mod(subst({P},x,y+1), subst(polcyclo({q}),x,y+1)))")
    co=pari('Vecrev')(Q, q-1)
    best=None
    for i,c in enumerate(co):
        c=Fraction(int(pari('numerator')(c)), int(pari('denominator')(c)))
        if c==0: continue
        v=sp.multiplicity(q,c.numerator)-sp.multiplicity(q,c.denominator)
        w=v*(q-1)+i
        best=w if best is None else min(best,w)
    return best if best is not None else 10**9
nfs={}
def val_nf(z,q):
    if q not in nfs:
        nf=pari(f"nfinit(polcyclo({q}))"); pr=pari(f"idealprimedec")(nf,q)[0]; nfs[q]=(nf,pr)
    nf,pr=nfs[q]
    return int(pari('nfeltval')(nf, pari('lift')(z), pr))
res=[]
primes_q=[q for q in sp.primerange(7,60)]
c2_min={}
for q in primes_q:
    x=pari(f"Mod(x, polcyclo({q}))"); pi=x-1
    # C2' en forma H
    c2_min[q]=min(val_pi(H_exacto(q,t)-pari(1)/2+pari(t)/12*pi**2,q) for t in range(1,q))
    for c in range(1,q):
        p=max(pp for pp in sp.primerange(2,5000) if pp%q==c)  # representante distinto del suyo
        pb=pow(p,-1,q)
        kap=(p*p+p-1-pb)
        kap2=(p-1)*(p+1)**2*pow(p,-1,q)
        assert (kap-kap2)%q==0
        E={}; vmin=10**9; vctrl=10**9
        for j in range(1,q):
            Ej=(p-1)*H_exacto(q,j)-H_exacto(q,pb*j%q)+p*H_exacto(q,p*j%q)
            E[j]=Ej
            rj=Ej-(p-1)+pari(j*kap)/12*pi**2
            vmin=min(vmin,val_pi(rj,q))
            vctrl=min(vctrl,val_pi(rj+pari(j)/12*pi**2,q))
        distintos=len({str(v) for v in E.values()})
        pred = 1 if c==q-1 else q-1
        # diferencias: valoracion exacta 2 si kappa no=0
        vd=None
        if kap%q:
            vd={val_pi(E[1]-E[j],q) for j in range(2,q)}
        res.append((q,c,p,vmin,vctrl,distintos,pred,vd))
print('C2prima v_min por q:', c2_min)
mal=[r for r in res if r[3]<3 or r[4]!=2 or r[5]!=r[6] or (r[7] is not None and r[7]!={2})]
print('pares', len(res),'fallos', mal)
print('min v_resto', min(r[3] for r in res), ' q=7:', [r[3] for r in res if r[0]==7])
# contraste nfeltval en q=7,11,13
cmp=0;tot=0
for q in (7,11,13):
    x=pari(f"Mod(x, polcyclo({q}))"); pi=x-1
    for t in range(1,q):
        for z in (H_exacto(q,t)-pari(1)/2+pari(t)/12*pi**2, H_exacto(q,t)-H_exacto(q,1)):
            if z==0: continue
            tot+=1; cmp+= val_pi(z,q)==val_nf(z,q)
print('valoracion propia = nfeltval:', cmp,'/',tot)
