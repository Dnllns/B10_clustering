"""P19 · El fallo de H24 en m = 1183 = 7·13²: herencia de la reflexión y clasificación de las
coincidencias forzadas por T1 + LD + R (+ antiperiodicidad) en las clases con g > 1.

Origen: H24 (`prereg/h24`, resultados en 444db95) refutó C1 en m = 1183, donde las 6 clases
[13, 13j], j = 1..6, valen 184 548. Los otros 389 módulos de H24 cumplen C1.

NOTACIÓN (la de informes/definiciones-formales.md §14 y §15; un símbolo, un significado):
  F(a, c) es el valor en el PAR (a, c); F[g, t] = F(g, g·t) es el valor en la CLASE (g, t).
  n₀ = m/g. H_n(r) = Σ_{u∈U_n} η_n^{r·ū}/(η_n^u − 1), η_n = e^{−2π₀i/n}. μ, φ, c_n de siempre.
  En una clase [g, t]: h = mcd(t, n₀) (h = n₀ si t ≡ 0), L₀ = n₀/h (NIVEL SUPERIOR) y
    x₀ = t/h mod L₀ ∈ U_{L₀}. La FAMILIA (g, h) es el conjunto de las φ(L₀) clases [g, h·x],
    x ∈ U_{L₀} (las familias parten las σ(m) clases).
  Para un primo p | m: α_p = v_p(n₀), γ_p = v_p(g) (α_p + γ_p = v_p(m)).
  Q[U_L] es el álgebra de grupo; [u] es el elemento básico; N_K = Σ_{k∈K}[k] para K ≤ U_L.
  ψ(n) = φ(n)/n = Π_{ℓ|n}(1 − 1/ℓ).

LEMA LDg (LD generalizada). Si n ≥ 2, e | n, n′ = n/e ≥ 2 y s ∈ Z:
  H_n(e·s) = Σ_{f | e, f libre de cuadrados, mcd(f, n′) = 1} μ(f)·(e/f)·H_{n′}(f̄·s),
  con f̄ = f⁻¹ mod n′ (con e primo es LD de §14). Demostración en §15.9 del informe;
  comprobación exacta en `ldg_exacta` (n ≤ 60).

T1 POR NIVELES. Para d | g con n₀d > 1 sean e_d = mcd(t·d², n₀·d), L_d = n₀d/e_d y s_d = t·d²/e_d.
  F[g, t] = m²·Σ_{d|g} T_d + [g = m]·m²(m−1)/2, con
    T_d = −φ(n₀d)/(2n₀d)                                    si L_d = 1,
    T_d = (1/L_d)·Σ_{f | e_d libre de cuadrados, (f, L_d)=1} (μ(f)/f)·H_{L_d}(f̄·s_d)   si L_d ≥ 2.
  (T1 + LDg: (1/(n₀d))·μ(f)·(e_d/f) = μ(f)/(f·L_d).)

FACTOR LOCAL. Si p | m, p ∤ L₀ (es decir, p^{α_p} | t), entonces L_d no depende de v_p(d) y la suma
  sobre v_p(d) = δ ∈ [0, γ] y sobre f_p ∈ {1, p} actúa en Q[U_L] como
    P_p = Σ_{δ=0}^{γ} ([p^δ] − [α + δ ≥ 1]·p⁻¹·[p^{δ−1}]).
  Si α ≥ 1: P_p = [p^γ] + (1 − 1/p)·Σ_{δ<γ}[p^δ] − p⁻¹·[p⁻¹].
LEMA NORMA. Si α_p ≥ 1, r = ord_L(p) y γ_p ≡ −1 (mod r), entonces P_p = ((γ+1)(p−1)/(p·r))·N_⟨p⟩.

TEOREMA HR (herencia de la reflexión). Sea [g, t] una clase con L₀ ≥ 3 y sea
    S = {p | m primo : p ∤ L₀, α_p ≥ 1, ord_{L₀}(p) ≥ 2, γ_p ≡ −1 (mod ord_{L₀}(p))},
    K = ⟨S⟩ ≤ U_{L₀}.
  (a) F[g, h·x] = F[g, h·x·k] para todo x ∈ U_{L₀} y todo k ∈ K.
  (b) Si −1 ∈ K, las φ(L₀) clases de la familia tienen el mismo valor, que es el racional
        F = m²·Σ_{d|g} T_d^Q + [g = m]·m²(m−1)/2,
      con T_d^Q = −φ(n₀d)/(2n₀d) si L_d = 1 y T_d^Q = −(μ(L_d)/(2L_d))·Π_{ℓ | e_d, ℓ ∤ L_d}(1 − 1/ℓ)
      si L_d ≥ 2.
  Caso de 1183: m = 7·13², g = 13, h = 13, L₀ = 7, S = {13}, 13 ≡ −1 (mod 7): K = {±1},
    F[13, 13j] = m·p·(p−1) = 1183·13·12 = 184 548.
PROPOSICIÓN 𝔮 (familia [p, pj] en m = q·p², q ≥ 7 primo, p ≠ q primo). Con E(j) =
  (p−1)·H_q(j) − H_q(p̄·j) + p·H_q(p·j) se tiene F[p, pj] = p³q·E(j), y por C2′:
  E(j₁) − E(j₂) ≡ −(π_q²/12)·(j₁ − j₂)·(p−1)(p+1)²/p (mod 𝔮³). Así, las q − 1 clases [p, pj],
  j ∈ U_q, tienen valores distintos dos a dos si p ≢ ±1 (mod q) (valoración 2) y si p ≡ 1
  (E = 2(p−1)·H_q(j) y C2′); si p ≡ −1 son todas iguales. Se comprueba en `qadico` (q ≤ 59).
MECANISMO B (clases racionales). Toda clase con L₀ ≤ 2, o de una familia con −1 ∈ K, tiene valor
  racional explícito (`valor_racional`). Dos de ellas coinciden si y solo si coinciden esos
  racionales. Para t ≡ 0 y g ≠ m: F[g, 0] = −(m²ψ(m)/2)·Π_ℓ A_ℓ(γ_ℓ), con A_ℓ(γ) = γ + 1 si
  γ < v_ℓ(m) y A_ℓ(v_ℓ(m)) = v_ℓ(m) + ℓ/(ℓ−1). Si p² | m y q² | m (p ≠ q), F[p, 0] = F[q, 0].

MODELO LIBRE (`expresion_libre`): cada F[g, t] como combinación de 1 y de los símbolos
  X_{L,x} = H_L(x) (L ≥ 3 impar, o 4 | L; x ∈ U_L módulo R y la antiperiodicidad), con
  H_2(1) = 1/2, H_n(0) = −φ(n)/2 y, si L = 2L′ con L′ ≥ 3 impar, H_L(x) = −2H_{L′}(2̄x) + H_{L′}(4̄x)
  (antiperiodicidad + LD). Usa solo identidades demostradas; dos clases con la misma expresión
  tienen el mismo valor (teorema). N_libre(m) es el número de expresiones distintas.
FÓRMULA CERRADA (`n_formula`): Σ_{familias no racionales} [U_{L₀} : K] + #(valores racionales
  distintos). Debe coincidir con N_libre en todo módulo comprobado (lo hace en los usados).

CONJETURA C1″ (dominio D″ = {m > 1 : mcd(m, 30) = 1} ∪ {m = 2k : k impar, libre de cuadrados,
  mcd(k, 15) = 1, k ≥ 7}): F toma exactamente N_formula(m) valores distintos, y ningún valor es 0.
  En particular, si m ∈ D″ no cumple ninguna condición de la lista (HR o B), toma σ(m) valores.

REGLA DE DOMINIO (2026-12-13): no se calcula nada (ni F, ni H_n, ni el modelo libre, ni la fórmula)
  fuera de USADOS = {m ≤ 60} ∪ H23 ∪ H24 (390) ∪ {539, 1001, 1309, 2002} ∪ {m ≤ 500 con
  mcd(m, 30) = 1} ∪ los módulos del verificador de H24 (75, 36, 392, 5819, 5887, 8281, 11767, 13013,
  15379, 20339, 137917 y 142373). `_guarda(m)` es la primera instrucción de toda función que
  depende de m. H_n solo se evalúa con n ≤ 60. Los módulos nuevos quedan para H25.

Semilla: no hay azar. Uso: .venv/bin/python -m scripts.p19_fallo_1183
Salidas: datos/p19_fallo_1183_modulos.csv, datos/p19_fallo_1183_exacto.csv y
  datos/p19_fallo_1183_qadico.csv.
"""

