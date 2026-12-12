"""P11 · Demostraciones de H17: C1 (rango del cuadrado védico) y C2 (valores de su DFT).

Datos: SOLO los ya usados en H17. C1 se comprueba en m = 1..60 y C2 en los primos del dominio de
H17, p ∈ {5, 7, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47}. No se calcula ningún primo nuevo ni
ningún m > 60. No hay aleatoriedad (no hace falta semilla).

FORMULACIÓN
  Índices en Z_m = {0..m−1}. V0[i][j] = i·j mod m (C_m de Shi 2026), Z[i][j] = [m | i·j],
  Vm = V0 + m·Z (cuadrado védico con el 0 escrito como m). Para q | m, q > 1, d = m/q y
  u ∈ U_q (unidades mod q), la fila i = d·u de V0 es r_{q,u}(j) = d·(u·j mod q) y la de Z es
  z_q(j) = [q | j]; la fila 0 de V0 es nula y la de Z es 𝟙. Así, el conjunto de filas no nulas de V0
  es {r_{q,u}}.
  p primo impar, ζ = e^{−2πi/p} (el ω del script de H17) y π = ζ − 1.
  F(t) = Σ_{i,j} (ij mod p)·ζ^{i+tj} para t ∈ U_p = F_p^*.
  𝔮 = (π) es el primo de Z[ζ] sobre p, con v_𝔮(p) = p − 1.

TEOREMA C1′ (para todo m ≥ 1; no depende de Shi):  fila(Vm) = fila(V0) ⊕ ⟨𝟙⟩, luego
  rango(Vm) = rango(V0) + 1. Con el teorema 1.1 de Shi (2026) sale la fórmula de C1:
  rango(Vm) = ⌊(m−1)/2⌋ + d(m).
  Ingredientes: (a) la columna 0 de V0 es nula, así que 𝟙 ∉ fila(V0);
  (b) identidad (I): Σ_{u∈U_q} r_{q,u} = (m·φ(q)/2)·(𝟙 − z_q) para todo q | m, q > 1;
  (c) de (I): Σ_u (fila d·u de Vm) = (m·φ(q)/2)·(𝟙 + z_q), y 𝟙 = (fila 0 de Vm)/m.
  Prueba de (I), con d = m/q:
    si q | j, todos los sumandos son 0;
    si q ∤ j, sean g = mcd(j, q) y q′ = q/g > 1. Entonces u ↦ u·(j/g) mod q′ recorre U_{q′}
    φ(q)/φ(q′) veces, y Σ_{y∈U_{q′}} y = q′·φ(q′)/2. Así, Σ_u (u·j mod q) = g·(φ(q)/φ(q′))·
    q′φ(q′)/2 = q·φ(q)/2, y al multiplicar por d sale m·φ(q)/2.
  Generalización (verificada con PARI en m ≤ 60 y 9 valores de g): para m ≥ 2, con
  V_g = V0 + g·Z, rango(V_g) = rango(V0) + 1 si y solo si g ∉ {0, m/2}. Con g = m/2 las filas
  cumplen v(j) + v(−j) = m, y rango(V_{m/2}) = ⌈m/2⌉.

TEOREMA C2′ (para todo primo p ≥ 7):  2F(t) − p ≡ −(p/6)·t·π²  (mod 𝔮^{p+2}).
  t es un representante entero; el resultado solo depende de t mod p. En consecuencia,
  v_𝔮(2F(t) − p) = p + 1 y v_𝔮(F(t) − F(t′)) = p + 1 para t ≠ t′, así que los p − 1 valores F(t)
  son distintos.
  Contabilidad: 2F(t) − p = 2·Σ_{a impar} A_a·ω(t)^a, con A_a = c_{ω^{−a}}·G(ω^{−a})².
    a = 1: c ≡ −p/12 (mod p²) y G² ≡ π² (mod π³), luego 2·A_1·ω(t) ≡ −(p/6)·t·π²
      (valoración p+1);
    a = p−2: v = 2p − 4 ≥ p + 3 (aquí se usa p ≥ 7);
    3 ≤ a ≤ p−4 impar: v ≥ (p−1) + 2a ≥ p + 5.
  Refinamiento P6 (teorema VERIFICADO para p ≥ 7; prueba en informes/definiciones-formales.md §13
  e informes/2026-12-12-verificacion-p6.md): G(ω^{−1}) ≡ −π + π²/2 (mod π³), de donde
  2F(t) − p ≡ −(p/6)·t·(π² − π³) (mod 𝔮^{p+3}).
  Convención: G(χ) = Σ_x χ(x)ζ^x, sin signo menos.
  Ingredientes: (L3) F(t) = p/2 + Σ_{χ impar} c_χ·G(χ)²·χ̄(t), con G(χ) = Σ_x χ(x)ζ^x y
  c_χ = (1/(p−1))·Σ_{x=1}^{p−1} x·χ̄(x); (L4) congruencia de Stickelberger
  G(ω^{−a}) ≡ −π^a/a! (mod π^{a+1}), con ω el carácter de Teichmüller; (L5) c_{ω^{−a}} es una
  unidad solo si a = p−2, y Σ_x x·ω(x) ≡ p/12 (mod p²).
  Prueba elemental de esto último, del verificador (no hace falta Kummer): sea y = x^p ≡ ω(x)
  (mod p²) y x = y + p·e. Como p − 1 ∤ 2, Σ y² ≡ Σ ω(x)² = 0; así Σ x² ≡ 2p·Σ ye y
  Σ x·y ≡ p·Σ ye, de modo que Σ x^{p+1} = Σ x·y ≡ ½·Σ x² = ½·(p−1)p(2p−1)/6 ≡ p/12 (mod p²).
  En p = 5, los caracteres ω y ω^{−1} empatan en valoración (2p − 4 = p + 1), y
  2F(t) − 5 ≡ −5π²·(t + 2/t) (mod 𝔮^7): el término principal es invariante por la involución
  t ↦ 2/t, que intercambia restos {1, 4} y no restos {2, 3}. La igualdad exacta F(t) = F(2/t)
  se comprueba en Z[ζ_5]. «F(1) = 5φ» vale para ζ = e^{±2πi/5}; la igualdad F(1) = F(2) no depende
  del encaje.
PROPOSICIÓN A («todo o nada»): si F(t) = F(t′) con t′/t = h no cuadrado, Galois da F(hs) = F(s)
  para todo s del coset; por eso en p = 5 coinciden a la vez F(1) = F(2) y F(3) = F(4).
PROPOSICIÓN B (p ≡ 3 mod 4, incluido p = 3; sin Kummer; versión completa del verificador):
  supongamos F(t₀) = F(h·t₀) con h ≠ 1. Galois extiende la igualdad a t₀·QR, y la reflexión
  F(t) + F(−t) = p la extiende a −t₀·QR = t₀·NQR, es decir, a todo F_p^*. Por L3 y la independencia
  de los caracteres, c_χ·G(χ)²·(1 − χ̄(h)) = 0 para todo χ impar. Con χ = ω (c_ω ≡ 1 mod p y
  G(ω) ≠ 0) se obtiene h = 1: contradicción.

Qué comprueba el script (todo exacto salvo el bloque «complejo»):
  C1: (a), (I), la versión para Vm y los rangos sobre Z con FLINT (Vm, V0, [V0; 𝟙], [Vm; V0]).
  C2: reflexión F(t) + F(−t) = p; Galois σ_a F(t) = F(a²t); L3 en C (mpmath) y en Z_p (mod p^N);
      L4 y L5 en Z_p; congruencia de C2′ coeficiente a coeficiente en la base de potencias de π;
      v_𝔮 de todas las diferencias; normas N_{K/Q}(F(1) − F(s)) por determinantes; grado de los
      polinomios mínimos; p = 5 exacto.

Uso: .venv/bin/python -m scripts.p11_demostraciones_c1_c2
Salida: datos/p11_demostraciones_c1_c2.csv
"""

