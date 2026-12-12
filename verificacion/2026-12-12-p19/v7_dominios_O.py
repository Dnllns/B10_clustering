"""Solapamiento de los dominios O1–O6 con datos ya usados (H23) y con teoremas (S2, S3, C2′, LJ).
Solo aritmética de índices: NO calcula ningún H_n ni J_n."""
from math import gcd
import sympy
C_GEN = [77, 91, 119, 121, 133, 143, 161, 169, 187, 343, 1001] + [62, 74, 82, 86, 94, 106, 118, 122, 134, 142, 146, 154, 158, 166, 178, 182, 194]
C_3P = [3 * p for p in (23, 29, 31, 37, 41, 43, 47, 53, 59, 61)]
C_5Q = [5 * q for q in (13, 17, 19, 23, 29, 31, 37, 41)]
C_R = [98, 100, 104]
H23 = set(C_GEN + C_3P + C_5Q + C_R)
qmin = {7: 11, 11: 19, 13: 23, 17: 37, 19: 41, 23: 53, 29: 71, 31: 83}
def S2(n):
    f = sympy.factorint(n)
    if len(f) != 2 or any(e > 1 for e in f.values()):
        return False
    p, q = sorted(f)
    return p >= 7 and p in qmin and q >= qmin[p]
O5 = [n for n in range(61, 201) if gcd(n, 30) == 1]
prim = [n for n in O5 if sympy.isprime(n)]
comp = [n for n in O5 if not sympy.isprime(n)]
print("O5: n en 61..200 con mcd(n,30)=1:", len(O5), "| primos (C2′ + soporte):", len(prim), "| compuestos:", comp)
print("   compuestos en H23 (C_GEN):", [n for n in comp if n in H23], "| fuera de H23:", [n for n in comp if n not in H23])
print("   unidades cubiertas por S2:", [n for n in comp if S2(n)])
O4 = [n for n in range(61, 201) if n % 4]
print("O4 (4∤n, 61..200):", len(O4), "| en H23:", len([n for n in O4 if n in H23]),
      "| 2p/3p (S3, unidades):", len([n for n in O4 if (n % 2 == 0 and sympy.isprime(n // 2) and n // 2 >= 5) or (n % 3 == 0 and sympy.isprime(n // 3) and n // 3 >= 5)]),
      "| primos:", len([n for n in O4 if sympy.isprime(n)]))
O3 = list(range(61, 151))
print("O3: primos en 61..150 (LJ ⇒ sin ceros, ya teorema):", len([n for n in O3 if sympy.isprime(n)]), "de", len(O3))
O2 = [p for p in range(61, 114) if sympy.isprime(p)]
print("O2: primos 61..113:", O2, "(todos ≥ 11: cubiertos por el desarrollo −s²/480·π⁴ si se formaliza)")
print("O1: 121 y 169 en H23 C_GEN:", 121 in H23, 169 in H23)