from __future__ import annotations

import csv
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import gcd
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SAL_MOD = RAIZ / "datos" / "p19_fallo_1183_modulos.csv"
SAL_EXA = RAIZ / "datos" / "p19_fallo_1183_exacto.csv"
SAL_QAD = RAIZ / "datos" / "p19_fallo_1183_qadico.csv"
M_FALLO = 1183
VALOR_FALLO = 184_548
N_MAX_H = 60  # H_n solo con n ≤ 60
VERIFICADOR_H24 = (75, 36, 392, 5819, 5887, 8281, 11767, 13013, 15379, 20339, 137917, 142373)

Expr = tuple[tuple[tuple[int, int], Fraction], ...]

# ---------------------------------------------------------------- aritmética (sin guarda)


@cache
def factores(n: int) -> dict[int, int]:
    out: dict[int, int] = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


@cache
def divisores(n: int) -> tuple[int, ...]:
    ds = [1]
    for p, a in factores(n).items():
        ds = [d * p**i for d in ds for i in range(a + 1)]
    return tuple(sorted(ds))


@cache
def phi(n: int) -> int:
    out = n
    for p in factores(n):
        out = out // p * (p - 1)
    return out


@cache
def mu(n: int) -> int:
    f = factores(n)
    return 0 if any(a > 1 for a in f.values()) else (-1) ** len(f)


