"""Pruebas cortas de §15 por vía numérica (mpmath, 40 díg.) y PARI, independiente del script.
Solo n ≤ 60."""
from math import gcd
import itertools
import random
import mpmath as mp
import cypari2
import sympy

mp.mp.dps = 40
EPS = mp.mpf(10) ** -30
random.seed(20261212)
P = cypari2.Pari()
units = lambda n: [u for u in range(1, n) if gcd(u, n) == 1]
E = lambda n, e: mp.expj(-2 * mp.pi * (e % n) / n)  # η_n^e


def H(n, r, k=1):  # σ_k aplicado a la definición: η → η^k
    return mp.fsum(E(n, k * r * pow(u, -1, n)) / (E(n, k * u) - 1) for u in units(n))


def J(n, s):
    return mp.fsum(E(n, s * pow(w, -1, n)) * E(n, w) / (E(n, w) - 1) ** 2 for w in units(n))


def K(a, b, n):
    return mp.fsum(E(n, a * u + b * pow(u, -1, n)) for u in units(n))


def ram(n, r):
    return mp.fsum(E(n, r * u) for u in units(n))


mu = lambda n: int(sympy.mobius(n))
fallos = {}
NS = range(2, 61)
# LK y LJ1(a): muestra estratificada: todos los n, r ∈ {0, unidad, no unidad}
for n in NS:
    rs = {0, random.choice(units(n))}
    nu = [r for r in range(1, n) if gcd(r, n) > 1]
    if nu:
        rs.add(random.choice(nu))
    for r in rs:
        lk = mp.fsum(y * K(y, r, n) for y in range(n)) / n
        fallos["LK"] = fallos.get("LK", 0) + (abs(lk - H(n, r)) > EPS)
        lj = mp.fsum(y * (n - y) * K(y, r, n) for y in range(n)) / (2 * n)
        fallos["LJ1a"] = fallos.get("LJ1a", 0) + (abs(lj - J(n, r)) > EPS)
# LJ1(b)
for p in [q for q in NS if sympy.isprime(q)]:
    fallos["LJ1b"] = fallos.get("LJ1b", 0) + (abs(J(p, 0) + mp.mpf(p * p - 1) / 12) > EPS)
# G1, G2 en todo n ≤ 40 (todo r, k muestra)
for n in range(2, 41):
    for r in range(n):
        h = H(n, r)
        fallos["G2"] = fallos.get("G2", 0) + (abs(h + H(n, -r) + ram(n, r)) > EPS)
        fallos["Hreal"] = fallos.get("Hreal", 0) + (abs(h.imag) > EPS)
        for k in random.sample(units(n), min(3, len(units(n)))):
            fallos["G1"] = fallos.get("G1", 0) + (abs(H(n, r, k) - H(n, k * k * r)) > EPS)
            fallos["G1_J"] = fallos.get("G1_J", 0) + (abs(mp.fsum(E(n, k * r * pow(w, -1, n)) * E(n, k * w) / (E(n, k * w) - 1) ** 2 for w in units(n)) - J(n, k * k * r)) > EPS)
# G3: casos r² ≡ −1
casos = [(n, r) for n in NS for r in range(n) if (r * r + 1) % n == 0]
casos_u = [(n, r) for (n, r) in casos if gcd(r, n) == 1]
g3 = sum(abs(H(n, r) + H(n, pow(r, -1, n)) + mu(n)) > EPS for (n, r) in casos_u)
print("G3: casos r²≡−1 en n ≤ 60 (r en 0..n−1):", len(casos), "| con n ≥ 2 y r unidad:", len(casos_u), "| fallos:", g3)
print("   desglose:", casos)
# G4
g4 = 0
for n in NS:
    seen, orbs = set(), 0
    for r in range(n):
        if r in seen:
            continue
        orbs += 1
        seen |= {k * k * r % n for k in units(n)}
    f = sum(sum(1 for x in units(e) if x * x % e == 1 % e) if e > 1 else 1 for e in sympy.divisors(n))
    g4 += orbs != f
