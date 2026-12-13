import sys; sys.path.insert(0,'.')
from nucleo import *
from teoria import *
import time
def comprobar(m, todas=True):
    fams=familias(m)
    cache={}
    def F(c):
        if c not in cache: cache[c]=F_clase(m,*c)
        return cache[c]
    fa=fb=fv=0; colapsan=[]; nfam=0
    for f in fams:
        cls=clases_familia(m,f)
        L0=f['L0']
        need = todas or (L0>=3 and len(f['K'])>1) or L0<=2 and cls[0][1]==0
        if not need: continue
        n0=m//f['g']
        for (g,t) in cls:
            x=(t//f['h']) % L0 if L0>1 else 0
            for k in f['K']:
                t2=f['h']*(x*k%L0)%n0
                if F((g,t))!=F((g,t2)): fa+=1
        if f['rac']:
            vals={F(c) for c in cls}
            if len(vals)!=1: fb+=1
            for c in cls:
                v=F(c)
                if not es_racional(v) or Fraction(v[0])!=valor_Q(m,*c): fv+=1
        if L0>=3 and len(f['K'])>1: colapsan.append((f['g'],f['h'],L0,f['S'],len(f['K']),f['rac'], len({F(c) for c in cls}), len(cls)))
    return fa,fb,fv,colapsan,cache

if __name__=='__main__':
    t0=time.time()
    tot_cls=0
    for m in list(range(2,61))+[75,392]:
        fa,fb,fv,col,cache=comprobar(m)
        tot_cls+=len(cache)
        if col or fa or fb or fv:
            print(m, 'fallos a,b,val:',fa,fb,fv,'familias que colapsan (g,h,L0,S,|K|,rac,#valores,#clases):',col)
    print('clases evaluadas',tot_cls, round(time.time()-t0,1),'s')
