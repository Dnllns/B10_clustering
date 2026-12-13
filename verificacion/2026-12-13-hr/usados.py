import csv
from math import gcd
R='/home/dnllns/proyectos/B10_clustering/datos/'
def leer(fn, col='m'):
    with open(R+fn) as fh: return [int(r[col]) for r in csv.DictReader(fh)]
H23=leer('p18_h23_resumen.csv'); H24=leer('p19_h24_c1_nuevo.csv')
P60=leer('p18_exploracion_compuestos_resumen.csv')
VER={36, 75, 392, 5819, 5887, 8281, 11767, 13013, 15379, 20339, 137917, 142373}
USADOS=sorted(set(range(2,61))|set(H23)|set(H24)|{539,1001,1309,2002}|{m for m in range(2,501) if gcd(m,30)==1}|VER)
