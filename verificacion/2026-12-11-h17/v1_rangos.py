"""Verificación independiente de C0/C1 (H17) y C1' (rangos), m <= 60 (sin datos reservados)."""
import cypari2
from sympy import divisor_count, Matrix
from sympy.polys.matrices import DomainMatrix
from sympy import QQ

pari = cypari2.Pari()
pari.allocatemem(2 * 10**9)

def mat_pari(rows):
    return pari.matrix(len(rows), len(rows[0]), [x for r in rows for x in r])

def rank_pari(rows):
    return int(pari.matrank(mat_pari(rows)))

def rank_sympy(rows):
    return DomainMatrix([[QQ(x) for x in r] for r in rows], (len(rows), len(rows[0])), QQ).rank()

dominio_c1 = [m for m in range(4, 61) if m not in (9, 11)]
fallos = []
tabla = {}
for m in range(1, 61):
    V0 = [[(i * j) % m for j in range(m)] for i in range(m)]
    Vm = [[(m if (i * j) % m == 0 else (i * j) % m) for j in range(m)] for i in range(m)]
    r0, rm = rank_pari(V0), rank_pari(Vm)
    r0s, rms = rank_sympy(V0), rank_sympy(Vm)
    d = int(divisor_count(m))
    c1 = (m - 1) // 2 + d
    c0 = c1 - 1
    r0u = rank_pari(V0 + [[1] * m])
    rmv = rank_pari(Vm + V0)
    tabla[m] = (r0, rm)
    ok = (r0 == r0s == c0) and (rm == rms == c1) and r0u == r0 + 1 and rmv == rm
    if not ok:
        fallos.append((m, r0, r0s, c0, rm, rms, c1, r0u, rmv))
print("m=1..60: fallos", fallos or "ninguno")
print("dominio C1 (55 m):", len(dominio_c1), "todos ok:", all(m not in [f[0] for f in fallos] for m in dominio_c1))
print("muestra:", {m: tabla[m] for m in (1, 2, 3, 4, 9, 11, 12, 30, 60)})

# Generalización V_g = V0 + g Z, g en un conjunto de valores (incluido m/2)
from fractions import Fraction
fallos_g, excep_m2 = [], []
for m in range(1, 61):
    V0 = [[(i * j) % m for j in range(m)] for i in range(m)]
    Z = [[1 if (i * j) % m == 0 else 0 for j in range(m)] for i in range(m)]
    r0 = tabla[m][0]
    gs = [1, 2, 3, m - 1, m + 1, -1, -m, 2 * m, 7]
    gs = [g for g in gs if g != 0 and 2 * g != m]
    for g in gs:
        Vg = [[V0[i][j] + g * Z[i][j] for j in range(m)] for i in range(m)]
        if rank_pari(Vg) != r0 + 1:
            fallos_g.append((m, g))
    # g = m/2 (racional si m impar): ¿cae el rango?
    num, den = m, 2
    Vh = [[den * V0[i][j] + num * Z[i][j] for j in range(m)] for i in range(m)]  # 2*V_{m/2}
    rh = rank_pari(Vh)
    excep_m2.append((m, r0, rh, rh - r0))
print("V_g, g no en {0, m/2}: fallos", fallos_g or "ninguno")
caidas = [(m, r0, rh) for (m, r0, rh, dlt) in excep_m2 if dlt != 1]
print("g = m/2: m con rango != rango(V0)+1:", caidas)
print("g = m/2: distribución de rango(V_{m/2}) - rango(V0):",
      {dlt: sum(1 for e in excep_m2 if e[3] == dlt) for dlt in sorted({e[3] for e in excep_m2})})
