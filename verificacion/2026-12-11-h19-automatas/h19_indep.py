"""Verificación independiente de H19 (sin importar scripts.simetrias ni el script de H19).

Réplica literal del notebook generalizada a base b:
  rb_10_subtraction (celda 9), an_k (16), gen_matrix (59), gen_matrix_list (66),
  reduce_matrix (73), build_supermatrix (120).
f = id, RB⁻, n0 = 0, w = h = b, offset = b², count = W·H, W = H.
Compara con datos/p12_h19_rb_resta_paridad.csv (copia de edfafa8) y con q_par del grafo.
Uso: python -I h19_indep.py RUTA_COPIA
"""
import csv
import json
import sys
import time
from fractions import Fraction
from pathlib import Path

COPIA = Path(sys.argv[1])


def digitos_b(n, b):
    if n == 0:
        return [0]
    ds = []
    while n:
        n, d = divmod(n, b)
        ds.append(d)
    return ds[::-1]


def rb_menos(n, b):
    """rb_10_subtraction literal: primera cifra; resta las demás; mientras < 0, suma b-1."""
    rb = 0
    first = True
    for d in digitos_b(n, b):
        if first:
            rb = d
            first = False
            continue
        rb -= d
        while rb < 0:
            rb += b - 1
    return rb


def an_k(a, n, k):
    out = []
    for _ in range(k):
        out.append(a(n))
        n += 1
    return out


def gen_matrix(a, rb, n_i, w, h):
    data = []
    for _ in range(h):
        fila = an_k(a, n_i, w)
        fila = [rb(x) for x in fila]
        data.append(fila)
        n_i += w
    return data


def gen_matrix_list(a, rb, n_0, w, h, count, offset):
    cl = []
    for _ in range(count):
        cl.append(gen_matrix(a, rb, n_0, w, h))
        n_0 += offset
    return cl


def build_supermatrix(cw, ch, clusters):
    return [[clusters[i * cw + j] for j in range(cw)] for i in range(ch)]


def reduce_matrix_con_suma(matrix, rb):
    s = 0
    for fila in matrix:
        for x in fila:
            s += rb(x)
    return s, rb(s)


def caso(b, W):
    m = b - 1
    A = (m + 2) * m * (m - 1) // 2
    rb = lambda x: rb_menos(x, b)  # noqa: E731
    cl = gen_matrix_list(lambda n: n, rb, 0, b, b, W * W, b * b)
    SM = build_supermatrix(W, W, cl)
    viol_i = viol_ii_iii = 0
    hist = {}
    n_sup = 0
    for I in range(W):
        for J in range(W):
            c = I * W + J
            sig, R = reduce_matrix_con_suma(SM[I][J], rb)
            T = rb(c)
            tau = 2 * m if c == 0 else T  # definición de definiciones-formales §6
            viol_i += sig != A + tau
            if b % 2:
                pred = (m - 2 - T) % m
            else:
                sup = tau >= (m - 1) // 2
                n_sup += sup
                pred = (m - 1 - T) % m if sup else (m - 3 - T) % m
            viol_ii_iii += R != pred
            key = (T % m, R % m)
            hist[key] = hist.get(key, 0) + 1
    fits = {}
    for a in range(m):
        for be in range(m):
            fits[(a, be)] = sum(v for (t, r), v in hist.items() if (a * t + be) % m == r)
    best = max(fits.values())
    argmax = sorted(k for k, v in fits.items() if v == best)
    return dict(b=b, W=W, viol_i=viol_i, viol_ley=viol_ii_iii, best=best, argmax=argmax,
                n_sup=n_sup, N=W * W)


def q_cerrada(b, W):
    m = b - 1
    if W == b:
        return Fraction(3 + (m + 1) * (m + 2) // 2, b * b)
    if W == 2 * b and b >= 10:
        return Fraction(3 + 2 * (m + 1) * (m + 2), 4 * b * b)
    return None


def main():
    filas_csv = {(int(r["b"]), int(r["W"])): r
                 for r in csv.DictReader(open(COPIA / "datos" / "p12_h19_rb_resta_paridad.csv"))}
    g = json.load(open(COPIA / "grafo" / "grafo_conocimiento.json"))
    nodo = [n for n in g["nodes"] if n["id"] == "hipotesis:h19-rb-resta-paridad-base"][0]
    qpar = nodo["prediccion"]["q_par"]
    t0 = time.time()
    todo_ok = True
    for b in range(14, 26):
        m = b - 1
        for W in (b, 2 * b):
            r = caso(b, W)
            fila = filas_csv[(b, W)]
            frac_best = Fraction(r["best"], r["N"])
            ok_csv = (
                int(fila["viol_i"]) == r["viol_i"]
                and int(fila["viol_ley"]) == r["viol_ley"]
                and float(fila["mejor_ajuste"]) == r["best"] / r["N"]
                and fila["argmax"] == str(r["argmax"])
            )
            if b % 2:
                ok_pred = r["best"] == r["N"] and r["argmax"] == [(m - 1, m - 2)]
                qinfo = ""
            else:
                q = Fraction(r["n_sup"], r["N"])
                qc = q_cerrada(b, W)
                q_graf = qpar[f"{b},{W}"]
                ok_pred = frac_best == q and r["argmax"] == [(m - 1, m - 1)]
                ok_q = float(q) == q_graf and (qc is None or qc == q)
                ok_pred = ok_pred and ok_q
                qinfo = f" q={q} (cerrada {qc}) grafo={q_graf} ok_q={ok_q}"
            todo_ok &= ok_csv and ok_pred and r["viol_i"] == 0 and r["viol_ley"] == 0
            print(f"b={b} W={W}: viol_i={r['viol_i']} viol_ley={r['viol_ley']} "
                  f"mejor={frac_best} argmax={r['argmax']} | CSV igual={ok_csv} "
                  f"pred={ok_pred}{qinfo}", flush=True)
    print("TODO OK:", todo_ok, f"({time.time() - t0:.1f} s)")


if __name__ == "__main__":
    main()
