"""P11 · EXPLORACIÓN (no confirmatoria): huella espectral del cuadrado védico sobre el toro.

Solo se usan las bases b = 10 y 12 (m = 9 y m = 11). Las demás bases quedan reservadas para la
confirmación y este script NO las toca (``BASES = (10, 12)`` está fijado y se comprueba).

Formulación
-----------
m = b − 1, toro Z_m × Z_m con índices 0..m−1, ω = exp(−2πi/m), ζ = exp(2πi/m) (ω = ζ⁻¹).
R = RB⁺: R(0) = 0 y R(n) = 1 + (n − 1) mod m para n ≥ 1.

Objetos (todos son funciones g(Q(i, j) mod m) con g: Z_m → Z):

* ``Vm`` (objeto principal, convención del proyecto sobre el toro): el cuadrado védico del motor
  (P7, ``M[i][j] = R(P(b·i + j))``) restringido al bloque 1..m × 1..m, que solo contiene enteros
  positivos, y reindexado con m ↦ 0. Entonces Vm[i][j] = R(i·j) con el 0 escrito como m:
  g_m(x) = x para x ∈ 1..m−1 y g_m(0) = m.
* ``V0`` = C_m de Shi (2026): V0[i][j] = (i·j mod m) ∈ 0..m−1, g_0(x) = x, g_0(0) = 0.
  Vm = V0 + m·Z con Z[i][j] = [i·j ≡ 0 (mod m)].
* ``Vlit``: R(i·j) literal con índices 0..m−1 (fila y columna 0 valen 0; los múltiplos positivos
  de m valen m). Para m primo Vlit = V0; para m = 9 difiere en las celdas {3,6}².
  No es función de i·j mod m: solo se usa como referencia.
* ``E_k`` (k = 1, 2, 3): bloque 1..m × 1..m de la matriz del motor ``R(exp_k(b·i + j))``,
  reindexado m ↦ 0. Como R(exp_k(n)) ≡ S_k(n) (mod m) y n ≥ b + 1 > 0 en el bloque,
  E_k[i][j] = R(i^k + j^k) con el 0 escrito como m. Es la misma elección de bloque que para Vm,
  sin la celda n = 0, y es una función bien definida sobre el toro (las cifras i y m son el mismo
  resto). Se comprueba celda a celda contra el motor.
* Modelo nulo: permutaciones aleatorias de las entradas de Vm (misma distribución de valores),
  semilla fija ``SEMILLA``.

Preguntas:
1. DFT 2D F(a,c) = Σ X[i][j] ω^(a·i + c·j), calculada EXACTAMENTE en Z[ζ_m] (polinomios
   enteros reducidos módulo el ciclotómico Φ_m). Soporte, valores (polinomio mínimo), forma cerrada:
   - fórmula general (todo m): F(a,c) = Σ_s G(s) Σ_{i: s·i ≡ c} ω^(a·i), G(s) = Σ_x g(x) ω^(s·x);
   - m = p primo: F(a,c) = −g(0) + Σ_{x≠0} g(x)·Kl(a·c·x) si a·c ≠ 0, con la suma de
     Kloosterman Kl(n) = Σ_{u≠0} ω^(u + n/u); F(a,0) = F(0,c) = p·g(0) − Σ_x g(x) si (a,c) ≠ 0;
     F(0,0) = (p−1)·Σ_x g(x) + p·g(0).
2. Autovalores de X (simétrica real) y bloques por caracteres de Dirichlet de U_m: si
   (T_u f)(i) = f(u·i), entonces V·T_u = T_{u⁻¹}·V, así que V lleva W_χ a W_χ̄.
3. Energía isotípica bajo D4 (toroidal, centro 0: r(i,j) = (j, −i), s(i,j) = (j,i); y visual,
   centro de la imagen del bloque 1..m) y defecto de invariancia bajo el grupo multiplicativo
   G = {(i,j) ↦ (u·i, u⁻¹·j)} ⋊ ⟨swap⟩. Energías exactas con fracciones.
4. Comparación con E_k y con el nulo (esperanza exacta + simulación con semilla).

Salidas: ``datos/p11_exploracion_espectral_dft.csv``,
``datos/p11_exploracion_espectral_energia.csv`` y figuras ``informes/figuras/p11_*.png``.
Uso: ``.venv/bin/python -m scripts.p11_exploracion_espectral``
"""

from __future__ import annotations

import csv
import math
from fractions import Fraction
from functools import partial
from math import gcd
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import sympy as sp  # noqa: E402

from scripts.simetrias import exp_k, matriz, producto, rb_suma  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
DATOS = RAIZ / "datos"
FIG = RAIZ / "informes" / "figuras"
BASES = (10, 12)  # EXPLORACIÓN: solo estas bases. No ampliar (reservadas para la confirmación).
SEMILLA = 20261210
N_SIM = 2000
TOL = 1e-9  # comparaciones numéricas de autovalores (matrices 9×9 y 11×11, cond. moderado)

