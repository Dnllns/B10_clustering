"""Implementación propia e independiente (verificador H24). No importa nada del proyecto."""
from math import gcd
import numpy as np
import flint, gmpy2
from sympy import factorint, divisors, isprime, totient

def dominio():
    def d1(m): return m % 2 == 1 and gcd(m, 30) == 1 and not isprime(m)
    def d2(m):
        if m % 4 != 2: return False
        k = m // 2
        return gcd(k, 30) == 1 and k >= 7 and all(e == 1 for e in factorint(k).values())
    D1 = [m for m in range(501, 2048) if d1(m) and m not in (539, 1001, 1309)]
    D2 = [m for m in range(501, 2048) if d2(m) and m != 2002]
    return D1, D2

def primos_l(m, n, desde=2**19):
    """n primos l ≡ 1 mod m, l < 2**21, primalidad con FLINT y gmpy2."""
    out = []; l = (desde // m + 1) * m + 1
    while len(out) < n:
        a = flint.fmpz(l).is_prime(); b = gmpy2.is_prime(l)
        assert a == b
        if a: out.append(l)
        l += m
    assert out[-1] < 2**21
    return out

def raiz_orden(m, l):
    # raíz de orden exacto m: busca x con x^((l-1)/m) de orden m
    fm = factorint(m)
    for x in range(2, l):
        r = pow(x, (l - 1) // m, l)
        if all(pow(r, m // q, l) != 1 for q in fm):
            return r

def clase_ids(m):
    a = np.arange(m)[:, None]; c = np.arange(m)[None, :]
    g = np.gcd(np.gcd(a, c), m)
    n0 = m // g
    t = ((a // g) * (c // g)) % n0
    return g, t

def F_mod(m, l, r):
    """Matriz F(a,c) mod l, ω -> r^{-1}. float64 exacto: l < 2^21, m < 2^11."""
    assert l < 2**21 and m < 2**11
    w = pow(r, -1, l)
    pot = np.array([pow(w, e, l) for e in range(m)], dtype=np.int64)
    idx = np.arange(m)
    W = pot[(idx[:, None] * idx[None, :]) % m].astype(np.float64)
    V = ((idx[:, None] * idx[None, :]) % m).astype(np.float64)
    X = np.fmod(W @ V, l)
    Y = np.fmod(X @ W.T, l)
    assert np.all(Y == np.floor(Y))
    return Y.astype(np.int64)

def vec_exacto(m, a, c):
    """coeficientes de ζ^e (ζ = e^{2πi/m}) de F(a,c) = Σ (ij mod m) ζ^{-(ai+cj)}."""
    out = np.zeros(m, dtype=np.int64)
    j = np.arange(m)
    for i in range(m):
        np.add.at(out, (-(a * i + c * j)) % m, (i * j) % m)
    return out
