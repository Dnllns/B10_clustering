import sys, csv, itertools
from fractions import Fraction as F
sys.path.insert(0, sys.argv[1])
from stdnum import luhn as sl, verhoeff as sv, damm as sd
L=4
# --- Verhoeff from D5 construction
def d5(i,j):
    if i<5 and j<5: return (i+j)%5
    if i<5: return 5+(i+j)%5
    if j<5: return 5+(i-j)%5
    return (i-j)%5
D=[[d5(i,j) for j in range(10)] for i in range(10)]
sig={1:5,5:8,8:9,9:4,4:2,2:7,7:0,0:1,3:6,6:3}
P=[list(range(10))]
for _ in range(7): P.append([sig[x] for x in P[-1]])
INV=[next(j for j in range(10) if D[i][j]==0) for i in range(10)]
# compare with project tables (read literally from file text, not import)
src=open('/home/dnllns/proyectos/B10_clustering/scripts/p15_digitos_control.py').read()
ns={}
import re
for name in ['_VD','_VP','_VINV']:
    m=re.search(name+r' = (\[.*?\n\])' if name!='_VINV' else r'_VINV = (\[.*?\])',src,re.S)
    ns[name]=eval(m.group(1))
print('VD==D5', ns['_VD']==D, 'VP==sigma^k', ns['_VP']==P, 'VINV', ns['_VINV']==INV)
print('sigma^8 = id', [sig[x] for x in P[7]]==list(range(10)))
def verh(s):
    c=0
    for i,ch in enumerate(reversed(s+'0')): c=D[c][P[i%8][int(ch)]]
    return INV[c]
def luhn(s):
    t=0
    for i,ch in enumerate(reversed(s)):
        d=int(ch)*(2 if i%2==0 else 1); t+=d//10+d%10
    return -t%10
def dr(n): return 0 if n==0 else (n-1)%9+1
def drit(n):
    while n>=10: n=sum(map(int,str(n)))
    return n
def B(s):
    r=int(s[0])
    for ch in s[1:]:
        r-=int(ch)
        while r<0: r+=9
    return r
S={'A':lambda s: drit(int(s)),'B':B,
   'C':lambda s: drit(int(''.join(str(int(c)**3) for c in str(int(s))))),
   'D':lambda s: drit(int(''.join(str(int(c)**2) for c in str(int(s))))),
   'S1':lambda s: sum(map(int,s))%10,'LUHN':luhn,'VERHOEFF':verh,
   'DAMM':lambda s:int(sd.calc_check_digit(s)),
   'MOD11w':None}
def mod11(s):  # ISBN-10-like weights 5..2 on 4 digits: check in 0..10 (10='X')
    t=sum((L+1-i)*int(c) for i,c in enumerate(s)); return (-t)%11
S['MOD11w']=mod11
def mod97(s): return 98-(int(s)*100)%97
S['MOD97']=mod97
cargas=[f"{n:04d}" for n in range(10**L)]
# cross-check with stdnum
assert all(luhn(s)==int(sl.calc_check_digit(s)) for s in cargas)
assert all(verh(s)==int(sv.calc_check_digit(s)) for s in cargas)
print('luhn/verhoeff == python-stdnum on all 10^4 payloads')
def ev(s):
    for i in range(L):
        for a in '0123456789':
            if a!=s[i]: yield 'unica',i,s[:i]+a+s[i+1:]
    for i in range(L-1):
        if s[i]!=s[i+1]: yield 'adyacente',i,s[:i]+s[i+1]+s[i]+s[i+2:]
    for i in range(L-2):
        if s[i]!=s[i+2]: yield 'salto',i,s[:i]+s[i+2]+s[i+1]+s[i]+s[i+3:]
    for i in range(L-1):
        if s[i]==s[i+1]:
            for b in '0123456789':
                if b!=s[i]: yield 'gemelo',i,s[:i]+b+b+s[i+2:]
    for i in range(L-1):  # fonetico: "1a"<->"a0", a in 2..9 (e.g. 13<->30)
        x=s[i:i+2]
        if x[0]=='1' and x[1] in '23456789': yield 'fonetico',i,s[:i]+x[1]+'0'+s[i+2:]
        if x[1]=='0' and x[0] in '23456789': yield 'fonetico',i,s[:i]+'1'+x[0]+s[i+2:]
res={}
for k,f in S.items():
    t={s:f(s) for s in cargas}
    tot={};det={};pos={}
    for s in cargas:
        for c,i,e in ev(s):
            tot[c]=tot.get(c,0)+1; dd=t[e]!=t[s]; det[c]=det.get(c,0)+dd
            pos.setdefault((c,i),[0,0]); pos[(c,i)][0]+=dd; pos[(c,i)][1]+=1
    res[k]=(det,tot,pos)
    print(k, {c:(det[c],tot[c],round(det[c]/tot[c],6)) for c in tot})
csvr={(r['esquema'],r['clase']):r for r in csv.DictReader(open('/home/dnllns/proyectos/B10_clustering/datos/p15_digitos_control.csv'))}
ok=all(int(csvr[(k,c)]['detectados'])==res[k][0][c] and int(csvr[(k,c)]['eventos'])==res[k][1][c] for (k,c) in csvr)
print('CSV coincide (21 filas):', ok, len(csvr))
print('Verhoeff salto por posicion', {k:v for k,v in res['VERHOEFF'][2].items() if k[0]=='salto'}, F(16960,18000))
print('B por posicion', {k:v for k,v in res['B'][2].items() if k[0]!='unica'})
# excesses: list detected events that theory says undetected
def lista(k, cond):
    t={s:S[k](s) for s in cargas}; out=[]
    for s in cargas:
        for c,i,e in ev(s):
            if cond(c,i,s,e) and t[e]!=t[s]: out.append((c,s,e,t[s],t[e]))
    return out
cl3=lambda x:(x**3)%9; cl2=lambda x:(x**2)%9
dif=lambda s,e:[j for j in range(L) if s[j]!=e[j]]
print('A exc', lista('A',lambda c,i,s,e:c=='unica' and abs(int(s[i])-int(e[i]))==9))
print('B exc unica', lista('B',lambda c,i,s,e:c=='unica' and abs(int(s[i])-int(e[i]))==9))
print('B exc ady/salto', lista('B',lambda c,i,s,e:c in('adyacente','salto') and (i>0 if c=='adyacente' else i>0 or abs(int(s[0])-int(s[2]))==9) or (c=='adyacente' and i==0 and abs(int(s[0])-int(s[1]))==9)))
print('C exc', lista('C',lambda c,i,s,e:c=='unica' and cl3(int(s[i]))==cl3(int(e[i]))))
print('D exc n', len(lista('D',lambda c,i,s,e:c=='unica' and cl2(int(s[i]))==cl2(int(e[i])))))
