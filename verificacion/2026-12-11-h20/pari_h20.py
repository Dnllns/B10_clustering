"""Verificación independiente de H20 con PARI (cypari2).

F(t) se calcula por OTRA fórmula: F(t) = Σ_{r∈U_p} r·Kl(t·r), Kl(n) = Σ_{u∈U_p} ζ^{u + n·u⁻¹},
en GP, sin usar coef_f/reducir/base_pi del proyecto. ζ = x mod polcyclo(p) (abstracto; las
afirmaciones P1–P6 son invariantes por Galois, que permuta las raíces primitivas).
Valoraciones con nfeltval(nf, ·, pr), nf = nfinit([polcyclo(p), [p]]), pr el único primo sobre p.
Uso: python -I pari_h20.py p1 p2 ... [--pares-todos] [--p5-todos]
"""
import sys, time, random
import cypari2

pari = cypari2.Pari()
pari.allocatemem(6 * 10**9)
pari("FK(p,t,T)=my(v=vector(p),inv=vector(p-1,u,lift(Mod(u,p)^-1)),k);"
     "for(r=1,p-1,for(u=1,p-1,k=(u+t*r*inv[u])%p;v[k+1]+=r));Mod(Polrev(v),T)")

FKc = pari("FK")
args = [a for a in sys.argv[1:] if not a.startswith("--")]
TODOS_PARES = "--pares-todos" in sys.argv
P5_TODOS = "--p5-todos" in sys.argv
random.seed(20261211)

def legendre(a, p):
    return int(pari.kronecker(a % p, p))

for p in map(int, args):
    t0 = time.time()
    T = pari.polcyclo(p)
    nf = pari.nfinit(pari([T, [p]]))
    dec = pari.idealprimedec(nf, p)
    assert len(dec) == 1 and int(dec[0][2]) == p - 1 and int(dec[0][3]) == 1
    pr = dec[0]
    z = pari.Mod(pari("x"), T)
    pz = z - 1
    ts = list(range(1, p))
    F = {t: FKc(p, t, T) for t in ts}
    def v(e):
        r = pari.nfeltval(nf, e, pr)
        return 10**9 if r.type() == 't_INFINITY' else int(r)
    sexto = pari("1/6")
    # P2, P1, P6 (todas las t)
    v2 = {t: v(2 * F[t] - p) for t in ts}
    v1 = {t: v(2 * F[t] - p + sexto * p * t * pz**2) for t in ts}
    v6 = {t: v(2 * F[t] - p + sexto * p * t * (pz**2 - pz**3)) for t in ts}
    # Vía de coeficientes en la base π, recalculada con PARI: subst(x -> y+1)
    y = pari("y")
    inv6 = pow(6, -1, p)
    fallo_coef_p1 = fallo_coef_p6 = 0
    for t in ts:
        b = [int(c) for c in pari.Vecrev(pari.subst(pari.lift(2 * F[t] - p), "x", y + 1))]
        b += [0] * (p - 1 - len(b))
        q = p * p
        ok1 = b[0] % q == 0 and b[1] % q == 0 and (b[2] + p * t * inv6) % q == 0 and all(b[k] % p == 0 for k in range(3, p - 1))
        ok6 = ok1 and (b[3] - p * t * inv6) % q == 0
        fallo_coef_p1 += not ok1
        fallo_coef_p6 += not ok6
    # P3: todos los pares o muestra
    pares = [(t, u) for i, t in enumerate(ts) for u in ts[i + 1:]]
    if not TODOS_PARES:
        pares = random.sample(pares, min(len(pares), 1500))
    v3 = [v(F[t] - F[u]) for t, u in pares]
    # P4
    distintos = len({str(pari.lift(F[t])) for t in ts})
    # Controles: reflexión, Galois, Kummer
    refl = all(F[t] + F[p - t] == p for t in ts)
    L1 = pari.lift(F[1])
    gal = all(pari.Mod(pari.subst(L1, "x", pari("x") ** a), T) == F[a * a % p] for a in ts)
    kum = sum(pow(xx, p + 1, p * p) for xx in range(1, p)) % (p * p) == (p * pow(12, -1, p)) % (p * p)
    # v_p(N(x)) = v_q(x) en los elementos usados (muestra)
    muestra_t = random.sample(ts, min(8, len(ts)))
    norma_ok = all(int(pari.valuation(pari.norm(2 * F[t] - p), p)) == v2[t] for t in muestra_t)
    norma_ok &= all(int(pari.valuation(pari.norm(6 * (2 * F[t] - p) + p * t * pz**2), p)) == v1[t] for t in muestra_t)
    # P5
    g = next(a for a in range(2, p) if legendre(a, p) == -1)
    if P5_TODOS:
        tp5 = ts
    else:
        tp5 = sorted(set([1, g, 2, 3, p - 1, (p + 1) // 2] + random.sample(ts, 6)))
    mp = {}
    p5_ok = True
    for t in tp5:
        P = pari.minpoly(F[t])
        chi = pari.charpoly(F[t])
        p5_ok &= int(pari.poldegree(P)) == (p - 1) // 2 and chi == P**2
        mp[t] = P
    for i, t in enumerate(tp5):
        for u in tp5[i + 1:]:
            mismo = mp[t] == mp[u]
            p5_ok &= mismo == (legendre(u * pow(t, -1, p), p) == 1)
    print(f"p={p} (p mod 4 = {p % 4}) | P2 v=p+1: {sum(x == p + 1 for x in v2.values())}/{p-1}"
          f" | P1 v>=p+2: {sum(x >= p + 2 for x in v1.values())}/{p-1} (valores {sorted(set(v1.values()))})"
          f" | P6 v>=p+3: {sum(x >= p + 3 for x in v6.values())}/{p-1} (valores {sorted(set(v6.values()))})"
          f" | coef P1 fallos {fallo_coef_p1}, P6 fallos {fallo_coef_p6}"
          f" | P3 {'todos' if TODOS_PARES else 'muestra'} {len(v3)} pares: v=p+1 en {sum(x == p + 1 for x in v3)}"
          f" | P4 distintos {distintos}/{p-1} | refl {refl} | Galois {gal} | Kummer {kum} | vp(N)=vq {norma_ok}"
          f" | P5 ({len(tp5)} t, NQR g={g}) {p5_ok} | {time.time() - t0:.1f} s", flush=True)
