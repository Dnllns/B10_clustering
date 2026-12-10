from decimal import Decimal, getcontext
from fractions import Fraction
import cypari2; pari=cypari2.Pari()
import importlib.util
spec=importlib.util.spec_from_file_location("v","%s/v.py"%__import__("os").path.dirname(__file__))
def rd10(s):  # s: cadena de cifras decimales
    n=sum(int(c) for c in s if c.isdigit())
    while n>=10: n=sum(int(c) for c in str(n))
    return n
getcontext().prec=200
out=[]
for n in range(0,41):
    x=Decimal(360)/(Decimal(2)**n)
    assert Fraction(x)==Fraction(360,2**n)   # exacto
    s=format(x.normalize(),'f')
    # vía alternativa: cifras de 360*5^n (mismo string sin punto y ceros)
    alt=360*5**n
    out.append((n,s,rd10(s),rd10(str(alt))))
for r in out[:21]: print(r)
print("todos 9 n=0..40:",all(r[2]==9 and r[3]==9 for r in out))
print("poligonos n=3..100:",all(rd10(str((k-2)*180))==9 for k in range(3,101)), "y hasta 10000:",all(rd10(str((k-2)*180))==9 for k in range(3,10001)))
print("eneagono exterior 40 ->",rd10("40"),"interior 140 ->",rd10("140"))
# orbita hasta b=200: preperiodo=v2, periodo=znorder (implementacion propia minima)
def rd(n,b):
    while n>=b:
        s=0
        while n: s+=n%b; n//=b
        n=s
    return n
for b in range(3,201):
    xs=[1]; seen={1:0}
    while True:
        x=rd(2*xs[-1],b)
        if x in seen: pre,per=seen[x],len(xs)-seen[x]; break
        seen[x]=len(xs); xs.append(x)
    m=b-1; a=(m&-m).bit_length()-1; mp=m>>a
    assert pre==a and per==(1 if mp==1 else int(pari.znorder(pari.Mod(2,mp)))), b
    assert set(xs)=={pow(2,t,m) or m for t in range(a+per)}
print("b=3..200 preperiodo/periodo/visitados OK")
