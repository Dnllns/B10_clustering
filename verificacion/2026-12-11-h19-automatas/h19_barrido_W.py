"""Barrido de W para las cláusulas de argmax de (ii) y (iii), usando Σ(c) = A + τ(c) (demostrado)
y RB⁻ literal para R = RB⁻(Σ) y T = RB⁻(c). Uso: python -I h19_barrido_W.py BMAX WFAC"""
import sys

import numpy as np

BMAX = int(sys.argv[1])
WFAC = int(sys.argv[2])


def digs(n, b):
    if n == 0:
        return [0]
    ds = []
    while n:
        n, d = divmod(n, b)
        ds.append(d)
    return ds[::-1]


def rbm(n, b):
    ds = digs(n, b)
    r = ds[0]
    for d in ds[1:]:
        r -= d
        while r < 0:
            r += b - 1
    return r


def barrido(b, Wmax):
    m = b - 1
    A = (m + 2) * m * (m - 1) // 2
    N = Wmax * Wmax
    T = np.array([rbm(c, b) for c in range(N)])
    tau = T.copy()
    tau[0] = 2 * m
    R = np.array([rbm(A + int(t), b) for t in tau])
    sup = tau >= (m - 1) // 2
    H = np.zeros((m, m), dtype=np.int64)
    t_ax = np.arange(m)
    al = np.arange(m)[:, None, None]
    be = np.arange(m)[None, None, :]
    idx = (al * t_ax[None, :, None] + be) % m  # (α, t, β)
    fallos = []
    nsup = 0
    for W in range(1, Wmax + 1):
        lo, hi = (W - 1) ** 2, W * W
        np.add.at(H, (T[lo:hi] % m, R[lo:hi] % m), 1)
        nsup += int(sup[lo:hi].sum())
        F = H[t_ax[None, :, None], idx].sum(axis=1)  # (α, β)
        best = F.max()
        arg = [tuple(int(x) for x in a) for a in np.argwhere(F == best)]
        if b % 2:
            ok = best == hi and arg == [(m - 1, m - 2)]
        else:
            ok = best == nsup and arg == [(m - 1, m - 1)]
        if not ok:
            fallos.append((W, int(best), hi, nsup, arg[:4], int(F[m - 1, m - 1]), int(F[m - 1, (m - 3) % m])))
    return fallos


for b in range(5, BMAX + 1):
    Wmax = WFAC * b
    f = barrido(b, Wmax)
    Ws = [x[0] for x in f]
    print(f"b={b} ({'impar' if b % 2 else 'par'}), W=1..{Wmax}: {len(f)} fallos; W = {Ws}", flush=True)
    for x in f[:3]:
        if x[0] > 1:
            W, best, N, nsup, arg, f11, f13 = x
            print(f"    W={W}: mejor {best}/{N}, argmax {arg}, q·W² = {nsup}, ajuste(m−1,m−1) = {f11}, ajuste(m−1,m−3) = {f13}")
