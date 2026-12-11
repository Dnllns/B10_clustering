"""Bordes fuera del dominio (información) y v_p(N(x)) = v_q(x) en elementos aleatorios."""
import random
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2 * 10**9)
pari("FK(p,t,T)=my(v=vector(p),inv=vector(p-1,u,lift(Mod(u,p)^-1)),k);"
     "for(r=1,p-1,for(u=1,p-1,k=(u+t*r*inv[u])%p;v[k+1]+=r));Mod(Polrev(v),T)")
FK = pari("FK")
random.seed(11)
for p in (7, 53, 113):
    T = pari.polcyclo(p); nf = pari.nfinit(pari([T, [p]])); pr = pari.idealprimedec(nf, p)[0]
    z = pari.Mod(pari("x"), T); pz = z - 1
    val = lambda e: (lambda r: 'inf' if r.type() == 't_INFINITY' else int(r))(pari.nfeltval(nf, e, pr))
    # v_p(N(x)) = v_q(x) en 40 elementos aleatorios π^k·p^m·u
    ok = True
    for _ in range(40):
        u = pari.Mod(pari.Polrev([random.randint(-9, 9) for _ in range(p - 1)]), T)
        if u == 0:
            continue
        e = pz ** random.randint(0, 2 * p) * p ** random.randint(0, 2) * u
        ok &= int(pari.valuation(pari.norm(e), p)) == val(e)
    # t = 0 (fuera del dominio): F(0) y valoraciones
    F0 = pari.FK if False else None
    v = [0] * p
    for i in range(p):
        for j in range(p):
            v[i % p] += (i * j) % p
    F0 = pari.Mod(pari.Polrev(v), T)
    # representante t + p (offset) en la congruencia de P1
    F1 = FK(p, 1, T)
    off = val(2 * F1 - p + pari("1/6") * p * (1 + p) * pz**2)
    print(f"p={p}: vp(N)=vq en aleatorios: {ok} | F(0) = {pari.lift(F0)} (−p(p−1)/2 = {-p*(p-1)//2})"
          f" | v(2F(0)−p) = {val(2 * F0 - p)} (P2 pediría {p+1}) | P1 con t=0: v = {val(2 * F0 - p)} ≥ {p+2}"
          f" | P1 con t = 1+p (offset): v = {off} ≥ {p+2}")
