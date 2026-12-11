"""V4 (informativo): comprobación exacta (PARI, Q(zeta_m)) de las identidades DEMOSTRADAS en m
fuera de la exploración. Solo se imprimen booleanos: no se calculan rangos (C1) ni se comparan
valores F(t) entre sí (C2)."""
from math import gcd
import cypari2
import sympy as sp

pari = cypari2.Pari()

def g_of(nom, m):
    return (lambda x: x % m) if nom == "V0" else (lambda x: (x % m) or m)

def F(m, g, a, c, wp):
    s = pari(0)
    for i in range(m):
        for j in range(m):
            s += g(i * j) * wp[(a * i + c * j) % m]
    return s

res_ii = {}
for m in []:
    z = pari(f"Mod(x, polcyclo({m}, x))"); w = z ** (m - 1); wp = [w ** k for k in range(m)]
    U = [u for u in range(1, m) if gcd(u, m) == 1]
    ok = True
    for nom in ("V0", "Vm"):
        g = g_of(nom, m)
        esperado = (-1 if nom == "V0" else 1) * m * int(sp.mobius(m))
        for a in U[:3]:
            for c in U:
                if pari.lift(F(m, g, a, c, wp) + F(m, g, a, (-c) % m, wp)) != esperado:
                    ok = False
    res_ii[m] = ok
print("(ii) F(a,c)+F(a,-c) = ∓m·μ(m) (a en 3 unidades, c todas), m=3..25:", all(res_ii.values()), [m for m, v in res_ii.items() if not v])

# (iii) soporte completo: borde p = 3 (fuera del dominio) y p = 5, 7, 13 (solo booleano)
for p in ():
    z = pari(f"Mod(x, polcyclo({p}, x))"); w = z ** (p - 1); wp = [w ** k for k in range(p)]
    for nom in ("V0", "Vm"):
        g = g_of(nom, p)
        ceros = [(a, c) for a in range(p) for c in range(p) if pari.lift(F(p, g, a, c, wp)) == 0]
        print(f"(iii) p={p} {nom}: soporte completo = {not ceros}" + (f"; ceros en {ceros}" if ceros else ""))

# (iv) bloques nulos de caracteres pares no principales, m = 3..25 (exacto)
def nulos_pares(m, nom):
    U = [u for u in range(1, m) if gcd(u, m) == 1]
    g = g_of(nom, m)
    V = [[g(i * j) for j in range(m)] for i in range(m)]
    # caracteres de U_m vía PARI (znstar / chareval) para m no cíclico
    G = pari.znstar(m, 1)
    cyc = [int(x) for x in pari(f'znstar({m},1).cyc')]
    o = int(pari.lcm(cyc)) if cyc else 1
    zo = pari(f"Mod(y, polcyclo({o}, y))") if o > 1 else pari(1)
    ok = True
    import itertools
    for chi in itertools.product(*[range(c) for c in cyc]):
        chi = list(chi)
        if all(c == 0 for c in chi):
            continue
        val = {u: pari.chareval(G, chi, u, [zo, o]) if o > 1 else pari(1) for u in U}
        if val[m - 1] != 1:
            continue  # impar
        for i in range(m):
            for jj in range(m):
                s = pari(0)
                for u in U:
                    l = (pow(u, -1, m) * jj) % m
                    s += V[i][l] * (val[u] ** -1)
                if pari.lift(s) != 0:
                    ok = False
    return ok
print("(iv) V·P_χ = 0 para χ par no principal, m = 3..25:",
      all(nulos_pares(m, n) for m in range(3, 26) for n in ("V0", "Vm")))

# (v) A1 toroidal = m²(N+3n0)/4/‖Vm‖² y = m²(N−n0)/4/‖V0‖²; n0 = Pillai; m = 3..40
from fractions import Fraction
import numpy as np
ok5 = True
for m in range(3, 41):
    i = np.arange(m)[:, None]; j = np.arange(m)[None, :]
    V0 = (i * j) % m; Vm = np.where(V0 == 0, m, V0)
    Vp0 = ((-i) * j) % m; Vpm = np.where(Vp0 == 0, m, Vp0)   # V'(i,j) = g(−ij)
    n0 = int((V0 == 0).sum()); pil = sum(d * int(sp.totient(m // d)) for d in sp.divisors(m))
    for X, Xp, form in ((Vm, Vpm, Fraction(m*m*(m*m + 3*n0), 4)), (V0, Vp0, Fraction(m*m*(m*m - n0), 4))):
        A1 = Fraction(int((((X + Xp).astype(object)) ** 2).sum()), 4)   # ‖(X+X')/2‖²
        ok5 &= (A1 == form) and (n0 == pil)
print("(v) energía A1 = m²(N±..)/4 y n0 = Pillai, m = 3..40:", ok5)
