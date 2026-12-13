import sys, hashlib, csv; sys.path.insert(0, '.')
import gmpy2, flint, cypari2
from math import gcd
from nucleo_v import dominio
pari = cypari2.Pari()
D1, D2 = dominio()
filas = []
csvr = {int(x['m']): x['reducciones'] for x in csv.DictReader(open('/home/dnllns/proyectos/B10_clustering/datos/p19_h24_c1_nuevo.csv'))}
mal = 0
for m in D1 + D2:
    ls = []; l = (10**9 // m + 1) * m + 1
    while len(ls) < 2:
        a, b = gmpy2.is_prime(l), flint.fmpz(l).is_prime()
        assert a == b
        if a: ls.append(l)
        l += m
    k = 2
    while gcd(k, m) != 1 or k * k % m == 1: k += 1
    fila = []
    for l in ls:
        gam = int(pari.znprimroot(l).lift())
        r1 = pow(gam, (l - 1) // m, l)
        fila += [(m, l, 1, r1), (m, l, k, pow(r1, k, l))]
    filas += fila
    mio = ' '.join(f'{l}:{kk}:{r}' for _, l, kk, r in fila)
    mal += mio != csvr[m]
txt = '\n'.join(f'{m},{l},{k},{r}' for m, l, k, r in filas)
print('sha', hashlib.sha256(txt.encode()).hexdigest(), 'filas CSV distintas:', mal)
