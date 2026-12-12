"""Comprobación de las afirmaciones matemáticas de Rosas Soto y Castellano (2024).

Fuente: «Espiral de multiplicación de Tesla, secuencia de raíz digital Tesla-Zollner y su relación
con los números primos y compuestos», Rev. Bases de la Ciencia 9(2), 14–24,
DOI 10.33936/revbasdelaciencia.v9i2.6693. Ficha: fuentes/espiral-tesla-rosas-castellano-2024.md.
Es un aporte del usuario (2026-12-12): cada afirmación es una hipótesis hasta comprobarla.

Rd(n) es la raíz digital ITERADA (definición del artículo, §2.1), calculada sumando cifras de
forma literal, no con la fórmula, para que la comprobación no sea circular. Para n < 0 se usa
su convenio Rd(−n) = −Rd(n).

Afirmaciones comprobadas (todas en base 10; n ≤ N):
  A1  Teorema 3.1: Rd(n) = 9 si 9 | n, y n mod 9 en otro caso (n ≥ 1).
  A2  Corolario 3.1: Rd(n + 9) = Rd(n).
  A3  Teorema 3.2: si p ≥ 5 es primo, Rd(p) ∈ {1, 2, 4, 5, 7, 8}. Se dan también las frecuencias.
  A4  Lema 3.2 (ii) y (iii) con n, m ∈ N, y su extensión a Z con el convenio de signo (§4 la usa).
  A5  Secuencias de raíz digital en 6k + r (tablas de los casos r = 0..5).
  A6  FRNP = {6k ± 1}: contiene todos los primos ≥ 5 y es la rueda mod 6. Se compara con las
      ruedas mod 30 y mod 210 (método de referencia).
  A7  Corolario 3.2: Rd(n) = Rd(n − 1) + 1.
  A8  Corolario 3.3: Rd(n^k) = Rd(Rd(n)^k) para k ≥ 2.
  A9  Lemas 3.3 y 3.4: valores de Rd(n²) y Rd(n³) y su asignación por clases mod 9.
  A10 §4: x³ + y³ + z³ = 114 no tiene soluciones con una coordenada nula. Además se mira si la
      prueba mod 9 excluye las soluciones sin ceros.
  A11 Espiral de 12 posiciones: las posiciones 3, 6, 9 y 12 tienen Rd ∈ {3, 6, 9}.
      Generalización propia: en una espiral de anchura P en base b (m = b − 1), la columna i
      recorre el coset i + d·Z_m, con d = mcd(P, m) y periodo m/d (b = 3..16, P = 2..30).

Salida: datos/fuente_espiral_tesla_comprobacion.csv (afirmación, veredicto, casos, fallos, detalle).
Uso: .venv/bin/python -m scripts.fuente_espiral_tesla_comprobacion. No usa aleatoriedad.
"""

from __future__ import annotations

import csv
from math import gcd
from pathlib import Path

import numpy as np
from sympy import primerange

N = 10**6
N_PRIMOS = 10**7
RAIZ = Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "datos" / "fuente_espiral_tesla_comprobacion.csv"


def suma_cifras(n: int, b: int = 10) -> int:
    s = 0
    while n:
        n, d = divmod(n, b)
        s += d
    return s


def rd(n: int, b: int = 10) -> int:
    """Raíz digital iterada (literal). Rd(0) = 0 y Rd(−n) = −Rd(n) (convenio del artículo)."""
    if n < 0:
        return -rd(-n, b)
    while n >= b:
        n = suma_cifras(n, b)
    return n


def fila(afirm: str, veredicto: str, casos: int, fallos: int, detalle: str) -> dict[str, object]:
    return {
        "afirmacion": afirm,
        "veredicto": veredicto,
        "casos": casos,
        "fallos": fallos,
        "detalle": detalle,
    }


