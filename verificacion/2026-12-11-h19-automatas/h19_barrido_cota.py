"""(iii) para W ≥ b en bases pares grandes, con una cota rigurosa para los (α, β) con α ≠ m−1:
un ajuste con γ = α+1 ≢ 0 acierta como mucho 1 clase de restos de T por grupo si g = mcd(γ, m) = 1,
o g clases de un solo grupo si g > 1 (las dos congruencias exigirían g | 2). Si U > L y la cota < U,
(m−1, m−1) es el argmax único. Uso: python -I h19_barrido_cota.py BMIN BMAX WFAC"""
import math
import sys

import numpy as np

BMIN, BMAX, WFAC = (int(x) for x in sys.argv[1:4])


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


peor = []
for b in range(BMIN, BMAX + 1, 2):
    m = b - 1
    Wmax = WFAC * b
    N = Wmax * Wmax
    T = np.array([rbm(c, b) for c in range(N)])
    tau = T.copy()
    tau[0] = 2 * m
    up = tau >= (m - 1) // 2
    # clase de cada c para el ajuste: (grupo, T mod m); c=0 y T=m caen en (sup, 0)
    cls = (T % m) + m * up
    divs = [g for g in range(2, m) if m % g == 0]
    ok_all = True
    margen_min = None
    cnt = np.bincount(cls[: b * b], minlength=2 * m).astype(np.int64)
    for W in range(b, Wmax + 1):
        lo, hi = (W - 1) ** 2, W * W
        if W > b:
            cnt += np.bincount(cls[lo:hi], minlength=2 * m)
        U = int(cnt[m:].sum())
        L = int(cnt[:m].sum())
        top_u = np.sort(cnt[m:])[::-1]
        top_l = np.sort(cnt[:m])[::-1]
        cota = int(top_u[0] + top_l[0])
        for g in divs:
            cota = max(cota, int(top_u[:g].sum()), int(top_l[:g].sum()))
        ok = U > L and cota < U
        ok_all &= ok
        marg = min(U - L, U - cota)
        margen_min = marg if margen_min is None else min(margen_min, marg)
    print(f"b={b}: W=b..{Wmax}: argmax único (m−1,m−1) demostrado por cota en todo W: {ok_all}; "
          f"margen mínimo {margen_min}", flush=True)