Elem = tuple[int, ...]  # elemento de Z[ζ_m] en la base 1, ζ, …, ζ^(φ−1)


# ---------------------------------------------------------------------------
# Construcción
# ---------------------------------------------------------------------------


def R(x: int, m: int) -> int:
    return 0 if x == 0 else 1 + (x - 1) % m


def bloque_toro(M: np.ndarray, m: int) -> np.ndarray:
    """Bloque 1..m × 1..m de una matriz b×b del motor, reindexado m ↦ 0."""
    B = M[1 : m + 1, 1 : m + 1]
    idx = np.arange(1, m + 1) % m
    T = np.zeros((m, m), dtype=np.int64)
    T[np.ix_(idx, idx)] = B
    return T


def construir(b: int) -> dict[str, np.ndarray]:
    assert b in BASES, "base no permitida en la exploración"
    m = b - 1
    i = np.arange(m)[:, None]
    j = np.arange(m)[None, :]
    rb = partial(rb_suma, b=b)
    Vm = bloque_toro(matriz(partial(producto, b=b), rb, 0, b, b), m)
    V0 = (i * j) % m
    Vlit = np.vectorize(lambda x: R(int(x), m))(i * j)
    # Comprobaciones contra las fórmulas
    assert np.array_equal(Vm, np.where(V0 == 0, m, V0))
    out = {"Vm": Vm, "V0": V0, "Vlit": Vlit}
    for k in (1, 2, 3):
        Ek = bloque_toro(matriz(partial(exp_k, k=k, b=b), rb, 0, b, b), m)
        formula = (i**k + j**k) % m
        assert np.array_equal(Ek, np.where(formula == 0, m, formula)), f"E_{k} b={b}"
        out[f"E{k}"] = Ek
    return out


# ---------------------------------------------------------------------------
# Aritmética exacta en Z[ζ_m]
# ---------------------------------------------------------------------------


class Ciclotomico:
    def __init__(self, m: int) -> None:
        self.m = m
        x = sp.Symbol("x")
        self.phi_poly = [
            int(c) for c in reversed(sp.Poly(sp.cyclotomic_poly(m, x), x).all_coeffs())
        ]
        self.grado = len(self.phi_poly) - 1  # φ(m)

    def reducir(self, v: list[int]) -> Elem:
        """v: coeficientes de ζ^0..ζ^(m−1) (exponentes ya reducidos mod m)."""
        v = list(v)
        g = self.grado
        for d in range(len(v) - 1, g - 1, -1):
            c = v[d]
            if c:
                for t, pc in enumerate(self.phi_poly):
                    v[d - g + t] -= c * pc
        assert all(c == 0 for c in v[g:])
        return tuple(v[:g])

    def conj_bruto(self, v: list[int]) -> list[int]:
        m = self.m
        w = [0] * m
        for e, c in enumerate(v):
            w[(-e) % m] += c
        return w

    def numerico(self, e: Elem) -> complex:
        z = np.exp(2j * np.pi / self.m)
        return complex(sum(c * z**k for k, c in enumerate(e)))

    def polinomio_minimo(self, e: Elem) -> sp.Expr:
        """Factor irreducible del polinomio característico de la multiplicación por e."""
        m, g = self.m, self.grado
        bruto = list(e) + [0] * (m - g)
        cols = []
        for k in range(g):
            sh = [0] * m
            for t, c in enumerate(bruto):
                sh[(t + k) % m] += c
            cols.append(list(self.reducir(sh)))
        A = sp.Matrix(cols).T
        y = sp.Symbol("y")
        cp = A.charpoly(y).as_expr()
        factores = sp.factor_list(cp, y)[1]
        assert len(factores) == 1, f"charpoly no es potencia de un irreducible: {factores}"
        return sp.expand(factores[0][0])


def dft_exacta(X: np.ndarray, Q: Ciclotomico) -> tuple[dict[tuple[int, int], Elem], bool]:
    """F(a,c) = Σ X[i][j] ω^(ai+cj) con ω = ζ⁻¹. Devuelve también si F es real (exacto)."""
    m = Q.m
    F: dict[tuple[int, int], Elem] = {}
    real = True
    for a in range(m):
        for c in range(m):
            v = [0] * m
            for i in range(m):
                for j in range(m):
                    v[(-(a * i + c * j)) % m] += int(X[i, j])
            F[(a, c)] = Q.reducir(v)
            if Q.reducir(Q.conj_bruto(v)) != F[(a, c)]:
                real = False
    return F, real


def suma_bruta(terminos: list[tuple[int, int]], m: int) -> list[int]:
    """Σ coef · ζ^e a partir de pares (coef, e)."""
    v = [0] * m
    for c, e in terminos:
        v[e % m] += c
    return v


