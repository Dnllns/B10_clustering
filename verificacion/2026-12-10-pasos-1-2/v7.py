from sympy import primerange
def digs(n,b):
    o=[]
    while n: o.append(n%b); n//=b
    return o
print(210%7,201%7,sorted(str(210)),sorted(str(201)))
cnt=0
for b in range(3,37):
    m=b-1
    for q in primerange(2,40):
        if m%q==0: continue
        if b%q==0: n,n2=b,1
        else:
            n=next(x for x in range(b, b*b*q+b, b*b) if x%q==0); n2=n-m
        A=sorted(d for d in digs(n,b) if d); B=sorted(d for d in digs(n2,b) if d)
        assert A==B and n%q==0 and n2%q!=0,(b,q,n,n2); cnt+=1
print('pares ok',cnt)
