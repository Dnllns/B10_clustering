"""P18 · Núcleo de cálculo: DFT del cuadrado védico con módulo m compuesto.

Objeto (como en P11, informes/definiciones-formales.md §13):
  V0[i][j] = (i·j mod m) ∈ {0..m−1}, índices en Z_m;
  F(a, c) = Σ_{i,j} V0[i][j]·ω^{a·i + c·j}, con ω = e^{−2πi/m} = ζ⁻¹ y ζ = e^{2πi/m}.
F(a, c) se guarda como vector entero de coeficientes de ζ^e (e mod m) y se compara de forma
EXACTA en Z[ζ_m] reduciendo módulo el ciclotómico Φ_m (python-flint).

Clase (g, t) de un par (a, c) (§14 de las definiciones formales):
  g = mcd(a, c, m) (con mcd(0, 0, m) = m), n0 = m/g y t = (a/g)·(c/g) mod n0 (t = 0 si n0 = 1).
  Hay σ(m) clases; el representante de (g, t) es (a, c) = (g mod m, g·t mod m).

Fórmula cerrada (teorema T1 de §14, pendiente de verificación), en términos de
  H_n(r) = Σ_{u ∈ U_n} η_n^{r·ū} / (η_n^u − 1),  η_n = e^{−2πi/n},  ū = u⁻¹ mod n:
  F(g, t) = m²·Σ_{n0 | n | m, n > 1} H_n(t·(n/n0)²)/n + [n0 = 1]·m²(m−1)/2.
Con 1/(η^u − 1) = (1/n)·Σ_{x<n} x·η^{u·x}, cada término es entero en la base ζ^e:
  (m/n)²·Σ_{u ∈ U_n} Σ_{x<n} x·ζ^{−(m/n)·(r·ū + u·x)}.

Funciones puras y deterministas; sin E/S.
"""

from __future__ import annotations

from functools import cache
from math import gcd

import numpy as np

Elem = tuple[int, ...]
Clase = tuple[int, int]


def divisores(m: int) -> list[int]:
    return [d for d in range(1, m + 1) if m % d == 0]


def sigma(m: int) -> int:
    return sum(divisores(m))


def unidades(n: int) -> list[int]:
    return [u for u in range(1, n) if gcd(u, n) == 1] if n > 1 else []


def clase(m: int, a: int, c: int) -> Clase:
    g = gcd(gcd(a % m, c % m), m)
    n0 = m // g
    t = ((a % m) // g) * ((c % m) // g) % n0 if n0 > 1 else 0
    return (g, t)


def clases(m: int) -> list[Clase]:
    return [(g, t) for g in divisores(m) for t in range(max(m // g, 1))]


def representante(m: int, g: int, t: int) -> tuple[int, int]:
    return (g % m, (g * t) % m)


@cache
def _rejilla(m: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    i, j = np.meshgrid(np.arange(m, dtype=np.int64), np.arange(m, dtype=np.int64), indexing="ij")
    return i, j, (i * j) % m


def f_bruto(m: int, a: int, c: int) -> np.ndarray:
    """Coeficientes enteros de ζ^e (e = 0..m−1) de F(a, c), sin reducir (vía a: suma directa)."""
    i, j, w = _rejilla(m)
    e = (-(a * i + c * j)) % m
    return np.bincount(e.ravel(), weights=w.ravel(), minlength=m).astype(np.int64)


def f_formula(m: int, g: int, t: int) -> np.ndarray:
    """Coeficientes enteros de ζ^e de F(g, t) por la fórmula cerrada T1 (vía b)."""
    n0 = m // g
    v = np.zeros(m, dtype=np.int64)
    if n0 == 1:
        v[0] += m * m * (m - 1) // 2
    for n in divisores(m):
        if n == 1 or n % n0:
            continue
        r = (t * (n // n0) ** 2) % n
        u = np.array(unidades(n), dtype=np.int64)
        ub = np.array([pow(int(x), -1, n) for x in u], dtype=np.int64)
        x = np.arange(n, dtype=np.int64)
        e = (-(m // n) * ((r * ub[:, None] + u[:, None] * x[None, :]) % n)) % m
        pesos = np.broadcast_to(x[None, :], e.shape)
        v += (m // n) ** 2 * np.bincount(e.ravel(), weights=pesos.ravel(), minlength=m).astype(
            np.int64
        )
    return v


@cache
def _ciclotomico(m: int):
    import flint

    return flint.fmpz_poly.cyclotomic(m)


def grado(m: int) -> int:
    return int(_ciclotomico(m).degree())


def reducir(m: int, v: np.ndarray) -> Elem:
    """Forma canónica en Z[ζ_m]: coeficientes de 1, ζ, …, ζ^{φ(m)−1} (longitud φ(m))."""
    import flint

    r = flint.fmpz_poly([int(x) for x in v]) % _ciclotomico(m)
    cs = [int(x) for x in r.coeffs()]
    return tuple(cs + [0] * (grado(m) - len(cs)))


def numerico(m: int, e: Elem) -> float:
    """Valor real de un elemento reducido (F es real: P11 (i))."""
    z = np.exp(2j * np.pi * np.arange(len(e)) / m)
    return float(np.real(np.dot(np.array(e, dtype=np.float64), z)))


def es_racional(e: Elem) -> bool:
    return not any(e[1:])


def es_cero(e: Elem) -> bool:
    return not any(e)


def valores_por_clase(m: int) -> dict[Clase, Elem]:
    """F en el representante de cada clase (vía a), reducido."""
    return {cl: reducir(m, f_bruto(m, *representante(m, *cl))) for cl in clases(m)}


def formula_coincide(m: int, vals: dict[Clase, Elem]) -> int:
    """Número de clases en que la vía b (fórmula) difiere de la vía a. Debe ser 0."""
    return sum(reducir(m, f_formula(m, *cl)) != e for cl, e in vals.items())


def constancia(m: int, vals: dict[Clase, Elem], pares: list[tuple[int, int]] | None) -> int:
    """Pares (a, c) cuyo F difiere del de su clase. pares=None recorre los m² pares."""
    lista = [(a, c) for a in range(m) for c in range(m)] if pares is None else pares
    return sum(reducir(m, f_bruto(m, a, c)) != vals[clase(m, a, c)] for a, c in lista)


def grupos(vals: dict[Clase, Elem]) -> dict[Elem, list[Clase]]:
    out: dict[Elem, list[Clase]] = {}
    for cl, e in vals.items():
        out.setdefault(e, []).append(cl)
    return out


def coincidencias(vals: dict[Clase, Elem]) -> list[tuple[Elem, list[Clase]]]:
    """Grupos de dos o más clases (g, t) distintas con el mismo valor exacto."""
    return [(e, cls) for e, cls in grupos(vals).items() if len(cls) > 1]


def orbitas_g(m: int) -> int:
    """Órbitas de G = ⟨(a, c) ↦ (u·a, u⁻¹·c), u ∈ U_m; (a, c) ↦ (c, a)⟩ en Z_m² (P11 (i))."""
    us = unidades(m) or [1]
    inv = {u: pow(u, -1, m) if m > 1 else 0 for u in us}
    visto: set[tuple[int, int]] = set()
    k = 0
    for a in range(m):
        for c in range(m):
            if (a, c) in visto:
                continue
            k += 1
            pila = [(a, c)]
            while pila:
                x = pila.pop()
                if x in visto:
                    continue
                visto.add(x)
                pila.extend(((u * x[0]) % m, (inv[u] * x[1]) % m) for u in us)
                pila.append((x[1], x[0]))
    return k
