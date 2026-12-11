"""V2: DFT exacta en Q(zeta_m) con PARI (Mod(., polcyclo(m))) y numérica con mpmath (50 dígitos)."""
import cypari2
import mpmath as mp

pari = cypari2.Pari()
mp.mp.dps = 50

def objetos(m):
    return {"V0": lambda x: x % m, "Vm": lambda x: (x % m) or m}

for m in (9, 11):
    z = pari(f"Mod(x, polcyclo({m}, x))")
    w = z ** (m - 1)  # omega = zeta^-1
    wp = [w ** k for k in range(m)]
    om = mp.exp(-2j * mp.pi / m)
    for nom, g in objetos(m).items():
        F = {}
        Fn = {}
        for a in range(m):
            for c in range(m):
                s = pari(0)
                sn = mp.mpc(0)
                for i in range(m):
                    for j in range(m):
                        e = (a * i + c * j) % m
                        s += g(i * j) * wp[e]
                        sn += g(i * j) * om ** e
                F[(a, c)] = s
                Fn[(a, c)] = sn
        ceros = [k for k, v in F.items() if pari.lift(v) == 0]
        ceros_n = [k for k, v in Fn.items() if abs(v) < mp.mpf(10) ** -40]
        maximag = max(abs(mp.im(v)) for v in Fn.values())
        # realidad exacta: F == conj(F) (conj = zeta -> zeta^-1)
        real = all(pari.subst(pari.lift(v), "x", w) == v for v in F.values())
        # coincidencia PARI vs mpmath
        def ev(v):
            L = pari.lift(v)
            zz = mp.exp(2j*mp.pi/m)
            return sum(int(pari.polcoef(L, d)) * zz**d for d in range(m))
        dif = max(abs(ev(F[k]) - Fn[k]) for k in F)
        print(f"m={m} {nom}: soporte {m*m-len(ceros)}/{m*m} (mpmath: {m*m-len(ceros_n)}), ceros={len(ceros)}, real exacto={real}, max|Im| mpmath={mp.nstr(maximag,3)}, max|PARI-mpmath|={mp.nstr(dif,3)}")
        if m == 9:
            print("   ceros (a,c):", sorted(ceros))
            print("   ac de los ceros:", sorted({a*c % m for a, c in ceros}))
        # depende solo de ac fuera del origen (m=11)
        clave = {}
        ok_ac = True
        for (a, c), v in F.items():
            if (a, c) == (0, 0):
                continue
            if clave.setdefault(a * c % m, v) != v:
                ok_ac = False
        print(f"   F función solo de ac fuera del origen: {ok_ac}; F(0,0)={pari.lift(F[(0,0)])}, F(1,0)={pari.lift(F[(1,0)])}")
        if m == 11:
            # F(t) = F(1,t)
            for t in range(1, m):
                Ft = F[(1, t)]
                mpol = pari.minpoly(Ft)
                print(f"   t={t:2d} F={mp.nstr(mp.re(Fn[(1,t)]), 15)} minpoly={mpol}  F(t)+F(-t)={pari.lift(F[(1,t)] + F[(1,(-t) % m)])}")
            vals = [pari.lift(F[(1,t)]) for t in range(1, m)]
            print("   valores F(t) distintos (exacto):", len(set(str(v) for v in vals)), "de", m - 1)
