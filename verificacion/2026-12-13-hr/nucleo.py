"""Nucleo propio del verificador (independiente del proyecto)."""
from fractions import Fraction
from math import gcd
from functools import lru_cache
import numpy as np
import sympy as sp
import cypari2

pari = cypari2.Pari()
pari.allocatemem(2*10**9)

USADOS_EXTRA = {36, 75, 392, 5819, 5887, 8281, 11767, 13013, 15379, 20339, 137917, 142373,
                539, 1001, 1309, 2002, 1183}
PROHIBIDOS = {5929, 14161, 6517, 9317, 20111, 22477} | set(range(2049, 4001))

def guarda(m, usados=None):
    if m in PROHIBIDOS:
        raise PermissionError(m)
    if usados is not None and m not in usados:
        raise PermissionError(m)

def fac(n): return sp.factorint(n)
def divs(n): return sorted(sp.divisors(n))
def phi(n): return int(sp.totient(n))
def mu(n): return int(sp.mobius(n))
def sigma(n): return int(sp.divisor_sigma(n))

def orden(p, L):
    if L <= 2: return 1
    return int(sp.n_order(p % L, L))

# ---------- F directo por la definicion, exacto en Z[x]/Phi_m (x = omega) ----------
@lru_cache(None)
def phi_pol(m):
    return pari(f"polcyclo({m})")

def F_directo(m, a, c):
    guarda(m)
    I = np.arange(m, dtype=np.int64)[:, None]
    J = np.arange(m, dtype=np.int64)[None, :]
    val = (I * J) % m
    idx = (a * I + c * J) % m
    coef = np.bincount(idx.ravel(), weights=val.ravel().astype(np.float64), minlength=m)
    coef = [int(round(x)) for x in coef]
    pol = pari("Pol")(pari(list(reversed(coef))) if False else 0)
    # construir polinomio sum coef[k] x^k
    P = pari("Polrev")(coef)
    R = pari("lift")(pari("Mod")(P, phi_pol(m)))
    return tuple(int(x) for x in pari("Vecrev")(R, phi(m))) if m > 1 else (coef[0],)

def F_clase(m, g, t):
    return F_directo(m, g % m, (g * t) % m)

def es_racional(v):
    return all(x == 0 for x in v[1:])

# ---------- H_n exacto en Q(eta_n), eta_n raiz primitiva = Mod(x, Phi_n) ----------
@lru_cache(None)
def H_exacto(n, r):
    if n > 60: raise PermissionError(n)
    x = pari(f"Mod(x, polcyclo({n}))")
    s = pari(0)
    for u in range(1, n):
        if gcd(u, n) == 1:
            ub = pow(u, -1, n)
            s += x ** ((r * ub) % n) / (x ** u - 1)
    return s
