"""Reproducción estratificada de datos/p19_exploracion_*.csv (solo lectura) por vías propias:
huellas mod ℓ grandes (2 primos), mpmath a 40 díg., PARI desde la definición (norma, traza,
polinomio mínimo, rango) y F_p[x]/Φ_{n'} para certificados. Semilla fija. Solo n ≤ 60."""
import csv
import random
from fractions import Fraction
from math import gcd
from pathlib import Path
import mpmath as mp
import cypari2
import sympy
import flint

D = Path("/home/dnllns/proyectos/B10_clustering/datos")
rd = lambda name: list(csv.DictReader(open(D / f"p19_exploracion_{name}.csv", encoding="utf-8")))
random.seed(20261212)
mp.mp.dps = 40
P = cypari2.Pari()
P.allocatemem(1_000_000_000, silent=True)
P("H(n,r)=my(T=polcyclo(n));sum(u=1,n-1,if(gcd(u,n)==1,Mod(x^((r*lift(Mod(u,n)^-1))%n),T)/Mod(x^(u%n)-1,T),0))")
P("J(n,s)=my(T=polcyclo(n));sum(w=1,n-1,if(gcd(w,n)==1,Mod(x^((s*lift(Mod(w,n)^-1))%n),T)*Mod(x^(w%n),T)/Mod(x^(w%n)-1,T)^2,0))")
units = lambda n: [u for u in range(1, n) if gcd(u, n) == 1]
E = lambda n, e: mp.expj(-2 * mp.pi * (e % n) / n)
Hmp = lambda n, r: mp.fsum(E(n, r * pow(u, -1, n)) / (E(n, u) - 1) for u in units(n))
Jmp = lambda n, s: mp.fsum(E(n, s * pow(w, -1, n)) * E(n, w) / (E(n, w) - 1) ** 2 for w in units(n))


def ells(n, k=2, base=10**9):
    out, ell = [], base - base % n + 1
    while len(out) < k:
        if sympy.isprime(ell):
            out.append(ell)
        ell += n
    return out


