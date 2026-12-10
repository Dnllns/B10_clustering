import csv
from collections import Counter
rows=list(csv.DictReader(open('/home/dnllns/proyectos/B10_clustering/datos/p3_barrido_h8_h9.csv')))
agree=0;tot=0;mis=[]
for r in rows:
    b,k=int(r['b']),int(r['k']); m=b-1
    pred = Counter(2*pow(d,k,m)%m for d in range(b))==Counter(2*d%m for d in range(b))
    obs = r['informe_igual_a_k1']=='True'
    tot+=1; agree+= pred==obs
    if pred!=obs: mis.append((b,k,pred,obs))
    if r['en_prediccion_h9']=='False' and obs: print('control coincide',b,k,'multiset_pred=',pred)
print(agree,'/',tot,'mismatch',mis)
