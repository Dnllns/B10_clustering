from fractions import Fraction as F
def d5(i,j):
    if i<5 and j<5: return (i+j)%5
    if i<5: return 5+(i+j)%5
    if j<5: return 5+(i-j)%5
    return (i-j)%5
sig={1:5,5:8,8:9,9:4,4:2,2:7,7:0,0:1,3:6,6:3}
P=[list(range(10))]
for _ in range(7): P.append([sig[x] for x in P[-1]])
m=lambda *xs: __import__('functools').reduce(d5,xs)
for k in range(8):
    und=sum(1 for a in range(10) for b in range(10) for c in range(10) if a!=c and
            m(P[(k+2)%8][a],P[(k+1)%8][b],P[k%8][c])==m(P[(k+2)%8][c],P[(k+1)%8][b],P[k%8][a]))
    tw=sum(1 for a in range(10) for b in range(10) if a!=b and m(P[(k+1)%8][a],P[k%8][a])==m(P[(k+1)%8][b],P[k%8][b]))
    ph=sum(1 for a in range(2,10) for (x,y) in [((1,a),(a,0)),((a,0),(1,a))] if m(P[(k+1)%8][x[0]] if False else P[(k+1)%8][x[0]],P[k%8][x[1]])==m(P[(k+1)%8][y[0]],P[k%8][y[1]]))
    print(k,'salto det',F(900-und,900),float(F(900-und,900)),'gemelo det',F(90-tw,90),'fonetico det',F(16-ph,16))
