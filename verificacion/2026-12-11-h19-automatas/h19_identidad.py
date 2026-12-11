"""Comprobaciones algebraicas de la demostración de (i):
  F(δ) = Σ_{i,j=0..m} g(δ − i − j) = A + (δ mod m) + m·[δ = m],  g(x) = x si x ≥ 0, x mod m si x < 0
  Σ(0) = Σ_{l<b²} RB⁻(l) = A + 2m
  RB⁻(c·b² + i·b + j) = g(δ(c) − i − j), δ(c) = d0(c) − (S1(c) − d0(c)), para c ≥ 1
"""
import random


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


fallos = 0
for m in range(1, 61):
    A = (m + 2) * m * (m - 1) // 2
    for delta in range(-6 * m - 3, m + 1):
        F = sum((x if x >= 0 else x % m) for i in range(m + 1) for j in range(m + 1)
                for x in [delta - i - j])
        pred = A + (delta % m) + (m if delta == m else 0)
        fallos += F != pred
print("identidad F(δ): fallos =", fallos, "(m = 1..60, δ = −6m−3..m)")

f0 = 0
for b in range(2, 80):
    m = b - 1
    A = (m + 2) * m * (m - 1) // 2
    f0 += sum(rbm(l, b) for l in range(b * b)) != A + 2 * m
print("Σ(0) = A + 2m: fallos =", f0, "(b = 2..79)")

random.seed(20261211)
f1 = 0
for _ in range(20000):
    b = random.randint(2, 40)
    m = b - 1
    c = random.randint(1, b ** random.randint(1, 6))
    ds = digs(c, b)
    delta = ds[0] - (sum(ds) - ds[0])
    i, j = random.randint(0, m), random.randint(0, m)
    x = delta - i - j
    g = x if x >= 0 else x % m
    f1 += rbm(c * b * b + i * b + j, b) != g
    # T(c) = g(δ)
    f1 += rbm(c, b) != (delta if delta >= 0 else delta % m)
print("RB⁻(c b² + i b + j) = g(δ − i − j) y T = g(δ): fallos =", f1, "(20 000 casos aleatorios, semilla 20261211)")
