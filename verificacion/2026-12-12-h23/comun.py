"""Utilidades propias del verificador (H23). No importa nada de scripts/ del proyecto."""
from math import gcd

import numpy as np
import cypari2
import gmpy2

pari = cypari2.Pari()
pari.allocatemem(2 * 10**9, silent=True)


def divs(m):
    return [d for d in range(1, m + 1) if m % d == 0]


def sig(m):
    return sum(divs(m))


def mi_clase(m, a, c):
    a %= m
    c %= m
    g = gcd(gcd(a, c), m)  # gcd(0,0,m) = m
    n0 = m // g
    return (g, ((a // g) * (c // g)) % n0)


def todas_las_clases(m):
    return [(g, t) for g in divs(m) for t in range(m // g)]


# ---------- vía exacta con PARI: suma por filas en Q(zeta_m) ----------
def vector_por_filas(m, a, c):
    """Coeficientes de zeta^e (zeta = e^{2 pi i/m}, omega = zeta^-1) de
    F(a,c) = sum_i omega^{a i} * sum_j (i j mod m) omega^{c j}, fila a fila."""
    v = np.zeros(m, dtype=np.int64)
    j = np.arange(m, dtype=np.int64)
    ecol = (-c * j) % m
    for i in range(m):
        fila = (i * j) % m
        e = (ecol - a * i) % m
        np.add.at(v, e, fila)
    return v


_phi_cache = {}


def ciclo(m):
    if m not in _phi_cache:
        _phi_cache[m] = pari.polcyclo(m)
    return _phi_cache[m]


def clave_pari(m, v):
    """Forma canónica exacta: lift(Mod(sum v_e x^e, polcyclo(m)))."""
    P = pari.Polrev([int(x) for x in v])
    r = pari.lift(pari.Mod(P, ciclo(m)))
    return str(r)


def F_pari(m, a, c):
    return clave_pari(m, vector_por_filas(m, a, c))


# ---------- vía modular: Z[zeta_m] -> F_l, zeta -> r (orden m) ----------
def primos_l(m, cuantos, cota=2**25):
    """Primos l = k m + 1 < cota (de mayor a menor), comprobados con gmpy2 y PARI."""
    out = []
    k = (cota - 1) // m
    while len(out) < cuantos and k > 0:
        l = k * m + 1
        if gmpy2.is_prime(l) and bool(pari.isprime(l)):
            out.append(l)
        k -= 1
    return out


def raiz_orden_m(m, l, k=1):
    g = int(pari.znprimroot(l).lift())
    r = pow(g, (l - 1) // m, l)
    # orden exacto m
    for q in set(int(x) for x in pari.factor(m)[0]) if m > 1 else []:
        assert pow(r, m // q, l) != 1
    assert pow(r, m, l) == 1
    return pow(r, k, l)


def F_mod_todos(m, l, r):
    """Matriz m x m de F(a, c) mod l con zeta -> r: F = W V0 W^T, W[a][i] = r^{-a i}."""
    rinv = pow(r, -1, l)
    pot = np.array([pow(rinv, e, l) for e in range(m)], dtype=np.int64)
    idx = np.arange(m, dtype=np.int64)
    W = pot[(idx[:, None] * idx[None, :]) % m]
    V0 = (idx[:, None] * idx[None, :]) % m
    A = (W @ V0) % l  # entradas < l*m*m
    return (A @ W.T) % l  # productos < l^2, suma de m términos