def huellas(n, kind="H"):
    res = []
    for ell in ells(n):
        h = pow(sympy.primitive_root(ell), (ell - 1) // n, ell)
        d = {}
        for r in range(n):
            acc = 0
            for u in units(n):
                z = pow(h, u, ell)
                num = pow(h, r * pow(u, -1, n) % n, ell)
                acc += num * pow(z - 1, -1, ell) if kind == "H" else num * z * pow(z - 1, -2, ell)
            d[r] = acc % ell
        res.append(d)
    return res

out = []
# (a) separación: valores distintos (todos / unidades) en todo n
sep = {int(f["n"]): f for f in rd("separacion")}
bad_a = []
for n in range(2, 61):
    hs = huellas(n)
    U = units(n)
    t1 = [len({h[r] for r in range(n)}) for h in hs]
    t2 = [len({h[r] for r in U}) for h in hs]
    nm = len({mp.nstr(Hmp(n, r).real, 25) for r in range(n)})
    if not (t1[0] == t1[1] == nm == int(sep[n]["valores_distintos_todos"]) and t2[0] == t2[1] == int(sep[n]["valores_distintos_unidades"])):
        bad_a.append((n, t1, nm, sep[n]["valores_distintos_todos"], t2, sep[n]["valores_distintos_unidades"]))
out.append(f"(a) separacion: 59 n, discrepancias {bad_a}")
# (b) ceros de J
csvz = {(int(f["n"]), int(f["s"])) for f in rd("ceros_J")}
mine = set()
for n in range(2, 61):
    hj = huellas(n, "J")
    for s in range(n):
        if hj[0][s] == 0 and hj[1][s] == 0 and abs(Jmp(n, s)) < mp.mpf(10) ** -30:
            mine.add((n, s))
out.append(f"(b) ceros_J: CSV {len(csvz)}, propios {len(mine)}, iguales {csvz == mine}")
# (c) certificados (F_p[x]/Φ_{n'}, desde la definición)
def in_pO(npr, p, kind, s1, s2=None):
    Phi = flint.nmod_poly(flint.fmpz_poly.cyclotomic(npr).coeffs(), p)
    def X(e):
        c = [0] * (e % npr + 1); c[e % npr] = 1
        return flint.nmod_poly(c, p) % Phi
    one = flint.nmod_poly([1], p)
    def inv(f):
        g, a, _ = f.xgcd(Phi); return (a * (1 / g[0])) % Phi
    def val(s, k):
        acc = flint.nmod_poly([0], p)
        for w in units(npr):
            i = inv(X(w) - one)
            acc = (acc + X(s * pow(w, -1, npr)) * (i if k == "H" else X(w) * i * i)) % Phi
        return acc
    v = val(s1, kind) - (val(s2, kind) if s2 is not None else 0)
    return v % Phi == 0

cert = {int(f["n"]): f for f in rd("certificados")}
bad_c = []
for n in (21, 33, 35, 42, 45, 55, 57, 20, 60, 30, 39, 51):
    hs = huellas(n)
    U = units(n)
    pares = [(a, b) for i, a in enumerate(U) for b in U[i + 1:] if hs[0][a] != hs[0][b]]
    union = set()
    fila = {"pares": len(pares)}
    for p in sympy.primefactors(n):
        npr = n // p
        if p < 5 or npr % p == 0 or npr < 2:
            continue
        be = pow(p, -1, npr)
        cA = cB = 0
        for r1, r2 in pares:
            s1, s2 = be * be * r1 % npr, be * be * r2 % npr
            if s1 == s2:
                ok = not in_pO(npr, p, "J", s1); cB += ok
            else:
                ok = not in_pO(npr, p, "H", s1, s2); cA += ok
            if ok:
                union.add((r1, r2))
        fila[p] = (cA, cB)
        c = cert[n]
        if (str(cA), str(cB)) != (c[f"p{p}_cert_A"], c[f"p{p}_cert_B"]):
            bad_c.append((n, p, cA, cB, c[f"p{p}_cert_A"], c[f"p{p}_cert_B"]))
    if (len(pares), len(union)) != (int(cert[n]["pares_valores_distintos"]), int(cert[n]["certificados_union"])):
        bad_c.append((n, "union", len(pares), len(union), cert[n]["pares_valores_distintos"], cert[n]["certificados_union"]))
out.append(f"(c) certificados en 12 n: discrepancias {bad_c}")
# (d) potencias de primo: v_𝔓(H(r1) − H(r2)) por normas (totalmente ramificado, f = 1)
pot = {int(f["n"]): f["v_dif:profundidad:pares"] for f in rd("potencias_primo")}
for p in (3, 5, 7):
    n = p * p
    U = units(n)
    hv = {r: P(f"H({n},{r})") for r in U}
    dist = {}
    for i, a in enumerate(U):
        for b in U[i + 1:]:
            nm = P.norm(hv[a] - hv[b])
            v = "igual" if nm == 0 else int(P.valuation(nm, p))
            prof = 1 if (a - b) % p == 0 else 0
            dist[(v, prof)] = dist.get((v, prof), 0) + 1
    s = " ".join(f"{v}:{d}:{c}" for (v, d), c in sorted(dist.items(), key=str))
    out.append(f"(d) n={n}: propio [{s}] | CSV [{pot[n]}] | SA-v predice {p*p-p-2} (prof 0) y {p*p-3} (prof 1)")
# (e) C2′ en H por normas
c2 = {int(f["p"]): int(f["v_min_resto_C2prima_en_H"]) for f in rd("c2prima_en_H")}
bad_e = []
for p in [q for q in range(7, 60) if sympy.isprime(q)]:
    vm = min(int(P.valuation(P.norm(P(f"H({p},{t})") - P("1/2") + P(f"{t}/12") * P(f"Mod(x-1,polcyclo({p}))") ** 2), p)) for t in range(1, p))
    if vm != c2[p]:
        bad_e.append((p, vm, c2[p]))
out.append(f"(e) c2prima_en_H (normas): discrepancias {bad_e}")
# (f) valores: muestra estratificada (por n: 1 unidad, 1 no unidad)
vals = {(int(f["n"]), int(f["r"])): f for f in rd("valores")}
bad_f, nf_ = [], 0
for n in range(2, 61):
    rs = [random.choice(units(n))]
    nu = [r for r in range(n) if gcd(r, n) > 1]
    if nu:
        rs.append(random.choice(nu))
    for r in rs:
        nf_ += 1
        f = vals[(n, r)]
        h = P(f"H({n},{r})")
        tr = Fraction(str(P.trace(h)))
        nm = Fraction(str(P.norm(h)))
        deg = int(P.poldegree(P.minpoly(h)))
        trn = mp.fsum(mp.fsum(E(n, k * r * pow(u, -1, n)) / (E(n, k * u) - 1) for u in units(n)) for k in units(n)).real
        ok = (tr == Fraction(f["traza"]) and nm == Fraction(f["norma"]) and deg == int(f["grado"])
              and abs(trn - mp.mpf(tr.numerator) / tr.denominator) < 1e-25 and abs(float(f["H"]) - float(Hmp(n, r).real)) < 1e-9)
        if not ok:
            bad_f.append((n, r, str(tr), f["traza"], str(nm), f["norma"], deg, f["grado"]))
out.append(f"(f) valores: {nf_} filas (estratificadas por n y unidad/no unidad), discrepancias {bad_f}")
# (g) RC1: pares coprimos y rangos
cache = {}
def Hp(n, r):
    if (n, r) not in cache:
        cache[(n, r)] = P(f"H({n},{r % n})")
    return cache[(n, r)]
def rango(n, a, b):
    T = P(f"polcyclo({n})")
    d = int(P.poldegree(T))
    vec = lambda z: [P.polcoef(P.lift(z), i) for i in range(d)]
    M = P.matrix(3, d, vec(Hp(n, a)) + vec(Hp(n, b)) + [1] + [0] * (d - 1))
    return int(P.matrank(M))
pslq = {(int(f["n"]), int(f["r"])): f for f in rd("reciprocidad_pslq")}
pares = [(n, r) for n in range(3, 61) for r in range(2, n) if gcd(n, r) == 1]
both3, bad_g = 0, []
for n, r in pares:
    a = rango(n, r, pow(r, -1, n))
    b = rango(r, n % r, pow(n, -1, r)) if r > 1 else 1
    both3 += a == 3 and b == 3
    f = pslq[(n, r)]
    if (str(a), str(b)) != (f["rango_n"], f["rango_r"]):
        bad_g.append((n, r, a, b, f["rango_n"], f["rango_r"]))
out.append(f"(g) RC1: pares {len(pares)} (CSV {len(pslq)}), rango 3 en ambos lados {both3}, discrepancias de rango {bad_g[:5]} (total {len(bad_g)})")
# (h) coincidencias: 2 filas por tipo de explicación
co = rd("coincidencias")
tipos = {}
for f in co:
    tipos.setdefault(f["explicacion"], []).append(f)
bad_h = []
for t, fs in tipos.items():
    for f in random.sample(fs, min(2, len(fs))):
        n, a, b = int(f["n"]), int(f["r1"]), int(f["r2"])
        if abs(Hmp(n, a) - Hmp(n, b)) > 1e-30:
            bad_h.append((t, n, a, b))
out.append(f"(h) coincidencias: {len(tipos)} tipos, 2 filas por tipo; no coinciden: {bad_h}")
print("\n".join(out))
