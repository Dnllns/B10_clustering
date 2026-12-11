"""P16 · Raíz digital de potencias perfectas (beejank) y su utilidad como filtro.

Origen: aporte del usuario («el sueño» 2): los cuadrados solo dan raíz digital 1, 4, 7 o 9, y los
cubos 1, 8 o 9.

Demostración por restos (regla 4): RB⁺_b(n^k) solo depende de n mod m (m = b−1), así que el
conjunto de raíces digitales posibles de las k-ésimas potencias es exactamente
{x^k mod m : x ∈ Z/m}, escribiendo 0 como m (n > 0). Recorrerlo entero es una demostración.

Utilidad (regla 9): un número cuya raíz digital no esté en el conjunto no es una k-ésima potencia.
Fracción de enteros que el filtro rechaza = 1 − |{x^k mod q}|/q, con q el módulo del filtro.
Referencias: GMP (mpz_perfect_square_p) usa los cuadrados mod 256 y residuos mod 2^24−1 o
2^48−1, que es la «raíz digital» en base 2^24 o 2^48 (pendiente de confirmar en la fuente).

Uso: .venv/bin/python -m scripts.p16_filtro_potencias
"""

from __future__ import annotations

import csv
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parent.parent


def raices_posibles(b: int, k: int) -> list[int]:
    m = b - 1
    return sorted({(pow(x, k, m) or m) for x in range(m)})


def fraccion_residuos(q: int, k: int) -> float:
    x = np.arange(q, dtype=np.int64)
    r = x.copy()
    for _ in range(k - 1):
        r = (r * x) % q
    return len(np.unique(r)) / q


def main() -> None:
    print("Base 10: cuadrados ->", raices_posibles(10, 2), "| cubos ->", raices_posibles(10, 3))
    ciclo = [((n**3 - 1) % 9) + 1 for n in range(1, 13)]
    print("dr(n³), n = 1..12:", ciclo)
    print("Ejemplo beejank: 346² =", 346**2, "| dr(346)² ≡", (4 * 4 - 1) % 9 + 1)
    filas = []
    for b in range(3, 37):
        for k in (2, 3):
            pos = raices_posibles(b, k)
            filas.append({"b": b, "k": k, "posibles": pos, "rechaza": 1 - len(pos) / (b - 1)})
    with (RAIZ / "datos" / "p16_filtro_potencias.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)
    print("\nFiltro de cuadrados (fracción de enteros rechazada):")
    filtros = []
    for nombre, q in [("mod 9 (raíz digital, base 10)", 9), ("mod 11", 11), ("mod 63", 63),
                      ("mod 64", 64), ("mod 256 (GMP, paso 1)", 256),
                      ("mod 2^24−1 completo, con 241 (raíz digital en base 2^24)", 2**24 - 1),
                      ("mod 9·5·7·13·17 (GMP 32 bits, sin 241)", 9 * 5 * 7 * 13 * 17)]:  # fmt: skip
        r = 1 - fraccion_residuos(q, 2)
        filtros.append({"filtro": nombre, "modulo": q, "rechaza": round(r, 6)})
        print(f"  {nombre:58s} {r:.4f}")
    a256 = fraccion_residuos(256, 2)
    for nombre, q in [("mod 256 y luego mod 2^24−1 completo", 2**24 - 1),
                      ("mod 256 y luego 9·5·7·13·17 (GMP 32 bits)", 9 * 5 * 7 * 13 * 17),
                      ("mod 256 y luego 9·5·7·13·17·97 (GMP 64 bits)",
                       9 * 5 * 7 * 13 * 17 * 97)]:  # fmt: skip
        r = (1 - a256) + a256 * (1 - fraccion_residuos(q, 2))
        filtros.append({"filtro": nombre, "modulo": q, "rechaza": round(r, 6)})
        print(f"  {nombre:58s} {r:.4f}")
    salida = RAIZ / "datos" / "p16_filtro_potencias_fracciones.csv"
    with salida.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(filtros[0]))
        w.writeheader()
        w.writerows(filtros)


if __name__ == "__main__":
    main()
