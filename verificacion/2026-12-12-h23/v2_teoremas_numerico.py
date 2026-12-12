"""V2 (verificador H23): T1, LD, H_n(0), corolario de herencia (y su identidad de Möbius), R,
P3p y P5q, comprobados NUMÉRICAMENTE con una implementación propia de H_n (definición directa,
complex128) y F por FFT 2D (np.fft.fft2, convención omega = e^{-2 pi i/m}). Sin semilla (determinista)."""
from functools import lru_cache
from math import gcd

import numpy as np
from sympy import mobius, primefactors, totient, isprime


def divs(m):
    return [d for d in range(1, m + 1) if m % d == 0]


@lru_cache(None)
def Hvec(n):
    """H_n(r) para r = 0..n-1, por la definición: sum_{u in U_n} eta^{r ubar}/(eta^u - 1)."""
    eta = np.exp(-2j * np.pi / n)
    out = np.zeros(n, dtype=complex)
    for u in range(1, n):
        if gcd(u, n) == 1:
            ub = pow(u, -1, n)
            r = np.arange(n)
            out += eta ** ((r * ub) % n) / (eta**u - 1)
    return out


def H(n, r):
    return Hvec(n)[r % n]


@lru_cache(None)
def Ffft(m):
    i = np.arange(m)
    V0 = (i[:, None] * i[None, :]) % m
    return np.fft.fft2(V0.astype(float))  # sum V0 e^{-2 pi i (a i + c j)/m}


