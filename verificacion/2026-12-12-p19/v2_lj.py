"""Lema J (§15.5) por dos vías independientes del script (que usa Kloosterman + nfeltval).
Vía 1 (FLINT): en Z[η_p]/(p) = F_p[t]/(t^{p-1}), t = π_p = η_p - 1.
   π²·J_p(s) = Σ_w η^{s w̄}·η^w·u_w², con u_w = π/(η^w - 1) = (Σ_{j≥1} C(w,j) t^{j-1})^{-1} (unidad).
   v_𝔮(J - c) = v_t(π²J - c·t²) - 2, válido mientras v_t(·) < p - 1.
Vía 2 (PARI): J_p(s) exacto desde la definición en Q[x]/Φ_p; integralidad (denominadores = 1)
   y valoración por p-integralidad de (J - J0)/π^k. Sin Kloosterman ni nfeltval.
Solo primos p ≤ 59 (n ≤ 60)."""
from math import comb
import flint
import cypari2


def primes(a, b):
    return [p for p in range(a, b + 1) if p > 1 and all(p % d for d in range(2, int(p**0.5) + 1))]


def via1(p):
    k = p - 1
    T = lambda cs: flint.nmod_poly([c % p for c in cs], p)
    eta = lambda e: T([comb(e % p, j) for j in range(min(k, e % p + 1))])  # (1+t)^e trunc
    u = {}
    for w in range(1, p):
        d = T([comb(w, j + 1) for j in range(min(k, w))])
        u[w] = d.inverse_series_trunc(k)
    def pi2J(s):
        acc = T([0])
        for w in range(1, p):
            wb = pow(w, -1, p)
            acc = acc + (eta(s * wb).mul_low(eta(w), k)).mul_low(u[w].mul_low(u[w], k), k)
        return acc
    def vt(f):
        cs = [int(c) for c in f.coeffs()]
        for i, c in enumerate(cs):
            if c % p:
                return i
        return 10**6  # ≥ k (no determinable)
    j0 = pi2J(0)
    inv12 = pow(12, -1, p)
    t2_12 = T([0, 0, inv12])
    vdiff = {s: vt(pi2J(s) - j0) - 2 for s in range(1, p)}
    v12 = {s: vt(pi2J(s) - t2_12) - 2 for s in range(0, p)}
    return vdiff, v12


P = cypari2.Pari()
P.allocatemem(800_000_000, silent=True)
P("J(n,s)=my(T=polcyclo(n));sum(w=1,n-1,if(gcd(w,n)==1,Mod(x^((s*lift(Mod(w,n)^-1))%n),T)*Mod(x^(w%n),T)/Mod(x^(w%n)-1,T)^2,0))")


def via2(p, kmax=8):
    T = P(f"polcyclo({p})")
    pi = P(f"Mod(x-1,{T})")
    out = {}
    integ = True
    j0 = P(f"J({p},0)")
    assert j0 == P(f"-({p}^2-1)/12"), "J_p(0)"
    for s in range(1, p):
        J = P(f"J({p},{s})")
        den = int(P.denominator(P.content(P.lift(J))))
        integ &= den == 1
        d = J - j0
        v = 0
        while v < kmax and int(P.denominator(P.content(P.lift(d / pi ** (v + 1))))) % p != 0:
            v += 1
        out[s] = v
    return integ, out


print("p | vía1 min v(J-J0) | vía1 min v(J-1/12) | vía1 distribución v(J-J0) | vía2 integral | vía2 min v(J-J0) (tope 8) | coinciden")
for p in primes(7, 59):
    vd, v12 = via1(p)
    integ, v2 = via2(p)
    dist = {}
    for s, v in vd.items():
        dist[v] = dist.get(v, 0) + 1
    coinc = all(min(vd[s], 8) == v2[s] for s in vd)
    print(p, min(vd.values()), min(v12.values()), dict(sorted(dist.items())), integ, min(v2.values()), coinc, flush=True)

# p = 5: fuera de dominio
print("--- p = 5 ---")
for s in range(5):
    print("J_5(%d) =" % s, P(f"J(5,{s})"))
print("--- integralidad de H_p (para S2), PARI desde la definición ---")
P("H(n,r)=my(T=polcyclo(n));sum(u=1,n-1,if(gcd(u,n)==1,Mod(x^((r*lift(Mod(u,n)^-1))%n),T)/Mod(x^(u%n)-1,T),0))")
bad = [(p, t) for p in primes(5, 59) for t in range(1, p) if int(P.denominator(P.content(P.lift(P(f"H({p},{t})"))))) != 1]
print("H_p(t) no enteros (p=5..59):", bad)