def formula_general(g: list[int], Q: Ciclotomico) -> dict[tuple[int, int], Elem]:
    """F(a,c) = Σ_s G(s) Σ_{i: s i ≡ c} ω^(a i), con G(s) = Σ_x g(x) ω^(s x) (todo m)."""
    m = Q.m
    out = {}
    for a in range(m):
        for c in range(m):
            v = [0] * m
            for s in range(m):
                for i in range(m):
                    if (s * i - c) % m == 0:
                        for x in range(m):
                            v[(-(s * x + a * i)) % m] += g[x]
            out[(a, c)] = Q.reducir(v)
    return out


def formula_kloosterman(g: list[int], Q: Ciclotomico) -> dict[tuple[int, int], Elem]:
    """Solo m = p primo. Ver la docstring."""
    p = Q.m
    assert sp.isprime(p)
    inv = {u: pow(u, -1, p) for u in range(1, p)}
    out = {}
    for a in range(p):
        for c in range(p):
            t = a * c % p
            if a == 0 and c == 0:
                # F(0,0) = Σ V = (p−1)·Σ_x g(x) + p·g(0)
                out[(a, c)] = Q.reducir([(p - 1) * sum(g) + p * g[0]] + [0] * (p - 1))
                continue
            if t == 0:
                out[(a, c)] = Q.reducir([p * g[0] - sum(g)] + [0] * (p - 1))
                continue
            terminos = [(-g[0], 0)]
            for x in range(1, p):
                n = t * x % p
                for u in range(1, p):
                    terminos.append((g[x], -(u + n * inv[u])))
            out[(a, c)] = Q.reducir(suma_bruta(terminos, p))
    return out


# ---------------------------------------------------------------------------
# Caracteres de Dirichlet (U_m cíclico para m = 9, 11; generador 2)
# ---------------------------------------------------------------------------


def caracteres(m: int) -> tuple[list[int], int, list[np.ndarray]]:
    U = [u for u in range(1, m) if gcd(u, m) == 1]
    ph = len(U)
    gen = 2
    log = {pow(gen, e, m): e for e in range(ph)}
    assert len(log) == ph, "2 no es raíz primitiva"
    chis = []
    for k in range(ph):
        chi = np.zeros(m, dtype=complex)
        for u in U:
            chi[u] = np.exp(2j * np.pi * k * log[u] / ph)
        chis.append(chi)
    return U, ph, chis


def descomposicion_caracteres(X: np.ndarray, m: int) -> list[dict[str, object]]:
    """Base ortonormal de cada W_χ (órbitas O_d = {x: gcd(x,m) = d}) y espectro por bloque."""
    U, ph, chis = caracteres(m)
    divisores = [d for d in range(1, m + 1) if m % d == 0]
    base: dict[int, list[np.ndarray]] = {}
    for k, chi in enumerate(chis):
        vecs = []
        for d in divisores:
            orb = [x for x in range(m) if gcd(x, m) % m == d % m] if d < m else [0]
            f = np.zeros(m, dtype=complex)
            ok = True
            for x in orb:
                # valor f(x) = χ(w) con w ∈ U tal que x = w·d (mod m); debe ser coherente
                ws = [w for w in U if (w * (d % m)) % m == x]
                vals = {complex(np.round(chi[w], 12)) for w in ws}
                if len(vals) != 1:
                    ok = False
                    break
                f[x] = chi[ws[0]]
            if ok and np.linalg.norm(f) > 0:
                vecs.append(f / np.linalg.norm(f))
        base[k] = vecs
    total = sum(len(v) for v in base.values())
    assert total == m, (m, total)
    salida = []
    hechos = set()
    for k in range(ph):
        kc = (-k) % ph
        if k in hechos:
            continue
        B = np.array(base[k] + (base[kc] if kc != k else [])).T  # columnas
        Xb = B.conj().T @ X @ B
        # comprobación de V·W_χ ⊂ W_χ̄ (residuo fuera del bloque)
        P = B @ B.conj().T
        resid = np.linalg.norm(X @ B - P @ (X @ B))
        ev = np.sort(np.linalg.eigvalsh((Xb + Xb.conj().T) / 2))
        chi = chis[k]
        paridad = "par" if abs(chi[m - 1] - 1) < 1e-9 else "impar"
        orden = ph // math.gcd(k, ph)
        salida.append(
            {
                "k": k,
                "k_conj": kc,
                "orden": orden,
                "paridad": paridad,
                "dim": B.shape[1],
                "residuo_bloque": float(resid),
                "autovalores": ev,
            }
        )
        hechos |= {k, kc}
    return salida


# ---------------------------------------------------------------------------
# Grupos y energía isotípica (exacta)
# ---------------------------------------------------------------------------


