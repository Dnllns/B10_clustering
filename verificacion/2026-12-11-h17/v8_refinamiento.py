"""Refinamiento propuesto por el verificador (solo primos ya usados, 7..47):
2F(t) - p = -(p/6) t (pi^2 - pi^3)  (mod q^(p+3)), y por tanto v_q(2F(t) - p + (p/6) t pi^2) = p+2 exacto."""
import cypari2
pari = cypari2.Pari()
pari.allocatemem(2 * 10**9)
x = pari("x")
for p in [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]:
    T = pari.polcyclo(p, x)
    nf = pari.nfinit(T)
    pr = pari.idealprimedec(nf, p)[0]
    pi = pari.Mod(x - 1, T)
    def F(t):
        coef = [0] * p
        for i in range(p):
            for j in range(p):
                coef[(i + t * j) % p] += (i * j) % p
        return pari.Mod(pari.Pol(list(reversed(coef)), x), T)
    v = lambda z: int(pari.idealval(nf, pari.lift(z), pr))
    sixth = pari("1/6")
    v_ref = [v(2 * F(t) - p + sixth * p * t * (pi**2 - pi**3)) for t in range(1, p)]
    v_c2p = [v(2 * F(t) - p + sixth * p * t * pi**2) for t in range(1, p)]
    print(f"p={p}: min v(2F - p + (p/6)t(pi^2 - pi^3)) = {min(v_ref)} (umbral p+3 = {p+3}) | "
          f"v(2F - p + (p/6) t pi^2) en {sorted(set(v_c2p))} (p+2 = {p+2})")
