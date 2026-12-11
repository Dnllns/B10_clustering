"""P12 · Exploración (SOLO base 10): reducción por bloques de la supermatriz y autosemejanza.

Origen: intuición del usuario (fuentes/aporte-usuario-reduccion-fractal-2026-12-11.md).

Definiciones (motor de scripts/simetrias):
  - Supermatriz: el bloque (P, Q) es B[i][j] = RB(f(n0 + (P·W + Q)·offset + i·w + j)).
  - Reducción por bloques: R[P][Q] = reducir(B_{P,Q}, RB) = RB(Σ RB(B[i][j])).
  - Objetivo de comparación: T[P][Q] = RB(f(n0 + P·W + Q)), la «misma matriz una escala arriba».

Teoría previa (RB⁺, f q-aditiva como n o exp_k, w = h = b^e, offset = w·h, n0 = 0):
  n = c·b^(2e) + l, con c = P·W + Q y 0 ≤ l < b^(2e), y S_k(n) = S_k(c) + S_k(l). Entonces
  R ≡ b^(2e)·S_k(c) + Σ_l S_k(l) ≡ S_k(c) + K (mod m), con K = 2e·b^(2e−1)·Σ_d d^k.
  ⇒ R = T salvo un desplazamiento constante K y la celda c = 0 (convenio 0 frente a m).
Medidas:
  - coincidencia exacta R = T;
  - mejor ajuste afín R ≡ α·T + β (mod m), buscado entre todos los α, β;
  - número de valores distintos de R;
  - dimensión de conteo de cajas del conjunto {celdas ≡ 0 mod m} en la imagen ensamblada,
    frente a un nulo: máscara aleatoria con la misma densidad (semilla 20261211).
Uso: .venv/bin/python -m scripts.p12_reduccion_bloques_exploracion
"""

from __future__ import annotations

import csv
from collections.abc import Callable
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from scripts.simetrias.cifras import exp_k, producto, rb_resta, rb_suma
from scripts.simetrias.matrices import ensamblar, reducir, supermatriz

B = 10
M_ = B - 1
RAIZ = Path(__file__).resolve().parent.parent

FS: dict[str, Callable[[int], int]] = {
    "id": lambda n: n,
    "exp_2": lambda n: exp_k(n, 2, B),
    "exp_3": lambda n: exp_k(n, 3, B),
    "producto": lambda n: producto(n, B),
}
RBS: dict[str, Callable[[int], int]] = {
    "RB+": lambda n: rb_suma(n, B),
    "RB-": lambda n: rb_resta(n, B),
}
# (nombre, w, h, offset, W, H)
DISPOSICIONES = [
    ("alineada_e1", 10, 10, 100, 30, 30),
    ("no_alineada_w12", 12, 12, 144, 30, 30),
    ("offset_101", 10, 10, 101, 30, 30),
]


def reducida(s: np.ndarray, rb: Callable[[int], int]) -> np.ndarray:
    H, W = s.shape[:2]
    return np.array([[reducir(s[p, q], rb) for q in range(W)] for p in range(H)], dtype=np.int64)


def objetivo(f: Callable[[int], int], rb: Callable[[int], int], W: int, H: int) -> np.ndarray:
    return np.array([[rb(f(p * W + q)) for q in range(W)] for p in range(H)], dtype=np.int64)


def mejor_afin(R: np.ndarray, T: np.ndarray) -> tuple[float, int, int]:
    r, t = R % M_, T % M_
    mejor = (-1.0, 0, 0)
    for a in range(M_):
        for c in range(M_):
            fr = float(((a * t + c) % M_ == r).mean())
            if fr > mejor[0]:
                mejor = (fr, a, c)
    return mejor


