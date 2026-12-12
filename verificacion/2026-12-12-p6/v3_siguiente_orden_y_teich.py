"""Verificador P6 · vía 3: coeficientes exactos en la base π (FLINT, Taylor propio) y
comprobación analítica (sympy) del orden siguiente; Teichmüller propio (Hensel con gmpy2)
frente a PARI; u ≡ −1/12 por tres vías. Sin aleatoriedad.

Predicción analítica del verificador (hecha antes de ejecutar este script):
  R(t) = 2F(t) − p + (p/6)t(π² − π³) ≡ −(11p/72)·t·π⁴ + [p = 7]·2t⁻¹π^{2p−4} (mod 𝔮^{p+4}),
  porque G(ω⁻¹) ≡ −log(1+π) coeficiente a coeficiente mod p y log(1+π)² = π² − π³ + (11/12)π⁴ − (5/6)π⁵ + …
  Así: b_4/p ≡ −11t/72 − [p=7]·2/t (mod p); v(R) = p+3 si p ≥ 7, p ≠ 11; en p = 11,
  b_4 ≡ 0 (mod p²) y b_5/p ≡ 5t/36 (mod 11), de donde v(R) = p + 4 = 15.
"""

import cypari2
import flint
import gmpy2
import sympy as sp

pari = cypari2.Pari()

# --- sympy: serie de log(1+y)^2 y la forma cerrada Σ_{x≠0} x⁻¹C(x,j) ≡ (−1)^j/j
y = sp.symbols("y")
ser = sp.series(sp.log(1 + y) ** 2, y, 0, 7).removeO()
print("log(1+y)^2 =", sp.expand(ser))


def closed_form_ok(p: int) -> bool:
    ok = True
    for j in range(1, p):
        s = sum(pow(x, -1, p) * sp.binomial(x, j) for x in range(1, p)) % p
        ok &= s == (sp.Integer(-1) ** j * sp.mod_inverse(j, p)) % p
    return ok


def teich_hensel(x: int, p: int, N: int) -> int:
    """Raíz de X^{p−1} − 1 ≡ 0 que reduce a x, por Newton con gmpy2 (no por potencia p^{N−1})."""
    q = gmpy2.mpz(p) ** N
    r = gmpy2.mpz(x)
    for _ in range(N + 2):
        f = gmpy2.powmod(r, p - 1, q) - 1
        df = (p - 1) * gmpy2.powmod(r, p - 2, q)
        r = (r - f * gmpy2.invert(df, q)) % q
    assert gmpy2.powmod(r, p - 1, q) == 1 and r % p == x % p
    return int(r)


def pi_basis(vz: list[int], p: int) -> list[int]:
    """vector de coeficientes en ζ^k (k < p) → base π^k (k ≤ p−2), con FLINT."""
    f = flint.fmpz_poly(vz)
    g = f(flint.fmpz_poly([1, 1]))  # composición: f(1 + y)
    P = flint.fmpz_poly.cyclotomic(p)(flint.fmpz_poly([1, 1]))
    r = g % P  # P mónico
    c = [int(a) for a in r.coeffs()]
    return (c + [0] * (p - 1))[: p - 1]


def vp(n: int, p: int) -> int:
    if n == 0:
        return 10**6
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


for p in [5, 7, 11, 13, 17, 19, 23, 29, 31]:
    N = 6
    q = p**N
    tp = [int(pari(f"lift(teichmuller({x} + O({p}^{N})))")) for x in range(1, p)]
    th = [teich_hensel(x, p, N) for x in range(1, p)]
    S = sum(x * w for x, w in zip(range(1, p), th))  # Σ x ω(x)
    c1 = S * pow(p - 1, -1, q) % q
    u_mod_p = (c1 // p) % p if c1 % p == 0 else None
    # vía Bernoulli: B_{1,ω} = (1/p) Σ a ω(a) ≡ B_2/2 (mod p) (Washington, cor. 5.15)
    b1w = (S // p) % p if S % p == 0 else None
    bern = sp.bernoulli(2) / 2
    bern_mod = int(bern.p * pow(int(bern.q), -1, p) % p)
    mpp = int((-pow(12, -1, p)) % p)
    print(f"=== p = {p}")
    print(f"  Teichmüller PARI == Hensel gmpy2: {tp == th};  forma cerrada (−1)^j/j: {closed_form_ok(p)}")
    print(f"  u mod p = {u_mod_p}, −1/12 mod p = {mpp};  B_(1,ω) mod p = {b1w}, B_2/2 mod p = {bern_mod}")
    # coeficientes exactos de R(t) en la base π (multiplicados por 6 para que sean enteros)
    for t in range(1, p):
        w = [0] * p
        for i in range(p):
            for j in range(p):
                w[(i + t * j) % p] += (i * j) % p
        b = pi_basis(w, p)
        b6 = [12 * x for x in b]  # 6·2F
        b6[0] -= 6 * p
        b6[2] += p * t
        b6[3] -= p * t
        # R6 = 6R = Σ b6_k π^k ; v = min k + (p−1) v_p(b6_k)
        v = min(k + (p - 1) * vp(c, p) for k, c in enumerate(b6) if c)
        if p >= 7 and p != 11:
            pred = (-(11 * t * pow(72, -1, p)) - (2 * pow(t, -1, p) if p == 7 else 0)) % p
            obs = (b6[4] // p) * pow(6, -1, p) % p if b6[4] % p == 0 else None
            if t <= 3 or obs != pred:
                print(f"  t={t}: v(R) = {v}; b_4/p mod p obs = {obs}, pred = {pred}")
        elif p == 11:
            obs4 = vp(b6[4], p)
            obs5 = (b6[5] // p) * pow(6, -1, p) % p if b6[5] % p == 0 else None
            pred5 = 5 * t * pow(36, -1, p) % p
            if t <= 3 or obs5 != pred5:
                print(f"  t={t}: v(R) = {v}; v_p(b_4) = {obs4}; b_5/p mod 11 obs = {obs5}, pred = {pred5}")
        else:
            print(f"  t={t}: v(R) = {v}")
