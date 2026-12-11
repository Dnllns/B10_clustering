"""Compara la vía vectorizada del script preregistrado (copia de prereg/h18) con:
 (1) reducir() celda a celda del motor, en TODOS los bloques (el script solo mira 3);
 (2) las matrices R de la reimplementación independiente (indep_todas.json).
Se ejecuta con cwd = copia/ y python -B (no escribe nada en el proyecto)."""
import json
import sys

import numpy as np

from scripts.simetrias.cifras import producto_vec, rb_suma, rb_suma_exp_k_mod_vec, rb_suma_vec
from scripts.simetrias.matrices import reducir, supermatriz_vectorizada

ind = json.load(open(sys.argv[1]))
BASES = [4, 5, 6, 7, 8, 9, 11, 12, 13]
fallos = []


def red_vec(S, b):
    return rb_suma_vec(S.sum(axis=(2, 3)), b)


def red_celda(S, b):
    H, W = S.shape[:2]
    return np.array([[reducir(S[p, q], lambda x: rb_suma(x, b)) for q in range(W)] for p in range(H)])


tot_bloques = 0
for b in BASES:
    W = b * b
    for k in (1, 2, 3):
        S = supermatriz_vectorizada(lambda ns: rb_suma_exp_k_mod_vec(ns, k, b), 0, b, b, W, W, b * b)
        Rv, Rc = red_vec(S, b), red_celda(S, b)
        tot_bloques += Rv.size
        Ri = np.array(ind[f"a|{b}|{k}"]["R1"])
        S2 = Rv.reshape(b, b, b, b).transpose(0, 2, 1, 3)
        R2v, R2c = red_vec(S2, b), red_celda(S2, b)
        R2i = np.array(ind[f"a|{b}|{k}"]["R2"])
        for nom, x, y in (("a1 vec/celda", Rv, Rc), ("a1 vec/indep", Rv, Ri),
                          ("a2 vec/celda", R2v, R2c), ("a2 vec/indep", R2v, R2i)):
            if not np.array_equal(x, y):
                fallos.append((b, k, nom, int((x != y).sum())))
    for d in ind[f"b|{b}|None"]["res"]:
        w, h, off, n0 = d["disp"]
        S = supermatriz_vectorizada(lambda ns: rb_suma_vec(ns, b), n0, w, h, 2 * b, 2 * b, off)
        Rv, Rc, Ri = red_vec(S, b), red_celda(S, b), np.array(d["R"])
        tot_bloques += Rv.size
        for nom, x, y in (("b vec/celda", Rv, Rc), ("b vec/indep", Rv, Ri)):
            if not np.array_equal(x, y):
                fallos.append((b, d["disp"], nom, int((x != y).sum())))
    S = supermatriz_vectorizada(lambda ns: rb_suma_vec(producto_vec(ns, b), b), 0, b, b, W, W, b * b)
    Rv, Rc, Ri = red_vec(S, b), red_celda(S, b), np.array(ind[f"c|{b}|None"]["R"])
    tot_bloques += Rv.size
    for nom, x, y in (("c vec/celda", Rv, Rc), ("c vec/indep", Rv, Ri)):
        if not np.array_equal(x, y):
            fallos.append((b, "c", nom, int((x != y).sum())))
    print(b, "hecho", flush=True)
print("bloques comparados:", tot_bloques, "| fallos:", fallos or "ninguno")
