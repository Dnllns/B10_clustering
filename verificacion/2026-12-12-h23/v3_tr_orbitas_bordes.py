"""V3 (verificador H23): TR exacto (PARI) en los m pares del dominio; órbitas de §13(i) en m = 10, 30;
bordes (información): m <= 60 frente a la exploración, m = 2k con k no libre de cuadrados,
m impares grandes (1309 = 7·11·17) y barrido de C1/C2/C3 fuera del dominio de prueba.
Distinción exacta por huellas modulares (homomorfismos Z[zeta_m] -> F_l: huellas distintas
=> valores distintos, certificado); igualdades de huella confirmadas con PARI exacto."""
import csv
import sys
from collections import defaultdict
from math import gcd
from pathlib import Path

import numpy as np
from sympy import isprime, mobius

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import (F_pari, divs, mi_clase, pari, primos_l, raiz_orden_m, sig, todas_las_clases)

MODO = sys.argv[1]


def huellas(m, nl=2, nk=2):
    """F(g, g t) mod l para cada clase, con nl primos y nk raíces: O(m^2) por divisor g."""
    idx = np.arange(m, dtype=np.int64)
    V0 = (idx[:, None] * idx[None, :]) % m
    out = defaultdict(tuple)
    for l in primos_l(m, nl):
        ks = [k for k in range(1, m) if gcd(k, m) == 1][:nk] if m > 2 else [1]
        for k in ks:
            r = raiz_orden_m(m, l, k)
            rinv = pow(r, -1, l)
            pot = np.array([pow(rinv, e, l) for e in range(m)], dtype=np.int64)
            for g in divs(m):
                u = pot[(g * idx) % m]
                P = (u @ V0) % l
                n0 = m // g
                cs = (g * np.arange(n0, dtype=np.int64)) % m
                Wc = pot[(cs[:, None] * idx[None, :]) % m]
                vals = (Wc @ P) % l
                for t in range(n0):
                    out[(g, t)] = out[(g, t)] + (int(vals[t]),)
    return out


def analiza(m, confirmar=True):
    h = huellas(m)
    gr = defaultdict(list)
    for cl, x in h.items():
        gr[x].append(cl)
    # confirmar exactamente con PARI las coincidencias de huella (y los ceros)
    grupos_ex = []
    for x, cls in gr.items():
        if len(cls) > 1 and confirmar:
            claves = defaultdict(list)
            for cl in cls:
                claves[F_pari(m, cl[0] % m, (cl[0] * cl[1]) % m)].append(cl)
            grupos_ex += [sorted(v) for v in claves.values() if len(v) > 1]
        elif len(cls) > 1:
            grupos_ex.append(sorted(cls))
    ceros = sorted(cl for cl, x in h.items() if not any(x))
    if confirmar:
        ceros = [cl for cl in ceros if F_pari(m, cl[0] % m, (cl[0] * cl[1]) % m) == "0"]
    nval = sig(m) - sum(len(g) - 1 for g in grupos_ex)
    return nval, sorted(grupos_ex), ceros