def d4_toroidal(m: int) -> dict[str, tuple[str, list[tuple[int, int]]]]:
    """Elementos de D4 como mapas (i,j) ↦ imagen, con su clase de conjugación."""

    def r(p: tuple[int, int]) -> tuple[int, int]:
        return (p[1], (-p[0]) % m)

    def s(p: tuple[int, int]) -> tuple[int, int]:
        return (p[1], p[0])

    pts = [(i, j) for i in range(m) for j in range(m)]
    elems: dict[str, tuple[str, list[tuple[int, int]]]] = {}
    actual = pts
    for e in range(4):
        elems[f"r{e}"] = ("e" if e == 0 else "r2" if e == 2 else "r", list(actual))
        refl = [s(q) for q in actual]
        # r^e ∘ s: s = transpuesta (clase "diag"), r^2 s = antitranspuesta (diag)
        elems[f"r{e}s"] = ("diag" if e % 2 == 0 else "eje", refl)
        actual = [r(q) for q in actual]
    return elems


def d4_visual(m: int) -> dict[str, tuple[str, list[tuple[int, int]]]]:
    """D4 de la imagen del bloque 1..m (índice visual p = i−1 si i ≥ 1, p = m−1 si i = 0)."""
    N = m

    def a_vis(i: int) -> int:
        return (i - 1) % m

    def de_vis(p: int) -> int:
        return (p + 1) % m

    mapas = {
        "r0": ("e", lambda p, q: (p, q)),
        "r1": ("r", lambda p, q: (q, N - 1 - p)),
        "r2": ("r2", lambda p, q: (N - 1 - p, N - 1 - q)),
        "r3": ("r", lambda p, q: (N - 1 - q, p)),
        "r0s": ("diag", lambda p, q: (q, p)),
        "r2s": ("diag", lambda p, q: (N - 1 - q, N - 1 - p)),
        "r1s": ("eje", lambda p, q: (p, N - 1 - q)),
        "r3s": ("eje", lambda p, q: (N - 1 - p, q)),
    }
    out = {}
    for nombre, (clase, f) in mapas.items():
        img = []
        for i in range(m):
            for j in range(m):
                pp, qq = f(a_vis(i), a_vis(j))
                img.append((de_vis(pp), de_vis(qq)))
        out[nombre] = (clase, img)
    return out


TABLA_D4 = {  # carácter por clase: e, r2, r, diag, eje
    "A1": (1, 1, 1, 1, 1),
    "A2": (1, 1, 1, -1, -1),
    "B_diag": (1, 1, -1, 1, -1),  # simétrica bajo las diagonales, antisimétrica bajo r
    "B_eje": (1, 1, -1, -1, 1),
    "E": (2, -2, 0, 0, 0),
}
CLASES = ("e", "r2", "r", "diag", "eje")


def energia_isotipica(X: np.ndarray, elems: dict) -> dict[str, Fraction]:
    m = X.shape[0]
    pts = [(i, j) for i in range(m) for j in range(m)]
    total = Fraction(int((X.astype(object) ** 2).sum()))
    out = {}
    for rho, chi in TABLA_D4.items():
        d = chi[0]
        acum = np.zeros((m, m), dtype=object)
        for _nombre, (clase, img) in elems.items():
            coef = chi[CLASES.index(clase)]
            if coef == 0:
                continue
            # (g·X)(g(p)) = X(p)
            gX = np.zeros((m, m), dtype=object)
            for p, q in zip(pts, img, strict=True):
                gX[q] = int(X[p])
            acum = acum + coef * gX
        # P_ρ X = (d/8)·acum
        e = Fraction(sum(int(v) ** 2 for v in acum.ravel()) * d * d, 64)
        out[rho] = e / total
    assert sum(out.values()) == 1, out
    return out


def traza_proyector(elems: dict, m: int) -> dict[str, Fraction]:
    pts = [(i, j) for i in range(m) for j in range(m)]
    out = {}
    for rho, chi in TABLA_D4.items():
        t = Fraction(0)
        for _n, (clase, img) in elems.items():
            fijos = sum(1 for p, q in zip(pts, img, strict=True) if p == q)
            t += chi[CLASES.index(clase)] * fijos
        out[rho] = t * chi[0] / 8
    return out


def esperanza_nulo(X: np.ndarray, elems: dict) -> dict[str, Fraction]:
    """E‖P_ρ X_π‖² / E‖X_π‖² para X_π = permutación uniforme de las entradas (exacta)."""
    m = X.shape[0]
    N = m * m
    vals = [int(v) for v in X.ravel()]
    mu = Fraction(sum(vals), N)
    s2 = Fraction(sum(v * v for v in vals), N) - mu * mu  # varianza poblacional
    tr = traza_proyector(elems, m)
    tot = N * (mu * mu + s2)
    out = {}
    for rho in TABLA_D4:
        if rho == "A1":
            e = mu * mu * N + s2 * Fraction(N, N - 1) * (tr[rho] - 1)
        else:
            e = s2 * Fraction(N, N - 1) * tr[rho]
        out[rho] = e / tot
    assert sum(out.values()) == 1
    return out


