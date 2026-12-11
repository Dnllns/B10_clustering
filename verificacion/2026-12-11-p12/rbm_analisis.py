"""RB⁻ descriptivo de H18, SOLO bases ya usadas (4..13, incluida 10). Nada de b >= 14.
Literal: supermatriz(id, RB⁻, n0=0, w=h=b, offset=b², W=H) y reduce_matrix con RB⁻.
Comprueba la forma cerrada derivada por el verificador:
  Σ(c) = A + τ(c),  A = (m+2)·m·(m-1)/2,  τ(c) = (2·d0(c) - S1(c)) mod m + m·[c = m·b^j]   (c ≥ 1)
  Σ(0) = m·b + m²(m-1)/2
  R ≡ 2·L(Σ) - T (mod m), L = primera cifra de Σ.
  b impar ≥ 5: L(Σ) = m/2 - 1 en todo bloque ⇒ R = (-2 - T) mod m (exacto, como entero).
  b par ≥ 6:   L = (m-3)/2 si τ < (m-1)/2, si no (m-1)/2  ⇒ ley afín a trozos."""
import sys

sys.path.insert(0, sys.argv[1])
from indep import digs, rb_minus, reduced  # noqa: E402

BASES_USADAS = [4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
CSV = {4: 0.8125, 5: 1.0, 6: 0.6667, 7: 1.0, 8: 0.6094, 9: 1.0, 11: 1.0, 12: 0.5625, 13: 1.0}


def es_especial(c, m, b):  # c = m·b^j
    if c == 0:
        return False
    while c % b == 0:
        c //= b
    return c == m


def analiza(b, W):
    assert b <= 13
    m = b - 1
    rbm = lambda x: rb_minus(x, b)  # noqa: E731
    R = reduced(lambda n: n, rbm, 0, b, b, W, W, b * b)
    T = [[rbm(P * W + Q) for Q in range(W)] for P in range(W)]
    cel = [(P, Q) for P in range(W) for Q in range(W)]
    # mejor ajuste afín como el script: a, c en range(m)
    fr = {}
    for a in range(m):
        for c0 in range(m):
            fr[(a, c0)] = sum((a * (T[P][Q] % m) + c0) % m == R[P][Q] % m for P, Q in cel) / len(cel)
    best = max(fr.values())
    argmax = [k for k, v in fr.items() if v == best]
    # forma cerrada de Σ y de la primera cifra
    A = (m + 2) * m * (m - 1) // 2
    ok_sigma = ok_ley = 0
    Ls, sigmas = set(), []
    for P, Q in cel:
        c = P * W + Q
        blk = [rbm(c * b * b + i * b + j) for i in range(b) for j in range(b)]
        sig = sum(blk)
        sigmas.append(sig)
        if c == 0:
            pred = m * b + m * m * (m - 1) // 2
            tau = None
        else:
            ds = digs(c, b)
            tau = (2 * ds[0] - sum(ds)) % m + (m if es_especial(c, m, b) else 0)
            pred = A + tau
        ok_sigma += sig == pred
        L = digs(sig, b)[0]
        Ls.add(L)
        if b % 2 == 1:
            ley = (-2 - T[P][Q]) % m
            ok_ley += R[P][Q] == ley  # igualdad EXACTA de enteros
        else:
            if b == 4:
                Lp = L  # caso especial: Σ puede tener 2 cifras
            else:
                t = tau if tau is not None else (sig - A)  # c = 0: usar Σ(0) - A como τ efectivo
                Lp = (m - 3) // 2 if t < (m - 1) // 2 else (m - 1) // 2
            ok_ley += (R[P][Q] - (2 * Lp - T[P][Q])) % m == 0 and L == Lp
    return {"b": b, "W": W, "mejor": round(best, 4), "csv": CSV.get(b), "argmax": argmax,
            "Sigma_forma_cerrada_ok": f"{ok_sigma}/{len(cel)}", "ley_ok": f"{ok_ley}/{len(cel)}",
            "primeras_cifras_L": sorted(Ls), "Sigma_min_max": (min(sigmas), max(sigmas)),
            "b2*m/2": b * b * m / 2, "A": A}


if __name__ == "__main__":
    for b in BASES_USADAS:
        print(analiza(b, b))
    print("--- exploración b = 10 con W = H = 30 (c de hasta 3 cifras):")
    print(analiza(10, 30))
    print("--- robustez en bases ya usadas con W = H = b² (c de hasta 4 cifras):")
    for b in [4, 5, 6, 7, 8, 9]:
        print(analiza(b, b * b))
