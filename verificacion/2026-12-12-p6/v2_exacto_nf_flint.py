"""Verificador P6 · vía 2: exacta en Z[ζ] (sin p-ádicos, sin Teichmüller).

F(t) por la fórmula de Kloosterman F(t) = Σ_{x=1}^{p−1} x·Σ_{i=1}^{p−1} ζ^{i + t·x·i⁻¹}
(otra fórmula, no la doble suma del proyecto). Valoración de
R(t) = 2F(t) − p + (p/6)·t·(π² − π³) por dos vías:
  (A) PARI nfinit(polcyclo(p)) + idealprimedec + nfeltval;
  (B) FLINT: v_p(Res(Φ_p, D·R)) con D el denominador (unidad en p), pues 𝔮 es el único primo
      sobre p con f = 1 y v_p(N(x)) = v_𝔮(x).
Convenios de signo: (s) ζ = x, π = x − 1; (c) ζ = x⁻¹, π = x⁻¹ − 1 (conjugado);
(m) mezcla: F con ζ = x y π con x⁻¹ − 1.
También comprueba la dirección «falla mod 𝔮^{p+4}» (valor exacto de la valoración).
Sin aleatoriedad.
"""

import sys

import cypari2
import flint

pari = cypari2.Pari()
pari.allocatemem(2 * 10**9)


def F_kloosterman(p: int, t: int, s: int) -> list[int]:
    """Coeficientes (exponentes 0..p−1) de F(t) con ζ^s (s = ±1)."""
    v = [0] * p
    for x in range(1, p):
        m = (t * x) % p
        for i in range(1, p):
            e = (i + m * pow(i, -1, p)) % p
            v[(s * e) % p] += x
    return v


def a_pari(v: list[int]):
    return pari("Pol")(pari("Vecrev")(v)).subst("x", "x")  # noqa: just build polynomial


def poly_gp(v: list[int]) -> str:
    return "+".join(f"({c})*x^{k}" for k, c in enumerate(v) if c) or "0"


PS = [int(a) for a in sys.argv[1:]] or [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
for p in PS:
    phi = flint.fmpz_poly.cyclotomic(p)
    nf = pari(f"nfinit(polcyclo({p}, x))")
    pr = pari(f"idealprimedec(nfinit(polcyclo({p}, x)), {p})")[0]
    assert int(pr[2]) == p - 1 and int(pr[3]) == 1  # e = p−1, f = 1
    res = {"s": [], "c": [], "m": [], "flint": [], "chk": []}
    for t in range(1, p):
        for conv in ("s", "c", "m"):
            sF = 1 if conv in ("s", "m") else -1
            Fv = F_kloosterman(p, t, sF)
            pi_expr = "(x - 1)" if conv == "s" else "(Mod(x, polcyclo(%d, x))^(-1) - 1)" % p
            expr = (f"lift(Mod(2*({poly_gp(Fv)}) - {p} + ({p}/6)*{t}*({pi_expr}^2 - {pi_expr}^3),"
                    f" polcyclo({p}, x)))")
            R = pari(expr)
            v = int(pari.nfeltval(nf, R, pr))
            res[conv].append(v)
            if conv == "s":
                # vía FLINT: norma por resultante
                D = int(pari.denominator(pari.content(R)))
                coeffs = [int(c) for c in pari.Vecrev(R * D)]
                Rn = int(phi.resultant(flint.fmpz_poly(coeffs)))
                vp = 0
                while Rn % p == 0:
                    Rn //= p
                    vp += 1
                res["flint"].append(vp)
                # comprobación: misma F por la doble suma propia (otra fórmula)
                w = [0] * p
                for i in range(p):
                    for j in range(p):
                        w[(i + t * j) % p] += (i * j) % p
                res["chk"].append(w == Fv)
    print(f"=== p = {p}: objetivo ≥ {p + 3}")
    for k in ("s", "c", "m"):
        print(f"  nfeltval [{k}] por t: {res[k]}  min = {min(res[k])}")
    print(f"  FLINT v_p(N(R)) [s] por t: {res['flint']}  coincide con nfeltval: {res['flint'] == res['s']}")
    print(f"  Kloosterman == doble suma (todo t): {all(res['chk'])}")
