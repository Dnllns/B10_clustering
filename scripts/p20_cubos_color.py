"""P20 · Cubos de colores: fusión por el TCR, espectro de Kloosterman y la «sombra» numérica.

FASE: EXPLORACIÓN (no confirmatoria). Origen: `fuentes/aporte-usuario-sueno-cubos-color-fusion-
2026-12-13.md` (cubos de colores que «se fusionan multiplicando»). Redacción: §16 de
`informes/definiciones-formales.md` (pendiente de verificación).

NOTACIÓN (la de §13–§15; un símbolo, un significado en todo §16). En el encargo, la raíz se llama
ζ_m; aquí se escribe η_m = e^{−2π₀i/m}, como en §15, porque ζ ya tiene dos significados en el
proyecto (§13, bloque C2, y `p18_nucleo.py`). Así, η_m es el ω de §13 y la DFT 2D es la de P11.
  U_m = (Z/m)^*, ū = u⁻¹, ρ(z) = 1/(z − 1), K(a, b; n) = Σ_{u∈U_n} η_n^{a·u + b·ū} (con
  K(·, ·; 1) = 1), c_n = suma de Ramanujan, μ, φ.
  ϑ_k(n) = número de factorizaciones ordenadas de n en k factores (función divisor de Piltz;
    ϑ_1 = 1, ϑ_2 = número de divisores). No se usa τ: en §6 y §15 τ ya significa otras cosas.
  σ^{(d)}(m) = número de clases de F_d (σ^{(2)} = σ de §14). σ_k sigue siendo el automorfismo
    η ↦ η^k de §15.
  Kl_r(α₁, …, α_r; n) = Σ_{x∈U_n^r, x₁⋯x_r ≡ 1} η_n^{α·x} (hiper-Kloosterman generalizada) y
    Kl_r(t; n) = Kl_r(1, …, 1, t; n) = Σ_{y₁⋯y_r ≡ t} η_n^{y₁+…+y_r} (Kl_2(t; n) = K(1, t; n)).
  Γ_a(y) = Σ_{i∈Z_m^d, i₁⋯i_d ≡ y} η_m^{a·i} (función espectral de a); a y a′ están en la misma
    CLASE ESPECTRAL si Γ_a = Γ_{a′}; σ_esp^{(d)}(m) = número de clases espectrales.
  Los elementos de Z[η_m] se guardan como vectores enteros de coeficientes de η_m^e (e = 0..m−1)
  y se comparan de forma EXACTA reduciendo módulo Φ_m (python-flint). Comprobaciones
  exhaustivas baratas: imagen en F_ℓ (η ↦ w de orden m, ℓ ≡ 1 mod m, dos primos ℓ < 2^24).

OBJETOS.
  Cubo de colores:   C_d(m)[i₁, …, i_d] = η_m^{i₁⋯i_d}, índices en Z_m (color = fase).
  Cubo torcido:      C_d^{(s)}(m)[i] = η_m^{s·i₁⋯i_d}.
  Espectro:          Ĉ_d(m)(a) = Σ_{i∈Z_m^d} η_m^{i₁⋯i_d + a·i} = m·Γ_{(a₁..a_{d−1})}(−a_d).
  Cubo numérico:     V_d(m)[i] = (i₁⋯i_d mod m) ∈ {0..m−1};  F_d(a) = Σ_i V_d[i]·η_m^{a·i}.
  Con d = 2, F_2 = F de §13 y §14.

TEOREMAS (prueba en §16; aquí se comprueban de forma exacta con m ≤ 60):
  FK  (fusión de Kronecker, m = m₁m₂ coprimos, m̄₂ = m₂⁻¹ mod m₁, m̄₁ = m₁⁻¹ mod m₂). Con la
      biyección TCR(x, y) ≡ (x mod m₁, y mod m₂) en cada eje,
      η_m^{Π TCR(x,y)} = η_{m₁}^{m̄₂·Πx}·η_{m₂}^{m̄₁·Πy}, es decir,
      C_d(m) reindexado = C_d^{(m̄₂)}(m₁) ⊗ C_d^{(m̄₁)}(m₂).
      Con Good(x, y) = m₂x + m₁y mod m en UN eje y TCR en los demás, el giro desaparece:
      C_d(m) reindexado = C_d(m₁) ⊗ C_d(m₂). Es el algoritmo de Good–Thomas (clásico).
  FP  (fusión parcial, m = n·n′ con n′ | n). Con i = x + n·y (x ∈ [0, n)^d, y ∈ Z_{n′}^d):
      C_d(m)[x + n·y] = η_m^{Πx}·η_{n′}^{Σ_k y_k·∂_kΠ(x)}, y
      Ĉ_d(m)(a) = n′^d·Σ_{x∈[0,n)^d : ∂_kΠ(x) + a_k ≡ 0 (mod n′) ∀k} η_m^{Πx + a·x}
      (fase estacionaria; con d = 2 es la factorización de Cooley–Tukey con sus «twiddles»).
  RBc (reducción por bloques de lado s, m = s·M, origen o ∈ {0, 1} de los índices):
      R[P] = Σ_{i en el bloque P} V_d[i] ≡ Π_k (s²·P_k + B) (mod m), B = s(s−1)/2 + o·s.
      Si mcd(s, M) = 1: R ≡ B^d (mod s), constante, y R ≡ s^{2d}·Π_k (P_k + c) (mod M) con
      c = B·s̄² mod M: proyecta el cubo sobre el factor M (torcido por s^{2d−1} y trasladado c).
  E3  Ĉ₃(m)(a, b, c) = m·Σ_{ik ≡ −b} η^{ai + ck} = m·Σ_{e | mcd(b, c, m)} e·K(a, −(b/e)(c/e); m/e).
      Si b ∈ U_m queda m·K(a, −bc; m). Si b = c = 0: m·Σ_{e|m} e·c_{m/e}(a).
  Ed  Si a_d ∈ U_m: Ĉ_d(m)(a) = m·Kl_{d−1}(a₁, …, a_{d−2}, −a_{d−1}a_d; m);
      si todas las a_k son unidades: Ĉ_d(m)(a) = m·Kl_{d−1}(−a₁⋯a_d; m). (d = 2: m·η^{−ab}.)
  SO  (sombra) F_d(a) = (1/m)·Σ_{y<m} y·Ĉ_{d+1}(m)(a, −y) = Σ_y y·Γ_a(y). Con d = 2 y E3:
      F(a, c) = Σ_{e | g} e·Σ_{y<m} y·K(y, ac/e²; m/e), g = mcd(a, c, m); con LK da T1.
  CL  (clases) F_d(a) solo depende de la clase de a: para cada p^k ∥ m, la órbita de a mod p^k
      bajo {u ∈ U_{p^k}^d : Πu = 1} ⋊ S_d, cuyo invariante completo es el multiconjunto de
      valoraciones v_p(a_j) (con tope k) y t_p = Π_j (a_j/p^{v_j}) mod p^{k − máx v}.
      σ^{(d)}(m) = Σ_{e|m} φ(e)·ϑ_d(m/e) = Σ_{e|m} e·ϑ_{d−1}(m/e) (σ^{(2)} = σ).
  T1d F_d(a) = m·Σ_{e | g₁, e<m} e^{d−1}·H^{(d)}_{m/e}(a/e) + [a = 0]·m^d(m−1)/2,
      con g₁ = mcd(a, m) y
      H^{(d)}_n(b) = Σ_{s∈U_n} ρ(η_n^s)·(1/n)·Σ_{x∈Z_n^d} η_n^{−s·Πx + b·x}. Si b ∈ U_n^d,
      H^{(d)}_n(b) = Σ_{s·y₁⋯y_{d−1} ≡ Πb} ρ(η_n^s)·η_n^{y₁+…+y_{d−1}} (H^{(2)}_n(b) = H_n(b₁b₂)).
  Rd  Si a ∈ U_m^d: F_d(a) + F_d(a₁, …, a_{d−1}, −a_d) = −m·μ(m)^{d−1}. Con d impar,
      F_d(−a) = conj F_d(a) y la clase de −a tiene −t, así que Re F_3[1|1|1; t] = −m·μ(m)²/2.
  G1d σ_k(F_d(a)) = F_d(k·a) y la clase de k·a tiene t ↦ k^d·t (con d = 2 es G1).
  AN  (anulación, solo d ≥ 3) Si p^k ∥ m con k ≥ 2, a_{j₀} es unidad mod p y, entre las otras
      d − 1 coordenadas, las valoraciones no son todas iguales y la mínima es ≤ k − 2, entonces
      Γ_a ≡ 0 y F_d(a) = 0 (sustitución x_{j₁} ↦ λx_{j₁}, x_{j₂} ↦ λ⁻¹x_{j₂}, λ = 1 + p^{k−v−1}t).
  PD  (paridad diádica, m = 2k con k impar) Si a ≢ 0 (mod 2), F_d(a) = (−1)^{|a mod 2|}·Φ(a mod k),
      con |b| = número de coordenadas impares: dos clases con la misma parte impar y pesos
      2-ádicos de la misma paridad valen lo mismo (solo posible con d ≥ 3).

REGLA DE DOMINIO (2026-12-13). Todo cálculo de P20 usa m ≤ 60 (`_guarda`). Los m = 61..200 quedan
  SIN TOCAR (reservados para confirmar las conjeturas de P20) y la DFT 2D solo se calcula con
  m ≤ 60, así que no se toca ningún módulo de H25 (4459, 5929, 14161, 6517, 9317, 20111, 22477
  ni 2049..4000). Módulos usados (lista completa en `M_USADOS`):
    d = 2 y d = 3: m = 2..60;   d = 4: m = 2..30 (clases, valores y NTT), y espectro Ed exacto por
    muestra en m = 2..60;   d = 5: m = 2..12 (espectro Ed, muestra exacta).
Semillas: `SEMILLA = 20261213` (solo para elegir muestras estratificadas).
Uso: .venv/bin/python -m scripts.p20_cubos_color
Salidas: datos/p20_cubos_color_*.csv.
"""

