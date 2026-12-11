from fractions import Fraction as F
from functools import reduce
def d5(i,j):
    if i<5 and j<5: return (i+j)%5
    if i<5: return 5+(i+j)%5
    if j<5: return 5+(i-j)%5
    return (i-j)%5
sig={1:5,5:8,8:9,9:4,4:2,2:7,7:0,0:1,3:6,6:3}
P=[list(range(10))]
for _ in range(7): P.append([sig[x] for x in P[-1]])
def seg(k,digs):  # digs left->right, rightmost has exponent k; product in processing order (right first)
    n=len(digs); return reduce(d5,[P[(k+n-1-j)%8][digs[j]] for j in reversed(range(n))])
for k in range(8):
    js=sum(1 for a in range(10) for b in range(10) for c in range(10) if a!=c and seg(k,[a,b,c])!=seg(k,[c,b,a]))
    tw=sum(1 for a in range(10) for b in range(10) if a!=b and seg(k,[a,a])!=seg(k,[b,b]))
    ph=sum(1 for a in range(2,10) for x,y in [((1,a),(a,0)),((a,0),(1,a))] if seg(k,list(x))!=seg(k,list(y)))
    jt=sum(1 for a in range(10) for b in range(10) for c in range(10) if a!=c and seg(k,[a,b,a])!=seg(k,[c,b,c]))
    print(k,'salto',F(js,900),'gemelo',F(tw,90),round(tw/90,6),'fonetico',F(ph,16),'gemelo-salto',F(jt,900),round(jt/900,6))
