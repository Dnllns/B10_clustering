"""Corolarios 2p (p = 5..29) y 3p (p = 5..19) de S3: distinción exacta por huellas mod ℓ grandes.
Huellas distintas ⇒ valores distintos (H_n(r) es ℓ-entero porque ℓ ∤ n)."""
from math import gcd
import sympy

units = lambda n: [u for u in range(1, n) if gcd(u, n) == 1]


def huella(n, ell):
    g = sympy.primitive_root(ell)
    h = pow(g, (ell - 1) // n, ell)
    return {r: sum(pow(h, r * pow(u, -1, n) % n, ell) * pow(pow(h, u, ell) - 1, -1, ell) for u in units(n)) % ell for r in range(n)}


def ells(n, k=2, base=10**9):
    out, ell = [], base - base % n + 1
    while len(out) < k:
        if sympy.isprime(ell):
            out.append(ell)
        ell += n
    return out

for n in [2 * p for p in (5, 7, 11, 13, 17, 19, 23, 29)] + [3 * p for p in (5, 7, 11, 13, 17, 19)]:
    U = units(n)
    r = [len({huella(n, e)[x] for x in U}) == len(U) for e in ells(n)]
    print(n, len(U), r)
# Control negativo: n = 20 (4p) debe dar coincidencias en las dos huellas
for n in (20, 28):
    U = units(n)
    print("control", n, [len({huella(n, e)[x] for x in U}) for e in ells(n)], "de", len(U))