def clase(m, a, c):
    g = gcd(gcd(a % m, c % m), m)
    n0 = m // g
    return g, ((a % m // g) * (c % m // g)) % n0


def T1(m, g, t):
    n0 = m // g
    s = sum(H(n, t * (n // n0) ** 2) / n for n in divs(m) if n > 1 and n % n0 == 0)
    return m * m * s + (m * m * (m - 1) / 2 if g == m else 0)


def rel(x, y):
    return abs(x - y) / max(1.0, abs(y))


# ---- T1 en todos los pares, m = 1..60 y algunos m > 60 ----
peor = 0.0
for m in list(range(1, 61)) + [62, 64, 72, 81, 98, 100, 121]:
    FF = Ffft(m)
    cache = {}
    for a in range(m):
        for c in range(m):
            cl = clase(m, a, c)
            if cl not in cache:
                cache[cl] = T1(m, *cl)
            peor = max(peor, rel(FF[a, c], cache[cl]))
print(f"T1 (fft2 vs fórmula con H_n directa), m=1..60 + {{62,64,72,81,98,100,121}}, todos los pares: peor error rel = {peor:.2e}")
print("  m=1: F(0,0) =", Ffft(1)[0, 0], " T1 =", T1(1, 1, 0))

# ---- imaginaria de F (F real) ----
print("max |Im F| m<=60:", max(np.abs(Ffft(m).imag).max() for m in range(1, 61)))

# ---- LD y H_n(0) ----
peor_ld, casos = 0.0, 0
for n in range(2, 301):
    for q in primefactors(n):
        n1 = n // q
        if n1 == 1:
            continue
        for s in range(n1):
            if n1 % q:
                qb = pow(q, -1, n1)
                rhs = q * H(n1, s) - H(n1, qb * s)
            else:
                rhs = q * H(n1, s)
            peor_ld = max(peor_ld, rel(H(n, q * s), rhs))
            casos += 1
print(f"LD: n=2..300, todos q|n con n'>1 y todo s mod n': {casos} casos, peor error rel {peor_ld:.2e}")
print("H_n(0) = -phi(n)/2, n=2..300:", max(rel(H(n, 0), -int(totient(n)) / 2) for n in range(2, 301)))
# ¿la relación vale con s cualquiera en Z (no solo mod n')? H_n(q s) depende de s mod n' -> ok por construcción
# LD con n' = 1 (fuera de dominio): H_q(q s) = H_q(0) = -(q-1)/2 ; q H_1 no está definido.

# ---- identidad de Möbius del corolario y corolario ----
peor_mob = 0.0
peor_cor = 0.0
fallos_fuera = []
for n0 in range(2, 40):
    for k in range(1, 40):
        if n0 * k > 400:
            continue
        sqf = mobius(k) != 0
        cop = gcd(k, n0) == 1
        for t in range(n0):
            lhs = H(n0 * k, t * k * k)
            rhs = sum(int(mobius(k // e)) * e * H(n0, e * t) for e in divs(k))
            err = rel(lhs, rhs)
            if sqf and cop:
                peor_mob = max(peor_mob, err)
            elif err > 1e-8:
                fallos_fuera.append((n0, k, t))
print(f"Möbius H_(n0 k)(t k^2) = sum mu(k/e) e H_n0(e t) [k libre de cuadrados, (k,n0)=1]: peor {peor_mob:.2e}")
print("  fuera de hipótesis falla en", len(fallos_fuera), "casos; ejemplos", fallos_fuera[:4])
for m in range(2, 201):
    for g in divs(m):
        n0 = m // g
        if n0 == 1 or mobius(g) == 0 or gcd(g, n0) != 1:
            continue
        for t in range(n0):
            cor = (m * m / n0) * sum(int(totient(g // e)) / (g // e) * H(n0, e * t) for e in divs(g))
            peor_cor = max(peor_cor, rel(cor, T1(m, g, t)))
print(f"Corolario de herencia vs T1, m=2..200: peor {peor_cor:.2e}")

# ---- R ----
peor_refl = max(rel(H(n, t) + H(n, -t), -int(mobius(n))) for n in range(2, 301) for t in range(1, n) if gcd(t, n) == 1)
peor_anti = max(rel(H(n, r + n // 2), -H(n, r)) for n in range(2, 301, 2) for r in range(n))
peor_cor_r = 0.0
for m in range(2, 201, 2):
    FF = Ffft(m)
    for t in range(1, m):
        if gcd(t, m) == 1:
            peor_cor_r = max(peor_cor_r, rel(FF[1, (m // 2 - t) % m], FF[1, t] + m * int(mobius(m))))
print(f"R reflexión n<=300: {peor_refl:.2e}; antiperiodicidad n par <=300: {peor_anti:.2e}; corolario F(1,m/2-t)=F(1,t)+m mu(m), m par <=200 (fft): {peor_cor_r:.2e}")
# reflexión con t no unidad (fuera de dominio): ¿falla?
nf = sum(rel(H(n, t) + H(n, -t), -int(mobius(n))) > 1e-8 for n in range(2, 61) for t in range(n) if gcd(t, n) != 1)
print("  reflexión con t no unidad (fuera de dominio), n<=60: fallos", nf)

# ---- no genericidad para m par con mu = 0 (m >= 8): clases (1,t) y (1, m/2 - t) distintas ----
malos = []
for m in range(4, 201, 2):
    if mobius(m) != 0:
        continue
    ok = any(gcd(t, m) == 1 and (m // 2 - t) % m != t for t in range(1, m))
    if not ok:
        malos.append(m)
print("m par con mu=0 en 4..200 sin par de clases distintas:", malos)

# ---- H_3 y P3p ----
print("H_3(0), H_3(1), H_3(2) =", [complex(np.round(H(3, r), 12)) for r in range(3)])
print("H_5(1), H_5(2), H_5(3), H_5(4) =", [complex(np.round(H(5, r), 12)) for r in range(1, 5)])
filas = []
for p in [2, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61]:
    m = 3 * p
    FF = Ffft(m)
    if p % 3 == 1:
        ok = abs(FF[p, 2 * p]) < 1e-6 * m**3 and abs(FF[1, 2 * p]) < 1e-6 * m**3
    else:
        ok = abs(FF[p, 2 * p] - 3 * p * p) < 1e-6 * m**3 and abs(FF[1, p] - 3 * p * p) < 1e-6 * m**3
    filas.append((p, p % 3, ok))
print("P3p (fft; (p,2) -> par (p, 2p)):", filas)
filas = []
for q in [2, 3, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 59, 61]:
    m = 5 * q
    FF = Ffft(m)
    e = lambda x, y: abs(x - y) < 1e-7 * m**3
    ok = (e(FF[q, q], FF[q, 2 * q]) and e(FF[q, 3 * q], FF[q, 4 * q]) and e(FF[1, q], FF[1, 2 * q])
          and e(FF[1, 3 * q], FF[1, 4 * q]))
    filas.append((q, q % 5, ok))
print("P5q (fft; las 4 igualdades):", filas)
