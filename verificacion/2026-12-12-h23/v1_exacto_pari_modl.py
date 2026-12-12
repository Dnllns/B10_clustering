"""V1 (verificador H23): valores de F por clase en Q(zeta_m) con PARI (suma por filas) y
huellas modulares en F_l (2D-DFT W V0 W^T), comparados con datos/p18_h23_*.csv.
Uso: python v1_exacto_pari_modl.py m1 m2 ...   Semilla propia: 20261212."""
import csv
import random
import sys
import time
from collections import defaultdict
from math import cos, gcd, pi
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import (F_mod_todos, F_pari, clave_pari, divs, mi_clase, primos_l, raiz_orden_m, sig,
                   todas_las_clases, vector_por_filas)

DATOS = Path("/home/dnllns/proyectos/B10_clustering/datos")
SEMILLA = 20261212


def leer_csv():
    res = {int(r["m"]): r for r in csv.DictReader(open(DATOS / "p18_h23_resumen.csv"))}
    coinc = defaultdict(list)
    for r in csv.DictReader(open(DATOS / "p18_h23_coincidencias.csv")):
        coinc[int(r["m"])].append((r["clases"], float(r["valor"]), r["cero"] == "True"))
    return res, coinc


def fmt(cls):
    return " ".join(f"({g},{t})" for g, t in sorted(cls))


def unidad_de(m, rng):
    while True:
        u = rng.randrange(1, m) if m > 1 else 0
        if gcd(u, m) == 1:
            return u


def main(ms):
    res, coinc = leer_csv()
    for m in ms:
        t0 = time.time()
        cls = todas_las_clases(m)
        assert len(cls) == sig(m)
        # --- exacto (PARI) en el representante (g, g t) ---
        vec = {}
        clave = {}
        for (g, t) in cls:
            v = vector_por_filas(m, g % m, (g * t) % m)
            vec[(g, t)] = v
            clave[(g, t)] = clave_pari(m, v)
        grupos = defaultdict(list)
        for cl, k in clave.items():
            grupos[k].append(cl)
        nval = len(grupos)
        ceros = sorted(cl for cl, k in clave.items() if k == "0")
        coinc_ex = sorted([sorted(v) for v in grupos.values() if len(v) > 1])
        num = {cl: sum(int(x) * cos(2 * pi * e / m) for e, x in enumerate(vec[cl])) for cl in cls}
        # --- comparación con el CSV ---
        r = res[m]
        ok_val = int(r["valores"]) == nval and int(r["sigma"]) == sig(m)
        ok_ceros = r["ceros"] == " ".join(f"({g},{t})" for g, t in ceros)
        g_csv = sorted(x.strip() for x in r["grupos"].split("|")) if r["grupos"] else []
        g_mio = sorted(fmt(x) for x in coinc_ex)
        ok_grupos = g_csv == g_mio
        # valores numéricos de las coincidencias
        err_num = 0.0
        filas_c = {c: (v, z) for c, v, z in coinc[m]}
        ok_coinc_set = set(filas_c) == set(g_mio)
        for gr in coinc_ex:
            v_csv, z_csv = filas_c.get(fmt(gr), (None, None))
            if v_csv is None:
                continue
            err_num = max(err_num, abs(num[gr[0]] - v_csv))
            if z_csv != (clave[gr[0]] == "0"):
                ok_coinc_set = False
        # --- vía modular: constancia exhaustiva y huellas ---
        ls = primos_l(m, 2)
        huella = defaultdict(tuple)
        fallos_const = 0
        for l in ls:
            for k in (1, unidad_de(m, random.Random(l)) if m > 2 else 1):
                rr = raiz_orden_m(m, l, k)
                M = F_mod_todos(m, l, rr)
                rep = {}
                for a in range(m):
                    for c in range(m):
                        cl = mi_clase(m, a, c)
                        x = int(M[a, c])
                        if cl in rep:
                            fallos_const += rep[cl] != x
                        else:
                            rep[cl] = x
                for cl in cls:
                    huella[cl] = huella[cl] + (rep[cl],)
        gh = defaultdict(list)
        for cl, h in huella.items():
            gh[h].append(cl)
        part_h = sorted(sorted(v) for v in gh.values())
        part_ex = sorted(sorted(v) for v in grupos.values())
        ceros_h = sorted(cl for cl, h in huella.items() if not any(h))
        # --- constancia exacta (PARI) en pares aleatorios, estratificada por g ---
        rng = random.Random(SEMILLA + m)
        pares = [(rng.randrange(m), rng.randrange(m)) for _ in range(150)]
        for g in divs(m):
            n0 = m // g
            for _ in range(8 if g < m else 1):
                while True:
                    u, w = rng.randrange(n0), rng.randrange(n0)
                    if gcd(gcd(u, w), n0) == 1 or n0 == 1:
                        break
                pares.append(((g * u) % m, (g * w) % m))
        fallos_ex = sum(F_pari(m, a, c) != clave[mi_clase(m, a, c)] for a, c in pares)
        print(f"m={m} sigma={sig(m)} valores={nval} ceros={ceros} grupos={len(coinc_ex)} | "
              f"CSV: valores {ok_val} ceros {ok_ceros} grupos {ok_grupos} filas_coinc {ok_coinc_set} "
              f"err_num={err_num:.2e} | modl l={ls} const_fallos={fallos_const} "
              f"particion_huella==exacta {part_h == part_ex} ceros_huella==exactos {ceros_h == ceros} | "
              f"pares_exactos={len(pares)} fallos={fallos_ex} | {time.time() - t0:.1f}s", flush=True)
        if coinc_ex and len(coinc_ex) <= 6:
            for gr in coinc_ex:
                print("   ", fmt(gr), "=", clave[gr[0]][:80], f"~ {num[gr[0]]:.6f}")


if __name__ == "__main__":
    main([int(x) for x in sys.argv[1:]])
