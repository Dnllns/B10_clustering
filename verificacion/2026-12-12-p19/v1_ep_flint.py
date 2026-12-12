"""Verificación independiente de E𝔓 (§15.4) sin nfeltval ni Kloosterman.

Idea: Z[η_n]/(π_p^3) ≅ F_p[x]/(Φ_{n'}(x)^3) si n = p·n', p ∤ n', p - 1 ≥ 3 (x ↦ η_n).
  - Φ_n ≡ Φ_{n'}^{p-1} (mod p); π_p = η_n^{n'} - 1 ↦ x^{n'} - 1, divisible por Φ_{n'}; (π_p) = rad(p).
  - R ∈ 𝔓^3 para todo 𝔓 | p  ⇔  R ≡ 0 en F_p[x]/(Φ_{n'}^3)   (Φ_{n'} sin cuadrados mod p).
Cada término se calcula DESDE LA DEFINICIÓN: η^{rū}/(η^u - 1), inversos en el anillo cociente.
Solo n ≤ 60 (regla del encargo). Fuera de dominio (p = 3, p² | n, n' = 1) solo como información.
"""
from math import gcd
import sys
import flint

N_MAX = 60


def units(n):
    return [u for u in range(1, n) if gcd(u, n) == 1]


def isprime(n):
    return n > 1 and all(n % d for d in range(2, int(n**0.5) + 1))


def ring(p, modpoly):
    def red(f):
        return f % modpoly

    def inv(f):
        g, s, _t = f.xgcd(modpoly)
        assert g.degree() == 0, "no invertible"
        return red(s * (1 / g[0]) if g[0] != 1 else s)

    return red, inv


def xpow(e, p):
    c = [0] * (e + 1)
    c[e] = 1
    return flint.nmod_poly(c, p)


def resto_E(n, p, k=3, con_pi2=True):
    """Devuelve {r: R mod Φ_{n'}^k} con R = H_n(r) + H_{n'}(β²r) - α² r J_{n'}(β²r) π_p²."""
    assert n <= N_MAX
    npr = n // p
    al, be = pow(npr, -1, p), pow(p, -1, npr)
    phi_np = flint.nmod_poly(flint.fmpz_poly.cyclotomic(npr).coeffs(), p)
    M = phi_np**k
    red, inv = ring(p, M)
    X = lambda e: red(xpow(e % n, p))  # η_n^e
    one = flint.nmod_poly([1], p)
    pi = red(X(npr) - one)
    U = units(n)
    Ub = {u: pow(u, -1, n) for u in U}
    invd = {u: inv(X(u) - one) for u in U}
    Up = units(npr)
    Upb = {w: pow(w, -1, npr) for w in Up}
    inv1 = {w: inv(X(p * w) - one) for w in Up}  # 1/(η_{n'}^w - 1), η_{n'} = η_n^p
    out = {}
    for r in range(n):
        H = flint.nmod_poly([0], p)
        for u in U:
            H = red(H + X(r * Ub[u]) * invd[u])
        s = be * be * r % npr
        Hp = flint.nmod_poly([0], p)
        Jp = flint.nmod_poly([0], p)
        for w in Up:
            num = X(p * s * Upb[w])
            Hp = red(Hp + num * inv1[w])
            Jp = red(Jp + num * X(p * w) * inv1[w] * inv1[w])
        R = red(H + Hp)
        if con_pi2:
            R = red(R - (al * al * (r % p)) * Jp * pi * pi)
        out[r] = R
    return out


def casos():
    for n in range(2, N_MAX + 1):
        for p in range(5, n + 1):
            if isprime(p) and n % p == 0 and n % (p * p) and n // p >= 2:
                yield n, p


if __name__ == "__main__":
    tot = 0
    print("n p n' | R≡0 mod Φ^3 (todo r) | control sin π²: unidades con R≢0 | #r con R≡0 mod Φ^4")
    for n, p in casos():
        res = resto_E(n, p)
        ok = all(R == 0 for R in res.values())
        ctrl = resto_E(n, p, con_pi2=False)
        U = units(n)
        ctrl_fail = sum(1 for r in U if ctrl[r] != 0)
        r4 = resto_E(n, p, k=4) if p - 1 >= 4 else None
        n4 = sum(1 for R in r4.values() if R == 0) if r4 else "-"
        tot += 1
        print(n, p, n // p, ok, f"{ctrl_fail}/{len(U)}", n4, flush=True)
        if not ok:
            print("FALLO", n, p)
    print("casos:", tot)
    # Fuera de dominio (información)
    print("--- fuera de dominio (info) ---")
    for n, p in [(6, 3), (12, 3), (15, 3), (21, 3), (33, 3)]:
        # p = 3: Z[η_n]/(π^3) no es F_p[x]/(Φ^3) (p - 1 = 2 < 3): uso k = 2 (mod 𝔓^2), válido
        res = resto_E(n, p, k=2)
        print("p=3 mod 𝔓^2:", n, all(R == 0 for R in res.values()))
