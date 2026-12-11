"""L3 exacto en Q(zeta_N), N = p(p-1): F(t) = p/2 + sum_{chi impar} c_chi G(chi)^2 conj(chi)(t).
Tambien: c_chi = 0 para chi par no principal, c_chi0 = p/2, G(chi0) = -1, y L1 (Kloosterman)."""
import sys, time
import cypari2
pari = cypari2.Pari()
pari.allocatemem(4 * 10**9)

def primroot(p):
    return int(pari.znprimroot(p).lift())

for p in [int(a) for a in sys.argv[1:]]:
    t0 = time.time()
    N = p * (p - 1)
    y = pari("y")
    PhiN = pari.polcyclo(N, y)
    Y = pari.Mod(y, PhiN)
    zp = Y ** (p - 1)        # raiz p-esima primitiva
    eta = Y ** p             # raiz (p-1)-esima primitiva
    g = primroot(p)
    log = {pow(g, e, p): e for e in range(p - 1)}
    zpow = [zp ** k for k in range(p)]
    etapow = [eta ** k for k in range(p - 1)]
    def chi(k, x):           # chi_k(g^e) = eta^(k e)
        return etapow[(k * log[x]) % (p - 1)]
    def chib(k, x):
        return etapow[(-k * log[x]) % (p - 1)]
    # F(t) por la doble suma
    def F(t):
        s = 0
        coef = [0] * p
        for i in range(p):
            for j in range(p):
                coef[(i + t * j) % p] += (i * j) % p
        return sum(c * zpow[e] for e, c in enumerate(coef))
    G = {k: sum(chi(k, x) * zpow[x] for x in range(1, p)) for k in range(p - 1)}
    c = {k: pari("1") * sum(x * chib(k, x) for x in range(1, p)) / (p - 1) for k in range(p - 1)}
    ok_princ = (c[0] == pari(p) / 2) and (G[0] == -1)
    ok_pares = all(c[k] == 0 for k in range(2, p - 1, 2))
    ok_impares_no_nulos = all(c[k] != 0 for k in range(1, p - 1, 2))
    A = {k: c[k] * G[k] ** 2 for k in range(1, p - 1, 2)}
    ok_l3 = True
    for t in range(1, p):
        rhs = pari(p) / 2 + sum(A[k] * chib(k, t) for k in A)
        ok_l3 &= (F(t) - rhs == 0)
    # Mellin: Kl(c) = (1/(p-1)) sum_chi G(chi)^2 conj(chi)(c)
    ok_mellin = True
    for cc in range(1, p):
        kl = sum(zpow[(yy + cc * pow(yy, -1, p)) % p] for yy in range(1, p))
        rhs = sum(G[k] ** 2 * chib(k, cc) for k in range(p - 1)) / (p - 1)
        ok_mellin &= (kl - rhs == 0)
    extra = ""
    if p == 5:
        # chi_1(2) = eta^(log 2) con g = 2: eta = y^5 tiene orden 4; ¿chi_1(2) = i en el encaje zeta_20 = e^{-2 pi i/20}?
        pari.default("realprecision", 60)
        emb = pari("exp(-2*Pi*I/20)")
        val = lambda z: pari.subst(pari.lift(z), y, emb)
        extra = (f" chi1(2)={complex(val(chi(1, 2)))} zeta_5={complex(val(zp))} "
                 f"a_chi1={complex(val(A[1]))} (5sqrt5/4)(1+i)={complex(pari('5*sqrt(5)/4*(1+I)'))}")
    print(f"p={p}: L3 exacto={ok_l3} Mellin={ok_mellin} principal(c=p/2,G=-1)={ok_princ} "
          f"c_par=0:{ok_pares} c_impar!=0:{ok_impares_no_nulos}{extra} [{time.time()-t0:.1f}s]", flush=True)
