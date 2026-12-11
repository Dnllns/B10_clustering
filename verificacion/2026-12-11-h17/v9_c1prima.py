"""C1': identidad (I), version Vm, z_q y 1 en fila(Vm), fila(V0) en fila(Vm); m = 1..60. Via propia (sympy totient + PARI)."""
from math import gcd
from sympy import totient, divisors
import cypari2
pari = cypari2.Pari()

def rk(rows):
    return int(pari.matrank(pari.matrix(len(rows), len(rows[0]), [v for r in rows for v in r])))

fallos = []
for m in range(1, 61):
    V0 = [[(i * j) % m for j in range(m)] for i in range(m)]
    Vm = [[V0[i][j] + (m if (i * j) % m == 0 else 0) for j in range(m)] for i in range(m)]
    rVm = rk(Vm)
    uno = [1] * m
    for q in divisors(m):
        if q == 1:
            continue
        d, ph = m // q, int(totient(q))
        zq = [1 if j % q == 0 else 0 for j in range(m)]
        filas_u = [i for i in range(1, m) if gcd(i, m) == d]          # i = d*u, u unidad mod q
        assert len(filas_u) == ph
        s0 = [sum(V0[i][j] for i in filas_u) for j in range(m)]
        sm = [sum(Vm[i][j] for i in filas_u) for j in range(m)]
        if any(2 * s0[j] != m * ph * (1 - zq[j]) for j in range(m)): fallos.append((m, q, "I"))
        if any(2 * sm[j] != m * ph * (1 + zq[j]) for j in range(m)): fallos.append((m, q, "I-Vm"))
        if rk(Vm + [zq]) != rVm: fallos.append((m, q, "z_q fuera de fila(Vm)"))
    if rk(Vm + [uno]) != rVm: fallos.append((m, "1 fuera de fila(Vm)"))
    if rk(Vm + V0) != rVm: fallos.append((m, "fila(V0) no contenida"))
    if rk(V0 + [uno]) != rk(V0) + 1: fallos.append((m, "1 en fila(V0)"))
print("C1' m=1..60: fallos", fallos or "ninguno")
