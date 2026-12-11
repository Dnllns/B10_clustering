"""Solo bases YA USADAS (4..13). Comprueba la ley propuesta para H19 con W = H = b y 2b,
y si la fracción del mejor ajuste afín (pares) = cuota del tramo superior τ ≥ (m-1)/2."""
import sys

sys.path.insert(0, sys.argv[1])
from indep import digs, rb_minus, reduced  # noqa: E402


def tau(c, m, b):
    if c == 0:
        return 2 * m
    ds = digs(c, b)
    x = c
    while x % b == 0:
        x //= b
    return (2 * ds[0] - sum(ds)) % m + (m if x == m else 0)


for W_fac in ("b", "2b"):
    for b in range(4, 14):
        assert b <= 13
        m = b - 1
        W = b if W_fac == "b" else 2 * b
        rbm = lambda x: rb_minus(x, b)  # noqa: E731
        R = reduced(lambda n: n, rbm, 0, b, b, W, W, b * b)
        cel = [(P, Q, P * W + Q) for P in range(W) for Q in range(W)]
        T = {c: rbm(c) for _, _, c in cel}
        ok = 0
        sup = 0
        for P, Q, c in cel:
            t = tau(c, m, b)
            if b % 2:
                pred = (m - 2 - T[c]) % m
            else:
                up = t >= (m - 1) // 2 if b > 4 else None
                if b == 4:  # caso especial: A = 15 < b² = 16
                    s = (m + 2) * m * (m - 1) // 2 + t
                    L = digs(s, b)[0]
                    pred = (2 * L - T[c]) % m
                    up = L == 1
                else:
                    pred = (m - 1 - T[c]) % m if up else (m - 3 - T[c]) % m
                sup += bool(up)
            ok += R[P][Q] == pred
        fr = max(sum((a * (T[c] % m) + be) % m == R[P][Q] % m for P, Q, c in cel) / len(cel)
                 for a in range(m) for be in range(m))
        extra = "" if b % 2 else f" | cuota tramo superior {sup}/{len(cel)} = {sup/len(cel):.4f}"
        print(f"W={W_fac:2s} b={b:2d}: ley exacta (enteros) {ok}/{len(cel)} | mejor afín {fr:.4f}{extra}")
