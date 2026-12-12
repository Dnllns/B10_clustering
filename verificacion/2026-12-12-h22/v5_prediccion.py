"""Recalcula la predicción con li de H22 por una vía propia (mpmath li con dps = 40 y, como
segunda vía, la integral de 1/log t con mpmath.quad) y la compara con datos/p17_h22_prediccion.csv.
Sin aleatoriedad."""
import csv, sys
from fractions import Fraction
from math import gcd
import mpmath as mp

BASES = [5, 9, 17, 33, 6, 7, 11, 13, 14, 19]
def k_b(b):
    k = 0
    while b**k < 10**7: k += 1
    return k
def rejilla(b):
    B = b ** k_b(b)
    return [int(Fraction(2 + i, 2) * B) for i in range(2 * b - 2)]
def c(L, r, m): return 1 if gcd((2 * L - r) % m, m) == 1 else 0
def phi(m): return sum(1 for a in range(1, m + 1) if gcd(a, m) == 1)

def masas(b, N, metodo):
    m = b - 1; w = [mp.mpf(0)] * (m + 1)
    j = 1
    while b**j <= N:
        for L in range(1, m + 1):
            lo, hi = L * b**j, min((L + 1) * b**j, N + 1)
            if hi > lo:
                if metodo == 'li':
                    w[L] += mp.li(hi) - mp.li(lo)
                else:
                    w[L] += mp.quad(lambda x: 1 / mp.log(x), [lo, hi])
        j += 1
    return w

def ley(w, m):
    tot, ph = sum(w), phi(m)
    return [sum(w[L] / tot * c(L, r, m) for L in range(1, m + 1)) / ph for r in range(m)]

pred = {}
for f in csv.DictReader(open(sys.argv[1])):
    pred[(int(f['base']), int(f['N']), int(f['r']))] = float(f['f_pred_li'])
print('filas en el CSV de predicción:', len(pred))

mp.mp.dps = 40
peor, n = 0.0, 0
amp = {}
for b in BASES:
    m = b - 1
    tabla = []
    for N in rejilla(b):
        f = ley(masas(b, N, 'li'), m)
        tabla.append(f)
        for r in range(m):
            peor = max(peor, abs(float(f[r]) - pred[(b, N, r)])); n += 1
    amp[b] = max(max(t[r] for t in tabla) - min(t[r] for t in tabla) for r in range(m))
print(f'li propia: {n} filas, máx |f_mía − f_csv| = {peor:.2e}')
for b in BASES:
    print(f'  b={b:2d} amplitud predicha (máx_r) = {float(amp[b]):.6f}')

# Segunda vía (quad) en un subconjunto: b = 7 y b = 14 (todas sus N) y b = 33 (3 N)
mp.mp.dps = 25
peor2 = 0.0
for b, Ns in ((7, rejilla(7)), (14, rejilla(14)), (33, rejilla(33)[::30])):
    m = b - 1
    for N in Ns:
        f = ley(masas(b, N, 'quad'), m)
        for r in range(m):
            peor2 = max(peor2, abs(float(f[r]) - pred[(b, N, r)]))
print(f'quad (1/log t): máx |f_quad − f_csv| = {peor2:.2e}')
# algunos valores de li para contrastar con Wolfram
mp.mp.dps = 30
for x in (7**9, 2 * 7**9, 14**7, 27 * 14**7 // 2 + 1):
    print('li(', x, ') =', mp.li(x))
