"""SA-v (§15.6) por vía propia. H_{p²}(r) desde la DEFINICIÓN en Q[x]/Φ_{p²} con x = η (PARI).
Valoración v_𝔓, 𝔓 = (λ), λ = x − 1, por dos vías:
  (i) normas: v_𝔓(z) = v_p(N(z)) (p totalmente ramificado, f = 1);
  (ii) p-integralidad de z/λ^k en la base de potencias (base entera de Z[η]).
Solo n = p² ≤ 60 (p = 3, 5, 7) para H. Las piezas sin H (Σ a^j η^{2a}, lema W) también en p = 11, 13."""
from math import comb
import cypari2

P = cypari2.Pari()
P.allocatemem(1_000_000_000, silent=True)
P("H(n,r)=my(T=polcyclo(n));sum(u=1,n-1,if(gcd(u,n)==1,Mod(x^((r*lift(Mod(u,n)^-1))%n),T)/Mod(x^(u%n)-1,T),0))")


def vnorm(z, p):
    nz = P.norm(z)
    return 10**9 if nz == 0 else int(P.valuation(nz, p))


def vint(z, lam, p, lo=-10, hi=80):
    """máximo k con z/λ^k p-entero (búsqueda lineal)."""
    if z == 0:
        return 10**9
    k = lo
    while k < hi and int(P.denominator(P.content(P.lift(z / lam ** (k + 1))))) % p != 0:
        k += 1
    return k


out = []
for p in (3, 5, 7):
    n = p * p
    T = P(f"polcyclo({n})")
    lam = P(f"Mod(x-1,{T})")
    eta = P(f"Mod(x,{T})")
    U = [r for r in range(1, n) if r % p]
    Hv = {r: P(f"H({n},{r})") for r in U}
    # (a)
    va, vres_n, vres_i, fallos_cerr, depA = set(), 10**9, 10**9, 0, 0
    A_por_clase = {}
    G_no_entero = 0
    for r in U:
        rb = pow(r, -1, n)
        va.add((vnorm(Hv[r], p), vint(Hv[r], lam, p)))
        res = Hv[r] + P(f"{p}*{rb}/2") * lam ** -2
        vres_n = min(vres_n, vnorm(res, p)); vres_i = min(vres_i, vint(res, lam, p))
        # SA′ propia: H = p·Σ_a η^{2a} θ_a^{−α₁}/(θ_a − 1), θ_a = η_p^{x_a} = η^{p·x_a}
        S = P(0); A = P(0); G = P(0)
        for a in range(1, p):
            xa = r * pow(a, -1, p) % p
            al1 = (a * a * rb % n) // p
            th = eta ** (p * xa)
            S += eta ** (2 * a) * th ** (-al1) / (th - 1)
            A += eta ** (2 * a) / (th - 1)
            g = (th ** (-al1) - 1) / (th - 1)
            G += eta ** (2 * a) * g
        fallos_cerr += (p * S != Hv[r])
        G_no_entero += int(P.denominator(P.content(P.lift(G)))) != 1
        key = r % p
        if key in A_por_clase and A_por_clase[key] != A:
            depA += 1
        A_por_clase.setdefault(key, A)
    out.append(f"p={p}: (v_norma, v_λ) de H en unidades = {sorted(va)} (esperado {n-p-2}); "
               f"v(resto (a)) ≥ {vres_n}/{vres_i} (esperado ≥ {n-p-1}); SA′ fallos {fallos_cerr}; "
               f"A depende solo de r mod p: {depA == 0}; G no entero: {G_no_entero}")
    # (b), (c) todos los pares, por las dos vías
    dist = {}
    for i, r1 in enumerate(U):
        for r2 in U[i + 1:]:
            d = Hv[r1] - Hv[r2]
            v1, v2 = vnorm(d, p), vint(d, lam, p)
            prof = int((r1 - r2) % p == 0)
            dist.setdefault((prof, v1, v2), 0)
            dist[(prof, v1, v2)] += 1
    out.append(f"   pares (prof, v_norma, v_λ): {dist}  esperado prof0→{n-p-2}, prof1→{n-3}")
    # paso 3: v(π_p^-1 − λ^-p) (se afirma ≥ 1 − p)
    pip = eta ** p - 1
    out.append(f"   v(π_p⁻¹ − λ^(−p)) = {vnorm(1/pip - lam**(-p), p)} (afirmado ≥ {1-p}; cota fina p²−3p+1 = {p*p-3*p+1})")
    # paso 6: α₁(a; r₂) ≡ α₁(a; r₁) − m r̄₁² a² (mod p)
    bad6 = 0
    for r1 in U:
        for m in range(1, p):
            r2 = (r1 + p * m) % n
            c = m * pow(r1, -2, n)
            for a in range(1, p):
                a1 = (a * a * pow(r1, -1, n) % n) // p
                a2 = (a * a * pow(r2, -1, n) % n) // p
                bad6 += (a2 - (a1 - c * a * a)) % p != 0
    out.append(f"   paso 6 (dependencia de α₁): fallos {bad6}")

# Piezas sin H: Σ_a a η^{2a} ≡ −½ λ^{p−2} (mod 𝔓^{p−1}) y Σ_a a² η^{2a} ≡ ½ λ^{p−3} (mod 𝔓^{p−2})
for p in (3, 5, 7, 11, 13):
    n = p * p
    T = P(f"polcyclo({n})")
    lam = P(f"Mod(x-1,{T})"); eta = P(f"Mod(x,{T})")
    s1 = sum((a * eta ** (2 * a) for a in range(1, p)), P(0))
    s2 = sum((a * a * eta ** (2 * a) for a in range(1, p)), P(0))
    v1 = vnorm(s1 + lam ** (p - 2) / 2, p)
    v2 = vnorm(s2 - lam ** (p - 3) / 2, p)
    out.append(f"p={p}: v(Σaη^2a + ½λ^(p−2)) = {v1} (≥ {p-1}?), v(Σa²η^2a − ½λ^(p−3)) = {v2} (≥ {p-2}?), "
               f"v(Σaη^2a) = {vnorm(s1, p)}, v(Σa²η^2a) = {vnorm(s2, p)}")
# Lema W (enteros, otra implementación: coeficientes de C(2a,k) vía polinomio de PARI)
badW = []
for p in [q for q in range(3, 60) if all(q % d for d in range(2, q))]:
    b1 = [sum(a * comb(2 * a, k) for a in range(1, p)) for k in range(p)]
    b2 = [sum(a * a * comb(2 * a, k) for a in range(1, p)) for k in range(p)]
    ok = all(b1[k] % p == 0 for k in range(p - 2)) and (2 * b1[p - 2] + 1) % p == 0
    ok &= all(b2[k] % p == 0 for k in range(p - 3)) and (2 * b2[p - 3] - 1) % p == 0
    if not ok:
        badW.append(p)
out.append(f"Lema W en p = 3..59: fallos {badW}; p=3: b1(1) = {sum(a*comb(2*a,1) for a in (1,2))}, b2(0) = {sum(a*a for a in (1,2))}")
print("\n".join(out))
