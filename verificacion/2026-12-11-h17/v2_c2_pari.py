"""C2/C3 de H17 y C2' con aritmética exacta en Q(zeta_p) (PARI). Solo primos ya usados (<= 47)."""
import sys, time
import cypari2
pari = cypari2.Pari()
pari.allocatemem(4 * 10**9)
pari.default("parisizemax", 8 * 10**9)

PS = [int(a) for a in sys.argv[1:]] or [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]

def F_kloosterman(p, t):
    """F(t) = sum_v v*Kl(t v), Kl(c) = sum_y zeta^(y + c/y); vector de coeficientes de x^k, k<p."""
    coef = [0] * p
    inv = {y: pow(y, -1, p) for y in range(1, p)}
    for v in range(1, p):
        c = (t * v) % p
        for y in range(1, p):
            coef[(y + c * inv[y]) % p] += v
    return coef

def F_doble(p, t):
    coef = [0] * p
    for i in range(p):
        for j in range(p):
            coef[(i + t * j) % p] += (i * j) % p
    return coef

for p in PS:
    t0 = time.time()
    x = pari("x")
    T = pari.polcyclo(p, x)
    def mod(coef):
        return pari.Mod(pari.Pol(list(reversed(coef)), x), T)  # Pol: coeficientes de mayor a menor grado
    F = {t: mod(F_kloosterman(p, t)) for t in range(1, p)}
    Fd = {t: mod(F_doble(p, t)) for t in range(1, p)}
    iguales_vias = all(F[t] == Fd[t] for t in F)
    # C3: real (fijo por sigma_{-1}) y no nulo
    def sigma(a, z):
        return pari.Mod(pari.subst(pari.lift(z), x, x**a), T)
    reales = all(sigma(p - 1, F[t]) == F[t] for t in F)
    no_nulos = all(pari.norm(F[t]) != 0 for t in F)
    # Reflexion y Galois exactos
    refl = all(F[t] + F[p - t] == p for t in F)
    gal = all(sigma(a, F[t]) == F[(a * a * t) % p] for t in F for a in range(1, p))
    # C2: distincion exacta
    distintos = len({str(pari.lift(F[t])) for t in F})
    # Polinomios minimos
    n = (p - 1) // 2
    g = next(s for s in range(2, p) if pow(s, n, p) == p - 1)
    P1, Pg = pari.minpoly(F[1]), pari.minpoly(F[g])
    # Valoraciones en el primo sobre p con nfinit
    nf = pari.nfinit(T)
    pr = pari.idealprimedec(nf, p)[0]
    e = int(pr[2])
    pi = pari.Mod(x - 1, T)
    vals = {}
    for t in range(1, p):
        for s in range(t + 1, p):
            d = F[t] - F[s]
            v = "inf" if d == 0 else int(pari.idealval(nf, pari.lift(d), pr))
            vals[v] = vals.get(v, 0) + 1
    cong = None
    if p >= 7:
        cong = min(int(pari.idealval(nf, pari.lift(2 * F[t] - p + pari("1/6") * p * t * pi**2), pr))
                   for t in range(1, p))
    elif p == 5:
        cong = min(int(pari.idealval(nf, pari.lift(2 * F[t] - 5 + 5 * pi**2 * ((t + 2 * pow(t, -1, 5)) % 5)), pr))
                   for t in range(1, p))
    v_exact = sorted({int(pari.idealval(nf, pari.lift(2 * F[t] - p), pr)) for t in range(1, p)}) if p > 3 else None
    # normas
    vn = sorted({int(pari.valuation(pari.norm(F[1] - F[s]), p)) for s in range(2, p) if F[1] != F[s]})
    # gap numerico con zeta = exp(-2 pi i/p)
    pari.default("realprecision", 80)
    z = pari(f"exp(-2*Pi*I/{p})")
    num = {t: pari.subst(pari.lift(F[t]), x, z) for t in F}
    gap = min(abs(num[a] - num[b]) for a in F for b in F if a < b)
    maximag = max(abs(pari.imag(num[t])) for t in F)
    print(f"p={p}: vias_iguales={iguales_vias} real={reales} no_nulo={no_nulos} refl={refl} galois={gal} "
          f"distintos={distintos}/{p-1} deg(P1)={pari.poldegree(P1)} deg(Pg)={pari.poldegree(Pg)} P1==Pg={P1 == Pg} "
          f"e={e} v(F(t)-F(t'))={vals} min v(2F-p+(p/6)t pi^2)={cong} v(2F(t)-p)={v_exact} vp(N(F1-Fs))={vn} "
          f"gap={float(gap):.6g} max|Im|={float(maximag):.2g} [{time.time()-t0:.1f}s]", flush=True)
    if p in (3, 5):
        print("   P1 =", P1, " Pg =", Pg, " valores:", {t: str(pari.lift(F[t])) for t in F})
        print("   numericos:", {t: f"{float(pari.real(num[t])):.15f}" for t in F})
