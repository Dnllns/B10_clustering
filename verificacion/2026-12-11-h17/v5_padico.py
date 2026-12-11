"""Via p-adica independiente (PARI teichmuller, base zeta reducida por Phi_p, cambio a base pi):
L4, L5 y contabilidad de valoraciones de a_chi = c_chi G(chi)^2, para todos los primos del dominio.
Kummer con dos librerias (PARI bernfrac, sympy bernoulli) y suma entera exacta con gmpy2."""
from math import comb, factorial
import cypari2, gmpy2
from sympy import bernoulli, Rational
pari = cypari2.Pari()

NPREC = 8
def vp(x, p):
    x = int(x)
    if x == 0:
        return 10**9
    return int(gmpy2.remove(gmpy2.mpz(x), p)[1])

def mulmod_cyc(a, b, p, M):
    """producto en Z/M[z]/(Phi_p), vectores de longitud p-1 (base z^0..z^{p-2})"""
    w = [0] * (2 * p)
    for i, x in enumerate(a):
        if x:
            for j, yv in enumerate(b):
                if yv:
                    w[i + j] += x * yv
    # reducir z^p = 1
    v = [0] * p
    for k, x in enumerate(w):
        v[k % p] = (v[k % p] + x) % M
    c = v[p - 1]
    return [(v[k] - c) % M for k in range(p - 1)]

def zeta_vec(x, p, M):
    v = [0] * p
    v[x % p] = 1
    c = v[p - 1]
    return [(v[k] - c) % M for k in range(p - 1)]

def to_pi(v, p, M):
    b = [0] * (p - 1)
    for k, c in enumerate(v):
        if c:
            for r in range(k + 1):
                b[r] = (b[r] + c * comb(k, r)) % M
    return b

def val_pi(b, p, M, N):
    vals = []
    for k, c in enumerate(b):
        c %= M
        vals.append(k + (p - 1) * (vp(c, p) if c else N))
    return min(vals)

PS = [5, 7, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
for p in PS:
    M = p ** NPREC
    w = {x: int(pari.lift(pari.teichmuller(pari(f"{x} + O({p}^{NPREC})")))) for x in range(1, p)}
    assert all(pow(w[x], p - 1, M) == 1 and (w[x] - x) % p == 0 for x in w)
    zv = {x: zeta_vec(x, p, M) for x in range(1, p)}
    ok_st = True
    G = {}
    for a in range(p - 1):
        g = [0] * (p - 1)
        for x in range(1, p):
            coef = pow(w[x], (-a) % (p - 1), M)
            g = [(gi + coef * zi) % M for gi, zi in zip(g, zv[x])]
        G[a] = g
        b = to_pi(g, p, M)
        lead_ok = (b[a] + pow(factorial(a), -1, p)) % p == 0
        ok_st &= val_pi(b, p, M, NPREC) == a and lead_ok and all(b[k] % p == 0 for k in range(a))
    inv = pow(p - 1, -1, M)
    c = {a: inv * sum(x * pow(w[x], a, M) for x in range(1, p)) % M for a in range(p - 1)}
    ok_unit = all((c[a] % p != 0) == (a == p - 2) for a in range(p - 1))
    # Kummer: tres vias
    s_teich = sum(x * w[x] for x in range(1, p)) % p**2
    s_int = int(sum(gmpy2.mpz(x) ** (p + 1) for x in range(1, p)) % p**2)
    target = p * pow(12, -1, p) % p**2
    Bp1_pari = pari.bernfrac(p + 1)
    Bp1_sym = bernoulli(p + 1)
    kum_pari = int(pari.lift(pari.Mod(Bp1_pari / (p + 1) - pari("1/12"), p))) == 0
    kum_sym = (Rational(Bp1_sym, p + 1) - Rational(1, 12)) % p == 0 if False else None
    q = Rational(Bp1_sym) / (p + 1) - Rational(1, 12)
    kum_sym = (q.p * pow(q.q, -1, p)) % p == 0
    c1_ok = (c[1] + p * pow(12, -1, M)) % p**2 == 0
    # valoraciones de A_a
    vA = {}
    for a in range(1, p - 1, 2):
        A = [(c[a] * yv) % M for yv in mulmod_cyc(G[a], G[a], p, M)]
        vA[a] = val_pi(to_pi(A, p, M), p, M, NPREC)
    if p >= 7:
        cont = vA[1] == p + 1 and vA[p - 2] == 2 * p - 4 and all(vA[a] >= p - 1 + 2 * a for a in vA if a not in (1, p - 2))
        menor_resto = min([vA[a] for a in vA if a not in (1, p - 2)] or [None])
        segunda = min(vA[p - 2], menor_resto if menor_resto is not None else 10**9)
    else:
        cont = vA[1] == vA[3] == 6
        segunda = None
    irreg = [a for a in range(3, p - 3, 2) if vp(c[a], p) >= 2]
    print(f"p={p}: L4={ok_st} L5(unidad<=>a=p-2)={ok_unit} c1=-p/12 mod p^2:{c1_ok} "
          f"Kummer[teich={s_teich == target}, entero={s_int == target}, PARI B={kum_pari}, sympy B={kum_sym}] "
          f"v(A_1)={vA[1]} v(A_p-2)={vA[p-2]} cont={cont} 2a menor valoracion={segunda} (>= p+3: {segunda is None or segunda >= p + 3}) "
          f"a con v_p(c)>=2 (irregular): {irreg}", flush=True)
