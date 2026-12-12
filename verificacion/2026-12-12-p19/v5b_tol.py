from math import gcd
import mpmath as mp
mp.mp.dps = 40
units = lambda n: [u for u in range(1, n) if gcd(u, n) == 1]
E = lambda n, e: mp.expj(-2 * mp.pi * (e % n) / n)
H = lambda n, r: mp.fsum(E(n, r * pow(u, -1, n)) / (E(n, u) - 1) for u in units(n)).real
for n in (16, 32, 48):
    v = sorted(H(n, r) for r in range(n))
    grupos = 1 + sum(1 for a, b in zip(v, v[1:]) if b - a > mp.mpf(10) ** -30)
    vu = sorted(H(n, r) for r in units(n))
    gu = 1 + sum(1 for a, b in zip(vu, vu[1:]) if b - a > mp.mpf(10) ** -30)
    print(n, grupos, gu)