def sigma(n: int) -> int:
    return sum(divisores(n))


@cache
def orden(p: int, n: int) -> int:
    if n <= 2:
        return 1
    k, x = 1, p % n
    while x != 1:
        x = x * p % n
        k += 1
    return k


def libre_de_cuadrados(n: int) -> bool:
    return all(a == 1 for a in factores(n).values())


def en_dominio_c1(m: int) -> bool:
    """D″: mcd(m, 30) = 1 (m > 1), o m = 2k con k impar, libre de cuadrados, mcd(k, 15) = 1 y
    k ≥ 7."""
    if m > 1 and gcd(m, 30) == 1:
        return True
    k = m // 2
    return m % 2 == 0 and k % 2 == 1 and gcd(k, 15) == 1 and k >= 7 and libre_de_cuadrados(k)


# ---------------------------------------------------------------- módulos usados y guarda


def _h23() -> list[int]:
    from scripts.p18_h23_compuestos import C_3P, C_5Q, C_GEN, C_R

    return C_GEN + C_3P + C_5Q + C_R


def _h24() -> list[int]:
    from scripts.p19_h24_c1_nuevo import dominio

    d1, d2 = dominio()
    return d1 + d2


@cache
def usados() -> frozenset[int]:
    s = set(range(2, 61)) | set(_h23()) | set(_h24()) | {539, 1001, 1309, 2002}
    s |= {m for m in range(2, 501) if gcd(m, 30) == 1}
    s |= set(VERIFICADOR_H24)
    return frozenset(s)


def _guarda(m: int) -> None:
    """Bloquea ANTES de calcular cualquier m no usado (regla de dominio de H25)."""
    if m not in usados():
        raise PermissionError(f"m = {m} no está entre los módulos ya usados: reservado para H25")


# ---------------------------------------------------------------- modelo libre (con guarda)