from __future__ import annotations

import csv
import itertools
import time
from collections import defaultdict
from functools import cache
from math import gcd, prod
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parent.parent
DATOS = RAIZ / "datos"
SEMILLA = 20261213
M_MAX = 60
D4_M_MAX = 30
D5_M_MAX = 12
RESERVADOS_P20 = range(61, 201)
RESERVADOS_H25 = frozenset({4459, 5929, 14161, 6517, 9317, 20111, 22477}) | frozenset(
    range(2049, 4001)
)
M_USADOS = {
    2: tuple(range(2, M_MAX + 1)),
    3: tuple(range(2, M_MAX + 1)),
    4: tuple(range(2, M_MAX + 1)),  # clases y NTT solo con m ≤ D4_M_MAX; Ed exacto por muestra
    5: tuple(range(2, D5_M_MAX + 1)),
}

Elem = tuple[int, ...]


def _guarda(m: int) -> None:
    """Regla de dominio: solo m ≤ 60 (61..200 reservados para P20; H25 fuera de alcance)."""
    if not 1 <= m <= M_MAX or m in RESERVADOS_H25 or m in RESERVADOS_P20:
        raise PermissionError(f"m = {m} fuera del dominio de exploración de P20 (m ≤ {M_MAX})")


# ---------------------------------------------------------------- aritmética elemental


@cache
def factores(n: int) -> tuple[tuple[int, int], ...]:
    out: list[tuple[int, int]] = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            k = 0
            while n % d == 0:
                n //= d
                k += 1
            out.append((d, k))
        d += 1
    if n > 1:
        out.append((n, 1))
    return tuple(out)


@cache
def divisores(n: int) -> tuple[int, ...]:
    ds = [1]
    for p, k in factores(n):
        ds = [x * p**j for x in ds for j in range(k + 1)]
    return tuple(sorted(ds))


def unidades(n: int) -> list[int]:
    return [0] if n == 1 else [u for u in range(1, n) if gcd(u, n) == 1]


def phi(n: int) -> int:
    return prod(p ** (k - 1) * (p - 1) for p, k in factores(n))


def mu(n: int) -> int:
    fs = factores(n)
    return 0 if any(k > 1 for _, k in fs) else (-1) ** len(fs)


def tau_k(k: int, n: int) -> int:
    """τ_k(n): factorizaciones ordenadas de n en k factores (τ_1 = 1)."""
    out = 1
    for _, e in factores(n):
        num = 1
        for j in range(1, k):
            num = num * (e + j) // j
        out *= num
    return out


