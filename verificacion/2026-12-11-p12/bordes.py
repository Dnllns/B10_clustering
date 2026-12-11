"""Bordes FUERA del dominio de H18 (solo información; RB⁺, sin RB⁻ y sin bases >= 14)."""
import sys

sys.path.insert(0, sys.argv[1])
from indep import exp_k, prod, rb_plus, reduce_matrix, reduced  # noqa: E402


def viol_a(b, k, n0=0, off=None, e=1, Kfac=None):
    m, w = b - 1, b**e
    off = w * w if off is None else off
    W = b * b if e == 1 else b**2
    rb = lambda x: rb_plus(x, b)  # noqa: E731
    f = lambda n: exp_k(n, k, b)  # noqa: E731
    K = ((2 * e if Kfac is None else Kfac) * sum(d**k for d in range(b))) % m
    R1 = reduced(f, rb, n0, w, w, W, W, off)
    bad = [(P * W + Q) for P in range(W) for Q in range(W)
           if (R1[P][Q] - rb(f(P * W + Q)) - K) % m != 0]
    return len(bad), W * W, bad[:5]


print("k = 0 (exp_0 = 11…1; 0**0 = 1):")
for b in (4, 5, 7):
    print("  b", b, viol_a(b, 0))
print("n0 = 1, k = 2:")
for b in (4, 5, 7):
    print("  b", b, viol_a(b, 2, n0=1))
print("offset = b²+1, k = 2:")
for b in (4, 5, 7):
    print("  b", b, viol_a(b, 2, off=b * b + 1))
print("e = 2 (w = h = b², offset = b⁴), K = 2e·Σd^k = 4·Σd^k, k = 2 y 3:")
for b in (4, 5):
    for k in (2, 3):
        print("  b", b, "k", k, viol_a(b, k, e=2))
print("e = 2 con K de e = 1 (2·Σd^k), k = 2:")
for b in (4, 5):
    print("  b", b, viol_a(b, 2, e=2, Kfac=2))
print("b = 2 y 3, (a) k = 1..3:")
for b in (2, 3):
    print("  b", b, [viol_a(b, k)[0] for k in (1, 2, 3)])


def cajas(b):
    n = b**3
    esq = [[prod(i * n + j, b) != 0 for j in range(n)] for i in range(n)]
    out = []
    for s in (1, b, b * b):
        out.append(sum(any(esq[i][j] for i in range(I * s, I * s + s) for j in range(J * s, J * s + s))
                       for I in range(n // s) for J in range(n // s)))
    m = b - 1
    return out, [(m + m**2 + m**3) * (m**3 + 1), (m + m**2) * m**2 + 1 + m + m**2, m**2 + b]


print("(d) en b = 2 y 3:", cajas(2), cajas(3))


def viol_c(b):
    m, W = b - 1, b * b
    rb = lambda x: rb_plus(x, b)  # noqa: E731
    R = reduced(lambda n: prod(n, b), rb, 0, b, b, W, W, b * b)
    coef = (m * (m + 1) // 2) ** 2 % m
    return sum(((R[P][Q] - prod(P * W + Q, b) * coef) % m != 0) or ((R[P][Q] == 0) != (prod(P * W + Q, b) == 0))
               for P in range(W) for Q in range(W) if P * W + Q > 0)


print("(c) en b = 2 y 3 (c >= 1):", viol_c(2), viol_c(3))