def dim_cajas(mask: np.ndarray) -> float:
    n = min(mask.shape)
    escalas = [s for s in (1, 2, 3, 5, 6, 10, 15, 30, 60) if n % s == 0 and n // s >= 2]
    xs, ys = [], []
    for s in escalas:
        k = n // s
        sub = mask[: k * s, : k * s].reshape(k, s, k, s).any(axis=(1, 3))
        cnt = int(sub.sum())
        if cnt > 0:
            xs.append(np.log(1 / s))
            ys.append(np.log(cnt))
    return float(np.polyfit(xs, ys, 1)[0]) if len(xs) >= 2 else float("nan")


def main() -> None:
    filas = []
    ejemplos = {}
    for disp, w, h, off, W, H in DISPOSICIONES:
        for fn, f in FS.items():
            for rn, rb in RBS.items():
                S = supermatriz(f, rb, 0, w, h, W, H, off)
                R = reducida(S, rb)
                T = objetivo(f, rb, W, H)
                fa, a, c = mejor_afin(R, T)
                img = ensamblar(S)
                mask = img % M_ == 0
                dim = dim_cajas(mask)
                rng = np.random.default_rng(20261211)
                dim_nulo = dim_cajas(rng.random(mask.shape) < mask.mean())
                fila = {
                    "disposicion": disp, "f": fn, "rb": rn,
                    "exacta_R_igual_T": round(float((R == T).mean()), 4),
                    "afin_frac": round(fa, 4), "alfa": a, "beta": c,
                    "valores_distintos_R": len(np.unique(R)),
                    "dim_cajas_ceros": round(dim, 3),
                    "dim_cajas_nulo_misma_densidad": round(dim_nulo, 3),
                }  # fmt: skip
                filas.append(fila)
                print(fila)
                if disp == "alineada_e1":
                    ejemplos[(fn, rn)] = (R, T)
    salida = RAIZ / "datos" / "p12_reduccion_bloques_exploracion.csv"
    with salida.open("w", newline="", encoding="utf-8") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(filas[0]))
        wr.writeheader()
        wr.writerows(filas)

    # Iteración (autosemejanza a dos niveles), RB⁺ y f = id o exp_2, 100×100 bloques de 10×10.
    for fn in ("id", "exp_2"):
        f, rb = FS[fn], RBS["RB+"]
        S = supermatriz(f, rb, 0, 10, 10, 100, 100, 100)
        R1 = reducida(S, rb)  # 100×100, debería parecerse a T(f) de 100×100
        S2 = R1.reshape(10, 10, 10, 10).transpose(0, 2, 1, 3)  # bloques 10×10 de R1
        R2 = reducida(S2, rb)  # 10×10
        T1, T2 = objetivo(f, rb, 100, 100), objetivo(f, rb, 10, 10)
        print(
            f"iteración {fn}: nivel 1 afín {mejor_afin(R1, T1)}, nivel 2 afín {mejor_afin(R2, T2)}"
        )

    # Esqueleto fractal del producto: R alineado de 100×100 bloques (W = H = b², w = h = b).
    f, rb = FS["producto"], RBS["RB+"]
    Rp = reducida(supermatriz(f, rb, 0, 10, 10, 100, 100, 100), rb)
    no_nulo = Rp != 0  # R = 9 si el producto de cifras del bloque no se anula, 0 si se anula
    rng = np.random.default_rng(20261211)
    nulo = rng.random(no_nulo.shape) < no_nulo.mean()
    teor = 2 * np.log(B - 1) / np.log(B)
    for nombre, mk in (("producto R≠0", no_nulo), ("nulo misma densidad", nulo)):
        n1, n10 = int(mk.sum()), int(mk.reshape(10, 10, 10, 10).any(axis=(1, 3)).sum())
        print(f"{nombre}: densidad {mk.mean():.4f}, cajas s=1: {n1}, s=10: {n10}, "
              f"dim(1→10) = {np.log(n1 / n10) / np.log(10):.4f}, dim_cajas = {dim_cajas(mk):.4f}"
              f" | teórica 2·log(b−1)/log(b) = {teor:.4f}")  # fmt: skip
    print("valores de R (producto):", np.unique(Rp, return_counts=True))
    Tp = objetivo(f, rb, 100, 100)
    dif = np.argwhere(no_nulo != (Tp != 0))
    print("celdas con {R ≠ 0} ≠ {P(c) ≠ 0} en 100×100:", len(dif), dif[:5].tolist())
    # Tres escalas: esqueleto {P(c) ≠ 0} con c = i·b³ + j en 1000×1000 (vía vectorizada).
    from scripts.simetrias.cifras import producto_vec

    idx = np.arange(1000, dtype=np.int64)
    esq = producto_vec((idx[:, None] * 1000 + idx[None, :]).ravel(), B).reshape(1000, 1000) != 0
    nulo3 = np.random.default_rng(20261211).random(esq.shape) < esq.mean()
    for nombre, mk in (("esqueleto 1000×1000", esq), ("nulo misma densidad", nulo3)):
        cs = [int(mk.reshape(1000 // s, s, 1000 // s, s).any(axis=(1, 3)).sum())
              for s in (1, 10, 100)]  # fmt: skip
        dims = [np.log(cs[i] / cs[i + 1]) / np.log(10) for i in range(2)]
        print(f"{nombre}: N(1), N(10), N(100) = {cs}; dim por nivel = "
              f"{[round(float(d), 4) for d in dims]} | teórica {teor:.4f}")  # fmt: skip

    fig, axs = plt.subplots(2, 4, figsize=(16, 8))
    for k, (fn, rn) in enumerate([("id", "RB+"), ("exp_2", "RB+"), ("producto", "RB+"),
                                   ("id", "RB-")]):  # fmt: skip
        R, T = ejemplos[(fn, rn)]
        axs[0, k].imshow(T, cmap="viridis")
        axs[0, k].set_title(f"T = RB({fn}(c)) [{rn}]")
        axs[1, k].imshow(R, cmap="viridis")
        axs[1, k].set_title(f"R = reducción por bloques [{rn}]")
    fig.suptitle("P12 exploración (b = 10, bloques 10×10 alineados): ¿R se parece a T?")
    fig.tight_layout()
    fig.savefig(RAIZ / "informes" / "figuras" / "p12_reduccion_exploracion.png", dpi=110)


if __name__ == "__main__":
    main()
