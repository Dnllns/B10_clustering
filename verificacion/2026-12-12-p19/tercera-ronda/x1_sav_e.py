"""SA-v (e): vía propia. H_{p²}(r) para TODO r mod p² desde la definición en Q[x]/Φ_{p²} (x = η, PARI),
más una segunda vía por huellas mod ℓ (ℓ ≡ 1 mod n, ℓ ≈ 10⁹, dos primos) y mpmath.
Valoraciones por normas (f = 1). Solo n = 9, 25, 49 (≤ 60). C2′ en t ≡ 0 para p = 7..59."""
from math import gcd
import cypari2
import sympy
import mpmath as mp

P = cypari2.Pari()
P.allocatemem(1_000_000_000, silent=True)
P("H(n,r)=my(T=polcyclo(n));sum(u=1,n-1,if(gcd(u,n)==1,Mod(x^((r*lift(Mod(u,n)^-1))%n),T)/Mod(x^(u%n)-1,T),0))")
mp.mp.dps = 40
units = lambda n: [u for u in range(1, n) if gcd(u, n) == 1]


def vnorm(z, p):
    nz = P.norm(z)
    return "inf" if nz == 0 else int(P.valuation(nz, p))


def huellas(n):
    out = []
    ell = 10**9 - 10**9 % n + 1
    while len(out) < 2:
        if sympy.isprime(ell):
            h = pow(sympy.primitive_root(ell), (ell - 1) // n, ell)
            out.append({r: sum(pow(h, r * pow(u, -1, n) % n, ell) * pow(pow(h, u, ell) - 1, -1, ell) for u in units(n)) % ell for r in range(n)})
        ell += n
    return out


for p in (3, 5, 7):
    n = p * p
    T = P(f"polcyclo({n})")
    Hv = {r: P(f"H({n},{r})") for r in range(n)}
    Hp = {s: P(f"H({p},{s})") for s in range(p)}
    # LD: H_{p²}(p·s) = p·H_p(s), con η_p = η^p (x ↦ x^p)
    ld = sum(Hv[p * s] != p * P(f"Mod(subst(lift({Hp[s]}),x,x^{p}),{T})") for s in range(p))
    h0 = Hv[0] == P(f"-{p}*({p}-1)/2")
    dist_exact = len({str(P.lift(v)) for v in Hv.values()})
    hu = huellas(n)
    dist_h = [len(set(h.values())) for h in hu]
    E = lambda e: mp.expj(-2 * mp.pi * (e % n) / n)
    num = sorted(mp.fsum(E(r * pow(u, -1, n)) / (E(u) - 1) for u in units(n)).real for r in range(n))
    dist_num = 1 + sum(1 for a, b in zip(num, num[1:]) if b - a > mp.mpf(10) ** -30)
    coinc = [(a, b) for a in range(n) for b in range(a + 1, n) if Hv[a] == Hv[b]]
    v_nu = sorted({str(vnorm(Hv[p * s], p)) for s in range(p)})
    v_u = sorted({str(vnorm(Hv[r], p)) for r in units(n)})
    vpi = vnorm(P(f"Mod(x^{p}-1,{T})"), p)
    print(f"p={p} n={n}: distintos exacto/huellas/mpmath = {dist_exact}/{dist_h}/{dist_num}; LD fallos {ld}; H(0)=−p(p−1)/2: {h0}; "
          f"coincidencias {coinc}; v_𝔓 no unidades {v_nu}, unidades {v_u}; v_𝔓(π_p) = {vpi}")
    if p == 3:
        print("   H_3(0), H_3(1), H_3(2) =", [P.lift(Hp[s]) for s in range(3)], "; H_9(0), H_9(3), H_9(6) =", [P.lift(Hv[r]) for r in (0, 3, 6)])
    if p == 5:
        print("   H_5(1)=H_5(2):", Hp[1] == Hp[2], " H_5(3)=H_5(4):", Hp[3] == Hp[4])

# 𝔮·Z[η_{p²}] = 𝔓^p también sin H (p = 11, 13)
for p in (11, 13):
    n = p * p
    print(f"p={p}: v_𝔓(π_p) en Q(η_{n}) =", vnorm(P(f"Mod(x^{p}-1,polcyclo({n}))"), p))
# Paso 2: v_𝔮(H_p(s1) − H_p(s2)) = 2 para todo s1 ≢ s2 mod p, INCLUIDO 0; y v_𝔮(H_p(s)) = 0
bad = []
for p in [q for q in range(7, 60) if sympy.isprime(q)]:
    Hp = {s: P(f"H({p},{s})") for s in range(p)}
    assert 2 * Hp[0] - 1 == -p
    vs = {vnorm(Hp[a] - Hp[b], p) for a in range(p) for b in range(a + 1, p)}
    v0 = {vnorm(Hp[s], p) for s in range(p)}
    if vs != {2} or v0 != {0}:
        bad.append((p, vs, v0))
print("Paso 2–3 (p = 7..59): v_𝔮(H_p(s1)−H_p(s2)) = 2 y v_𝔮(H_p(s)) = 0 en todo s, incluido 0; fallos:", bad)
