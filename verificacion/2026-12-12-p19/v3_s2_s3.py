"""S2/S3 (§15.6): cotas, C_p, q mínimo y corolarios 2p, 3p. Solo n ≤ 60.
Vías: mpmath (cot/csc) para tamaños; huellas exactas mod ℓ (ℓ ≡ 1 mod n primo, η_n ↦ g^{(ℓ−1)/n})
para distinción: huellas distintas ⇒ valores distintos (los valores son ℓ-enteros, ℓ ∤ 2n).
q mínimo con sympy.nextprime y gmpy2.next_prime."""
from math import gcd
import mpmath as mp
import gmpy2
import sympy

mp.mp.dps = 40
units = lambda n: [u for u in range(1, n) if gcd(u, n) == 1]


def H_mp(n, r):
    # 1/(η^u − 1) = −1/2 + (i/2)cot(π u/n), η = e^{−2πi/n}
    s = mp.mpc(0)
    for u in units(n):
        s += mp.expj(-2 * mp.pi * (r * pow(u, -1, n) % n) / n) * (mp.mpf(-1) / 2 + mp.j / 2 * mp.cot(mp.pi * u / n))
    return s


def J_mp(n, s_):
    t = mp.mpc(0)
    for w in units(n):
        z = mp.expj(-2 * mp.pi * w / n)
        t += mp.expj(-2 * mp.pi * (s_ * pow(w, -1, n) % n) / n) * z / (z - 1) ** 2
    return t


def huella(n, ell, g, val):
    """H_n(r) mod ℓ para todo r: η ↦ h de orden n."""
    h = pow(g, (ell - 1) // n, ell)
    out = {}
    for r in range(n):
        acc = 0
        for u in units(n):
            acc += pow(h, r * pow(u, -1, n) % n, ell) * pow(pow(h, u, ell) - 1, -1, ell)
        out[r] = acc % ell
    return out


def ell_para(n, k=0):
    c = []
    ell = n + 1
    while len(c) < 2:
        if sympy.isprime(ell) and ell > 2 * n:
            c.append(ell)
        ell += n
    return c


# 1) C_p por otra vía (cot: Σ csc(x) = Σ cot(x/2) − cot(x)… uso csc = 1/sin con mpmath a 40 díg y gmpy2 mpfr 200 bits)
gmpy2.get_context().precision = 200
print("p | C_p (mpmath) | C_p (gmpy2) | (p²−1)/12 | q_min sympy | q_min gmpy2 | C_p > p")
for p in (7, 11, 13, 17, 19, 23, 29, 31):
    c1 = mp.fsum(1 / mp.sin(mp.pi * u / p) for u in range(1, p))
    c2 = sum(1 / gmpy2.sin(gmpy2.const_pi() * u / p) for u in range(1, p))
    um = max(c1, mp.mpf(p * p - 1) / 12)
    q1 = sympy.nextprime(int(mp.floor(um)))
    q2 = int(gmpy2.next_prime(int(mp.floor(um))))
    print(p, mp.nstr(c1, 12), str(c2)[:14], f"{(p*p-1)/12:g}", q1, q2, c1 > p)

# 2) Cotas de tamaño en primos p ≤ 59 (todas las s): |H_p(s)| ≤ C_p/2, |J_p(s)| ≤ (p²−1)/12
viol = 0
for p in [q for q in range(5, 60) if sympy.isprime(q)]:
    Cp = mp.fsum(1 / mp.sin(mp.pi * u / p) for u in range(1, p))
    for s_ in range(p):
        if abs(H_mp(p, s_)) > Cp / 2 + mp.mpf(10) ** -30 or abs(J_mp(p, s_)) > mp.mpf(p * p - 1) / 12 + mp.mpf(10) ** -30:
            viol += 1
    assert abs(J_mp(p, 0) + mp.mpf(p * p - 1) / 12) < mp.mpf(10) ** -30
print("violaciones de las cotas (p = 5..59):", viol)

# 3) Corolarios de S3: 2p (p = 5..29) y 3p (p = 5..19)
print("n | distintos en U_n (huella ℓ1) | (huella ℓ2) | (mpmath, sep. mín.)")
for n in [2 * p for p in (5, 7, 11, 13, 17, 19, 23, 29)] + [3 * p for p in (5, 7, 11, 13, 17, 19)]:
    U = units(n)
    res = []
    for ell in ell_para(n):
        g = sympy.primitive_root(ell)
        hu = huella(n, ell, g, None)
        res.append(len({hu[r] for r in U}) == len(U))
    vals = sorted(float(H_mp(n, r).real) for r in U)
    sep = min(b - a for a, b in zip(vals, vals[1:]))
    print(n, res[0], res[1], f"{sep:.3e}")

# 4) Datos de S3: J_2(1), H_3, J_3
print("J_2(1) =", mp.nstr(J_mp(2, 1), 15), "| H_3(1), H_3(2) =", mp.nstr(H_mp(3, 1), 12), mp.nstr(H_mp(3, 2), 12),
      "| J_3(1), J_3(2) =", mp.nstr(J_mp(3, 1), 12), mp.nstr(J_mp(3, 2), 12))
# 5) Control: n' = 4 y 5 violan (b), y 5n′: H_{5·2}? (información: n = 4p, 5p)
print("J_4(1), J_4(3), J_5(1), J_5(4) =", [mp.nstr(abs(J_mp(a, b)), 3) for a, b in ((4, 1), (4, 3), (5, 1), (5, 4))])
for n in (20, 28, 44, 52, 35, 55):
    U = units(n)
    vals = [H_mp(n, r).real for r in U]
    d = len({mp.nstr(v, 25) for v in vals})
    print(f"info n={n}: valores distintos en unidades {d}/{len(U)}")