def _unidad(L: int, x: int, out: dict[tuple[int, int], Fraction], c: Fraction) -> None:
    """Suma c·H_L(x) (x ∈ U_L) en forma canónica módulo R y antiperiodicidad."""
    if L == 2:
        out[(0, 0)] = out.get((0, 0), Fraction(0)) + c / 2
        return
    if L % 4 == 2:
        lp = L // 2
        i2 = pow(2, -1, lp)
        _unidad(lp, i2 * x % lp, out, -2 * c)
        _unidad(lp, i2 * i2 * x % lp, out, c)
        return
    if L % 4 == 0:
        orb = [(x, 1), (-x % L, -1), ((x + L // 2) % L, -1), ((L // 2 - x) % L, 1)]
        rep, sg = min(orb)
        out[(L, rep)] = out.get((L, rep), Fraction(0)) + sg * c
        return
    if x <= L - x:
        out[(L, x)] = out.get((L, x), Fraction(0)) + c
    else:
        out[(0, 0)] = out.get((0, 0), Fraction(0)) - mu(L) * c
        out[(L, L - x)] = out.get((L, L - x), Fraction(0)) - c


def _h_libre(n: int, r: int, out: dict[tuple[int, int], Fraction], c: Fraction) -> None:
    """Suma c·H_n(r) usando H_n(0) = −φ(n)/2 y LDg."""
    r %= n
    if r == 0:
        out[(0, 0)] = out.get((0, 0), Fraction(0)) + c * Fraction(-phi(n), 2)
        return
    e = gcd(r, n)
    L = n // e
    s = (r // e) % L
    primos = [p for p in factores(e) if L % p]
    for k in range(len(primos) + 1):
        for fs in combinations(primos, k):
            f = 1
            for p in fs:
                f *= p
            _unidad(L, pow(f, -1, L) * s % L, out, c * (-1) ** k * Fraction(e, f))


def _expresion(m: int, g: int, t: int) -> Expr:
    _guarda(m)
    n0 = m // g
    out: dict[tuple[int, int], Fraction] = {}
    if g == m:
        out[(0, 0)] = Fraction(m - 1, 2)
    for d in divisores(g):
        if n0 * d > 1:
            _h_libre(n0 * d, t * d * d, out, Fraction(1, n0 * d))
    return tuple(sorted((k, v) for k, v in out.items() if v))


def expresion_libre(m: int, g: int, t: int) -> Expr:
    """F[g, t]/m² en el modelo libre (1 ↦ clave (0, 0); H_L(x) ↦ clave (L, x))."""
    _guarda(m)
    return _expresion(m, g, t)


def particion_libre(m: int) -> dict[Expr, list[tuple[int, int]]]:
    _guarda(m)
    out: dict[Expr, list[tuple[int, int]]] = {}
    for g in divisores(m):
        for t in range(m // g):
            out.setdefault(_expresion(m, g, t), []).append((g, t))
    return out


# ---------------------------------------------------------------- teorema HR y fórmula (con guarda)


def _subgrupo(gens: list[int], L: int) -> set[int]:
    H = {1}
    pila = [1]
    while pila:
        x = pila.pop()
        for g in gens:
            y = x * g % L
            if y not in H:
                H.add(y)
                pila.append(y)
    return H


def _s_hr(m: int, g: int, L: int) -> list[int]:
    n0 = m // g
    return [
        p
        for p in factores(m)
        if L % p
        and factores(n0).get(p, 0) >= 1
        and orden(p, L) >= 2
        and factores(g).get(p, 0) % orden(p, L) == orden(p, L) - 1
    ]


def familias(m: int) -> list[dict[str, object]]:
    """Una fila por familia (g, h): L₀, S, |K|, −1 ∈ K y número de valores según HR."""
    _guarda(m)
    out = []
    for g in divisores(m):
        n0 = m // g
        for h in divisores(n0):
            L = n0 // h
            if L <= 2:
                out.append({"g": g, "h": h, "L": L, "S": (), "K": 1, "racional": True, "v": 1})
                continue
            S = _s_hr(m, g, L)
            K = _subgrupo(S, L)
            rac = (L - 1) in K
            v = 1 if rac else phi(L) // len(K)
            out.append(
                {"g": g, "h": h, "L": L, "S": tuple(S), "K": len(K), "racional": rac, "v": v}
            )
    return out


def _valor_racional(m: int, g: int, t: int) -> Fraction:
    _guarda(m)
    n0 = m // g
    v = Fraction(m - 1, 2) if g == m else Fraction(0)
    for d in divisores(g):
        n = n0 * d
        if n == 1:
            continue
        r = t * d * d % n
        if r == 0:
            v += Fraction(-phi(n), 2 * n)
            continue
        e = gcd(r, n)
        L = n // e
        prod = Fraction(1)
        for p in factores(e):
            if L % p:
                prod *= Fraction(p - 1, p)
        v += Fraction(-mu(L), 2 * L) * prod
    return v


def valor_racional(m: int, g: int, t: int) -> Fraction:
    """F[g, t]/m² por HR (b) (válido si L₀ ≤ 2 o −1 ∈ K). Es un valor de F: lleva guarda."""
    _guarda(m)
    return _valor_racional(m, g, t)


def n_formula(m: int) -> tuple[int, list[dict[str, object]], dict[Fraction, list[tuple[int, int]]]]:
    """(número de valores, familias que colapsan, grupos de clases racionales coincidentes)."""
    _guarda(m)
    tot = 0
    colapsan = []
    racionales: dict[Fraction, list[tuple[int, int]]] = {}
    for f in familias(m):
        g, h, L = int(f["g"]), int(f["h"]), int(f["L"])  # type: ignore[arg-type]
        if f["racional"]:
            t = h % (m // g) if m // g > 1 else 0
            racionales.setdefault(_valor_racional(m, g, t), []).append((g, t))
        else:
            tot += int(f["v"])  # type: ignore[arg-type]
        if L >= 3 and int(f["v"]) < phi(L):  # type: ignore[arg-type]
            colapsan.append(f)
    coinc = {k: v for k, v in racionales.items() if len(v) > 1}
    return tot + len(racionales), colapsan, coinc


def condiciones(m: int) -> dict[str, object]:
    """Lista aritmética (sin calcular F): testigos (p, L, r) de HR con L primo impar o 4, y B₀
    (dos primos al cuadrado). Es criterio suficiente; el recuento exacto es n_formula."""
    _guarda(m)
    f = factores(m)
    hr = []
    for p, a in f.items():
        resto = m // p**a
        for L in divisores(resto):
            if L >= 3 and (orden(p, L) >= 2) and a >= orden(p, L):
                hr.append((p, L, orden(p, L)))
    b0 = [p for p, a in f.items() if a >= 2]
    return {"HR": hr, "B0": len(b0) >= 2}


# ---------------------------------------------------------------- valores exactos (n ≤ 60 o usados)


@cache
def h_exacto(n: int, r: int) -> tuple[Fraction, ...]:
    """H_n(r) en la base η_n^k (k < φ(n)), por LK; solo n ≤ 60."""
    if n > N_MAX_H:
        raise PermissionError(f"H_{n}: solo se evalúa H_n con n ≤ {N_MAX_H}")
    import flint

    v = [0] * n
    for u in range(1, n):
        if gcd(u, n) == 1:
            ub = pow(u, -1, n)
            for y in range(n):
                v[(y * u + r * ub) % n] += y
    pol = flint.fmpz_poly(v) % flint.fmpz_poly.cyclotomic(n)
    cs = [Fraction(int(c), n) for c in pol.coeffs()]
    return tuple(cs + [Fraction(0)] * (phi(n) - len(cs)))


def ldg_exacta(n: int, e: int, s: int) -> bool:
    """LDg en Q(η_n) con n ≤ 60: H_n(e·s) = Σ_f μ(f)(e/f)·H_{n′}(f̄·s), embebiendo η_{n′} = η_n^e."""
    import flint

    lp = n // e

    def emb(x: tuple[Fraction, ...], k: int) -> list[Fraction]:
        w = [Fraction(0)] * n
        for i, c in enumerate(x):
            w[(i * k) % n] += c
        return w

    izq = emb(h_exacto(n, e * s % n), 1)
    der = [Fraction(0)] * n
    primos = [p for p in factores(e) if lp % p]
    for k in range(len(primos) + 1):
        for fs in combinations(primos, k):
            f = 1
            for p in fs:
                f *= p
            w = emb(h_exacto(lp, pow(f, -1, lp) * s % lp), e)
            for i in range(n):
                der[i] += (-1) ** k * Fraction(e, f) * w[i]
    dif = [a - b for a, b in zip(izq, der, strict=True)]
    den = 1
    for x in dif:
        den = den * x.denominator // gcd(den, x.denominator)
    pol = flint.fmpz_poly([int(x * den) for x in dif]) % flint.fmpz_poly.cyclotomic(n)
    return pol == 0


def valores_exactos(m: int, cls: list[tuple[int, int]]) -> dict[tuple[int, int], tuple[int, ...]]:
    """F[g, t] exacto en Z[ζ_m] (T1 por p18_nucleo.f_formula y reducción por Φ_m)."""
    _guarda(m)
    from scripts.p18_nucleo import f_formula, reducir

    return {cl: reducir(m, f_formula(m, *cl)) for cl in cls}


def _racional_exacto(e: tuple[int, ...]) -> Fraction | None:
    return Fraction(e[0]) if not any(e[1:]) else None


def comprobar_hr_exacto(m: int) -> dict[str, object]:
    """HR (a) y (b) y el valor racional, de forma exacta en Z[ζ_m], en las familias que colapsan
    y en las clases t ≡ 0. Usa F exacto: solo con m usado y pequeño."""
    _guarda(m)
    _, colapsan, _ = n_formula(m)
    fallos_a = fallos_b = fallos_val = 0
    clases_comp = 0
    for f in colapsan:
        g, h, L = int(f["g"]), int(f["h"]), int(f["L"])  # type: ignore[arg-type]
        S = list(f["S"])  # type: ignore[call-overload]
        K = _subgrupo(S, L)
        xs = [x for x in range(1, L) if gcd(x, L) == 1]
        cls = [(g, h * x % (m // g)) for x in xs]
        val = valores_exactos(m, cls)
        clases_comp += len(cls)
        for x in xs:
            for k in K:
                if val[(g, h * x % (m // g))] != val[(g, h * (x * k % L) % (m // g))]:
                    fallos_a += 1
        if f["racional"]:
            vs = {val[c] for c in cls}
            fallos_b += len(vs) != 1
            for c in cls:
                q = _racional_exacto(val[c])
                if q is None or q != m * m * _valor_racional(m, *c):
                    fallos_val += 1
    ceros = [(g, 0) for g in divisores(m)]
    val0 = valores_exactos(m, ceros)
    for c in ceros:
        q = _racional_exacto(val0[c])
        if q is None or q != m * m * _valor_racional(m, *c):
            fallos_val += 1
    return {
        "m": m,
        "familias_colapsan": len(colapsan),
        "clases_comprobadas": clases_comp + len(ceros),
        "fallos_HR_a": fallos_a,
        "fallos_HR_b": fallos_b,
        "fallos_valor_racional": fallos_val,
    }


def formula_verificador(m: int, p: int, j: int) -> Fraction:
    """−m·p·(p−1)·c_{n′}(j) (verificador de H24), con n′ = m/p²."""
    _guarda(m)
    n = m // (p * p)
    c = sum(mu(n // d) * d for d in divisores(gcd(j, n)))
    return Fraction(-m * p * (p - 1) * c)


# ---------------------------------------------------------------- proposición 𝔮 (q ≤ 59)


def _v_q(x: tuple[Fraction, ...], q: int) -> float:
    """v_𝔮 de x ∈ Q(η_q) (base η^k, k < q−1), con 𝔮 = (η_q − 1): base de Eisenstein π^k."""
    from math import comb

    a = [Fraction(0)] * (q - 1)
    for k, c in enumerate(x):  # η^k = Σ_i C(k, i) π^i, k ≤ q−2
        for i in range(k + 1):
            a[i] += c * comb(k, i)
    best = float("inf")
    for i, c in enumerate(a):
        if c:
            vq = 0
            num, den = c.numerator, c.denominator
            while num % q == 0:
                num //= q
                vq += 1
            while den % q == 0:
                den //= q
                vq -= 1
            best = min(best, vq * (q - 1) + i)
    return best


def kappa(p: int, q: int) -> int:
    """κ = (p−1)(p+1)²/p mod q (coeficiente de la proposición 𝔮)."""
    return (p - 1) * (p + 1) ** 2 * pow(p, -1, q) % q


def qadico(q: int, p: int, delta_kappa: int = 0) -> dict[str, object]:
    """E(j) = (p−1)H_q(j) − H_q(p̄j) + pH_q(pj), j ∈ U_q (q ≥ 7, H_q con q ≤ 60).
    Comprueba v_𝔮(E(j) − (p−1) + (j·κ/12)·π_q²) ≥ 3 para todo j (de donde, si κ ≢ 0, las
    diferencias tienen valoración exactamente 2) y cuenta los valores distintos.
    delta_kappa ≠ 0 es el control negativo (κ alterado: la congruencia debe fallar)."""
    pb = pow(p, -1, q)
    k = (kappa(p, q) + delta_kappa) % q
    pi2 = [Fraction(0)] * (q - 1)
    pi2[0], pi2[1], pi2[2] = Fraction(1), Fraction(-2), Fraction(1)
    E = {}
    vres = []
    for j in range(1, q):
        a, b, c = h_exacto(q, j), h_exacto(q, pb * j % q), h_exacto(q, p * j % q)
        E[j] = tuple((p - 1) * x - y + p * z for x, y, z in zip(a, b, c, strict=True))
        res = [e + Fraction(j * k, 12) * w for e, w in zip(E[j], pi2, strict=True)]
        res[0] -= p - 1
        vres.append(_v_q(tuple(res), q))
    return {
        "q": q,
        "p": p,
        "p_mod_q": p % q,
        "kappa_mod_q": k,
        "valores": len(set(E.values())),
        "v_resto_min": min(vres),
    }


# ---------------------------------------------------------------- comprobación en módulos usados


def _observados() -> dict[int, tuple[str, int]]:
    obs: dict[int, tuple[str, int]] = {}
    with open(RAIZ / "datos" / "p18_exploracion_compuestos_resumen.csv") as fh:
        for r in csv.DictReader(fh):
            obs[int(r["m"])] = ("m≤60", int(r["valores_distintos"]))
    with open(RAIZ / "datos" / "p18_h23_resumen.csv") as fh:
        for r in csv.DictReader(fh):
            obs[int(r["m"])] = ("H23", int(r["valores"]))
    with open(RAIZ / "datos" / "p19_h24_c1_nuevo.csv") as fh:
        for r in csv.DictReader(fh):
            m = int(r["m"])
            if m >= 501:
                obs[m] = ("H24", int(r["valores"]))
    return obs


def comprobar_modulos() -> list[dict[str, object]]:
    obs = _observados()
    filas = []
    for m in sorted(obs):
        fuente, o = obs[m]
        part = particion_libre(m)
        nl = len(part)
        nf, colapsan, coinc = n_formula(m)
        ceros = part.get((), [])
        filas.append(
            {
                "m": m,
                "fuente": fuente,
                "en_D": en_dominio_c1(m),
                "sigma": sigma(m),
                "N_libre": nl,
                "N_formula": nf,
                "observado": o,
                "libre_igual_obs": nl == o,
                "formula_igual_libre": nf == nl,
                "ceros_libre": " ".join(f"[{g},{t}]" for g, t in ceros),
                "familias_HR": " ".join(
                    f"(g={f['g']},h={f['h']},L={f['L']},S={list(f['S'])},v={f['v']})"  # type: ignore[call-overload]
                    for f in colapsan
                ),
                "racionales_coinc": " | ".join(
                    " ".join(f"[{g},{t}]" for g, t in v) for v in coinc.values()
                ),
            }
        )
    return filas


def main() -> None:
    filas = comprobar_modulos()
    SAL_MOD.parent.mkdir(exist_ok=True)
    with open(SAL_MOD, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)
    dom = [f for f in filas if f["en_D"]]
    print(f"módulos con observación: {len(filas)}; en D″: {len(dom)}")
    print("en D″, N_libre ≠ observado:", [f["m"] for f in dom if not f["libre_igual_obs"]])
    print("N_formula ≠ N_libre:", [f["m"] for f in filas if not f["formula_igual_libre"]])
    print("fuera de D″, N_libre ≠ observado:", [f["m"] for f in filas if not f["libre_igual_obs"]])
    print("con familias HR:", [(f["m"], f["familias_HR"]) for f in filas if f["familias_HR"]])
    print("ceros del modelo libre en D″:", [f["m"] for f in dom if f["ceros_libre"]])

    exa = []
    v1183 = valores_exactos(M_FALLO, [(13, 13 * j) for j in range(1, 7)])
    exa.append(
        {
            "comprobacion": "1183: F[13,13j] exacto = 184548 = m·p·(p−1)",
            "ok": all(_racional_exacto(e) == VALOR_FALLO for e in v1183.values())
            and M_FALLO * 13 * 12 == VALOR_FALLO
            and M_FALLO**2 * valor_racional(M_FALLO, 13, 13) == VALOR_FALLO
            and all(formula_verificador(M_FALLO, 13, j) == VALOR_FALLO for j in range(1, 7)),
        }
    )
    for m in [*range(2, 61), 75, 392, M_FALLO]:
        r = comprobar_hr_exacto(m)
        # todas las filas, también sin familias que colapsan: así no se oculta un fallo en [g, 0]
        ok = r["fallos_HR_a"] == r["fallos_HR_b"] == r["fallos_valor_racional"] == 0
        exa.append({"comprobacion": f"HR exacto {r}", "ok": ok})
    for m, p, n in ((75, 5, 3), (36, 3, 4), (392, 7, 8), (M_FALLO, 13, 7)):
        cls = [(p, p * j % (p * n)) for j in range(n)]
        val = valores_exactos(m, cls)
        ok = all(_racional_exacto(val[c]) == formula_verificador(m, p, c[1] // p) for c in cls)
        exa.append({"comprobacion": f"fórmula c_n′ del verificador, m = {m}", "ok": ok})
    ld = all(
        ldg_exacta(n, e, s)
        for n in range(4, 61)
        for e in divisores(n)
        if 1 < e < n and n // e >= 2
        for s in range(n // e)
    )
    exa.append({"comprobacion": "LDg exacta en 4 ≤ n ≤ 60, todo e y s", "ok": ld})
    with open(SAL_EXA, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["comprobacion", "ok"])
        w.writeheader()
        w.writerows(exa)
    for e in exa:
        print(e)

    qa = []
    primos_q = [q for q in range(7, 60) if len(factores(q)) == 1 and factores(q).get(q) == 1]
    primos_p = [p for p in range(2, 3000) if len(factores(p)) == 1 and factores(p).get(p) == 1]
    for q in primos_q:
        for c in range(1, q):
            p = next(p for p in primos_p if p % q == c and p != q)
            r = qadico(q, p)
            r["control_v"] = qadico(q, p, delta_kappa=1)["v_resto_min"]
            qa.append(r)
    with open(SAL_QAD, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(qa[0]))
        w.writeheader()
        w.writerows(qa)
    malos = [r for r in qa if not qadico_ok(r)]
    print(f"proposición 𝔮: {len(qa)} pares (q, p mod q); fallos: {malos}")


def qadico_ok(r: dict[str, object]) -> bool:
    """Lectura de la proposición 𝔮 en una fila (y su control negativo)."""
    q, pm = int(r["q"]), int(r["p_mod_q"])  # type: ignore[call-overload]
    vals, v, vc = int(r["valores"]), r["v_resto_min"], r["control_v"]  # type: ignore[call-overload]
    ok = v >= 3  # type: ignore[operator]
    ok = ok and vals == (1 if pm == q - 1 else q - 1)
    ok = ok and (int(r["kappa_mod_q"]) == 0) == (pm in (1, q - 1))  # type: ignore[call-overload]
    return bool(ok and vc == 2)


if __name__ == "__main__":
    main()