def defecto_multiplicativo(X: np.ndarray) -> float:
    """δ_G = ‖X − Π_G X‖² / ‖X − media‖², G = {(ui, u⁻¹j)} ⋊ swap."""
    m = X.shape[0]
    U = [u for u in range(1, m) if gcd(u, m) == 1]
    Xf = X.astype(float)
    acum = np.zeros_like(Xf)
    for u in U:
        ui = pow(u, -1, m)
        idx_i = (np.arange(m) * u) % m
        idx_j = (np.arange(m) * ui) % m
        Y = Xf[np.ix_(idx_i, idx_j)]
        acum += Y + Y.T
    P = acum / (2 * len(U))
    return float(((Xf - P) ** 2).sum() / ((Xf - Xf.mean()) ** 2).sum())


# ---------------------------------------------------------------------------
# Principal
# ---------------------------------------------------------------------------


def clasificar_dft(F: dict, Q: Ciclotomico) -> list[dict[str, object]]:
    m = Q.m
    grupos: dict[Elem, list[tuple[int, int]]] = {}
    for ac, v in F.items():
        grupos.setdefault(v, []).append(ac)
    filas = []
    for v, celdas in sorted(grupos.items(), key=lambda kv: -abs(Q.numerico(kv[0]).real)):
        val = Q.numerico(v)
        filas.append(
            {
                "valor": val.real,
                "imag": val.imag,
                "n_celdas": len(celdas),
                "productos_ac": sorted({a * c % m for a, c in celdas}),
                "gcds": sorted({tuple(sorted((gcd(a, m), gcd(c, m)))) for a, c in celdas}),
                "celdas": celdas,
                "elem": v,
            }
        )
    return filas


def orbitas_G(m: int) -> list[list[tuple[int, int]]]:
    """Órbitas de G = {(a,c) ↦ (ua, u⁻¹c)} ⋊ swap sobre Z_m²."""
    U = [u for u in range(1, m) if gcd(u, m) == 1]
    vistos: set[tuple[int, int]] = set()
    out = []
    for a in range(m):
        for c in range(m):
            if (a, c) in vistos:
                continue
            orb = {((u * a) % m, (pow(u, -1, m) * c) % m) for u in U}
            orb |= {(y, x) for x, y in orb}
            vistos |= orb
            out.append(sorted(orb))
    return out


def teoria_dft(F: dict, Q: Ciclotomico, nombre: str) -> None:
    """Comprobaciones de las proposiciones de la DFT (ver el informe de exploración)."""
    m = Q.m
    orbs = orbitas_G(m)
    vals = [F[o[0]] for o in orbs]
    nulas = [o[0] for o, v in zip(orbs, vals, strict=True) if not any(v)]
    print(
        f"  órbitas de G: {len(orbs)}; valores distintos: {len(set(vals))}; "
        f"órbitas con F = 0: {nulas}"
    )
    if not sp.isprime(m):
        return
    p = m
    t_val = {t: Q.numerico(F[(1, t)]).real for t in range(1, p)}
    s1 = sum(t_val.values())
    s2 = sum(v * v for v in t_val.values())
    if nombre == "V0":
        print(
            f"  Σ_t F(t) = {s1:.9f} (teoría p(p−1)/2 = {p * (p - 1) / 2}); "
            f"Σ_t F(t)² = {s2:.6f} "
            f"(teoría p²(p−1)(p²−2p+3)/12 = {p * p * (p - 1) * (p * p - 2 * p + 3) / 12})"
        )
    # Galois: σ_u(F(t)) = F(u²t), con σ_u: ζ ↦ ζ^u
    ok_gal = True
    for t in range(1, p):
        bruto = list(F[(1, t)]) + [0] * (p - Q.grado)
        for u in range(2, p):
            img = [0] * p
            for e, c in enumerate(bruto):
                img[(e * u) % p] += c
            if Q.reducir(img) != F[(1, (u * u * t) % p)]:
                ok_gal = False
    print(f"  Galois σ_u(F(t)) = F(u²·t) (exacto): {ok_gal}")


