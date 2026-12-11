"""Revisión de la conclusión negativa de la exploración (b = 10 SOLAMENTE).
Máscara = celdas ≡ 0 (mod 9) de la supermatriz ENSAMBLADA (300×300), como hizo la exploración,
y también de la matriz REDUCIDA R (30×30). Nulo: máscara aleatoria con la misma densidad,
500 semillas (no una sola). Mismo estimador (regresión log N frente a log 1/s)."""
import sys

import numpy as np

sys.path.insert(0, sys.argv[1])
from indep import exp_k, prod, rb_plus  # noqa: E402

B, M = 10, 9
ESC = (1, 2, 3, 5, 6, 10, 15, 30, 60)


def dim_cajas(mask):
    n = min(mask.shape)
    xs, ys = [], []
    for s in ESC:
        if n % s == 0 and n // s >= 2:
            k = n // s
            cnt = int(mask[: k * s, : k * s].reshape(k, s, k, s).any(axis=(1, 3)).sum())
            if cnt > 0:
                xs.append(np.log(1 / s))
                ys.append(np.log(cnt))
    return float(np.polyfit(xs, ys, 1)[0]) if len(xs) >= 2 else float("nan")


FS = {"id": lambda n: n, "exp_2": lambda n: exp_k(n, 2, B), "exp_3": lambda n: exp_k(n, 3, B),
      "producto": lambda n: prod(n, B)}
W = 30
for fn, f in FS.items():
    img = np.zeros((W * 10, W * 10), dtype=np.int64)
    R = np.zeros((W, W), dtype=np.int64)
    for P in range(W):
        for Q in range(W):
            c = P * W + Q
            blk = [[rb_plus(f(c * 100 + i * 10 + j), B) for j in range(10)] for i in range(10)]
            img[P * 10:(P + 1) * 10, Q * 10:(Q + 1) * 10] = blk
            R[P, Q] = rb_plus(sum(map(sum, blk)), B)
    mask = img % M == 0
    obs = dim_cajas(mask)
    rng = np.random.default_rng(12345)
    nul = np.array([dim_cajas(rng.random(mask.shape) < mask.mean()) for _ in range(500)])
    lo, hi = np.percentile(nul, [2.5, 97.5])
    # máscara sobre R (30×30): solo escalas 1,2,3,5,6,10,15
    mR = R % M == 0
    obsR = dim_cajas(mR) if 0 < mR.sum() < mR.size else float("nan")
    print(f"{fn:9s} densidad {mask.mean():.4f} | dim_obs(supermatriz) {obs:.3f} | nulo media "
          f"{nul.mean():.3f} IC95 [{lo:.3f}, {hi:.3f}] | dentro: {lo <= obs <= hi} | "
          f"R: densidad {mR.mean():.3f}, 'dim' {obsR:.3f}")
