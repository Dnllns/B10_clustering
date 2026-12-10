from v4 import mat, coinc
from v1h import rbm_lit, rep
from collections import Counter
def show(tag,A):
    c=coinc(A); N=len(A)*len(A[0])
    cnt=Counter(x for r in A for x in r); c0=sum((v/N)**2 for v in cnt.values())
    print(tag,{n:round(v[0]*100,3) for n,v in c.items()},'c0=%.2f'%(100*c0))
for n0 in (1,100,12345,10**4):
    show(f'k2 n0={n0}',mat(10,2,n0,100,100))
show('k3 n0=0',mat(10,3,0,100,100)); show('k3 n0=1e4',mat(10,3,10**4,100,100))
pred=sum(1 for j in range(100) if (2*sum(int(c)**3 for c in str(j)))%9==0)/100
print('pred (c) k3 b10',pred)
show('RB- k2 n0=0',mat(10,2,0,100,100,rb=rbm_lit))
show('RB- k2 n0=1e4',mat(10,2,10**4,100,100,rb=rbm_lit))
for b in (8,10,12,16):
    for k in (1,2,3,4):
        show(f'RB- b{b} k{k}',mat(b,k,0,b*b,b*b,rb=rbm_lit))