if MODO == "tr":
    MS = [62, 74, 82, 86, 94, 106, 118, 122, 134, 142, 146, 154, 158, 166, 178, 182, 194, 98, 100, 104]
    tot = 0
    for m in MS:
        mu = int(mobius(m))
        fallos = 0
        for t in range(1, m):
            if gcd(t, m) == 1:
                d = pari(F_pari(m, 1, (m // 2 - t) % m)) - pari(F_pari(m, 1, t)) - m * mu
                fallos += d != 0
                tot += 1
        print(f"TR m={m} mu={mu}: fallos {fallos}")
    print("TR: pares t comprobados:", tot)

elif MODO == "orbitas":
    for m in (10, 30, 12, 60):
        us = [u for u in range(1, m) if gcd(u, m) == 1]
        padre = {}
        def raiz(x):
            while padre.setdefault(x, x) != x:
                x = padre[x]
            return x
        def une(x, y):
            padre[raiz(x)] = raiz(y)
        for a in range(m):
            for c in range(m):
                for u in us:
                    une((a, c), ((u * a) % m, (pow(u, -1, m) * c) % m))
                une((a, c), (c, a))
        orb = len({raiz((a, c)) for a in range(m) for c in range(m)})
        cls = {mi_clase(m, a, c) for a in range(m) for c in range(m)}
        print(f"m={m}: órbitas {orb}, clases realizadas {len(cls)}, sigma {sig(m)}; "
              f"clase(0,1)={mi_clase(m,0,1)}, clase(2,5)={mi_clase(m,2,5) if m==10 else '-'}")

elif MODO == "explor":
    ref = {int(r["m"]): r for r in csv.DictReader(open(
        "/home/dnllns/proyectos/B10_clustering/datos/p18_exploracion_compuestos_resumen.csv"))}
    for m in range(2, 61):
        nval, grupos, ceros = analiza(m)
        r = ref[m]
        ok = int(r["valores_distintos"]) == nval and int(r["ceros"]) == len(ceros)
        fam = ("primo" if isprime(m) else "3p" if m % 3 == 0 and isprime(m // 3) and m // 3 != 3 else
               "5q" if m % 5 == 0 and isprime(m // 5) and m // 5 != 5 else
               "par_mu0" if m % 2 == 0 and mobius(m) == 0 else "otro")
        print(f"m={m:3d} [{fam:7s}] sigma={sig(m):4d} valores={nval:4d} genérico={nval == sig(m)} "
              f"ceros={ceros} coincide_con_exploración={ok}")

elif MODO == "c1":
    # dominio de validez de C1 fuera del de prueba (información, no confirmación)
    lim = int(sys.argv[2])
    MS = [m for m in range(1, lim + 1) if m % 2 and gcd(m, 30) == 1]
    MS += [2 * k for k in range(7, lim // 2 + 1) if k % 2 and gcd(k, 30) == 1 and mobius(k) != 0]
    malos = []
    for m in sorted(MS):
        nval, grupos, ceros = analiza(m)
        if nval != sig(m) or ceros:
            malos.append((m, nval, sig(m), grupos[:3], ceros))
    print(f"C1 validez, m <= {lim}: {len(MS)} módulos; fallos {malos}")

elif MODO == "c23":
    lim = int(sys.argv[2])
    for p in [p for p in range(7, lim) if isprime(p)]:
        m = 3 * p
        nval, grupos, ceros = analiza(m)
        esperado = [[(1, 2 * p), (p, 2)]] if p % 3 == 1 else [[(1, p), (p, 2)]]
        ec = [(1, 2 * p), (p, 2)] if p % 3 == 1 else []
        ok = grupos == esperado and ceros == ec and nval == sig(m) - 1
        print(f"C2 3p p={p} (p mod 3 = {p % 3}): {'cumple' if ok else 'FALLA ' + str((nval, grupos, ceros))}")
    for q in [q for q in range(7, lim) if isprime(q)]:
        m = 5 * q
        nval, grupos, ceros = analiza(m)
        if q % 5 in (1, 4):
            esperado = sorted(sorted(x) for x in [((q, 1), (q, 2)), ((q, 3), (q, 4)), ((1, q), (1, 2 * q)), ((1, 3 * q), (1, 4 * q))])
            ok = grupos == esperado and not ceros and nval == sig(m) - 4
        else:
            ok = nval == sig(m) and not ceros
        print(f"C3 5q q={q} (q mod 5 = {q % 5}): {'cumple' if ok else 'FALLA ' + str((nval, grupos[:5], ceros))}")

elif MODO == "lista":
    for m in map(int, sys.argv[2:]):
        nval, grupos, ceros = analiza(m)
        print(f"m={m} mu={int(mobius(m))} sigma={sig(m)} valores={nval} genérico={nval == sig(m)} "
              f"ngrupos={len(grupos)} ceros={ceros} primeros grupos={grupos[:4]}", flush=True)