fallos["G4"] = g4
# RC3/RC4: trazas con número de clases (PARI qfbclassno), p ≡ 3 (mod 4)
primos = [q for q in range(3, 60) if sympy.isprime(q)]
rc4 = 0
signo = 0
for p in primos:
    for q in primos:
        if q == p:
            continue
        tr = mp.fsum(H(p, k * k * q) for k in units(p)).real  # Tr = Σ_k σ_k (G1)
        tr2 = mp.fsum(H(p, q, k) for k in units(p)).real      # Tr = Σ_k σ_k (definición)
        if p % 4 == 1:
            esperado = mp.mpf(p - 1) / 2
        else:
            B1 = mp.mpf(-1) / 3 if p == 3 else -int(P.qfbclassno(-p))
            esperado = mp.mpf(p - 1) / 2 + sympy.legendre_symbol(q % p, p) * (-p * B1)
        rc4 += abs(tr - esperado) > EPS or abs(tr2 - esperado) > EPS
        if p % 4 == 3 and q % 4 == 3 and q < p:
            tq = mp.fsum(H(q, p, k) for k in units(q)).real
            signo += mp.sign(tr - mp.mpf(p - 1) / 2) == mp.sign(tq - mp.mpf(q - 1) / 2)
fallos["RC4"] = rc4
fallos["RC4_signo_no_opuesto"] = signo
# RC3: A_n(χ) = −n·B_{1,χ} para χ = (D/·) primitivo real impar con |D| = n (D discriminante fundamental < 0)
rc3 = 0
nD = 0
for n in NS:
    D = -n
    if not int(P.isfundamental(D)):
        continue
    nD += 1
    chi = {x: int(P.kronecker(D, x)) for x in units(n)}
    assert chi[n - 1] == -1
    tau = mp.fsum(chi[x] * E(n, x) for x in units(n))
    S = mp.fsum(chi[u] / (E(n, u) - 1) for u in units(n))
    B1 = mp.mpf(sum(chi[a] * a for a in units(n))) / n
    rc3 += abs(tau * S + n * B1) > EPS
    # traza completa en r = 1: −μφ/2 + Σ_{χ real impar} χ(1)A — aquí solo el primitivo; se omite
fallos["RC3_primitivos"] = rc3
print("RC3: discriminantes fundamentales −n con n ≤ 60:", nD)
# M2 triángulo (todas las factorizaciones coprimas, r muestra)
m2 = 0
nfac = 0
for n in NS:
    for n1 in sympy.divisors(n):
        n2 = n // n1
        if not (1 < n1 < n2 and gcd(n1, n2) == 1):
            continue
        nfac += 1
        a, b = pow(n2, -1, n1), pow(n1, -1, n2)
        for r in random.sample(range(n), min(3, n)):
            tri = -mp.fsum(K(x1, a * r, n1) * K(x2, b * r, n2) for x1 in range(n1) for x2 in range(n2) if x1 * n2 + x2 * n1 >= n)
            m2 += abs(tri - H(n, r)) > EPS
fallos["M2"] = m2
print("M2: factorizaciones coprimas n1<n2 en n ≤ 60:", nfac)
# LD₂ (muestra)
ld2 = 0
for n in range(4, 61):
    for q in sympy.primefactors(n):
        npr = n // q
        if npr < 2:
            continue
        for s in random.sample(range(npr), min(3, npr)):
            rhs = q * q * J(npr, s) - (J(npr, pow(q, -1, npr) * s) if npr % q else 0)
            ld2 += abs(J(n, q * s) - rhs) > EPS
fallos["LD2"] = ld2
# SA (p = 3, 5, 7; todo r unidad) y control p = 2
for p in (2, 3, 5, 7):
    n = p * p
    bad = 0
    for r in units(n):
        rb = pow(r, -1, n)
        sa = mp.fsum((l * l * rb % n) * E(n, 2 * l) for l in units(n)) / p
        bad += abs(sa - H(n, r)) > EPS
    print(f"SA p={p}: fallos {bad}/{len(units(n))}")
print(fallos)