def main() -> None:
    R = [0] + [rd(n) for n in range(1, N + 10)]
    filas = []

    f = sum(R[n] != (9 if n % 9 == 0 else n % 9) for n in range(1, N + 1))
    filas.append(fila("A1 Teorema 3.1", "CIERTO" if f == 0 else "FALSO", N, f, "n = 1..N"))

    f = sum(R[n + 9] != R[n] for n in range(1, N + 1))
    filas.append(fila("A2 Corolario 3.1", "CIERTO" if f == 0 else "FALSO", N, f, ""))

    cuenta = dict.fromkeys(range(10), 0)
    for p in primerange(5, N_PRIMOS + 1):
        cuenta[rd(int(p))] += 1
    tot = sum(cuenta.values())
    fuera = sum(cuenta[r] for r in (0, 3, 6, 9))
    frec = " ".join(f"{r}:{cuenta[r] / tot:.5f}" for r in (1, 2, 4, 5, 7, 8))
    filas.append(
        fila(
            "A3 Teorema 3.2",
            "CIERTO" if fuera == 0 else "FALSO",
            tot,
            fuera,
            f"primos 5..{N_PRIMOS}; frecuencias {frec} (Dirichlet: 1/6 asintótico)",
        )
    )

    f2 = f3 = c = 0
    for n in range(1, 2001):
        for m in range(1, 201):
            c += 1
            f2 += R[n + m] != rd(R[n] + R[m])
            f3 += rd(n * m) != rd(R[n] * R[m])
    filas.append(
        fila("A4 Lema 3.2 (ii), (iii) en N", "CIERTO" if f2 == f3 == 0 else "FALSO", c, f2 + f3, "")
    )
    fz = cz = 0
    ejemplo = ""
    for n in range(-300, 301):
        for m in range(-300, 301):
            cz += 1
            if rd(n + m) != rd(rd(n) + rd(m)):
                fz += 1
                ejemplo = (
                    ejemplo
                    or f"n={n}, m={m}: Rd(n+m)={rd(n + m)}, Rd(Rd n + Rd m)={rd(rd(n) + rd(m))}"
                )
            # solo la igualdad literal falla; la congruencia mod 9 se cumple siempre
            assert (rd(n + m) - rd(rd(n) + rd(m))) % 9 == 0
    filas.append(
        fila(
            "A4b Lema 3.2 (ii) extendido a Z (usado en §4)",
            "FALSO (literal); cierto mod 9",
            cz,
            fz,
            ejemplo,
        )
    )

    # A5: el artículo da Rd(6p + r) para p = 0, 1, 2 (p = k mod 3)
    tabla = {0: (6, 3, 9), 1: (1, 7, 4), 2: (2, 8, 5), 3: (3, 9, 6), 4: (4, 1, 7), 5: (5, 2, 8)}
    malas = []
    for r, esperado in tabla.items():
        real = tuple(R[18 + 6 * p + r] for p in range(3))  # k = 3 + p ≡ p (mod 3), n ≥ 18
        if real != esperado:
            malas.append(f"r={r}: artículo {esperado}, real {real}")
        ciclo = [R[6 * k + r] for k in range(3, N // 6 - 3)]
        assert all(ciclo[i] == ciclo[i + 3] for i in range(len(ciclo) - 3))
    filas.append(
        fila(
            "A5 Secuencias en 6k + r (tablas por p = k mod 3)",
            "CIERTO (ciclos de periodo 3)" + ("; tabla r = 0 desplazada" if malas else ""),
            6,
            len(malas),
            "; ".join(malas),
        )
    )

    ps = np.array(list(primerange(5, N + 1)))
    en_frnp = bool(np.all((ps % 6 == 1) | (ps % 6 == 5)))
    dens = {w: sum(gcd(x, w) == 1 for x in range(w)) / w for w in (6, 18, 30, 210)}
    filas.append(
        fila(
            "A6 FRNP = {6k ± 1} contiene los primos ≥ 5",
            "CIERTO (es la rueda mod 6)" if en_frnp else "FALSO",
            len(ps),
            0 if en_frnp else 1,
            "fracción de candidatos: "
            + ", ".join(f"rueda {w}: {d:.4f}" for w, d in dens.items())
            + " (FRNP = rueda 6 = rueda 18)",
        )
    )

    fallos7 = [n for n in range(2, N + 1) if R[n] != R[n - 1] + 1]
    filas.append(
        fila(
            "A7 Corolario 3.2: Rd(n) = Rd(n−1) + 1",
            "FALSO",
            N - 1,
            len(fallos7),
            f"falla exactamente en n ≡ 1 (mod 9), n ≥ 10: {all(n % 9 == 1 for n in fallos7)}; "
            f"primer contraejemplo n = {fallos7[0]} (Rd(10) = 1, Rd(9) + 1 = 10). "
            "Forma correcta: Rd(n) = Rd(Rd(n−1) + 1)",
        )
    )

    f = sum(rd(n**k) != rd(R[n] ** k) for n in range(1, 3001) for k in range(2, 8))
    filas.append(fila("A8 Corolario 3.3", "CIERTO" if f == 0 else "FALSO", 3000 * 6, f, "k = 2..7"))

    def asig2(n: int) -> int:
        r = n % 9
        return {1: 1, 8: 1, 2: 4, 7: 4, 4: 7, 5: 7, 3: 9, 6: 9, 0: 9}[r]

    def asig3(n: int) -> int:
        return {1: 1, 4: 1, 7: 1, 2: 8, 5: 8, 8: 8, 3: 9, 6: 9, 0: 9}[n % 9]

    f = sum(rd(n * n) != asig2(n) or rd(n**3) != asig3(n) for n in range(1, 100_001))
    filas.append(
        fila("A9 Lemas 3.3 y 3.4", "CIERTO" if f == 0 else "FALSO", 100_000, f, "generaliza: H16")
    )

    cubos = {x**3 % 9 for x in range(9)}
    dos = {(a + b) % 9 for a in cubos for b in cubos}
    tres = {(a + b + c) % 9 for a in cubos for b in cubos for c in cubos}
    filas.append(
        fila(
            "A10 §4: x³+y³+z³ = 114",
            "CIERTO pero no decide el caso",
            1,
            0,
            f"Rd(114) = {rd(114)}; cubos mod 9 = {sorted(cubos)}; dos cubos mod 9 = {sorted(dos)} "
            f"(6 ∉: sin soluciones con un 0); tres cubos mod 9 = {sorted(tres)} (6 ∈: la prueba "
            "mod 9 NO excluye soluciones sin ceros; solo excluye n ≡ ±4 mod 9)",
        )
    )

    ok = all(R[12 * h + i] in (3, 6, 9) for h in range(N // 12 - 1) for i in (3, 6, 9, 12))
    gen_fallos = gen_casos = 0
    for b in range(3, 17):
        m = b - 1
        for P in range(2, 31):
            d = gcd(P, m)
            for i in range(P):
                vals = [(P * h + i) % m for h in range(1, 3 * m + 1)]
                gen_casos += 1
                coset = {(i + d * j) % m for j in range(m)}
                periodo = next(
                    t
                    for t in range(1, m + 1)
                    if all(vals[j] == vals[j + t] for j in range(len(vals) - t))
                )
                gen_fallos += set(vals) != coset or periodo != m // d
    filas.append(
        fila(
            "A11 Espiral de 12: posiciones 3, 6, 9, 12 con Rd ∈ {3, 6, 9}; generalización",
            "CIERTO" if ok and gen_fallos == 0 else "FALSO",
            gen_casos,
            gen_fallos,
            "columna i de anchura P: coset i + mcd(P, m)·Z_m, periodo m/mcd(P, m); "
            "b = 3..16, P = 2..30",
        )
    )

    with SALIDA.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)
    for x in filas:
        print(x)


if __name__ == "__main__":
    main()
