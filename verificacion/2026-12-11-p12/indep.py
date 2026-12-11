"""Reimplementación INDEPENDIENTE de H18 (sin numpy, sin scripts.simetrias).

Definiciones literales del notebook (celdas 5, 9, 30, 59, 66, 73, 120), con 9 -> m = b-1:
  rb_plus: suma de cifras iterada; rb_minus: algoritmo de resta; exp_k: concatenación en base b;
  gen_matrix / gen_matrix_list / build_supermatrix / reduce_matrix, celda a celda.
Salida: JSON con violaciones, matrices R (para comparar con la vía vectorizada) y recuentos.
"""
from __future__ import annotations

import json
import sys
from multiprocessing import Pool


def digs(n: int, b: int) -> list[int]:
    if n == 0:
        return [0]
    out = []
    while n:
        n, r = divmod(n, b)
        out.append(r)
    return out[::-1]


def rb_plus(n: int, b: int) -> int:
    s = sum(digs(n, b))
    while s > b - 1:
        s = sum(digs(s, b))
    return s


def rb_minus(n: int, b: int) -> int:
    m = b - 1
    ds = digs(n, b)
    r = ds[0]
    for d in ds[1:]:
        r -= d
        while r < 0:
            r += m
    return r


def exp_k(n: int, k: int, b: int) -> int:
    cat: list[int] = []
    for d in digs(n, b):
        cat.extend(digs(d**k, b))
    v = 0
    for d in cat:
        v = v * b + d
    return v


def prod(n: int, b: int) -> int:
    p = 1
    for d in digs(n, b):
        p *= d
    return p


def gen_matrix(f, rb, n_i, w, h):
    rows = []
    for _ in range(h):
        rows.append([rb(f(n_i + j)) for j in range(w)])
        n_i += w
    return rows


def gen_matrix_list(f, rb, n0, w, h, count, offset):
    out = []
    for _ in range(count):
        out.append(gen_matrix(f, rb, n0, w, h))
        n0 += offset
    return out


def build_supermatrix(W, H, clusters):
    return [[clusters[i * W + j] for j in range(W)] for i in range(H)]


def reduce_matrix(mat, rb):
    s = 0
    for row in mat:
        for x in row:
            s += rb(x)
    return rb(s)


def reduced(f, rb, n0, w, h, W, H, offset):
    sm = build_supermatrix(W, H, gen_matrix_list(f, rb, n0, w, h, W * H, offset))
    return [[reduce_matrix(sm[P][Q], rb) for Q in range(W)] for P in range(H)]


# ------------------------------------------------------------------ partes
def parte_a(b: int, k: int):
    m, W = b - 1, b * b
    rb = lambda x: rb_plus(x, b)  # noqa: E731
    f = lambda n: exp_k(n, k, b)  # noqa: E731
    K = (2 * sum(d**k for d in range(b))) % m
    R1 = reduced(f, rb, 0, b, b, W, W, b * b)
    T1 = [[rb(f(P * W + Q)) for Q in range(W)] for P in range(W)]
    v1 = sum((R1[P][Q] - T1[P][Q] - K) % m != 0 for P in range(W) for Q in range(W))
    # nivel 2: bloques b×b de R1 (bloque (P2,Q2) = R1[P2*b+i][Q2*b+j])
    R2 = [[reduce_matrix([[R1[P2 * b + i][Q2 * b + j] for j in range(b)] for i in range(b)], rb)
           for Q2 in range(b)] for P2 in range(b)]
    T2 = [[rb(f(P * b + Q)) for Q in range(b)] for P in range(b)]
    v2 = sum((R2[P][Q] - T2[P][Q] - 2 * K) % m != 0 for P in range(b) for Q in range(b))
    exacta1 = sum(R1[P][Q] == rb(T1[P][Q] + K) if True else 0 for P in range(W) for Q in range(W))
    return {"b": b, "k": k, "K": K, "v1": v1, "v2": v2, "R1": R1, "R2": R2,
            "celdas1": W * W, "R1_igual_rb(T1+K)": exacta1}


def parte_b(b: int):
    m, W = b - 1, 2 * b
    rb = lambda x: rb_plus(x, b)  # noqa: E731
    disp = [(b, b, b * b, 0), (b + 2, b + 2, (b + 2) ** 2, 0), (b, b, b * b + 1, 0), (3, 5, 17, 7)]
    res = []
    for w, h, off, n0 in disp:
        wh = w * h
        al, be = (wh * off) % m, (wh * n0 + wh * (wh - 1) // 2) % m
        R = reduced(lambda n: n, rb, n0, w, h, W, W, off)
        v = sum((R[P][Q] - al * (P * W + Q) - be) % m != 0 for P in range(W) for Q in range(W))
        res.append({"disp": [w, h, off, n0], "alfa_beta": [al, be], "v": v, "R": R})
    return {"b": b, "res": res}


def parte_c(b: int):
    m, W = b - 1, b * b
    rb = lambda x: rb_plus(x, b)  # noqa: E731
    R = reduced(lambda n: prod(n, b), rb, 0, b, b, W, W, b * b)
    coef = (m * (m + 1) // 2) ** 2 % m
    v, v_cong, v_cero = 0, 0, 0
    for P in range(W):
        for Q in range(W):
            c = P * W + Q
            if c == 0:
                continue
            pc = prod(c, b)
            bad1 = (R[P][Q] - pc * coef) % m != 0
            bad2 = (R[P][Q] == 0) != (pc == 0)
            v += bad1 or bad2
            v_cong += bad1
            v_cero += bad2
    c0 = {"R(0)": R[0][0], "P(0)": prod(0, b), "cong_ok": (R[0][0] - 0) % m == 0,
          "cero_ok": (R[0][0] == 0) == (prod(0, b) == 0)}
    vals = sorted({x for row in R for x in row})
    return {"b": b, "coef": coef, "v": v, "v_cong": v_cong, "v_cero": v_cero, "c0": c0,
            "valores_R": vals, "R": R}


def parte_d(b: int):
    n = b**3
    esq = [[prod(i * n + j, b) != 0 for j in range(n)] for i in range(n)]
    out = []
    for s in (1, b, b * b):
        cnt = 0
        for I in range(n // s):
            for J in range(n // s):
                if any(esq[i][j] for i in range(I * s, I * s + s) for j in range(J * s, J * s + s)):
                    cnt += 1
        out.append(cnt)
    m = b - 1
    pred = [(m + m**2 + m**3) * (m**3 + 1), (m + m**2) * m**2 + 1 + m + m**2, m**2 + b]
    return {"b": b, "cajas": out, "formula": pred}


def tarea(t):
    kind = t[0]
    if kind == "a":
        return ("a", t[1], t[2], parte_a(t[1], t[2]))
    if kind == "b":
        return ("b", t[1], None, parte_b(t[1]))
    if kind == "c":
        return ("c", t[1], None, parte_c(t[1]))
    return ("d", t[1], None, parte_d(t[1]))


if __name__ == "__main__":
    bases = [int(x) for x in sys.argv[1].split(",")]
    tareas = [("a", b, k) for b in bases for k in (1, 2, 3)]
    tareas += [(p, b) for b in bases for p in ("b", "c", "d")]
    tareas.sort(key=lambda t: -t[1])  # las grandes primero
    with Pool(12) as pool:
        res = pool.map(tarea, tareas, chunksize=1)
    out = {f"{r[0]}|{r[1]}|{r[2]}": r[3] for r in res}
    json.dump(out, open(sys.argv[2], "w"))
    print("ok", len(out))
