"""V4 (verificador H23): T1 de forma EXACTA en Q(zeta_m) con PARI, usando la definición de H_n
(cocientes 1/(eta^u - 1) invertidos en el cuerpo), frente a la suma por filas. Sin aleatoriedad."""
import sys
from math import gcd
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import F_pari, ciclo, divs, pari, todas_las_clases


def main(ms):
    for m in ms:
        P = ciclo(m)
        x = pari.Mod(pari("x"), P)
        z = lambda e: x ** (e % m)  # zeta^e, zeta = e^{2 pi i/m}
        inv = {}

        def H(n, r):
            s = pari.Mod(0, P)
            k = m // n  # eta_n = zeta^{-k}
            for u in range(1, n):
                if gcd(u, n) == 1:
                    if (n, u) not in inv:
                        inv[(n, u)] = 1 / (z(-k * u) - 1)
                    s += z(-k * r * pow(u, -1, n)) * inv[(n, u)]
            return s

        fallos = 0
        for (g, t) in todas_las_clases(m):
            n0 = m // g
            val = pari.Mod(0, P)
            for n in divs(m):
                if n > 1 and n % n0 == 0:
                    val += pari(m * m) * H(n, (t * (n // n0) ** 2) % n) / n
            if g == m:
                val += m * m * (m - 1) // 2
            fallos += str(pari.lift(val)) != F_pari(m, g % m, (g * t) % m)
        print(f"T1 exacto (PARI, H_n por definición) m={m}: clases {len(todas_las_clases(m))}, discrepancias {fallos}", flush=True)


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]])
