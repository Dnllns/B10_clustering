"""Verificador P6 · vía 6 (bordes, información): t = 0 y representantes t + p, t − p (offsets)."""

import cypari2

pari = cypari2.Pari()
for p in [5, 7, 11, 13]:
    nf = pari(f"nfinit(polcyclo({p}, x))")
    pr = pari(f"idealprimedec(nfinit(polcyclo({p}, x)), {p})")[0]
    out = {}
    for t in [0, 1, 2, p + 1, 2 - p, 3 * p + 2]:
        tm = t % p
        F = f"sum(i = 0, {p}-1, sum(j = 0, {p}-1, ((i*j) % {p}) * x^((i + {tm}*j) % {p})))"
        R = pari(f"lift(Mod(2*({F}) - {p} + ({p}/6)*({t})*((x-1)^2 - (x-1)^3), polcyclo({p}, x)))")
        out[t] = int(pari.nfeltval(nf, R, pr)) if R != 0 else "inf"
    print(f"p = {p} (objetivo ≥ {p + 3}): v(R) por representante t:", out)