def sigma_d(d: int, m: int) -> int:
    """σ_d(m) = Σ_{e|m} φ(e)·τ_d(m/e) (número de clases de F_d)."""
    return sum(phi(e) * tau_k(d, m // e) for e in divisores(m))


def sigma_d_alternativa(d: int, m: int) -> int:
    """Σ_{e|m} e·τ_{d−1}(m/e) (φ * 1 = id); con d = 1 da m."""
    return m if d == 1 else sum(e * tau_k(d - 1, m // e) for e in divisores(m))


# ---------------------------------------------------------------- Z[η_m] exacto


@cache
def _ciclotomico(m: int):
    import flint

    return flint.fmpz_poly.cyclotomic(m)


def reducir(m: int, v: np.ndarray) -> Elem:
    """Forma canónica en Z[η_m] ≅ Z[x]/Φ_m (x ↦ η_m): coeficientes de 1, x, …, x^{φ(m)−1}."""
    import flint

    r = flint.fmpz_poly([int(x) for x in v]) % _ciclotomico(m)
    cs = [int(x) for x in r.coeffs()]
    return tuple(cs + [0] * (phi(m) - len(cs)))


def vec_exp(m: int, exps, pesos=None) -> np.ndarray:
    """Σ pesos·η_m^{exps} como vector entero de longitud m (exponentes ya enteros)."""
    e = np.asarray(exps, dtype=np.int64).ravel() % m
    if pesos is None:
        return np.bincount(e, minlength=m).astype(np.int64)
    w = np.asarray(pesos, dtype=np.float64).ravel()
    out = np.bincount(e, weights=w, minlength=m)
    assert float(np.abs(out).max(initial=0.0)) < 2.0**52
    return np.rint(out).astype(np.int64)


def numerico(m: int, v: np.ndarray | Elem) -> complex:
    """Valor complejo de un vector (sin reducir o reducido) en la base η_m^e."""
    w = np.exp(-2j * np.pi * np.arange(len(v)) / m)
    return complex(np.dot(np.asarray(v, dtype=np.float64), w))


def conv_ciclica(m: int, u: np.ndarray, v: np.ndarray) -> np.ndarray:
    """Producto en Z[x]/(x^m − 1) (enteros exactos)."""
    c = np.convolve(u.astype(object), v.astype(object))
    out = np.zeros(m, dtype=object)
    for i, x in enumerate(c):
        out[i % m] += x
    return out


def galois(m: int, v: np.ndarray, k: int) -> np.ndarray:
    """σ_k: η ↦ η^k sobre un vector sin reducir."""
    out = np.zeros(m, dtype=np.int64)
    np.add.at(out, (np.arange(m) * k) % m, v)
    return out


# ---------------------------------------------------------------- rejillas y cubos


@cache
def rejilla(m: int, d: int) -> tuple[np.ndarray, ...]:
    """Índices (i_1, …, i_d) de Z_m^d como arrays (m,)*d (solo lectura)."""
    _guarda(m)
    gs = np.meshgrid(*([np.arange(m, dtype=np.int64)] * d), indexing="ij")
    for g in gs:
        g.flags.writeable = False
    return tuple(gs)


@cache
def exponentes_cubo(m: int, d: int) -> np.ndarray:
    """E[i] = i₁⋯i_d mod m: exponente del cubo de colores y valor del cubo numérico."""
    _guarda(m)
    e = np.ones((m,) * d, dtype=np.int64)
    for g in rejilla(m, d):
        e = (e * g) % m
    e.flags.writeable = False
    return e


def _fase(m: int, d: int, a) -> np.ndarray:
    gs = rejilla(m, d)
    out = np.zeros((m,) * d, dtype=np.int64)
    for ak, g in zip(a, gs, strict=True):
        out = (out + (int(ak) % m) * g) % m
    return out


def espectro_cubo(m: int, a) -> np.ndarray:
    """Ĉ_d(m)(a) = Σ_i η^{Πi + a·i}, vector exacto (suma directa)."""
    d = len(a)
    return vec_exp(m, exponentes_cubo(m, d) + _fase(m, d, a))


def f_d(m: int, a) -> np.ndarray:
    """F_d(a) = Σ_i (Πi mod m)·η^{a·i}, vector exacto (suma directa)."""
    d = len(a)
    return vec_exp(m, _fase(m, d, a), exponentes_cubo(m, d))


# ---------------------------------------------------------------- Kloosterman exactas


def kloosterman(m: int, n: int, a: int, b: int) -> np.ndarray:
    """K(a, b; n) dentro de Z[η_m] (n | m): η_n = η_m^{m/n}. K(·, ·; 1) = 1."""
    _guarda(m)
    if n == 1:
        return vec_exp(m, [0])
    us = np.array(unidades(n), dtype=np.int64)
    ub = np.array([pow(int(u), -1, n) for u in us], dtype=np.int64)
    return vec_exp(m, (m // n) * ((a * us + b * ub) % n))


def hiper_kloosterman(m: int, alfas) -> np.ndarray:
    """Kl_r(α₁..α_r; m) = Σ_{x∈U_m^r, Πx ≡ 1} η^{α·x} (r ≥ 1)."""
    _guarda(m)
    r = len(alfas)
    us = unidades(m)
    exps = []
    for xs in itertools.product(us, repeat=r - 1):
        ult = pow(prod(xs) % m, -1, m) if m > 1 else 0
        exps.append(sum(al * x for al, x in zip(alfas, (*xs, ult), strict=True)))
    return vec_exp(m, exps)


def formula_e3(m: int, a: int, b: int, c: int) -> np.ndarray:
    """E3: m·Σ_{e | mcd(b, c, m)} e·K(a, −(b/e)(c/e); m/e)."""
    v = np.zeros(m, dtype=np.int64)
    for e in divisores(gcd(gcd(b % m, c % m), m)):
        n = m // e
        v += e * kloosterman(m, n, a % n, (-((b % m) // e) * ((c % m) // e)) % n)
    return m * v


def formula_ed(m: int, a) -> np.ndarray:
    """Ed: si a_d ∈ U_m, m·Kl_{d−1}(a₁, …, a_{d−2}, −a_{d−1}a_d; m). Con d = 2, m·η^{−a₁a₂}."""
    d = len(a)
    assert gcd(a[-1], m) == 1
    if d == 2:
        return m * vec_exp(m, [-a[0] * a[1]])
    alfas = [*a[: d - 2], -a[d - 2] * a[d - 1]]
    return m * hiper_kloosterman(m, alfas)


def formula_ed_unidades(m: int, a) -> np.ndarray:
    """Ed con todas las a_k unidades: m·Kl_{d−1}(−Πa; m)."""
    d = len(a)
    t = (-prod(a)) % m
    return m * hiper_kloosterman(m, [1] * (d - 2) + [t]) if d > 2 else m * vec_exp(m, [t])


# ---------------------------------------------------------------- fusión (TCR) y fusión parcial


def mapa_tcr(m1: int, m2: int) -> np.ndarray:
    """Índice de Kronecker x·m₂ + y ↦ τ(x, y) ∈ Z_m con τ ≡ x (mod m₁), τ ≡ y (mod m₂)."""
    m = m1 * m2
    x, y = np.meshgrid(np.arange(m1), np.arange(m2), indexing="ij")
    a, b = pow(m2, -1, m1), pow(m1, -1, m2)
    return ((x * m2 * a + y * m1 * b) % m).ravel()


def mapa_ruricola(m1: int, m2: int) -> np.ndarray:
    """Índice de Kronecker x·m₂ + y ↦ m₂·x + m₁·y mod m (Good)."""
    x, y = np.meshgrid(np.arange(m1), np.arange(m2), indexing="ij")
    return ((m2 * x + m1 * y) % (m1 * m2)).ravel()


def kron_exponentes(m1: int, m2: int, ea: np.ndarray, eb: np.ndarray) -> np.ndarray:
    """Exponentes (en η_m) de A ⊗ B, con A = η_{m₁}^{ea} y B = η_{m₂}^{eb} (η_{m₁} = η_m^{m₂})."""
    d = ea.ndim
    m = m1 * m2
    t = (m2 * ea.reshape(ea.shape + (1,) * d) + m1 * eb.reshape((1,) * d + eb.shape)) % m
    orden = [j for k in range(d) for j in (k, d + k)]
    return t.transpose(orden).reshape((m,) * d)


def comprobar_fusion(m1: int, m2: int, d: int) -> dict[str, int]:
    """Fallos de FU (girado y con Good) y del control sin giro. Exacto (enteros mod m)."""
    m = m1 * m2
    _guarda(m)
    em = exponentes_cubo(m, d)
    e1, e2 = exponentes_cubo(m1, d), exponentes_cubo(m2, d)
    a, b = pow(m2, -1, m1), pow(m1, -1, m2)
    t, r = mapa_tcr(m1, m2), mapa_ruricola(m1, m2)
    reind_tcr = em[np.ix_(*([t] * d))]
    reind_good = em[np.ix_(r, *([t] * (d - 1)))]
    girado = kron_exponentes(m1, m2, (a * e1) % m1, (b * e2) % m2)
    sin_giro = kron_exponentes(m1, m2, e1, e2)
    return {
        "fallos_tcr_girado": int(np.count_nonzero(reind_tcr != girado)),
        "fallos_good_sin_giro": int(np.count_nonzero(reind_good != sin_giro)),
        "control_tcr_sin_giro": int(np.count_nonzero(reind_tcr != sin_giro)),
    }


def cortes_parciales(m: int) -> list[tuple[int, int]]:
    """Pares (n, n′) con m = n·n′, n′ | n y n′ > 1 (dominio de FP)."""
    return [(m // q, q) for q in divisores(m) if q > 1 and (m // q) % q == 0]


def comprobar_fusion_parcial(m: int, n: int, d: int) -> dict[str, int]:
    """FP en posiciones: Π(x + n·y) ≡ Πx + n·Σ_k y_k ∂_kΠ(x) (mod m). Exacto en enteros."""
    _guarda(m)
    q = m // n
    xs = np.array(list(itertools.product(range(n), repeat=d)), dtype=np.int64)
    ys = np.array(list(itertools.product(range(q), repeat=d)), dtype=np.int64)
    idx = (xs[:, None, :] + n * ys[None, :, :]) % m
    lado = np.ones(idx.shape[:2], dtype=np.int64)
    for k in range(d):
        lado = (lado * idx[:, :, k]) % m
    px = np.prod(xs, axis=1) % m
    grad = np.stack(
        [np.prod(np.delete(xs, k, axis=1), axis=1) % m for k in range(d)], axis=1
    )  # ∂_kΠ(x)
    pred = (px[:, None] + n * (ys @ grad.T).T) % m
    control = px[:, None] % m * np.ones_like(lado)
    return {
        "fallos": int(np.count_nonzero(lado != pred)),
        "control_sin_gradiente": int(np.count_nonzero(lado != control)),
    }


def formula_fp(m: int, n: int, a) -> np.ndarray:
    """FP espectral: n′^d·Σ_{x : ∇Π(x) ≡ −a (mod n′)} η_m^{Πx + a·x}."""
    d = len(a)
    q = m // n
    exps = []
    for x in itertools.product(range(n), repeat=d):
        if all((prod(x[:k] + x[k + 1 :]) + a[k]) % q == 0 for k in range(d)):
            exps.append(prod(x) + sum(ak * xk for ak, xk in zip(a, x, strict=True)))
    return q**d * vec_exp(m, exps) if exps else np.zeros(m, dtype=np.int64)


def rango_despliegue(p: int, d: int) -> dict[str, float]:
    """C_d(p²) desplegado en filas x (cifra baja) y columnas y (cifra alta): rango y condición."""
    m = p * p
    _guarda(m)
    xs = list(itertools.product(range(p), repeat=d))
    ys = list(itertools.product(range(p), repeat=d))
    e = np.array(
        [[prod(xk + p * yk for xk, yk in zip(x, y, strict=True)) % m for y in ys] for x in xs]
    )
    mat = np.exp(-2j * np.pi * e / m)
    s = np.linalg.svd(mat, compute_uv=False)
    tol = s[0] * max(mat.shape) * np.finfo(float).eps
    nz = s[s > tol]
    grads = {tuple(prod(x[:k] + x[k + 1 :]) % p for k in range(d)) for x in xs}
    return {
        "rango_svd": int(len(nz)),
        "gradientes_distintos": len(grads),
        "cond_parte_no_nula": float(nz[0] / nz[-1]),
        "sigma_min_no_nula": float(nz[-1]),
        "sigma_max_nula": float(s[len(nz)]) if len(nz) < len(s) else 0.0,
        "tol": float(tol),
    }


def rango_predicho_p2_d3(p: int) -> int:
    """Gradientes distintos de x₁x₂x₃ en F_p³ (p impar): (p−1)³/2 + 3(p−1) + 1."""
    return (p - 1) ** 3 // 2 + 3 * (p - 1) + 1


# ---------------------------------------------------------------- reducción por bloques (RB)


def reduccion_bloques(m: int, s: int, d: int, origen: int) -> np.ndarray:
    """R[P] = Σ_{bloque P de lado s} (Πi mod m) mod m, con índices origen..origen+m−1."""
    _guarda(m)
    big = m // s
    e = np.ones((m,) * d, dtype=np.int64)
    for g in rejilla(m, d):
        e = (e * (g + origen)) % m
    forma = []
    for _ in range(d):
        forma += [big, s]
    r = e.reshape(forma).sum(axis=tuple(range(1, 2 * d, 2)))
    return r % m


def comprobar_rb(m: int, s: int, d: int, origen: int) -> dict[str, int]:
    big = m // s
    r = reduccion_bloques(m, s, d, origen)
    b = s * (s - 1) // 2 + origen * s
    ps = np.meshgrid(*([np.arange(big, dtype=np.int64)] * d), indexing="ij")
    pred = np.ones_like(r)
    for pk in ps:
        pred = (pred * (s * s * pk + b)) % m
    out = {"fallos_forma_cerrada": int(np.count_nonzero(r != pred))}
    if gcd(s, big) == 1 and big > 1:
        c = b * pow(s, -2, big) % big
        proy = np.ones_like(r)
        for pk in ps:
            proy = (proy * (pk + c)) % big
        proy = (pow(s, 2 * d, big) * proy) % big
        proy0 = np.ones_like(r)
        for pk in ps:
            proy0 = (proy0 * pk) % big
        proy0 = (pow(s, 2 * d, big) * proy0) % big
        out |= {
            "fallos_mod_s_constante": int(np.count_nonzero(r % s != pow(b, d, s))),
            "fallos_proyeccion_mod_M": int(np.count_nonzero(r % big != proy)),
            "control_sin_traslacion": int(np.count_nonzero(r % big != proy0)),
        }
    out["valores_distintos"] = len(np.unique(r))
    return out


# ---------------------------------------------------------------- clases de F_d


def _val_unidad(x: np.ndarray, p: int, k: int) -> tuple[np.ndarray, np.ndarray]:
    """Valoración p-ádica con tope k y parte unidad (1 si x ≡ 0) de x ∈ Z_{p^k}."""
    cero = x == 0
    y = np.where(cero, 1, x)
    v = np.zeros_like(x)
    for _ in range(k):
        div = (y % p) == 0
        v += div
        y = np.where(div, y // p, y)
    return np.where(cero, k, v), np.where(cero, 1, y)


def claves_clase(m: int, coords: np.ndarray) -> np.ndarray:
    """Clave entera del invariante CL de cada fila de coords (shape (N, d), residuos mod m)."""
    _guarda(m)
    n, d = coords.shape
    clave = np.zeros(n, dtype=np.int64)
    for p, k in factores(m):
        q = p**k
        x = coords % q
        vs, ws = zip(*(_val_unidad(x[:, j], p, k) for j in range(d)), strict=True)
        v = np.sort(np.stack(vs, axis=1), axis=1)
        vmax = v[:, -1]
        t = np.ones(n, dtype=np.int64)
        for w in ws:
            t = (t * w) % q
        modulo = np.array([p**j for j in range(k + 1)], dtype=np.int64)[k - vmax]
        t = np.where(modulo > 1, t % modulo, 0)
        codv = np.zeros(n, dtype=np.int64)
        for j in range(d):
            codv = codv * (k + 1) + v[:, j]
        clave = (clave * (k + 1) ** d + codv) * q + t
    return clave


def todas_las_coordenadas(m: int, d: int) -> np.ndarray:
    return np.stack([g.ravel() for g in rejilla(m, d)], axis=1)


def cadenas(m: int, d: int) -> list[tuple[int, ...]]:
    """Cadenas g₁ | g₂ | ⋯ | g_d | m."""
    out: list[tuple[int, ...]] = [()]
    for _ in range(d):
        out = [(*c, g) for c in out for g in divisores(m) if not c or g % c[-1] == 0]
    return out


def clases_d(m: int, d: int) -> list[tuple[tuple[int, ...], int]]:
    """Clases [g₁ | ⋯ | g_d ; t], t ∈ U_{m/g_d} (t = 0 si g_d = m)."""
    _guarda(m)
    return [(c, t) for c in cadenas(m, d) for t in unidades(m // c[-1])]


def representante_d(m: int, clase: tuple[tuple[int, ...], int]) -> tuple[int, ...]:
    """(g₁, …, g_{d−1}, g_d·t) mod m. Representa la clase de forma inyectiva (ver §16)."""
    gs, t = clase
    return (*(g % m for g in gs[:-1]), (gs[-1] * t) % m)


# ---------------------------------------------------------------- T1 en dimensión d


def _rho_n(m: int, n: int, s: int) -> np.ndarray:
    """n·ρ(η_n^s) = Σ_{x<n} x·η_n^{s·x}, en Z[η_m]."""
    x = np.arange(n, dtype=np.int64)
    return vec_exp(m, (m // n) * ((s * x) % n), x)


def _e_n(m: int, n: int, s: int, b) -> np.ndarray:
    """E_n(s; b) = Σ_{x∈Z_n^d} η_n^{s·Πx + b·x}, en Z[η_m]."""
    d = len(b)
    gs = np.meshgrid(*([np.arange(n, dtype=np.int64)] * d), indexing="ij")
    px = np.ones_like(gs[0])
    lin = np.zeros_like(gs[0])
    for bk, g in zip(b, gs, strict=True):
        px = (px * g) % n
        lin = (lin + (bk % n) * g) % n
    return vec_exp(m, (m // n) * ((s * px + lin) % n))


def m_t1d(m: int, a) -> np.ndarray:
    """m·F_d(a) por T1d, en enteros exactos.

    H^{(d)}_n(b) = (1/n²)·Σ_{s∈U_n} [n·ρ(η_n^s)]·E_n(−s; b) = acc/n², así que el término e vale
    m·e^{d−1}·acc/n² = e^{d+1}·acc/m (n = m/e), y m·F_d = Σ_e e^{d+1}·acc + [a = 0]·m^{d+1}(m−1)/2.
    """
    _guarda(m)
    g1 = m
    for x in a:
        g1 = gcd(g1, x % m)
    out = np.zeros(m, dtype=object)
    for e in divisores(g1):
        if e == m:
            continue
        n = m // e
        b = [(x % m) // e for x in a]
        acc = np.zeros(m, dtype=object)
        for s in unidades(n):
            acc = acc + conv_ciclica(m, _rho_n(m, n, s), _e_n(m, n, (-s) % n, b))
        out = out + e ** (len(a) + 1) * acc
    if g1 == m:
        out[0] += m ** (len(a) + 1) * (m - 1) // 2
    return out


def h_d_unidades(m: int, n: int, t: int, d: int) -> np.ndarray:
    """n·H^{(d)}_n(t) para t ∈ U_n por la convolución multiplicativa:
    Σ_{s·y₁⋯y_{d−1} ≡ t} [n·ρ(η_n^s)]·η_n^{y₁+…+y_{d−1}}, en Z[η_m]."""
    acc = np.zeros(m, dtype=object)
    for ys in itertools.product(unidades(n), repeat=d - 1):
        s = t * pow(prod(ys) % n, -1, n) % n
        acc = acc + conv_ciclica(m, _rho_n(m, n, s), vec_exp(m, [(m // n) * sum(ys)]))
    return acc


def espectro_cubo_capas(m: int, a) -> np.ndarray:
    """Ĉ_d(m)(a) por suma directa en capas i₁ = 0..m−1 (memoria O(m^{d−1}); vía independiente)."""
    d = len(a)
    resto = exponentes_cubo(m, d - 1)
    fase = _fase(m, d - 1, a[1:])
    v = np.zeros(m, dtype=np.int64)
    for i1 in range(m):
        v += vec_exp(m, (i1 * resto + fase + a[0] * i1) % m)
    return v


# ---------------------------------------------------------------- AN, paridad y clases espectrales


def vp(x: int, p: int, k: int) -> int:
    """v_p(x mod p^k) con tope k."""
    x %= p**k
    if x == 0:
        return k
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def anulacion_predicha(m: int, a) -> bool:
    """Teorema AN: existen p^k ∥ m (k ≥ 2) y j₀ con a_{j₀} unidad mod p tales que, entre las
    otras d − 1 ≥ 2 coordenadas, las valoraciones (con tope k) NO son todas iguales y la mínima
    es ≤ k − 2.

    (Con d = 3 equivale a «la mínima la alcanza una sola coordenada»; con d ≥ 4 es más general.)
    """
    d = len(a)
    if d < 3:
        return False
    for p, k in factores(m):
        if k < 2:
            continue
        vs = [vp(x, p, k) for x in a]
        for j0 in range(d):
            if vs[j0] != 0:
                continue
            otras = vs[:j0] + vs[j0 + 1 :]
            if len(set(otras)) > 1 and min(otras) <= k - 2:
                return True
    return False


def n_espectral(m: int, a) -> tuple[Elem, ...]:
    """N(y; a) = Σ_{Πi ≡ y} η^{a·i} para y = 0..m−1, reducidos (clave de la clase espectral)."""
    d = len(a)
    e = exponentes_cubo(m, d)
    tabla = np.bincount((e * m + _fase(m, d, a)).ravel(), minlength=m * m).reshape(m, m)
    return tuple(reducir(m, tabla[y]) for y in range(m))


def _crt(residuos: list[tuple[int, int]]) -> int:
    """x con x ≡ r (mod q) para cada (r, q) (módulos coprimos)."""
    x, modulo = 0, 1
    for r, q in residuos:
        t = ((r - x) * pow(modulo, -1, q)) % q
        x, modulo = x + modulo * t, modulo * q
    return x % modulo


def miembro_aleatorio(m: int, rep, rng: np.random.Generator) -> tuple[int, ...]:
    """Elemento de la clase de rep: en cada p^k, permutación y toro {Πu = 1} independientes."""
    d = len(rep)
    por_primo = []
    for p, k in factores(m):
        q = p**k
        us = unidades(q)
        u = [us[int(rng.integers(len(us)))] for _ in range(d - 1)]
        u.append(pow(prod(u) % q, -1, q) if q > 1 else 0)
        perm = rng.permutation(d)
        por_primo.append(([(u[j] * rep[int(perm[j])]) % q for j in range(d)], q))
    if not por_primo:
        return tuple(0 for _ in rep)
    return tuple(_crt([(vals[j], q) for vals, q in por_primo]) for j in range(d))


def clave_de(m: int, a) -> int:
    return int(claves_clase(m, np.array([list(a)], dtype=np.int64))[0])


# ---------------------------------------------------------------- aritmética mod ℓ (NTT exacta)


@cache
def primos_ntt(m: int, cuantos: int = 2) -> tuple[tuple[int, int], ...]:
    """Primos ℓ ≡ 1 (mod m), 2^20 < ℓ < 2^24, con una raíz m-ésima primitiva w (imagen de η_m)."""
    from sympy import isprime, primefactors, primitive_root

    out: list[tuple[int, int]] = []
    j = (1 << 20) // m + 1
    while len(out) < cuantos:
        ell = 1 + m * j
        j += 1
        if not isprime(ell):
            continue
        g = int(primitive_root(ell))  # type: ignore[arg-type]
        w = pow(g, (ell - 1) // m, ell)
        assert all(pow(w, m // q, ell) != 1 for q in primefactors(m)) or m == 1
        out.append((ell, w))
    assert all(ell < (1 << 24) for ell, _ in out)
    return tuple(out)


def potencias(m: int, ell: int, w: int) -> np.ndarray:
    return np.array([pow(w, e, ell) for e in range(m)], dtype=np.int64)


def dft_mod(arr: np.ndarray, m: int, ell: int, w: int) -> np.ndarray:
    """DFT d-dimensional Σ_i arr[i]·w^{a·i} mod ℓ (separable).

    Sin desbordamiento en int64: ℓ < 2^24 y m ≤ 60, así que cada suma es < 60·2^48 < 2^54."""
    pw = potencias(m, ell, w)
    r = np.arange(m, dtype=np.int64)
    mat = pw[np.outer(r, r) % m]
    out = arr % ell
    for _ in range(arr.ndim):
        out = np.tensordot(out, mat, axes=([0], [1])) % ell
    return out


def eval_mod(v, m: int, ell: int, w: int) -> int:
    pw = potencias(m, ell, w)
    return int(sum(int(x) * int(y) for x, y in zip(v, pw, strict=False)) % ell)


def comprobar_e3_ntt(m: int) -> dict[str, int]:
    """E3 en TODOS los (a, b, c) de Z_m³, en dos imágenes F_ℓ (η ↦ w). También el control sin
    los términos e > 1 y la sombra SO con d = 2: m·F(a, c) = Σ_y y·Ĉ₃(a, −y, c)."""
    _guarda(m)
    fallos = control = sombra = 0
    for ell, w in primos_ntt(m):
        pw = potencias(m, ell, w)
        cubo = pw[exponentes_cubo(m, 3)]
        lado = dft_mod(cubo, m, ell, w)
        ktab = {}
        for n in divisores(m):
            if n == 1:
                ktab[n] = np.ones((1, 1), dtype=np.int64)
                continue
            us = np.array(unidades(n), dtype=np.int64)
            ub = np.array([pow(int(u), -1, n) for u in us], dtype=np.int64)
            al = np.arange(n, dtype=np.int64)
            ex = (m // n) * ((al[:, None, None] * us + al[None, :, None] * ub) % n)
            ktab[n] = pw[ex % m].sum(axis=2) % ell
        ar = np.arange(m)
        for b in range(m):
            for c in range(m):
                tot = np.zeros(m, dtype=np.int64)
                solo1 = np.zeros(m, dtype=np.int64)
                for e in divisores(gcd(gcd(b, c), m)):
                    n = m // e
                    beta = (-(b // e) * (c // e)) % n
                    term = e * ktab[n][ar % n, beta] % ell
                    tot = (tot + term) % ell
                    if e == 1:
                        solo1 = term
                pred = m * tot % ell
                fallos += int(np.count_nonzero(lado[:, b, c] != pred))
                control += int(np.count_nonzero(lado[:, b, c] != m * solo1 % ell))
        f2 = dft_mod(exponentes_cubo(m, 2), m, ell, w)
        ys = np.arange(m, dtype=np.int64)
        som = np.einsum("y,ayc->ac", ys, lado[:, (-ys) % m, :]) % ell
        sombra += int(np.count_nonzero(som != (m * f2) % ell))
    return {"fallos_e3": fallos, "control_sin_e_mayor": control, "fallos_sombra_2d": sombra}


def comprobar_ed_ntt(m: int, d: int) -> dict[str, int]:
    """Ed en todos los a de Z_m^d con a_d ∈ U_m (d = 2 o 4), y la sombra de F_{d−1} (d = 4)."""
    _guarda(m)
    fallos = sombra = 0
    us = unidades(m)
    for ell, w in primos_ntt(m):
        pw = potencias(m, ell, w)
        lado = dft_mod(pw[exponentes_cubo(m, d)], m, ell, w)
        r = np.arange(m, dtype=np.int64)
        if d == 2:
            pred = m * pw[(-np.outer(r, r)) % m] % ell
            fallos += int(np.count_nonzero(lado[:, us] != pred[:, us]))
            continue
        assert d == 4
        a1, a2, a3 = np.meshgrid(r, r, r, indexing="ij")
        tabla = np.zeros((m, m, m), dtype=np.int64)
        for x1 in us:
            for x2 in us:
                y = pow(x1 * x2 % m, -1, m) if m > 1 else 0
                tabla = (tabla + pw[(a1 * x1 + a2 * x2 + a3 * y) % m]) % ell
        for a4 in us:
            for a3v in range(m):
                pred = m * tabla[:, :, (-a3v * a4) % m] % ell
                fallos += int(np.count_nonzero(lado[:, :, a3v, a4] != pred))
        f3 = dft_mod(exponentes_cubo(m, 3), m, ell, w)
        ys = np.arange(m, dtype=np.int64)
        som = np.einsum("y,abcy->abc", ys, lado[:, :, :, (-ys) % m]) % ell
        sombra += int(np.count_nonzero(som != (m * f3) % ell))
    return {"fallos_ed": fallos, "fallos_sombra_d_menos_1": sombra}


def constancia_ntt(m: int, d: int) -> dict[str, int]:
    """CL exhaustivo en imagen: F_d mod ℓ constante en cada clase (todas las a ∈ Z_m^d)."""
    _guarda(m)
    claves = claves_clase(m, todas_las_coordenadas(m, d))
    orden = np.argsort(claves, kind="stable")
    ks = claves[orden]
    fallos = 0
    for ell, w in primos_ntt(m):
        f = dft_mod(exponentes_cubo(m, d), m, ell, w).ravel()[orden]
        mismo = ks[1:] == ks[:-1]
        fallos += int(np.count_nonzero(mismo & (f[1:] != f[:-1])))
    return {"fallos_constancia_ntt": fallos, "claves_realizadas": len(np.unique(claves))}


# ---------------------------------------------------------------- exploración de clases de F_d


def explorar_clases(m: int, d: int, rng: np.random.Generator, ntt: bool = True) -> dict:
    """Clases, realización, constancia, clases espectrales, valores, ceros, AN, Rd, Gd y T1d."""
    _guarda(m)
    cl = clases_d(m, d)
    reps = [representante_d(m, c) for c in cl]
    claves_rep = [clave_de(m, r) for r in reps]
    fila: dict = {
        "d": d,
        "m": m,
        "sigma_d": sigma_d(d, m),
        "sigma_d_alternativa": sigma_d_alternativa(d, m),
        "n_cadenas_t": len(cl),
        "reps_inyectivos": len(set(claves_rep)) == len(cl),
    }
    if ntt:
        fila |= constancia_ntt(m, d)
        claves_todas = set(np.unique(claves_clase(m, todas_las_coordenadas(m, d))).tolist())
        fila["realizacion"] = claves_todas == set(claves_rep)
    vals: dict = {}
    vecs: dict = {}
    nesp: dict = {}
    for c, r in zip(cl, reps, strict=True):
        vecs[c] = f_d(m, r)
        vals[c] = reducir(m, vecs[c])
        nesp[c] = n_espectral(m, r)
    # constancia exacta: un miembro aleatorio por clase (estratificada por clase)
    malos_clave = malos_valor = 0
    for c, r in zip(cl, reps, strict=True):
        a = miembro_aleatorio(m, r, rng)
        malos_clave += clave_de(m, a) != clave_de(m, r)
        malos_valor += reducir(m, f_d(m, a)) != vals[c]
    fila["constancia_exacta_fallos_clave"] = malos_clave
    fila["constancia_exacta_fallos_valor"] = malos_valor
    # F constante en clases espectrales (teorema trivial) y recuentos
    por_n: dict = defaultdict(set)
    for c in cl:
        por_n[nesp[c]].add(vals[c])
    fila["F_constante_en_clase_espectral"] = all(len(s) == 1 for s in por_n.values())
    cero_n = tuple(tuple(0 for _ in range(phi(m))) for _ in range(m))
    fila["nu_d"] = len(por_n)
    fila["valores"] = len(set(vals.values()))
    fila["exceso"] = fila["nu_d"] - fila["valores"]
    ceros = {c for c in cl if not any(vals[c])}
    n_nulo = {c for c in cl if nesp[c] == cero_n}
    an = {c for c, r in zip(cl, reps, strict=True) if anulacion_predicha(m, r)}
    fila["ceros_F"] = len(ceros)
    fila["clases_N_nula"] = len(n_nulo)
    fila["clases_AN"] = len(an)
    fila["AN_sin_N_nula"] = len(an - n_nulo)  # teorema: debe ser 0
    fila["N_nula_sin_AN"] = len(n_nulo - an)  # completitud de AN: observado
    fila["ceros_con_N_no_nula"] = len(ceros - n_nulo)
    num = {c: numerico(m, vals[c]) for c in cl}
    fila["reales"] = sum(abs(z.imag) < 1e-6 for z in num.values())
    fila["imaginarios_puros"] = sum(
        abs(z.real) < 1e-6 and abs(z.imag) >= 1e-6 for z in num.values()
    )
    fila["racionales"] = len({v for v in vals.values() if not any(v[1:])})
    # Rd en las clases de unidades: F(a) + F(a₁..−a_d) = −m·μ^{d−1}
    rd = 0
    unid = [c for c in cl if c[0][-1] == 1 and m > 1]
    for c in unid:
        r = representante_d(m, c)
        rm = (*r[:-1], (-r[-1]) % m)
        suma = reducir(m, vecs[c] + f_d(m, rm))
        esperado = reducir(m, vec_exp(m, [0]) * (-m * mu(m) ** (d - 1)))
        rd += suma != esperado
    fila["Rd_fallos"] = rd
    fila["Rd_comprobadas"] = len(unid)
    # Gd: σ_k F(rep) = valor de la clase de k·rep
    por_clave = {k: vals[c] for k, c in zip(claves_rep, cl, strict=True)}
    gd = 0
    for c, r in zip(cl, reps, strict=True):
        for k in unidades(m):
            kr = tuple((k * x) % m for x in r)
            gd += reducir(m, galois(m, vecs[c], k)) != por_clave[clave_de(m, kr)]
    fila["Gd_fallos"] = gd
    return {"fila": fila, "valores": vals, "num": num, "nesp": nesp, "clases": cl}


def coincidencias_exceso(res: dict) -> list[tuple[complex, list]]:
    """Grupos de clases con el mismo valor de F_d pero distinta clase espectral."""
    grupos: dict = defaultdict(dict)
    for c in res["clases"]:
        grupos[res["valores"][c]].setdefault(res["nesp"][c], c)
    out = []
    for porn in grupos.values():
        if len(porn) > 1:
            c0 = next(iter(porn.values()))
            out.append((res["num"][c0], sorted(porn.values())))
    return out


def comprobar_paridad(m: int, d: int) -> dict[str, int]:
    """Lema P2 (m = 2k, k impar): F_d(a) = (−1)^{|a mod 2|}·Φ(a mod k) si a ≢ 0 (mod 2).
    Se comprueba cambiando solo la parte 2-ádica de cada representante."""
    _guarda(m)
    k = m // 2
    assert m % 2 == 0 and k % 2 == 1
    fallos = comprobadas = 0
    for c in clases_d(k, d) if k > 1 else [((1,) * d, 0)]:
        rep = representante_d(k, c) if k > 1 else (0,) * d
        ref = None
        for patron in itertools.product((0, 1), repeat=d):
            peso = sum(patron)
            if peso == 0:
                continue
            a = tuple(
                _crt([(x, k), (b, 2)]) if k > 1 else b for x, b in zip(rep, patron, strict=True)
            )
            v = f_d(m, a)
            if ref is None:
                ref = (peso, v)
                continue
            signo = (-1) ** (peso - ref[0])
            fallos += reducir(m, v) != reducir(m, signo * ref[1])
            comprobadas += 1
    return {"fallos": fallos, "comprobadas": comprobadas}


# ---------------------------------------------------------------- predicción para H-P20a (sin F)


def en_dominio_d3(m: int) -> bool:
    """D₃: 4 ∤ m, 9 ∤ m, sin p³ | m, y m libre de cuadrados si es par."""
    fs = dict(factores(m))
    if fs.get(2, 0) >= 2 or fs.get(3, 0) >= 2 or any(k >= 3 for k in fs.values()):
        return False
    return not (2 in fs and any(k >= 2 for k in fs.values()))


def nu3_predicho(m: int) -> int:
    """ν₃(m) en D₃: (1 + 2·[2 | m])·Π_{p impar} ℓ(p^k) + [∃ p² | m], ℓ(p) = p + 2,
    ℓ(p²) = p² + p + 3 (órbitas locales no anuladas por AN)."""
    assert en_dominio_d3(m)
    fs = dict(factores(m))
    out = 3 if 2 in fs else 1
    for p, k in fs.items():
        if p != 2:
            out *= p + 2 if k == 1 else p * p + p + 3
    return out + int(any(k == 2 for k in fs.values()))


def ceros_an_predichos(m: int, d: int = 3) -> int:
    """Número de clases de F_d a las que AN obliga a valer 0 (solo aritmética de clases)."""
    return sum(anulacion_predicha(m, representante_d(m, c)) for c in clases_d(m, d))


def omega_local(d: int, p: int, k: int) -> int:
    """Órbitas locales en Z_{p^k}^d: ω_d(p^k) = Σ_{j≤k} φ(p^j)·τ_d(p^{k−j})."""
    return sum(phi(p**j) * tau_k(d, p ** (k - j)) for j in range(k + 1))


def ceros_an_formula(m: int) -> int:
    """Clases AN de F₃ en D₃ (aritmética pura): σ₃(m) − Π_p (ω₃(p^k) − z(p^k)), z(p) = 0,
    z(p²) = p (las p órbitas locales [1|1|p; t] y [1|1|p²; 0])."""
    assert en_dominio_d3(m)
    resto = 1
    for p, k in factores(m):
        resto *= omega_local(3, p, k) - (p if k == 2 else 0)
    return sigma_d(3, m) - resto


# ------------------------------------------------ comprobaciones exactas por muestra


def comprobar_e3_exacto(m: int, rng: np.random.Generator) -> dict[str, int]:
    """E3 exacto en Z[η_m]: exhaustivo si m ≤ 10; si no, un (a, b, c) por estrato
    (mcd(a, m), mcd(b, m), mcd(c, m))."""
    _guarda(m)
    if m <= 10:
        trios = list(itertools.product(range(m), repeat=3))
    else:
        estratos: dict = defaultdict(list)
        for t in itertools.product(range(m), repeat=3):
            estratos[tuple(gcd(x, m) for x in t)].append(t)
        trios = [v[int(rng.integers(len(v)))] for _, v in sorted(estratos.items())]
    fallos = sum(reducir(m, espectro_cubo(m, t)) != reducir(m, formula_e3(m, *t)) for t in trios)
    return {"comprobados": len(trios), "fallos": fallos}


def comprobar_ed_exacto(m: int, d: int, rng: np.random.Generator) -> dict[str, int]:
    """Ed exacto (d ≥ 3): a_d unidad; un a por estrato = número de unidades en a₁..a_{d−1};
    y, si todas son unidades, también la forma m·Kl_{d−1}(−Πa)."""
    _guarda(m)
    us = unidades(m)
    fallos = comprobados = 0
    for nu in range(d):
        a = []
        for j in range(d - 1):
            if j < nu:
                a.append(us[int(rng.integers(len(us)))])
            else:
                no = [x for x in range(m) if gcd(x, m) > 1] or [0]
                a.append(no[int(rng.integers(len(no)))])
        a.append(us[int(rng.integers(len(us)))])
        lado = reducir(m, espectro_cubo_capas(m, tuple(a)))
        fallos += lado != reducir(m, formula_ed(m, tuple(a)))
        comprobados += 1
        if nu == d - 1:
            fallos += lado != reducir(m, formula_ed_unidades(m, tuple(a)))
            comprobados += 1
    return {"comprobados": comprobados, "fallos": fallos}


def comprobar_fp_espectral(m: int, n: int, d: int, rng: np.random.Generator) -> dict[str, int]:
    """FP espectral exacta, un a por estrato (mcd(a_k, m))_k."""
    _guarda(m)
    estratos: dict = defaultdict(list)
    for t in itertools.product(range(m), repeat=d):
        estratos[tuple(gcd(x, m) for x in t)].append(t)
    fallos = 0
    for _, v in sorted(estratos.items()):
        a = v[int(rng.integers(len(v)))]
        fallos += reducir(m, espectro_cubo(m, a)) != reducir(m, formula_fp(m, n, a))
    return {"comprobados": len(estratos), "fallos": fallos}


def f2_por_sombra(m: int, a: int, c: int) -> np.ndarray:
    """SO + E3 en d = 2: F(a, c) = Σ_{e | g} e·Σ_{y<m} y·K(y mod m/e, ac/e²; m/e)."""
    _guarda(m)
    g = gcd(gcd(a % m, c % m), m)
    v = np.zeros(m, dtype=np.int64)
    for e in divisores(g):
        n = m // e
        r = ((a % m) // e) * ((c % m) // e) % n
        for y in range(1, m):
            v += e * y * kloosterman(m, n, y % n, r)
    return v


def comprobar_sombra_exacta(m: int) -> dict[str, int]:
    """SO exacta en un representante de cada clase (g, t) de §14, contra la suma directa y contra
    `p18_nucleo.f_bruto` (base ζ = e^{2πi/m}: el coeficiente de ζ^{−e} es el de η^{e})."""
    _guarda(m)
    from scripts import p18_nucleo

    fallos = fallos_p18 = 0
    clases2 = [(g, t) for g in divisores(m) for t in range(max(m // g, 1))]
    for g, t in clases2:
        a, c = g % m, (g * t) % m
        directo = reducir(m, f_d(m, (a, c)))
        fallos += reducir(m, f2_por_sombra(m, a, c)) != directo
        p18 = p18_nucleo.f_bruto(m, a, c)
        fallos_p18 += reducir(m, p18[(-np.arange(m)) % m]) != directo
    return {"clases": len(clases2), "fallos": fallos, "fallos_contra_p18": fallos_p18}


def comprobar_t1d(m: int, d: int, rng: np.random.Generator) -> dict[str, int]:
    """T1d exacta: todas las clases si m ≤ 12; si no, una clase al azar por cada valor de g₁."""
    _guarda(m)
    cl = clases_d(m, d)
    if m > 12:
        por_g: dict = defaultdict(list)
        for c in cl:
            por_g[c[0][0]].append(c)
        cl = [v[int(rng.integers(len(v)))] for _, v in sorted(por_g.items())]
    fallos = 0
    for c in cl:
        r = representante_d(m, c)
        fallos += reducir(m, m_t1d(m, r)) != reducir(m, m * f_d(m, r))
    return {"comprobadas": len(cl), "fallos": fallos}


def comprobar_hd_unidades(m: int, d: int) -> dict[str, int]:
    """E_n(−s; b) = n·Kl_{d−1}(s̄·Πb; n) para b ∈ U_n^d (base de la forma de convolución de H^{(d)}),
    con n = m, todas las s ∈ U_m y un b fijo por cada t = Πb."""
    _guarda(m)
    fallos = comprobados = 0
    for t in unidades(m):
        b = [1] * (d - 1) + [t]
        for s in unidades(m):
            sb = pow(s, -1, m) if m > 1 else 0
            lado = reducir(m, _e_n(m, m, (-s) % m, b))
            pred = m * hiper_kloosterman(m, [1] * (d - 2) + [(sb * t) % m])
            fallos += lado != reducir(m, pred)
            comprobados += 1
    return {"comprobados": comprobados, "fallos": fallos}


def tiempos_utilidad(m: int = 60, d: int = 3, repeticiones: int = 5) -> dict:
    """Regla 9: método de referencia (FFT d-dimensional de numpy, todo el espectro) frente a la vía
    por clases (CL: un representante por clase, suma directa exacta). Mediana de `repeticiones`."""
    _guarda(m)
    v = exponentes_cubo(m, d).astype(np.float64)
    t_fft = []
    for _ in range(repeticiones):
        t = time.perf_counter()
        np.fft.fftn(v)
        t_fft.append(time.perf_counter() - t)
    reps = [representante_d(m, c) for c in clases_d(m, d)]
    t = time.perf_counter()
    vals = [f_d(m, r) for r in reps]
    t_cl = time.perf_counter() - t
    t = time.perf_counter()
    for x in vals:
        reducir(m, x)
    t_red = time.perf_counter() - t
    fft = np.fft.fftn(v)
    err = max(
        abs(fft[tuple(r)] - numerico(m, x)) / max(1.0, abs(fft[tuple(r)]))
        for r, x in zip(reps, vals, strict=True)
    )
    return {
        "m": m,
        "d": d,
        "fft_todo_s": float(np.median(t_fft)),
        "clases": len(reps),
        "clases_directo_s": t_cl,
        "reduccion_exacta_s": t_red,
        "error_relativo_max_fft": float(err),
    }


# ---------------------------------------------------------------- programa principal


def _escribir(nombre: str, filas: list[dict]) -> Path:
    ruta = DATOS / f"p20_cubos_color_{nombre}.csv"
    claves: list[str] = []
    for f in filas:
        for k in f:
            if k not in claves:
                claves.append(k)
    with ruta.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=claves)
        w.writeheader()
        w.writerows(filas)
    return ruta


def _cortes_coprimos(m: int) -> list[tuple[int, int]]:
    return [(a, m // a) for a in divisores(m) if 1 < a < m // a and gcd(a, m // a) == 1]


def main() -> None:
    t0 = time.time()
    rng = np.random.default_rng(SEMILLA)
    DATOS.mkdir(exist_ok=True)

    # 1. Fusión (exacta, exhaustiva en posiciones)
    filas = []
    for m in range(2, M_MAX + 1):
        for m1, m2 in _cortes_coprimos(m):
            for d in (2, 3, 4) if m <= D4_M_MAX else (2, 3):
                filas.append({"m": m, "m1": m1, "m2": m2, "d": d} | comprobar_fusion(m1, m2, d))
    _escribir("fusion", filas)
    print(f"[fusión] {len(filas)} casos; fallos =", sum(f["fallos_tcr_girado"] for f in filas))

    # 2. Fusión parcial (posiciones exhaustivas; espectro por muestra estratificada)
    filas = []
    for m in range(2, M_MAX + 1):
        for n, q in cortes_parciales(m):
            for d in (2, 3):
                fila = {"m": m, "n": n, "n_prima": q, "d": d} | comprobar_fusion_parcial(m, n, d)
                if n**d <= 30000:
                    esp = comprobar_fp_espectral(m, n, d, rng)
                    fila |= {
                        "espectro_comprobados": esp["comprobados"],
                        "espectro_fallos": esp["fallos"],
                    }
                filas.append(fila)
    _escribir("fusion_parcial", filas)
    filas = []
    for p in (2, 3, 5, 7):
        for d in (2, 3):
            r = rango_despliegue(p, d)
            pred = p**d if d == 2 else (rango_predicho_p2_d3(p) if p > 2 else 5)
            filas.append({"p": p, "m": p * p, "d": d, "rango_predicho": pred} | r)
    _escribir("despliegue", filas)
    print("[fusión parcial] hecho", round(time.time() - t0, 1), "s")

    # 3. Reducción por bloques
    filas = []
    for m in range(2, M_MAX + 1):
        for s in divisores(m):
            if 1 < s < m:
                for d in (2, 3):
                    for o in (0, 1):
                        filas.append(
                            {"m": m, "s": s, "d": d, "origen": o} | comprobar_rb(m, s, d, o)
                        )
    _escribir("rb", filas)
    print("[RB] hecho", round(time.time() - t0, 1), "s")

    # 4. Espectro: E3 (NTT exhaustiva + exacto), Ed (d = 2, 4 NTT; d = 4, 5 exacto) y sombra
    filas = []
    for m in range(2, M_MAX + 1):
        fila = {"m": m} | comprobar_e3_ntt(m)
        ex = comprobar_e3_exacto(m, rng)
        fila |= {"e3_exacto_comprobados": ex["comprobados"], "e3_exacto_fallos": ex["fallos"]}
        fila |= {"ed2_ntt_fallos": comprobar_ed_ntt(m, 2)["fallos_ed"]}
        if m <= D4_M_MAX:
            r4 = comprobar_ed_ntt(m, 4)
            fila |= {
                "ed4_ntt_fallos": r4["fallos_ed"],
                "sombra_3d_ntt_fallos": r4["fallos_sombra_d_menos_1"],
            }
        e4 = comprobar_ed_exacto(m, 4, rng)
        fila |= {"ed4_exacto_comprobados": e4["comprobados"], "ed4_exacto_fallos": e4["fallos"]}
        if m <= D5_M_MAX:
            e5 = comprobar_ed_exacto(m, 5, rng)
            fila |= {"ed5_exacto_comprobados": e5["comprobados"], "ed5_exacto_fallos": e5["fallos"]}
        so = comprobar_sombra_exacta(m)
        fila |= {f"sombra_exacta_{k}": v for k, v in so.items()}
        filas.append(fila)
    _escribir("espectro", filas)
    print("[espectro] hecho", round(time.time() - t0, 1), "s")

    # 5. Clases de F_d, T1d, Rd, Gd, AN y coincidencias
    filas, coinc, t1d = [], [], []
    for d, mmax in ((2, M_MAX), (3, M_MAX), (4, D4_M_MAX)):
        for m in range(2, mmax + 1):
            res = explorar_clases(m, d, rng)
            fila = res["fila"]
            if d == 3 and en_dominio_d3(m) and m >= 3:
                fila |= {
                    "en_D3": True,
                    "nu3_predicho": nu3_predicho(m),
                    "ceros_AN_formula": ceros_an_formula(m),
                }
            filas.append(fila)
            for z, grupo in coincidencias_exceso(res):
                coinc.append(
                    {
                        "d": d,
                        "m": m,
                        "re": round(z.real, 6),
                        "im": round(z.imag, 6),
                        "clases": grupo,
                    }
                )
            if (d == 3 and m <= 30) or (d == 4 and m <= 12) or (d == 2 and m <= 30):
                t1d.append({"d": d, "m": m} | comprobar_t1d(m, d, rng))
            print(
                f"[clases] d = {d}, m = {m}: {fila['valores']} valores", round(time.time() - t0, 1)
            )
    _escribir("clases", filas)
    _escribir("coincidencias", coinc)
    for d in (3, 4):
        for m in range(2, 31 if d == 3 else 13):
            t1d.append({"d": d, "m": m, "tipo": "Hd_unidades"} | comprobar_hd_unidades(m, d))
    _escribir("t1d", t1d)

    # 6. Paridad 2-ádica (m = 2k, k impar)
    filas = []
    for m in range(2, M_MAX + 1, 4):
        for d in (2, 3, 4) if m <= D4_M_MAX else (2, 3):
            filas.append({"m": m, "d": d} | comprobar_paridad(m, d))
    _escribir("paridad", filas)
    _escribir("tiempos", [tiempos_utilidad(60, 3), tiempos_utilidad(30, 4)])
    print("[total]", round(time.time() - t0, 1), "s")


if __name__ == "__main__":
    main()


# ------------------------------------------------ dominios propuestos (sin calcular F)


def dominio_h_p20a() -> list[int]:
    """Dominio propuesto de H-P20a: 61 ≤ m ≤ 200 con m ∈ D₃. Solo aritmética (no evalúa F)."""
    return [m for m in RESERVADOS_P20 if en_dominio_d3(m)]


def dominio_h_p20b() -> list[int]:
    """Dominio propuesto de H-P20b: primos 61 ≤ p ≤ 200 (d = 4). Solo aritmética."""
    return [m for m in RESERVADOS_P20 if len(factores(m)) == 1 and factores(m)[0][1] == 1]
