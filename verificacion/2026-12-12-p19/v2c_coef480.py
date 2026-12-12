"""Contraste: coeficiente de t^6 en π²(J_p(s) − J_p(0)) (F_p[t]/t^{p−1}) frente a −s²/480 mod p."""
import sys
sys.path.insert(0, ".")
from math import comb
import flint
from v2_lj import primes  # noqa (reusa la criba)

def coef(p, s):
    k = p - 1
    T = lambda cs: flint.nmod_poly([c % p for c in cs], p)
    eta = lambda e: T([comb(e % p, j) for j in range(min(k, e % p + 1))])
    acc0 = T([0]); acc = T([0])
    for w in range(1, p):
        u = T([comb(w, j + 1) for j in range(min(k, w))]).inverse_series_trunc(k)
        base = eta(w).mul_low(u.mul_low(u, k), k)
        acc = acc + eta(s * pow(w, -1, p)).mul_low(base, k)
        acc0 = acc0 + base
    d = acc - acc0
    cs = [int(c) for c in d.coeffs()] + [0] * 10
    return cs[:6], cs[6]

malos = 0
for p in primes(11, 59):
    for s in range(1, p):
        low, c6 = coef(p, s)
        esperado = (-s * s * pow(480, -1, p)) % p
        if any(low) or c6 != esperado:
            malos += 1
print("discrepancias con J_p(s) − J_p(0) ≡ −(s²/480)·π⁴ (mod 𝔮⁵), p = 11..59, todo s ∈ U_p:", malos)