from __future__ import annotations

import csv
from math import comb, factorial, gcd
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "datos" / "p11_demostraciones_c1_c2.csv"
MS = list(range(1, 61))  # C1: solo m ≤ 60 (ya usados)
PS = [5, 7, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]  # C2: dominio de H17, sin primos nuevos
N_PADICO = 6  # precisión p-ádica (mod p^6): basta para valoraciones < 6(p−1)
DPS = 40  # dígitos de mpmath en la comprobación compleja de L3
TOL = 1e-25  # tolerancia de esa comprobación (40 dígitos, sumas de ≤ 46² términos de módulo ≤ p²)

Fila = dict[str, object]


def fila(bloque: str, n: int, comprobacion: str, obs: object, esp: object, ok: bool) -> Fila:
    return {"bloque": bloque, "n": n, "comprobacion": comprobacion, "observado": obs,
            "esperado": esp, "ok": ok}  # fmt: skip


# ---------------------------------------------------------------------------
# Aritmética elemental
# ---------------------------------------------------------------------------


def phi(n: int) -> int:
    return sum(1 for u in range(1, n + 1) if gcd(u, n) == 1)


def divisores(n: int) -> list[int]:
    return [q for q in range(1, n + 1) if n % q == 0]


def raiz_primitiva(p: int) -> int:
    """Menor raíz primitiva módulo el primo p."""
    m, primos, d = p - 1, [], 2
    while d * d <= m:
        if m % d == 0:
            primos.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        primos.append(m)
    return next(g for g in range(2, p) if all(pow(g, (p - 1) // q, p) != 1 for q in primos))


def val_p(x: int, p: int, tope: int = 10**9) -> int:
    """Valoración p-ádica de x, truncada en ``tope`` (x = 0 devuelve ``tope``)."""
    if x == 0:
        return tope
    k = 0
    while x % p == 0 and k < tope:
        x //= p
        k += 1
    return k


# ---------------------------------------------------------------------------
# C1
# ---------------------------------------------------------------------------


def rango(filas: list[list[int]], m: int) -> int:
    import flint

    return int(flint.fmpz_mat(len(filas), m, [x for f in filas for x in f]).rank())


def comprobar_c1(m: int) -> list[Fila]:
    V0 = [[(i * j) % m for j in range(m)] for i in range(m)]
    Vm = [[m if (i * j) % m == 0 else (i * j) % m for j in range(m)] for i in range(m)]
    uno = [1] * m
    out: list[Fila] = []
    # (a) columna 0 de V0 nula
    out.append(fila("C1", m, "columna 0 de V0 nula", all(f[0] == 0 for f in V0), True,
                    all(f[0] == 0 for f in V0)))  # fmt: skip
    # (I) y su versión para Vm, para cada q | m, q > 1
    ok_i = ok_vm = True
    for q in divisores(m):
        if q == 1:
            continue
        dd = m // q
        U = [u for u in range(1, q) if gcd(u, q) == 1]
        zq = [1 if j % q == 0 else 0 for j in range(m)]
        s0 = [sum(V0[dd * u][j] for u in U) for j in range(m)]
        sm = [sum(Vm[dd * u][j] for u in U) for j in range(m)]
        # 2·Σ = m·φ(q)·(1 ∓ z_q), para quedarse en enteros
        ok_i &= all(2 * s0[j] == m * phi(q) * (1 - zq[j]) for j in range(m))
        ok_vm &= all(2 * sm[j] == m * phi(q) * (1 + zq[j]) for j in range(m))
    out.append(fila("C1", m, "identidad (I) para todo q|m", ok_i, True, ok_i))
    out.append(fila("C1", m, "identidad (I) en Vm: (mφ/2)(1+z_q)", ok_vm, True, ok_vm))
    r0, rm = rango(V0, m), rango(Vm, m)
    r0u, rmv = rango(V0 + [uno], m), rango(Vm + V0, m)
    shi = (m - 1) // 2 + len(divisores(m)) - 1
    out.append(fila("C1", m, "rango V0 = Shi", r0, shi, r0 == shi))
    out.append(fila("C1", m, "rango Vm = rango V0 + 1", rm, r0 + 1, rm == r0 + 1))
    out.append(fila("C1", m, "rango [V0; 1] = rango V0 + 1 (1 ∉ fila(V0))", r0u, r0 + 1,
                    r0u == r0 + 1))  # fmt: skip
    out.append(fila("C1", m, "rango [Vm; V0] = rango Vm (fila(V0) ⊂ fila(Vm))", rmv, rm,
                    rmv == rm))  # fmt: skip
    return out


# ---------------------------------------------------------------------------
# C2: aritmética exacta en Z[ζ] (ζ = e^{−2πi/p}) y en la base de potencias de π = ζ − 1
# ---------------------------------------------------------------------------


def coef_f(p: int, t: int) -> list[int]:
    """Coeficientes de F(t) en 1, ζ, …, ζ^{p−1} (sin reducir)."""
    v = [0] * p
    for i in range(p):
        for j in range(p):
            v[(i + t * j) % p] += (i * j) % p
    return v


def reducir(v: list[int], p: int) -> list[int]:
    """De longitud p (exponentes mod p) a la base 1..ζ^{p−2}, usando Φ_p(ζ) = 0."""
    c = v[p - 1]
    return [v[k] - c for k in range(p - 1)]


def galois(v: list[int], a: int, p: int) -> list[int]:
    """σ_a(ζ) = ζ^a sobre un vector de longitud p."""
    w = [0] * p
    for k, c in enumerate(v):
        w[(a * k) % p] += c
    return w


def mul_ciclotomico(x: list[int], y: list[int], p: int) -> list[int]:
    """Producto en Z[ζ] de dos vectores reducidos (longitud p−1)."""
    w = [0] * p
    for i, a in enumerate(x):
        if a:
            for j, b in enumerate(y):
                w[(i + j) % p] += a * b
    return reducir(w, p)


def base_pi(v: list[int], p: int) -> list[int]:
    """Vector reducido (base ζ^k, k ≤ p−2) → base π^k, k ≤ p−2, exacta sobre Z (ζ = 1 + π)."""
    b = [0] * (p - 1)
    for k, c in enumerate(v):
        if c:
            for r in range(k + 1):
                b[r] += c * comb(k, r)
    return b


def val_q(b: list[int], p: int) -> int | None:
    """v_𝔮 de Σ b_k π^k (b_k ∈ Z): min_k (k + (p−1)·v_p(b_k)). None si el elemento es 0."""
    if not any(b):
        return None
    return min(k + (p - 1) * val_p(c, p) for k, c in enumerate(b) if c)


def matriz_mult(x: list[int], p: int):
    """Matriz de la multiplicación por x en la base 1..ζ^{p−2} (para normas y polinomios)."""
    import flint

    cols = []
    for k in range(p - 1):
        e = [0] * (p - 1)
        e[k] = 1
        cols.append(mul_ciclotomico(x, e, p))
    return flint.fmpz_mat([[cols[k][r] for k in range(p - 1)] for r in range(p - 1)])


# ---------------------------------------------------------------------------
# C2: modelo p-ádico Z_p[π]/(Φ_p(1+π)) mod p^N, con caracteres de Teichmüller
# ---------------------------------------------------------------------------


class Padico:
    """Elementos Σ_{k<p−1} b_k π^k con b_k ∈ Z/p^N. π^{p−1} = −Σ_{k<p−1} C(p, k+1)·π^k."""

    def __init__(self, p: int, N: int) -> None:
        self.p, self.N, self.mod = p, N, p**N
        self.red = [comb(p, k + 1) % self.mod for k in range(p - 1)]

    def reducir(self, poly: list[int]) -> list[int]:
        p, mod = self.p, self.mod
        poly = [c % mod for c in poly]
        for dgr in range(len(poly) - 1, p - 2, -1):
            c = poly[dgr]
            if c:
                poly[dgr] = 0
                base = dgr - (p - 1)
                for k in range(p - 1):
                    poly[base + k] = (poly[base + k] - c * self.red[k]) % mod
        return (poly + [0] * (p - 1))[: p - 1]

    def mul(self, a: list[int], b: list[int]) -> list[int]:
        w = [0] * (2 * self.p - 3)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    w[i + j] += x * y
        return self.reducir(w)

    def zeta_pot(self, x: int) -> list[int]:
        return self.reducir([comb(x, k) for k in range(x + 1)])

    def teich(self, x: int) -> int:
        return pow(x, self.p ** (self.N - 1), self.mod)

    def val(self, b: list[int]) -> int:
        """v_π (truncada en (p−1)·N si todos los coeficientes son ≡ 0 mod p^N)."""
        return min(k + (self.p - 1) * val_p(c % self.mod, self.p, self.N) for k, c in enumerate(b))


def comprobar_padico(p: int, Fpi: dict[int, list[int]]) -> list[Fila]:
    """L4 (Stickelberger), L5 (tamaño de c, Kummer), valoraciones de a_χ y L3 mod p^N."""
    Z = Padico(p, N_PADICO)
    mod = Z.mod
    out: list[Fila] = []
    zp = {x: Z.zeta_pot(x) for x in range(1, p)}
    G: dict[int, list[int]] = {}
    ok_st = True
    for a in range(p - 1):
        g = [0] * (p - 1)
        for x in range(1, p):
            w = pow(Z.teich(x), (p - 1 - a) % (p - 1), mod)  # ω^{−a}(x)
            g = [(gi + w * zi) % mod for gi, zi in zip(g, zp[x], strict=True)]
        G[a] = g
        lead = (-pow(factorial(a), -1, p)) % p
        ok_st &= Z.val(g) == a and g[a] % p == lead and all(g[k] % p == 0 for k in range(a))
    out.append(fila("C2-L4", p, "G(ω^-a) ≡ −π^a/a! mod π^(a+1), a=0..p−2", ok_st, True, ok_st))
    inv = pow(p - 1, -1, mod)
    c = {a: inv * sum(x * pow(Z.teich(x), a, mod) for x in range(1, p)) % mod for a in range(p - 1)}
    ok_c = all((val_p(c[a], p, N_PADICO) == 0) == (a == p - 2) for a in range(p - 1))
    out.append(fila("C2-L5", p, "c_{ω^-a} unidad ⟺ a = p−2", ok_c, True, ok_c))
    kum_t = sum(x * Z.teich(x) for x in range(1, p)) % p**2
    kum_e = p * pow(12, -1, p) % p**2
    kum_i = sum(x ** (p + 1) for x in range(1, p)) % p**2  # vía entera independiente
    out.append(fila("C2-L5", p, "Σ x·ω(x) ≡ p/12 mod p² (y Σ x^(p+1))", (kum_t, kum_i), kum_e,
                    kum_t == kum_e == kum_i))  # fmt: skip
    A = {a: [(c[a] * y) % mod for y in Z.mul(G[a], G[a])] for a in range(1, p - 1, 2)}
    vals = {a: Z.val(A[a]) for a in A}
    if p >= 7:
        ok_v = vals[1] == p + 1 and vals[p - 2] == 2 * p - 4
        ok_v &= all(vals[a] >= p - 1 + 2 * a for a in A if a not in (1, p - 2))
        esp = "v(a_{ω^-1}) = p+1, v(a_ω) = 2p−4, resto ≥ p−1+2a"
    else:
        ok_v = vals[1] == vals[p - 2] == p + 1
        esp = "p = 5: empate v(a_{ω^-1}) = v(a_ω) = 6"
    out.append(fila("C2-val", p, "valoraciones de a_χ", sorted(vals.items()), esp, ok_v))
    ok_l3 = True
    for t in range(1, p):
        dos_d = [0] * (p - 1)
        for a, Aa in A.items():
            w = 2 * pow(Z.teich(t), a, mod)  # 2·χ̄(t) con χ = ω^{−a}
            dos_d = [(s + w * y) % mod for s, y in zip(dos_d, Aa, strict=True)]
        objetivo = [(2 * y) % mod for y in Fpi[t]]
        objetivo[0] = (objetivo[0] - p) % mod
        ok_l3 &= dos_d == objetivo
    out.append(fila("C2-L3", p, f"2F(t)−p = 2Σ a_χ χ̄(t) mod p^{N_PADICO} (todo t)", ok_l3, True,
                    ok_l3))  # fmt: skip
    return out


def comprobar_complejo(p: int, Fz: dict[int, list[int]]) -> list[Fila]:
    """L3 en C con caracteres complejos (generador g = raíz primitiva mínima)."""
    import mpmath as mp

    mp.mp.dps = DPS
    g = raiz_primitiva(p)
    log = {pow(g, e, p): e for e in range(p - 1)}
    z = [mp.exp(-2j * mp.pi * k / p) for k in range(p)]

    def chi(k: int, x: int):
        return mp.exp(2j * mp.pi * k * log[x] / (p - 1))

    coef = {}
    for k in range(1, p - 1, 2):  # χ_k impar ⟺ k impar
        Gk = mp.fsum(chi(k, x) * z[x] for x in range(1, p))
        ck = mp.fsum(x * mp.conj(chi(k, x)) for x in range(1, p)) / (p - 1)
        coef[k] = ck * Gk**2
    err = mp.mpf(0)
    for t in range(1, p):
        Ft = mp.fsum(c * z[e] for e, c in enumerate(Fz[t]))
        Dt = mp.fsum(coef[k] * mp.conj(chi(k, t)) for k in coef)
        err = max(err, abs(Ft - mp.mpf(p) / 2 - Dt))
    out = [fila("C2-L3", p, "F(t) = p/2 + Σ c_χ G(χ)² χ̄(t) en C", float(err), f"< {TOL}",
                err < TOL)]  # fmt: skip
    if p == 5:
        # g = 2, χ_1(2) = i; a_χ = (5√5/4)(1+i)
        esp = 5 * mp.sqrt(5) / 4 * (1 + 1j)
        e5 = abs(coef[1] - esp)
        out.append(fila("C2-p5", 5, "a_χ (χ(2)=i) = (5√5/4)(1+i)", float(e5), f"< {TOL}",
                        e5 < TOL))  # fmt: skip
        phi_aurea = (1 + mp.sqrt(5)) / 2
        F1 = mp.fsum(c * z[e] for e, c in enumerate(Fz[1]))
        e1 = abs(F1 - 5 * phi_aurea)
        out.append(fila("C2-p5", 5, "F(1) = 5φ (numérico)", float(e1), f"< {TOL}", e1 < TOL))
    return out


def comprobar_c2(p: int) -> list[Fila]:
    import flint

    out: list[Fila] = []
    n = (p - 1) // 2
    Fz = {t: coef_f(p, t) for t in range(1, p)}  # base ζ^0..ζ^{p−1}
    Fr = {t: reducir(Fz[t], p) for t in Fz}  # base reducida
    Fpi = {t: base_pi(Fr[t], p) for t in Fz}  # base de potencias de π
    # Reflexión y Galois (exacto)
    ok_ref = all(
        [x + y for x, y in zip(Fr[t], Fr[p - t], strict=True)] == [p] + [0] * (p - 2) for t in Fz
    )
    out.append(fila("C2", p, "F(t) + F(−t) = p (exacto)", ok_ref, True, ok_ref))
    ok_gal = all(
        reducir(galois(Fz[t], a, p), p) == Fr[(a * a * t) % p] for t in Fz for a in range(1, p)
    )
    out.append(fila("C2", p, "σ_a F(t) = F(a²t) (exacto)", ok_gal, True, ok_gal))
    out += comprobar_complejo(p, Fz)
    out += comprobar_padico(p, Fpi)
    # Congruencia de C2′ coeficiente a coeficiente: 2F(t) − p = Σ b_k π^k
    p2, inv6 = p * p, pow(6, -1, p * p)
    ok_cong = True
    for t in Fz:
        b = [2 * x for x in Fpi[t]]
        b[0] -= p
        if p >= 7:
            ok_cong &= b[0] % p2 == 0 and b[1] % p2 == 0 and (b[2] + p * t * inv6) % p2 == 0
            ok_cong &= all(x % p == 0 for x in b[3:])
        else:  # p = 5: 2F(t) − 5 ≡ −5π²(t/6 + 2/t) mod 𝔮^7
            ok_cong &= b[0] % 25 == 0 and b[1] % 25 == 0 and all(x % 5 == 0 for x in b[3:])
            ok_cong &= (b[2] + 5 * (t * inv6 + 2 * pow(t, -1, 25))) % 25 == 0
    esp = "b0≡b1≡0, b2≡−pt/6 (mod p²); bk≡0 (mod p), k≥3"
    if p == 5:
        esp = "p=5: b2 ≡ −5(t/6 + 2/t) mod 25"
    etiqueta = (
        "2F(t) − p ≡ −(p/6)·t·π² mod 𝔮^(p+2)"
        if p >= 7
        else "p = 5 (C2′ no aplica): 2F(t) − 5 ≡ −5π²(t/6 + 2/t) mod 𝔮⁷"
    )
    out.append(fila("C2′", p, etiqueta, ok_cong, esp, ok_cong))
    # v_𝔮 de todas las diferencias
    vs: dict[str, int] = {}
    for t in range(1, p):
        for s in range(t + 1, p):
            v = val_q([x - y for x, y in zip(Fpi[t], Fpi[s], strict=True)], p)
            clave = "inf" if v is None else str(v)
            vs[clave] = vs.get(clave, 0) + 1
    if p >= 7:
        ok_v = vs == {str(p + 1): (p - 1) * (p - 2) // 2}
        esp_v: object = {str(p + 1): (p - 1) * (p - 2) // 2}
    else:
        ok_v = vs == {"inf": 2, "6": 4}
        esp_v = {"inf": 2, "6": 4}
    out.append(fila("C2′", p, "v_q(F(t) − F(t′)), t<t′ (recuento)", vs, esp_v, ok_v))
    distintos = len({tuple(Fr[t]) for t in Fr})
    out.append(fila("C2′", p, "n.º de valores distintos", distintos, p - 1 if p != 5 else 2,
                    distintos == (p - 1 if p != 5 else 2)))  # fmt: skip
    # Normas por determinantes: det(mult. por x) = N_{Q(ζ)/Q}(x) = N_{K/Q}(x)²
    if p >= 7:
        vn = {val_p(abs(int(matriz_mult([x - y for x, y in zip(Fr[1], Fr[s], strict=True)],
                                        p).det())), p) for s in range(2, p)}  # fmt: skip
        out.append(fila("C2′", p, "v_p N_{Q(ζ)/Q}(F(1) − F(s)), s=2..p−1", sorted(vn), [p + 1],
                        vn == {p + 1}))  # fmt: skip
    # Polinomios mínimos de F(1) y F(g), g = menor no resto
    g = next(x for x in range(2, p) if pow(x, n, p) == p - 1)
    pols = []
    ok_grado = True
    for t in (1, g):
        _, fac = matriz_mult(Fr[t], p).charpoly().factor()
        ok_grado &= len(fac) == 1 and fac[0][1] == 2 and fac[0][0].degree() == n
        pols.append(fac[0][0])
    iguales = pols[0] == pols[1]
    out.append(fila("C2-Galois", p, "grado P_1 = grado P_g = (p−1)/2", ok_grado, True, ok_grado))
    out.append(fila("C2-Galois", p, "P_1 = P_g (g no resto)", iguales, p == 5, iguales == (p == 5)))
    if p == 5:
        x = flint.fmpz_poly([0, 1])
        esp_p = x**2 - 5 * x - 25
        out.append(fila("C2-p5", 5, "P_1 = x² − 5x − 25", str(pols[0]), str(esp_p),
                        pols[0] == esp_p))  # fmt: skip
        dif = all(Fr[t] == Fr[(2 * pow(t, -1, 5)) % 5] for t in range(1, 5))
        out.append(fila("C2-p5", 5, "F(t) = F(2/t) exacto en Z[ζ_5]", dif, True, dif))
        e = [2 * y for y in Fr[1]]
        e[0] -= 5
        cuad = mul_ciclotomico(e, e, 5)
        out.append(fila("C2-p5", 5, "(2F(1) − 5)² = 125 exacto", cuad, [125, 0, 0, 0],
                        cuad == [125, 0, 0, 0]))  # fmt: skip
        u = {t: (t + 2 * pow(t, -1, 5)) % 5 for t in range(1, 5)}
        out.append(fila("C2-p5", 5, "u(t) = t + 2/t mod 5 (término principal)", u,
                        {1: 3, 2: 3, 3: 2, 4: 2}, u == {1: 3, 2: 3, 3: 2, 4: 2}))  # fmt: skip
    return out


def main() -> None:
    filas: list[Fila] = []
    for m in MS:
        filas += comprobar_c1(m)
    for p in PS:
        filas += comprobar_c2(p)
    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    with SALIDA.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)
    fallos = [f for f in filas if not f["ok"]]
    por_bloque: dict[str, list[int]] = {}
    for f in filas:
        b = por_bloque.setdefault(str(f["bloque"]), [0, 0])
        b[0] += 1
        b[1] += int(bool(f["ok"]))
    for b, (tot, ok) in por_bloque.items():
        print(f"{b:10s} {ok}/{tot}")
    print("Fallos:", fallos or "ninguno")
    print(f"Salida: {SALIDA.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
