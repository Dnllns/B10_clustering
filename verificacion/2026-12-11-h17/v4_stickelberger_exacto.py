"""L4 y L5 exactos en K = Q(zeta_N), N = p(p-1), con omega = caracter de Teichmuller mod un primo P | p.
v_P normalizada con v_P(zeta_p - 1) = 1 (e(P|p) = p-1)."""
import sys, time
from math import factorial
import cypari2
pari = cypari2.Pari()
pari.allocatemem(6 * 10**9)

for p in [int(a) for a in sys.argv[1:]]:
    t0 = time.time()
    N = p * (p - 1)
    y = pari("y")
    PhiN = pari.polcyclo(N, y)
    nf = pari.nfinit([PhiN, [p]])          # orden p-maximal: suficiente para v_P
    P = pari.idealprimedec(nf, p)[0]
    e = int(P[2])
    Y = pari.Mod(y, PhiN)
    zp, eta = Y ** (p - 1), Y ** p
    pi = zp - 1
    v = lambda z: (10**9 if z == 0 else int(pari.idealval(nf, pari.lift(z), P)))
    assert v(pi) == 1 and e == p - 1, (v(pi), e)
    etapow = [eta ** k for k in range(p - 1)]
    # omega(x) = eta^k con eta^k = x mod P
    omega = {}
    for x in range(1, p):
        ks = [k for k in range(p - 1) if v(etapow[k] - x) >= 1]
        assert len(ks) == 1
        omega[x] = ks[0]
    def om(x, a):  # omega(x)^a
        return etapow[(omega[x] * a) % (p - 1)]
    zpow = [zp ** k for k in range(p)]
    ok_st, vals_G = True, {}
    G = {}
    for a in range(p - 1):
        Ga = sum(om(x, -a) * zpow[x] for x in range(1, p))
        G[a] = Ga
        vals_G[a] = v(Ga)
        resto = v(Ga + pi ** a / factorial(a))
        ok_st &= (vals_G[a] == a) and (resto >= a + 1)
    c = {a: sum(x * om(x, a) for x in range(1, p)) / pari(p - 1) for a in range(p - 1)}  # c_{omega^{-a}}
    vc = {a: v(c[a]) // (p - 1) if c[a] != 0 else None for a in range(p - 1)}
    ok_unidad = all((vc[a] == 0) == (a == p - 2) for a in range(p - 1))
    # c_{omega^{-1}} = -p/12 mod p^2  <=>  v_P(c + p/12) >= 2(p-1)
    ok_kummer = v(c[1] + pari(p) / 12) >= 2 * (p - 1) if p >= 5 else None
    A = {a: c[a] * G[a] ** 2 for a in range(1, p - 1, 2)}
    vA = {a: v(A[a]) for a in A}
    if p >= 7:
        ok_cont = vA[1] == p + 1 and vA[p - 2] == 2 * p - 4 and all(vA[a] >= p - 1 + 2 * a for a in A if a not in (1, p - 2))
    else:
        ok_cont = None
    print(f"p={p}: L4 Stickelberger (v(G)=a y resto>=a+1, a=0..p-2)={ok_st} | L5 unidad<=>a=p-2: {ok_unidad} "
          f"| c_(w^-1) = -p/12 mod p^2: {ok_kummer} | v_p(c_(w^-a)) = {vc} | v(A_a) = {vA} | contabilidad={ok_cont} "
          f"[{time.time()-t0:.1f}s]", flush=True)