def teoria_espectro(objs: dict[str, np.ndarray], m: int) -> None:
    """Predicciones cerradas para m primo y fracciones D4 en forma cerrada (todo m)."""
    N = m * m
    prod = (np.arange(m)[:, None] * np.arange(m)[None, :]) % m
    n0 = int((prod == 0).sum())
    pillai = sum(d * sp.totient(m // d) for d in sp.divisors(m))
    print(f"\n[teoría] n_0 = #{{ij ≡ 0}} = {n0}; función de Pillai Σ_(d|m) d·φ(m/d) = {pillai}")
    e0 = Fraction(int((objs["V0"].astype(object) ** 2).sum()))
    em = Fraction(int((objs["Vm"].astype(object) ** 2).sum()))
    print(
        f"  D4 toroidal, A1 cerrada: V0 = m²(N−n0)/4/‖V0‖² = {Fraction(m * m * (N - n0), 4) / e0}; "
        f"Vm = m²(N+3n0)/4/‖Vm‖² = {Fraction(m * m * (N + 3 * n0), 4) / em}"
    )
    if sp.isprime(m):
        p = m
        print(
            f"  primo: A1(V0) = 3p/(2(2p−1)) = {Fraction(3 * p, 2 * (2 * p - 1))}; "
            f"A1(Vm) = 3p(p²+6p−3)/(2(2p−1)(p²+4p+1)) = "
            f"{Fraction(3 * p * (p * p + 6 * p - 3), 2 * (2 * p - 1) * (p * p + 4 * p + 1))}"
        )
        x = sp.Symbol("x")
        print(
            "  bloque principal de Vm: x² − p(p+1)/2·x − p²(p−1)/2 = "
            f"{sp.factor(x**2 - p * (p + 1) // 2 * x - p * p * (p - 1) // 2)}"
        )
        h = (
            sp.Integer(-sum(y * sp.jacobi_symbol(y, p) for y in range(1, p))) / p
            if p % 4 == 3
            else None
        )
        print(
            f"  h(−p) = −(1/p)Σ y·(y/p) = {h} (p ≡ 3 mod 4); "
            f"autovalor predicho −p·h(−p) = {-p * h if h else None}"
        )
        ev = np.linalg.eigvalsh(objs["V0"].astype(float))
        impares = [abs(v) for v in ev if abs(v) > 1e-9 and abs(v - p * (p - 1) / 2) > 1e-9]
        print(
            f"  Π |autovalores impares| = {np.prod(impares):.6f}; "
            "(2p)^((p−3)/2)·h⁻_p con h⁻_11 = 1: "
            f"{(2 * p) ** ((p - 3) // 2)}"
        )


def main() -> None:
    DATOS.mkdir(exist_ok=True)
    FIG.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(SEMILLA)
    filas_dft: list[dict[str, object]] = []
    filas_en: list[dict[str, object]] = []
    figs: dict[int, dict[str, np.ndarray]] = {}
    for b in BASES:
        m = b - 1
        print(f"\n{'=' * 78}\nb = {b}, m = {m} ({'primo' if sp.isprime(m) else 'compuesto'})")
        objs = construir(b)
        Q = Ciclotomico(m)
        perm = rng.permutation(objs["Vm"].ravel()).reshape(m, m)
        objs_fig = {}

        # ---------------- 1. DFT exacta ----------------
        for nombre in ("Vm", "V0", "Vlit", "E1", "E2", "E3"):
            X = objs[nombre]
            F, real = dft_exacta(X, Q)
            soporte = sum(1 for v in F.values() if any(v))
            print(f"\n[{nombre}] DFT exacta: real={real}, soporte={soporte}/{m * m}")
            Fnum = np.fft.fft2(X)  # numpy usa exp(−2πi·)/m: misma convención
            Fex = np.array([[Q.numerico(F[(a, c)]) for c in range(m)] for a in range(m)])
            err = np.abs(Fnum - Fex).max()
            print(f"  |FFT numpy − exacto|_max = {err:.2e}")
            objs_fig[nombre] = Fex  # complejo: la figura usa |F|
            # invariancias en frecuencia
            U = [u for u in range(1, m) if gcd(u, m) == 1]
            inv_G = all(
                F[(a, c)] == F[((u * a) % m, (pow(u, -1, m) * c) % m)] == F[(c, a)]
                for a in range(m)
                for c in range(m)
                for u in U
            )
            print(f"  F invariante por (a,c)→(ua,u⁻¹c) y swap: {inv_G}")
            if nombre in ("Vm", "V0", "Vlit"):
                grupos = clasificar_dft(F, Q)
                for gr in grupos:
                    el = gr["elem"]
                    mp = Q.polinomio_minimo(el)  # type: ignore[arg-type]
                    print(
                        f"  F = {gr['valor']:+.6f} (Im {gr['imag']:+.1e}) "
                        f"en {gr['n_celdas']:>3} celdas; "
                        f"ac ∈ {gr['productos_ac']}; gcd {gr['gcds']}; pol. mín.: {mp}"
                    )
                    filas_dft.append(
                        {
                            "b": b,
                            "objeto": nombre,
                            "valor": f"{gr['valor']:.12f}",
                            "n_celdas": gr["n_celdas"],
                            "ac": " ".join(map(str, gr["productos_ac"])),  # type: ignore[arg-type]
                            "gcds": str(gr["gcds"]),
                            "pol_min": str(mp),
                        }
                    )
                # ¿F depende solo de (ac, gcd(a), gcd(c)) salvo el origen?
                clave: dict[tuple[int, ...], Elem] = {}
                ok_ac = True
                for (a, c), v in F.items():
                    if (a, c) == (0, 0):
                        continue
                    kk = (a * c % m, *sorted((gcd(a, m), gcd(c, m))))
                    if clave.setdefault(kk, v) != v:
                        ok_ac = False
                print(
                    "  F(a,c) función de (ac mod m, {gcd(a,m), gcd(c,m)}) "
                    f"fuera del origen: {ok_ac}"
                )
                if nombre != "Vlit":
                    g = [int(X[1, xx]) for xx in range(m)]  # fila 1: X[1][x] = g(x)
                    if nombre == "Vm":
                        assert g[0] == m
                    fg = formula_general(g, Q)
                    print(f"  fórmula general Σ_s G(s)Σ_(si≡c) ω^(ai) coincide (exacto): {fg == F}")
                    if sp.isprime(m):
                        fk = formula_kloosterman(g, Q)
                        print(f"  fórmula de Kloosterman coincide (exacto): {fk == F}")
                    # F(a,c)+F(a,−c) para a·c ≠ 0
                    sumas = {
                        Q.numerico(
                            tuple(p + q for p, q in zip(F[(a, c)], F[(a, (-c) % m)], strict=True))
                        ).real
                        for a in range(1, m)
                        for c in range(1, m)
                        if gcd(a * c, m) == 1
                    }
                    print(
                        f"  F(a,c)+F(a,−c) con a, c unidades: {sorted(round(s, 9) for s in sumas)}"
                    )
                    signo = -1 if nombre == "V0" else 1
                    esperado = signo * m * int(sp.mobius(m))
                    ok_mu = all(abs(s_ - esperado) < 1e-9 for s_ in sumas)
                    print(f"    predicción ∓m·μ(m) (Ramanujan c_m(a) = μ(m)) = {esperado}: {ok_mu}")
                    teoria_dft(F, Q, nombre)

        # E2 = h(i²+j²): con m primo, F depende solo de a²+c² fuera del origen (forma dual)
        F2, _ = dft_exacta(objs["E2"], Q)
        cl: dict[int, Elem] = {}
        ok2 = all(
            cl.setdefault((a * a + c * c) % m, F2[(a, c)]) == F2[(a, c)]
            for a in range(m)
            for c in range(m)
            if (a, c) != (0, 0)
        )
        print(f"\n[E2] F función de a²+c² fuera del origen: {ok2}")
        teoria_espectro(objs, m)

        # ---------------- 2. Autovalores ----------------
        for nombre in ("Vm", "V0", "Vlit"):
            X = objs[nombre]
            M = sp.Matrix(X.tolist())
            cp = sp.factor(M.charpoly("x").as_expr())
            ev = np.linalg.eigvalsh(X.astype(float))
            rango = M.rank()
            print(f"\n[{nombre}] pol. característico = {cp}")
            print(f"  autovalores (numpy, eigvalsh) = {np.round(ev, 6)}")
            sv = np.linalg.svd(X.astype(float), compute_uv=False)
            cond = sv[0] / sv[-1] if sv[-1] > 1e-12 else float("inf")
            print(f"  rango exacto = {rango}; cond2 = {cond:.3g}")
            if nombre == "V0":
                divs = sum(1 for d in range(1, m) if m % d == 0)
                print(f"  Shi (2026): floor((m−1)/2)+k(m) = {(m - 1) // 2 + divs}")
            if nombre in ("Vm", "V0"):
                bloques = descomposicion_caracteres(X.astype(float), m)
                todos = []
                for blq in bloques:
                    todos += list(blq["autovalores"])  # type: ignore[arg-type]
                    print(
                        f"  χ_{blq['k']}(+χ_{blq['k_conj']}) orden {blq['orden']} "
                        f"{blq['paridad']:>5}, dim {blq['dim']}: "
                        f"autovalores {np.round(np.asarray(blq['autovalores']), 6)} "
                        f"(residuo fuera del bloque {blq['residuo_bloque']:.1e})"
                    )
                ok = np.allclose(np.sort(todos), np.sort(ev), atol=TOL * abs(ev).max())
                print(f"  unión de bloques = espectro: {ok}")
                # sumas Σ_{y∈U} g(y)χ(y) = m·B_{1,χ} (χ impar primitivo) y número de clases
                _U, ph, chis = caracteres(m)
                for k, chi in enumerate(chis):
                    S = sum(int(X[1, y]) * chi[y] for y in _U)
                    print(
                        f"    Σ_(y∈U) g(y)χ_{k}(y) = {S.real:+.6f}{S.imag:+.6f}i, "
                        f"|·| = {abs(S):.6f}"
                    )

        # ---------------- 3. Energía isotípica ----------------
        for etiqueta, elems in (("toroidal", d4_toroidal(m)), ("visual", d4_visual(m))):
            esp = esperanza_nulo(objs["Vm"], elems)
            print(f"\n[D4 {etiqueta}] fracción de ‖X‖² por componente")
            print(f"  {'objeto':<8}" + "".join(f"{r:>12}" for r in TABLA_D4) + f"{'δ_G':>10}")
            for nombre in ("Vm", "V0", "E1", "E2", "E3"):
                en = energia_isotipica(objs[nombre], elems)
                dg = defecto_multiplicativo(objs[nombre])
                print(
                    f"  {nombre:<8}"
                    + "".join(f"{float(en[r]):>12.6f}" for r in TABLA_D4)
                    + f"{dg:>10.4f}"
                )
                filas_en.append(
                    {
                        "b": b,
                        "d4": etiqueta,
                        "objeto": nombre,
                        **{r: str(en[r]) for r in TABLA_D4},
                        "delta_G": dg,
                    }
                )
                if nombre == "Vm":
                    print("          exactas: " + ", ".join(f"{r}={en[r]}" for r in TABLA_D4))
            print(f"  {'E[nulo]':<8}" + "".join(f"{float(esp[r]):>12.6f}" for r in TABLA_D4))
            # simulación del nulo
            sims = np.zeros((N_SIM, len(TABLA_D4)))
            dgs = np.zeros(N_SIM)
            sim_rng = np.random.default_rng(SEMILLA + b)
            valores = objs["Vm"].ravel()
            for t in range(N_SIM):
                Xp = sim_rng.permutation(valores).reshape(m, m)
                en = energia_isotipica(Xp, elems) if t < 300 else None
                if en is not None:
                    sims[t] = [float(en[r]) for r in TABLA_D4]
                dgs[t] = defecto_multiplicativo(Xp)
            s = sims[:300]
            lo, hi = np.percentile(s, [2.5, 97.5], axis=0)
            print(
                f"  {'nulo sim':<8}"
                + "".join(f"{v:>12.6f}" for v in s.mean(0))
                + f"{dgs.mean():>10.4f}"
            )
            print(
                f"  {'IC95 lo':<8}"
                + "".join(f"{v:>12.6f}" for v in lo)
                + f"{np.percentile(dgs, 2.5):>10.4f}"
            )
            print(
                f"  {'IC95 hi':<8}"
                + "".join(f"{v:>12.6f}" for v in hi)
                + f"{np.percentile(dgs, 97.5):>10.4f}"
            )
            print(f"  nulo: min δ_G en {N_SIM} permutaciones = {dgs.min():.4f}")
            for r_, e_ in esp.items():
                filas_en.append({"b": b, "d4": etiqueta, "objeto": f"E_nulo_{r_}", r_: str(e_)})
        objs_fig["nulo"] = np.fft.fft2(perm)
        figs[m] = objs_fig

    # ---------------- salidas ----------------
    with open(DATOS / "p11_exploracion_espectral_dft.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas_dft[0]))
        w.writeheader()
        w.writerows(filas_dft)
    campos = ["b", "d4", "objeto", *TABLA_D4, "delta_G"]
    with open(DATOS / "p11_exploracion_espectral_energia.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=campos)
        w.writeheader()
        w.writerows(filas_en)

    fig, axs = plt.subplots(2, 5, figsize=(16, 6.8), dpi=130)
    for fila, m in enumerate(sorted(figs)):
        for col, nombre in enumerate(("Vm", "E1", "E2", "E3", "nulo")):
            A = np.abs(figs[m][nombre]).copy()
            A[0, 0] = np.nan  # el origen (suma total) domina la escala
            ax = axs[fila, col]
            im = ax.imshow(A, cmap="magma")
            ax.set_title(f"|F| {nombre}, m={m} (sin origen)", fontsize=9)
            ax.set_xlabel("c")
            ax.set_ylabel("a")
            fig.colorbar(im, ax=ax, fraction=0.046)
    fig.suptitle(
        "P11 exploración: |DFT 2D| sobre el toro Z_m² (b = 10, 12). "
        "Con m = 11 (primo), Vm es constante en a·c = cte fuera del origen"
    )
    fig.tight_layout()
    fig.savefig(FIG / "p11_huella_dft.png")
    print(
        "\nEscritos datos/p11_exploracion_espectral_{dft,energia}.csv "
        "e informes/figuras/p11_huella_dft.png"
    )


if __name__ == "__main__":
    main()
