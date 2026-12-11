"""V6: P16 por otras vías: raíz digital iterando sumas de cifras reales; PARI para los restos;
conteo de cuadrados mod 2^24−1 por TCR con fórmula cerrada para p^e; factorización con 3 libs."""
import ast
import csv
from fractions import Fraction
import cypari2
import flint
import sympy as sp

pari = cypari2.Pari()
PROY = "/home/dnllns/proyectos/B10_clustering"

def suma_cifras(n, b):
    s = 0
    while n:
        n, r = divmod(n, b)
        s += r
    return s

def raiz_digital(n, b):
    while n >= b:
        n = suma_cifras(n, b)
    return n

# 1) conjuntos de raíces digitales, por iteración real de sumas de cifras sobre n = 1..3m
filas = {}
with open(f"{PROY}/datos/p16_filtro_potencias.csv") as fh:
    for r in csv.DictReader(fh):
        filas[(int(r["b"]), int(r["k"]))] = (ast.literal_eval(r["posibles"]), float(r["rechaza"]))
mal = []
for b in range(3, 37):
    m = b - 1
    for k in (2, 3):
        s_iter = sorted({raiz_digital(n**k, b) for n in range(1, 3 * m + 1)})
        s_pari = sorted({(int(pari.lift(pari.Mod(x, m) ** k)) or m) for x in range(m)})
        pos, rech = filas[(b, k)]
        if not (s_iter == s_pari == pos) or abs(rech - (1 - Fraction(len(pos), m))) > 1e-15:
            mal.append((b, k, s_iter, s_pari, pos))
print("P16 conjuntos bases 3..36 (iteración de cifras, PARI, CSV) discrepancias:", mal or "ninguna")
print("base 10 cuadrados:", filas[(10, 2)][0], "cubos:", filas[(10, 3)][0])

# 2) cuadrados mod q: fórmula cerrada
def n_cuad_pe(p, e):
    if p == 2:
        return {1: 2, 2: 2}.get(e, (2**e + (8 if e % 2 == 0 else 10)) // 6)
    if e % 2 == 0:
        return (p ** (e + 1) + p + 2) // (2 * (p + 1))
    return (p ** (e + 1) + 2 * p + 1) // (2 * (p + 1))

def n_cuad(q, fact):
    out = 1
    for p, e in fact:
        out *= n_cuad_pe(p, e)
    return out

q = 2**24 - 1
f_pari = [(int(a), int(b)) for a, b in zip(*pari.factor(q))]
f_flint = sorted((int(a), int(b)) for a, b in flint.fmpz(q).factor())
f_sympy = sorted(sp.factorint(q).items())
print("2^24−1 =", q, "factorización PARI/FLINT/sympy iguales:", f_pari == f_flint == f_sympy, f_pari)
# comprobar la fórmula p^e por fuerza bruta en los factores pequeños y en 256
for p, e in [(3, 2), (5, 1), (7, 1), (13, 1), (17, 1), (241, 1), (2, 8), (97, 1)]:
    bf = len({(x * x) % p**e for x in range(p**e)})
    assert bf == n_cuad_pe(p, e), (p, e, bf)
s256 = n_cuad_pe(2, 8); s9 = n_cuad_pe(3, 2); sq = n_cuad(q, f_pari)
r9 = 1 - Fraction(s9, 9); r256 = 1 - Fraction(s256, 256); rq = 1 - Fraction(sq, q)
comb = 1 - Fraction(s256, 256) * Fraction(sq, q)
print(f"mod 9: {s9} cuadrados, rechazo {r9} = {float(r9):.6f}")
print(f"mod 256: {s256} cuadrados, rechazo {r256} = {float(r256):.6f}")
print(f"mod 2^24−1: {sq} cuadrados, rechazo = {float(rq):.6f}")
print(f"combinado 256 + 2^24−1: {float(comb):.6f}")
# fuerza bruta independiente del conteo mod 2^24−1 (bytearray)
cnt = bytearray(q)
x = 0
for i in range(q):
    cnt[(i * i) % q] = 1
print("mod 2^24−1 por fuerza bruta:", sum(cnt), "== TCR:", sum(cnt) == sq)
# GMP
g32 = Fraction(s256, 256)
for p, e in [(3, 2), (5, 1), (7, 1), (13, 1), (17, 1)]:
    g32 *= Fraction(n_cuad_pe(p, e), p**e)
g64 = g32 * Fraction(n_cuad_pe(97, 1), 97)
print(f"GMP 32 bits (256, 9, 5, 7, 13, 17): rechazo {float(1 - g32):.6f}; 64 bits (+97): {float(1 - g64):.6f}")
sub = Fraction(1)
for p, e in [(3, 2), (5, 1), (7, 1), (13, 1), (17, 1)]:
    sub *= Fraction(n_cuad_pe(p, e), p**e)
print(f"solo los submódulos 9·5·7·13·17 (sin 256): rechazo {float(1 - sub):.6f}; con 241 añadido: {float(1 - sub * Fraction(121, 241)):.6f}")
