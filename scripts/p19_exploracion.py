"""P19 · EXPLORACIÓN (no confirmatoria): estructura de H_n(r) para separar valores (meta: C1, H23).

DOMINIO DE EXPLORACIÓN (fijado y comprobado en el código): 2 ≤ n ≤ 60 y r mod n. Todo n > 60
queda reservado para la confirmación y este script NO calcula ningún H_n ni J_n con n > 60: la
guarda `_dominio` lanza un error en todas las funciones Python de este script que devuelven H_n o
J_n (nh, nj, h_pari, h_fft, h_directa y h_ld), y `hdir` en PARI comprueba el dominio dentro de la
propia función. También están protegidas `kloosterman_exps` y `plegar`, con las que se podría
rehacer la vía B a mano. Hasta el 2026-12-12 solo nh y nj tenían guarda. `scripts/p18_nucleo.py`
(usado en H23) NO tiene guarda.
La única excepción declarada es la tarea 6, que cronometra FFT y suma directa sobre vectores
ALEATORIOS de longitud N ≤ 4096 (semilla fija), sin calcular ningún H_n. `cotas_s2` calcula
umbrales q > 60, pero no evalúa ningún H_q ni J_q.

Objetos (notación de informes/definiciones-formales.md §14):
  η_n = e^{−2πi/n}, ζ_n = e^{2πi/n} = η_n^{−1}, U_n = (Z/n)^*, ū = u⁻¹ mod n.
  H_n(r) = Σ_{u∈U_n} η_n^{r·ū}/(η_n^u − 1), con 1/(η^u − 1) = −1/2 + (i/2)·cot(πu/n).
  K(a, b; n) = Σ_{u∈U_n} η_n^{a·u + b·ū} (Kloosterman). c_n(r) = suma de Ramanujan.
  σ_k ∈ Gal(Q(ζ_n)/Q): ζ_n ↦ ζ_n^k (k ∈ U_n).
  J_n(s) = Σ_{w∈U_n} η_n^{s·w̄ + w}/(η_n^w − 1)²  (núcleo de segundo orden, tarea 5).
  π_p = η_p − 1 (como en §13, donde π = ω − 1 con ω = e^{−2πi/p}).
Todo lo exacto se hace en Z[ζ_n]: se guarda n·H_n(r) como vector entero en la base 1, ζ, …,
ζ^{φ(n)−1} (reducción por Φ_n con python-flint). PARI (cypari2) da la vía independiente del lema K,
las valoraciones 𝔓-ádicas y las normas.

Tareas (enunciados y demostraciones en el informe de retorno; aquí solo se calcula):
  1. Lema K: H_n(r) = (1/n)·Σ_{y<n} y·K(y, r; n). Vía B (lema K, enteros) frente a vía A (inverso
     exacto de η^u − 1 en Q[x]/Φ_n con PARI) y vía C (numérica con cot, float64, frente a mpmath).
  2. Galois: σ_k(H_n(r)) = H_n(k²·r); reflexión general H_n(r) + H_n(−r) = −c_n(r); órbitas.
  3. Reciprocidad: rango exacto de {H_n(r), H_n(r̄), 1} y {H_r(n), H_r(n̄), 1}; PSLQ a 60 dígitos
     sobre [H_n(r), H_n(r̄), H_r(n), H_r(n̄), 1]; trazas y su fórmula por caracteres reales;
     búsqueda exacta de relaciones lineales universales entre trazas; normas.
  4. Multiplicatividad: K torcida (exacta en Z[C_n]); fórmula exacta del triángulo; error del
     producto ingenuo H_{n1}(a²r)·H_{n2}(b²r).
  5. Separación: coincidencias y su explicación; normas, trazas y valoraciones 𝔓-ádicas;
     expansión 𝔓-ádica E𝔓 (n = p·n′, p ≥ 5); fórmula de Salié para n = p².
  6. Utilidad: tiempos de FFT, suma directa y vía LD, con la misma máquina.

Salidas: datos/p19_exploracion_*.csv.
Uso: .venv/bin/python -m scripts.p19_exploracion [--rapido]
Determinista: SEMILLA = 20261212 (solo la usa la tarea 6).
"""

from __future__ import annotations

import argparse
import csv
import time
import timeit
from collections import Counter
from fractions import Fraction
from functools import cache
from math import gcd, log10
from pathlib import Path

import numpy as np

N_MAX = 60
SEMILLA = 20261212
DPS_PSLQ = 60
RAIZ = Path(__file__).resolve().parent.parent
DATOS = RAIZ / "datos"

Elem = tuple[int, ...]


# ----------------------------------------------------------------------------- utilidades


def _dominio(n: int) -> None:
    if not 2 <= n <= N_MAX:
        raise ValueError(f"n = {n} fuera del dominio de exploración 2..{N_MAX}")


def unidades(n: int) -> list[int]:
    return [u for u in range(1, n) if gcd(u, n) == 1] if n > 1 else [0]


def divisores(n: int) -> list[int]:
    return [d for d in range(1, n + 1) if n % d == 0]


def factorizar(n: int) -> dict[int, int]:
    f: dict[int, int] = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def mobius(n: int) -> int:
    f = factorizar(n)
    return 0 if any(a > 1 for a in f.values()) else (-1) ** len(f)


def euler_phi(n: int) -> int:
    return len(unidades(n)) if n > 1 else 1


def carmichael(n: int) -> int:
    from math import lcm

    us = unidades(n)
    out = 1
    for u in us:
        k, x = 1, u
        while x != 1:
            x = x * u % n
            k += 1
        out = lcm(out, k)
    return out


def ramanujan(n: int, e: int) -> int:
    g = gcd(e, n)
    return sum(d * mobius(n // d) for d in divisores(g))


def legendre(a: int, p: int) -> int:
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


@cache
def _cicl(n: int):
    import flint

    return flint.fmpz_poly.cyclotomic(n)


def grado(n: int) -> int:
    return int(_cicl(n).degree())


def reducir(n: int, v) -> Elem:
    """Vector entero de exponentes de ζ_n (longitud cualquiera) → forma canónica en Z[ζ_n]."""
    import flint

    r = flint.fmpz_poly([int(x) for x in v]) % _cicl(n)
    cs = [int(x) for x in r.coeffs()]
    return tuple(cs + [0] * (grado(n) - len(cs)))


def plegar(n: int, exps: np.ndarray, pesos) -> np.ndarray:
    """Σ peso·ζ^exp como vector de longitud n (exponentes mod n), sin reducir por Φ_n."""
    _dominio(n)
    e = np.asarray(exps, dtype=np.int64) % n
    w = np.broadcast_to(np.asarray(pesos, dtype=np.int64), e.shape)
    return np.bincount(e.ravel(), weights=w.ravel(), minlength=n).astype(np.int64)


def galois(n: int, x: Elem, k: int) -> Elem:
    """σ_k(x) para x en la base reducida (ζ ↦ ζ^k)."""
    v = np.zeros(n, dtype=np.int64)
    for i, c in enumerate(x):
        v[(k * i) % n] += c
    return reducir(n, v)


def traza(n: int, x: Elem) -> int:
    """Tr_{Q(ζ_n)/Q}(x) para x entero en la base reducida (Tr ζ^i = c_n(i))."""
    return sum(c * ramanujan(n, i) for i, c in enumerate(x) if c)


def complejo(n: int, x: Elem, den: int) -> complex:
    z = np.exp(2j * np.pi * np.arange(len(x)) / n)
    return complex(np.dot(np.array(x, dtype=np.float64), z) / den)


def mp_valor(n: int, x: Elem, den: int):
    """Valor (real) de x/den con la precisión actual de mpmath."""
    import mpmath as mp

    s = mp.mpf(0)
    for i, c in enumerate(x):
        if c:
            s += c * mp.cos(2 * mp.pi * i / n)
    return s / den


# ----------------------------------------------------------------------------- tarea 1


def kloosterman_exps(n: int, a: int, b: int) -> np.ndarray:
    """Exponentes de ζ_n de K(a, b; n) = Σ_u η^{a·u + b·ū} (η = ζ⁻¹)."""
    _dominio(n)
    us = np.array(unidades(n), dtype=np.int64)
    ub = np.array([pow(int(u), -1, n) for u in us], dtype=np.int64)
    return (-(a * us + b * ub)) % n


@cache
def nh(n: int) -> dict[int, Elem]:
    """n·H_n(r) para r = 0..n−1, por la vía B (lema K): Σ_{y<n} y·K(y, r; n)."""
    _dominio(n)
    out: dict[int, Elem] = {}
    for r in range(n):
        v = np.zeros(n, dtype=np.int64)
        for y in range(1, n):
            v += y * plegar(n, kloosterman_exps(n, y, r), 1)
        out[r] = reducir(n, v)
    return out


_PARI = None


def pari():
    global _PARI
    if _PARI is None:
        import cypari2

        _PARI = cypari2.Pari()
        _PARI.allocatemem(1_500_000_000, silent=True)
        _PARI(
            'hdir(n,r)=if(n<2||n>60,error("P19: n fuera del dominio 2..60"));'
            "my(T=polcyclo(n));lift(sum(u=1,n-1,if(gcd(u,n)==1,"
            "Mod(x^((-r*lift(Mod(u,n)^-1))%n),T)/Mod(x^((-u)%n)-1,T),0)))"
        )
    return _PARI


def h_pari(n: int, r: int):
    """H_n(r) por la vía A (PARI, inverso exacto de η^u − 1 en Q[x]/Φ_n), con guarda de dominio."""
    _dominio(n)
    return pari()(f"hdir({n},{r})")


def a_pari(x: Elem, den: int):
    return pari()(f"Pol({list(reversed(x))},x)/{den}".replace(" ", ""))


def tarea1(ns: list[int]) -> list[dict]:
    """Lema K: vía A (PARI, inverso exacto) = vía B (Kloosterman); vía C numérica."""
    import mpmath as mp

    filas = []
    for n in ns:
        h = nh(n)
        dif_ab = 0
        control_aceptado = 0
        err_c = 0.0
        mp.mp.dps = 50
        us = np.array(unidades(n))
        ub = np.array([pow(int(u), -1, n) for u in us])
        cot = 1 / np.tan(np.pi * us / n)
        g = -0.5 + 0.5j * cot  # 1/(η^u − 1) con η = e^{−2πi/n}
        for r in range(n):
            a = h_pari(n, r)
            b = a_pari(h[r], n)
            if a != b:
                dif_ab += 1
            # control negativo: convención de signo opuesta (1/n)Σ y·z^{−y} da H_n(−r)
            if h[(-r) % n] == h[r]:
                control_aceptado += 1
            val_c = complex(np.sum(np.exp(-2j * np.pi * r * ub / n) * g))
            ref = mp_valor(n, h[r], n)
            err_c = max(err_c, abs(val_c.real - float(ref)), abs(val_c.imag))
        filas.append(
            {
                "n": n,
                "phi": euler_phi(n),
                "valores_r": n,
                "discrepancias_via_A_vs_B": dif_ab,
                "control_signo_aceptado": control_aceptado,
                "error_max_via_C_float64": f"{err_c:.3e}",
            }
        )
    return filas


# ----------------------------------------------------------------------------- tarea 2


def orbitas_cuadrados(n: int) -> list[list[int]]:
    """Órbitas de r ↦ k²·r (k ∈ U_n) en Z/n."""
    cuad = sorted({k * k % n for k in unidades(n)})
    visto: set[int] = set()
    out = []
    for r in range(n):
        if r in visto:
            continue
        orb = sorted({q * r % n for q in cuad})
        visto.update(orb)
        out.append(orb)
    return out


def orbitas_formula(n: int) -> int:
    """Σ_{e | n} [U_e : U_e²] = Σ_{e | n} #{x ∈ U_e : x² = 1} (con e = 1 → 1)."""
    tot = 0
    for e in divisores(n):
        tot += 1 if e == 1 else sum(1 for x in unidades(e) if x * x % e == 1)
    return tot


def tarea2(ns: list[int]) -> list[dict]:
    filas = []
    for n in ns:
        h = nh(n)
        fallos = control = comprobaciones = 0
        for r in range(n):
            for k in unidades(n):
                comprobaciones += 1
                s = galois(n, h[r], k)
                if s != h[(k * k * r) % n]:
                    fallos += 1
                if s == h[(k * r) % n]:
                    control += 1  # control negativo: σ_k(H(r)) = H(k·r) (falso en general)
        refl = sum(
            1
            for r in range(n)
            if tuple(a + b for a, b in zip(h[r], h[(-r) % n], strict=True))
            != reducir(n, [-n * ramanujan(n, r)])
        )
        anti = (
            sum(1 for r in range(n) if h[(r + n // 2) % n] != tuple(-c for c in h[r]))
            if n % 2 == 0
            else -1
        )
        orbs = orbitas_cuadrados(n)
        # grado de H_n(r) = número de conjugados distintos; ¿coincide con el tamaño de la órbita?
        deficientes = sum(1 for o in orbs if len({h[r] for r in o}) < len(o))
        valores = {h[r] for r in range(n)}
        unid = unidades(n)
        racionales_u = sum(1 for r in unid if not any(h[r][1:]))
        orbs_u = [o for o in orbs if gcd(o[0], n) == 1]
        # coincidencias entre órbitas distintas (todo o nada)
        rep = [h[o[0]] for o in orbs]
        entre = len(rep) - len(set(rep))
        menos1 = sum(1 for r in unid if (r * r + 1) % n == 0)
        menos1_ok = sum(
            1
            for r in unid
            if (r * r + 1) % n == 0
            and tuple(a + b for a, b in zip(h[r], h[pow(r, -1, n)], strict=True))
            == reducir(n, [-n * mobius(n)])
        )
        filas.append(
            {
                "n": n,
                "phi": euler_phi(n),
                "lambda": carmichael(n) if n > 2 else 1,
                "comprobaciones_sigma": comprobaciones,
                "fallos_sigma_k2": fallos,
                "control_sigma_k_aceptado": control,
                "fallos_reflexion_general": refl,
                "fallos_antiperiodicidad": anti,
                "orbitas_formula": orbitas_formula(n),
                "orbitas_contadas": len(orbs),
                "orbitas_unidades": len(orbs_u),
                "orbitas_con_grado_deficiente": deficientes,
                "coincidencias_entre_orbitas": entre,
                "valores_distintos": len(valores),
                "unidades_racionales": racionales_u,
                "r2_menos1": menos1,
                "r2_menos1_relacion_ok": menos1_ok,
            }
        )
    return filas


# ----------------------------------------------------------------------------- tarea 3


def rango(filas: list[Elem]) -> int:
    import flint

    return int(flint.fmpz_mat([list(f) for f in filas]).rank())


def espacio(n: int, r: int) -> tuple[int, str]:
    """Rango de {H_n(r), H_n(r̄), 1} sobre Q y el tipo de relación si es < 3."""
    h = nh(n)
    rb = pow(r, -1, n) if n > 1 else 0
    uno = reducir(n, [n])
    k = rango([h[r % n], h[rb % n], uno])
    if k == 3:
        return k, "-"
    if not any(h[r % n][1:]):
        return k, "racional"
    if h[r % n] == h[rb % n]:
        return k, "r2=1" if (r * r - 1) % n == 0 else "H(rbar)=H(r)(grado_deficiente)"
    if (r * r + 1) % n == 0:
        return k, "r2=-1(H+H(rbar)=-mu)"
    conj = {h[q * r % n] for q in {j * j % n for j in unidades(n)}}
    if len(conj) == 2 and h[rb % n] in conj:
        return k, "grado2(H+H(rbar)=Tr/phi*2)"
    return k, "otra"


def tarea3_pslq(pares: list[tuple[int, int]]) -> list[dict]:
    import mpmath as mp

    mp.mp.dps = DPS_PSLQ
    filas = []
    for n, r in pares:
        kn, tn = espacio(n, r)
        kr, tr = espacio(r, n % r)
        dim_exacta = 5 - (kn + kr - 1)
        hn, hr = nh(n), nh(r)
        rb, nb = pow(r, -1, n), pow(n % r, -1, r)
        v = [
            mp_valor(n, hn[r], n),
            mp_valor(n, hn[rb], n),
            mp_valor(r, hr[n % r], r),
            mp_valor(r, hr[nb], r),
            mp.mpf(1),
        ]
        ceros = [i for i, x in enumerate((hn[r], hn[rb], hr[n % r], hr[nb])) if not any(x)]
        if ceros:  # un valor exactamente nulo es ya una relación (p. ej. H_3(2) = 0)
            rel = [1 if i == ceros[0] else 0 for i in range(5)]
        else:
            rel = mp.pslq(v, maxcoeff=10**4, maxsteps=10**5)
        estado = "sin_relacion"
        if rel is not None:
            # comprobación EXACTA por disyunción lineal: cada mitad debe ser racional
            c = [int(x) for x in rel]
            a = tuple(c[0] * x + c[1] * y for x, y in zip(hn[r], hn[rb], strict=True))
            b = tuple(c[2] * x + c[3] * y for x, y in zip(hr[n % r], hr[nb], strict=True))
            ok = not any(a[1:]) and not any(b[1:])
            if ok:
                ok = Fraction(a[0], n) + Fraction(b[0], r) + c[4] == 0
            estado = "exacta" if ok else "espuria"
        filas.append(
            {
                "n": n,
                "r": r,
                "rango_n": kn,
                "tipo_n": tn,
                "rango_r": kr,
                "tipo_r": tr,
                "dim_relaciones_exacta": dim_exacta,
                "pslq": estado,
                "relacion": "" if rel is None else " ".join(str(int(x)) for x in rel),
            }
        )
    return filas


def caracteres_reales(n: int) -> list[dict[int, int]]:
    """Todos los caracteres reales mod n, como diccionarios u ↦ ±1 en U_n."""
    f = factorizar(n)
    gens: list[dict[int, int]] = []
    us = unidades(n)
    for p, a in f.items():
        if p > 2:
            gens.append({u: legendre(u, p) for u in us})
        else:
            if a >= 2:
                gens.append({u: 1 if u % 4 == 1 else -1 for u in us})
            if a >= 3:
                gens.append({u: 1 if u % 8 in (1, 7) else -1 for u in us})
    out = []
    for mask in range(1 << len(gens)):
        chi = {u: 1 for u in us}
        for i, g in enumerate(gens):
            if mask >> i & 1:
                chi = {u: chi[u] * g[u] for u in us}
        out.append(chi)
    return out


def conductor(n: int, chi: dict[int, int]) -> int:
    for d in divisores(n):
        if all(chi[u] == 1 for u in unidades(n) if (u - 1) % d == 0):
            return d
    return n


def tarea3_trazas(ns: list[int]) -> tuple[list[dict], dict[tuple[int, int], Fraction]]:
    """T(n, r) = Tr H_n(r) y la fórmula T = −μφ/2 + Σ_{χ real impar} χ(r)·A_n(χ) (r unidad)."""
    import mpmath as mp

    mp.mp.dps = 40
    filas = []
    T: dict[tuple[int, int], Fraction] = {}
    for n in ns:
        h = nh(n)
        for r in range(n):
            T[(n, r)] = Fraction(traza(n, h[r]), n)
        eta = [mp.expjpi(-2 * mp.mpf(e) / n) for e in range(n)]
        A: list[tuple[dict[int, int], Fraction, int, Fraction | None]] = []
        for chi in caracteres_reales(n):
            if chi[n - 1] != -1:
                continue  # par: A = 0 (salvo el principal, que va aparte)
            tau = mp.fsum(chi[x] * eta[x] for x in unidades(n))
            c = mp.fsum(chi[u] / (eta[u] - 1) for u in unidades(n))
            val = tau * c
            fr = Fraction(str(mp.nstr(mp.re(val), 30))).limit_denominator(10**6)
            err = abs(mp.re(val) - mp.mpf(fr.numerator) / fr.denominator)
            assert abs(mp.im(val)) < mp.mpf(10) ** -25 and err < mp.mpf(10) ** -25
            f = conductor(n, chi)
            b1 = None
            if f == n:
                b1 = Fraction(sum(chi[a] * a for a in unidades(n)), n)
            A.append((chi, fr, f, b1))
        fallos = 0
        for r in unidades(n):
            pred = Fraction(-mobius(n) * euler_phi(n), 2) + sum(ch[r] * a for ch, a, _, _ in A)
            if pred != T[(n, r)]:
                fallos += 1
        prim_ok = all(a == -n * b1 for _, a, f, b1 in A if b1 is not None)
        filas.append(
            {
                "n": n,
                "caracteres_reales_impares": len(A),
                "primitivos": sum(1 for _, _, f, _ in A if f == n),
                "A_chi": " ".join(f"{a}(f={f})" for _, a, f, _ in A),
                "fallos_formula_traza_unidades": fallos,
                "A_primitivo_igual_menos_n_B1": prim_ok,
                "trazas_distintas_unidades": len({T[(n, r)] for r in unidades(n)}),
            }
        )
    return filas, T


def tarea3_relaciones_trazas(T: dict[tuple[int, int], Fraction]) -> list[dict]:
    """Núcleo racional exacto de la familia de columnas sobre pares coprimos 2 ≤ r < n ≤ 60."""
    import sympy as sp

    def columnas(n: int, r: int) -> list[Fraction]:
        return [
            T[(n, r)],
            T[(r, n % r)],
            Fraction(1),
            Fraction(n),
            Fraction(r),
            Fraction(n * r),
            Fraction(n, r),
            Fraction(r, n),
            Fraction(1, n * r),
            Fraction(euler_phi(n)),
            Fraction(euler_phi(r)),
            Fraction(mobius(n) * euler_phi(n)),
            Fraction(mobius(r) * euler_phi(r)),
        ]

    nombres = "T(n,r) T(r,n) 1 n r nr n/r r/n 1/nr phi(n) phi(r) mu.phi(n) mu.phi(r)".split()
    familias = {
        "todos_coprimos": lambda n, r: True,
        "primos_1mod4": lambda n, r: _es_primo(n) and _es_primo(r) and n % 4 == 1 and r % 4 == 1,
        "primos_3mod4": lambda n, r: _es_primo(n) and _es_primo(r) and n % 4 == 3 and r % 4 == 3,
    }
    out = []
    for nombre, cond in familias.items():
        pares = [
            (n, r)
            for n in range(3, N_MAX + 1)
            for r in range(2, n)
            if gcd(n, r) == 1 and cond(n, r)
        ]
        M = sp.Matrix(
            [[sp.Rational(x.numerator, x.denominator) for x in columnas(n, r)] for n, r in pares]
        )
        nucleo = M.nullspace()
        rel_con_T = [v for v in nucleo if v[0] != 0 or v[1] != 0]
        out.append(
            {
                "familia": nombre,
                "pares": len(pares),
                "dim_nucleo": len(nucleo),
                "relaciones_con_trazas": len(rel_con_T),
                "ejemplo": "; ".join(
                    " + ".join(f"({c})·{nm}" for c, nm in zip(v, nombres, strict=True) if c != 0)
                    for v in rel_con_T[:2]
                ),
            }
        )
    return out


def _es_primo(n: int) -> bool:
    return n >= 2 and all(n % d for d in range(2, int(n**0.5) + 1))


def tarea3_reciprocidad_trazas(T: dict[tuple[int, int], Fraction]) -> dict:
    """Primos impares p ≠ q: T(p,q) − (p−1)/2 = (q/p)·(−p·B_{1,χ_p}) (0 si p ≡ 1 mod 4)."""
    primos = sorted({n for n, _ in T if n > 2 and _es_primo(n)})
    fallos = signo_fallos = pares = 0
    control_aceptado = 0
    for p in primos:
        chi = {a: legendre(a, p) for a in range(1, p)}
        b1 = Fraction(sum(chi[a] * a for a in range(1, p)), p)
        for q in primos:
            if q == p:
                continue
            pares += 1
            d = T[(p, q % p)] - Fraction(p - 1, 2)
            pred = Fraction(legendre(q, p)) * (-p * b1) if p % 4 == 3 else Fraction(0)
            if d != pred:
                fallos += 1
            if pred != 0 and d == -pred:
                control_aceptado += 1  # control negativo: con el signo cambiado no debe valer
            if p % 4 == 3 and q % 4 == 3:
                d2 = T[(q, p % q)] - Fraction(q - 1, 2)
                if not d * d2 < 0:
                    signo_fallos += 1
    return {
        "pares_primos": pares,
        "fallos_formula": fallos,
        "fallos_signo_opuesto_3mod4": signo_fallos,
        "control_signo_cambiado_aceptado": control_aceptado,
    }


# ----------------------------------------------------------------------------- tarea 4


def factorizaciones_coprimas(n: int) -> list[tuple[int, int]]:
    return [(d, n // d) for d in divisores(n) if 1 < d < n and gcd(d, n // d) == 1 and d < n // d]


def emb(n: int, d: int, x: Elem) -> np.ndarray:
    """Elemento de Z[ζ_d] (base reducida) como vector de exponentes de ζ_n (ζ_d = ζ_n^{n/d})."""
    v = np.zeros(n, dtype=np.int64)
    for i, c in enumerate(x):
        v[(i * (n // d)) % n] += c
    return v


def conv(n: int, a: np.ndarray, b: np.ndarray) -> np.ndarray:
    full = np.convolve(a, b)
    out = full[:n].copy()
    out[: len(full) - n] += full[n:]
    return out


def tarea4(ns: list[int]) -> tuple[list[dict], dict]:
    filas = []
    k_fallos = k_compr = 0
    for n in ns:
        h = nh(n)
        for n1, n2 in factorizaciones_coprimas(n):
            a, b = pow(n2, -1, n1), pow(n1, -1, n2)
            # multiplicatividad torcida de K, exacta en Z[C_n] (sin reducir por Φ_n)
            for y in range(n):
                for r in range(n):
                    k_compr += 1
                    izq = plegar(n, kloosterman_exps(n, y, r), 1)
                    k1 = plegar(n, (n2 * kloosterman_exps(n1, a * y, a * r)) % n, 1)
                    k2 = plegar(n, (n1 * kloosterman_exps(n2, b * y, b * r)) % n, 1)
                    if not np.array_equal(izq, conv(n, k1, k2)):
                        k_fallos += 1
            tri_fallos = prod_exactos = 0
            errs = []
            control_tri = 0
            for r in range(n):
                K1 = [plegar(n, (n2 * kloosterman_exps(n1, x1, a * r)) % n, 1) for x1 in range(n1)]
                K2 = [plegar(n, (n1 * kloosterman_exps(n2, x2, b * r)) % n, 1) for x2 in range(n2)]
                tot = np.zeros(n, dtype=np.int64)
                tot_ctrl = np.zeros(n, dtype=np.int64)
                for x1 in range(n1):
                    cola = sum(
                        (K2[x2] for x2 in range(n2) if x1 * n2 + x2 * n1 >= n),
                        start=np.zeros(n, dtype=np.int64),
                    )
                    tot -= conv(n, K1[x1], cola)
                    # control: sin la torsión (K(x1, r; n1) en vez de K(x1, n̄2·r; n1)). La
                    # desigualdad estricta NO sirve de control: x1·n2 + x2·n1 = n no tiene
                    # solución en el rango, así que daría lo mismo (sería una tautología).
                    k1_sin = plegar(n, (n2 * kloosterman_exps(n1, x1, r)) % n, 1)
                    cola_sin = sum(
                        (
                            plegar(n, (n1 * kloosterman_exps(n2, x2, r)) % n, 1)
                            for x2 in range(n2)
                            if x1 * n2 + x2 * n1 >= n
                        ),
                        start=np.zeros(n, dtype=np.int64),
                    )
                    tot_ctrl -= conv(n, k1_sin, cola_sin)
                if reducir(n, n * tot) != h[r]:
                    tri_fallos += 1
                if reducir(n, n * tot_ctrl) != h[r]:
                    control_tri += 1
                s1, s2 = a * a * r % n1, b * b * r % n2
                p = conv(n, emb(n, n1, nh(n1)[s1]), emb(n, n2, nh(n2)[s2]))
                if reducir(n, p) == h[r]:
                    prod_exactos += 1
                hv = complejo(n, h[r], n).real
                pv = complejo(n, reducir(n, p), n).real
                errs.append(abs(hv - pv) / max(abs(hv), 1e-12))
            filas.append(
                {
                    "n": n,
                    "n1": n1,
                    "n2": n2,
                    "fallos_triangulo": tri_fallos,
                    "control_triangulo_sin_torsion_rechazado": control_tri,
                    "producto_ingenuo_exacto": prod_exactos,
                    "err_rel_producto_mediana": f"{float(np.median(errs)):.3e}",
                    "err_rel_producto_max": f"{max(errs):.3e}",
                }
            )
    return filas, {"comprobaciones_K_torcida": k_compr, "fallos_K_torcida": k_fallos}


# ----------------------------------------------------------------------------- tarea 5


@cache
def nf(n: int):
    return pari()(f"nfinit([polcyclo({n}),vector({grado(n)},i,x^(i-1))])")


def val(n: int, x, pr) -> int:
    v = pari().nfeltval(nf(n), x, pr)
    s = str(v)
    return 10**6 if s == "+oo" else int(v)


@cache
def nj(n: int) -> dict[int, Elem]:
    """2n·J_n(s) por la identidad z/(z−1)² = (1/(2n))·Σ_{y<n} y(n−y)·z^y (z^n = 1, z ≠ 1)."""
    _dominio(n)
    out = {}
    for s in range(n):
        v = np.zeros(n, dtype=np.int64)
        for y in range(1, n):
            v += y * (n - y) * plegar(n, kloosterman_exps(n, y, s), 1)
        out[s] = reducir(n, v)
    return out


def explicar(n: int, r1: int, r2: int) -> str:
    """Explicación de una coincidencia H_n(r1) = H_n(r2) (r1 ≠ r2)."""
    if any((k * k * r1 - r2) % n == 0 for k in unidades(n)):
        return "galois(misma_orbita)"
    if n % 2 == 0 and (r1 + r2 - n // 2) % n == 0 and ramanujan(n, r1) == 0:
        return "R(n/2-r,c_n=0)"
    if (
        n % 2 == 0
        and ramanujan(n, r1) == 0
        and any((n // 2 - k * k * r1 - r2) % n == 0 for k in unidades(n))
    ):
        return "R+galois"
    if gcd(r1, n) > 1 and gcd(r2, n) > 1:
        return "no_unidades(LD)"
    if n == 5:
        return "excepcion_p5"
    if (gcd(r1, n) == 1) != (gcd(r2, n) == 1):
        return "mixta(unidad/no_unidad)" + ("_racional" if carmichael(n) <= 2 else "")
    return "sin_explicar"


def expansion_min_v(n: int, p: int) -> tuple[int, int]:
    """E𝔓: min sobre r ∈ Z/n y 𝔓 | p de v_𝔓(H_n(r) + H_{n′}(β²r) − α²·r·J_{n′}(β²r)·π²), con
    π = η_p − 1, α = n′⁻¹ mod p, β = p⁻¹ mod n′ (debe ser ≥ 3), y el mismo mínimo SIN el término
    π² en los r con p ∤ r (control: el mínimo debe ser ≤ 2; no baja en TODAS las unidades: con
    n′ = 4 no baja en ninguna unidad, porque J_4 se anula en los impares)."""
    P = pari()
    npr = n // p
    if p < 5 or n % (p * p) == 0 or npr < 2:
        raise ValueError("E𝔓 requiere p ≥ 5, p ∥ n y n′ ≥ 2")
    al, be = pow(npr, -1, p), pow(p, -1, npr)
    T = P(f"polcyclo({n})")
    pi = P(f"x^{(-npr) % n}-1")
    prs = P.idealprimedec(nf(n), p)
    h, hm, jm = nh(n), nh(npr), nj(npr)
    vmin = ctrl_min = 10**6
    for r in range(n):
        s = be * be * r % npr
        base = a_pari(h[r], n) + a_pari(tuple(int(c) for c in emb(n, npr, hm[s])), npr)
        termino = al * al * (r % p) * a_pari(tuple(int(c) for c in emb(n, npr, jm[s])), 2 * npr)
        resto = P.lift(P.Mod(base - termino * pi**2, T))
        ctrl = P.lift(P.Mod(base, T))
        for pr in prs:
            vmin = min(vmin, val(n, resto, pr))
            if gcd(r, p) == 1:
                ctrl_min = min(ctrl_min, val(n, ctrl, pr))
    return vmin, ctrl_min


def fallos_ep_p3(n: int) -> int:
    """Control de la hipótesis p ≥ 5 de E𝔓: con p = 3 (3 ∥ n, n′ = n/3 ≥ 2) cuenta los r ∈ Z/n
    con v_𝔓(resto de E𝔓) < 3 en algún 𝔓 | 3. Fuera del dominio del teorema: se espera > 0."""
    _dominio(n)
    P = pari()
    p, npr = 3, n // 3
    if n % 3 or n % 9 == 0 or npr < 2:
        raise ValueError("requiere 3 ∥ n y n′ ≥ 2")
    al, be = pow(npr, -1, p), pow(p, -1, npr)
    T = P(f"polcyclo({n})")
    pi = P(f"x^{(-npr) % n}-1")
    prs = P.idealprimedec(nf(n), p)
    h, hm, jm = nh(n), nh(npr), nj(npr)
    fallos = 0
    for r in range(n):
        s = be * be * r % npr
        base = a_pari(h[r], n) + a_pari(tuple(int(c) for c in emb(n, npr, hm[s])), npr)
        termino = al * al * (r % p) * a_pari(tuple(int(c) for c in emb(n, npr, jm[s])), 2 * npr)
        resto = P.lift(P.Mod(base - termino * pi**2, T))
        fallos += any(val(n, resto, pr) < 3 for pr in prs)
    return fallos


def identidades_simbolicas() -> dict[str, bool]:
    """sympy: Σ_{y<n} y·z^y = n/(z−1) y Σ_{y<n} y(n−y)·z^y = 2n·z/(z−1)² si z^n = 1, z ≠ 1;
    1/(αβ − 1) = AB/(A + B + 1) con A = 1/(α−1), B = 1/(β−1) (adición de cot);
    Σ_ζ yζ/(yζ − 1)² = q²·y^q/(y^q − 1)² (base de LD₂), comprobada para q = 2..7."""
    import sympy as sp

    y, n = sp.symbols("y n", integer=True, positive=True)
    z, a, b, t = sp.symbols("z alpha beta t")

    def con_zn_1(expr):
        """Rama z ≠ 1 de la suma cerrada y sustitución z^{n+k} → z^k (z^n = 1)."""
        e = sp.piecewise_fold(expr)
        if isinstance(e, sp.Piecewise):
            e = next(arg.args[0] for arg in e.args if arg.args[1] == sp.true)
        e = sp.expand(sp.powsimp(sp.expand(e)))
        e = e.replace(
            lambda x: x.is_Pow and x.base == z and x.exp.has(n),
            lambda x: z ** sp.simplify(x.exp - n),
        )
        return sp.simplify(e)

    s1 = con_zn_1(sp.summation(y * z**y, (y, 0, n - 1)))
    s2 = con_zn_1(sp.summation(y * (n - y) * z**y, (y, 0, n - 1)))
    A, B = 1 / (a - 1), 1 / (b - 1)
    ld2 = True
    for q in range(2, 8):
        zq = sp.exp(2 * sp.pi * sp.I / q)
        lhs = sum(t * zq**k / (t * zq**k - 1) ** 2 for k in range(q))
        rhs = q**2 * t**q / (t**q - 1) ** 2
        for tv in (sp.Rational(1, 3), sp.Rational(2, 7), sp.Integer(3)):
            ld2 &= abs(complex(sp.N((lhs - rhs).subs(t, tv), 40))) < 1e-30
    return {
        "suma_y": sp.simplify(s1 - n / (z - 1)) == 0,
        "suma_y(n-y)": sp.simplify(s2 - 2 * n * z / (z - 1) ** 2) == 0,
        "adicion_cot": sp.simplify(A * B / (A + B + 1) - 1 / (a * b - 1)) == 0,
        "base_LD2": bool(ld2),
    }


def tarea5(ns: list[int]) -> tuple[list[dict], list[dict], list[dict], list[dict]]:
    P = pari()
    resumen, coinc, expansion, salie = [], [], [], []
    for n in ns:
        h = nh(n)
        unid = unidades(n)
        grupos: dict[Elem, list[int]] = {}
        for r in range(n):
            grupos.setdefault(h[r], []).append(r)
        tipos = Counter()
        for rs in grupos.values():
            for i, r1 in enumerate(rs):
                for r2 in rs[i + 1 :]:
                    e = explicar(n, r1, r2)
                    tipos[e] += 1
                    coinc.append({"n": n, "r1": r1, "r2": r2, "explicacion": e})
        el = {r: a_pari(h[r], n) for r in range(n)}
        T = pari()(f"polcyclo({n})")
        normas = {r: P.norm(P.Mod(el[r], T)) for r in unid}
        orbs_u = [o for o in orbitas_cuadrados(n) if gcd(o[0], n) == 1]
        reps = [o[0] for o in orbs_u]
        normas_orb = {str(normas[r]) for r in reps}
        distintos_orb = len({h[r] for r in reps})
        trazas_u = {traza(n, h[r]) for r in unid}
        tw = {traza(n, _por_zeta(n, h[r])) for r in unid}
        fila: dict[str, object] = {
            "n": n,
            "phi": euler_phi(n),
            "valores_distintos_todos": len(grupos),
            "valores_distintos_unidades": len({h[r] for r in unid}),
            "coinc_galois": tipos["galois(misma_orbita)"],
            "coinc_R": tipos["R(n/2-r,c_n=0)"],
            "coinc_no_unidades": tipos["no_unidades(LD)"],
            "coinc_p5": tipos["excepcion_p5"],
            "coinc_R_galois": tipos["R+galois"],
            "coinc_mixtas": sum(c for k, c in tipos.items() if k.startswith("mixta")),
            "coinc_sin_explicar": tipos["sin_explicar"],
            "orbitas_unidades_valores_distintos": distintos_orb,
            "normas_distintas_orbitas": len(normas_orb),
            "trazas_distintas_unidades": len(trazas_u),
            "trazas_torcidas_Tr(H·zeta)_distintas": len(tw),
        }
        # valoraciones 𝔓-ádicas de diferencias entre unidades, un 𝔓 por primo p | n
        f = factorizar(n)
        for p, a in f.items():
            pr = P.idealprimedec(nf(n), p)[0]
            npr = n // p**a
            dist: Counter = Counter()
            for i, r1 in enumerate(unid):
                for r2 in unid[i + 1 :]:
                    if h[r1] == h[r2]:
                        continue
                    v = val(n, el[r1] - el[r2], pr)
                    dist[(v, "=" if (r1 - r2) % npr == 0 else "≠")] += 1
            vh = Counter(val(n, el[r], pr) if any(h[r]) else -1 for r in unid)
            fila[f"v_dif_p{p}"] = " ".join(f"{v}{s}:{c}" for (v, s), c in sorted(dist.items()))
            fila[f"v_H_p{p}"] = " ".join(f"{v}:{c}" for v, c in sorted(vh.items()))
        resumen.append(fila)
        # expansión E𝔓 (n = p·n′, p ≥ 5 primo, p ∤ n′, n′ ≥ 2), en todos los r y todos los 𝔓 | p
        for p, a in f.items():
            if a != 1 or p < 5 or n == p:
                continue
            npr = n // p
            prs = P.idealprimedec(nf(n), p)
            jm = nj(npr)
            vmin, ctrl_min = expansion_min_v(n, p)
            # J_{n′}(s) mod 𝔓: ¿se anula en algún primo sobre p? (s recorre Z/n′)
            jnul = []
            prs_m = P.idealprimedec(nf(npr), p)
            for s in range(npr):
                x = a_pari(jm[s], 2 * npr)
                if not any(jm[s]):
                    jnul.append(f"{s}:cero")
                    continue
                vs = [val(npr, x, q) for q in prs_m]
                if max(vs) > 0:
                    jnul.append(f"{s}:{vs}")
            expansion.append(
                {
                    "n": n,
                    "p": p,
                    "n_prima": npr,
                    "primos_sobre_p": len(prs),
                    "v_min_resto_E": vmin,
                    "v_min_control_sin_pi2_r_no_div_p": ctrl_min,
                    "J_nprima_divisible_por_algun_P": " ".join(jnul) or "-",
                }
            )
    # Salié para n = p² (p primo impar) y control con p = 2
    for p in (2, 3, 5, 7):
        n = p * p
        h = nh(n)
        fallos = 0
        for r in unidades(n):
            rb = pow(r, -1, n)
            ls = np.array(unidades(n), dtype=np.int64)
            pesos = (ls * ls * rb) % n
            v = p * plegar(n, (-2 * ls) % n, pesos)
            if reducir(n, v) != h[r]:
                fallos += 1
        salie.append({"n": n, "p": p, "unidades": euler_phi(n), "fallos_salie": fallos})
    return resumen, coinc, expansion, salie


def tarea5_tablas(ns: list[int]) -> tuple[list[dict], list[dict], list[dict]]:
    """Valores por (n, r) (grado, traza, norma, ¿unidad algebraica?), ceros de J_n y
    profundidad de congruencia en n = p^a frente a v_𝔮 de las diferencias."""
    import mpmath as mp

    mp.mp.dps = 30
    P = pari()
    valores, ceros_j, potencias = [], [], []
    for n in ns:
        h = nh(n)
        T = P(f"polcyclo({n})")
        cuad = sorted({j * j % n for j in unidades(n)})
        for r in range(n):
            x = a_pari(h[r], n)
            nm = P.norm(P.Mod(x, T))
            valores.append(
                {
                    "n": n,
                    "r": r,
                    "mcd": gcd(r, n),
                    "orbita": min(q * r % n for q in cuad),
                    "grado": len({h[q * r % n] for q in cuad}),
                    "traza": str(Fraction(traza(n, h[r]), n)),
                    "norma": str(nm),
                    "unidad_algebraica": bool(nm in (1, -1) and P.denominator(P.content(x)) == 1),
                    "H": mp.nstr(mp_valor(n, h[r], n), 25),
                }
            )
        j = nj(n)
        for s in range(n):
            if not any(j[s]):
                ceros_j.append({"n": n, "s": s, "mcd": gcd(s, n), "H_n(s)": str(h[s])})
        f = factorizar(n)
        if len(f) == 1:
            ((p, a),) = f.items()
            pr = P.idealprimedec(nf(n), p)[0]
            dist: Counter = Counter()
            unid = unidades(n)
            for i, r1 in enumerate(unid):
                for r2 in unid[i + 1 :]:
                    if h[r1] == h[r2]:
                        dist[("igual", 0)] += 1
                        continue
                    prof = max(e for e in range(a + 1) if (r1 - r2) % p**e == 0)
                    dist[(val(n, a_pari(h[r1], n) - a_pari(h[r2], n), pr), prof)] += 1
            potencias.append(
                {
                    "n": n,
                    "p": p,
                    "a": a,
                    "v_p_en_Q(zeta_n)": euler_phi(n),
                    "v_dif:profundidad:pares": " ".join(
                        f"{v}:{d}:{c}" for (v, d), c in sorted(dist.items(), key=str)
                    ),
                }
            )
    return valores, ceros_j, potencias


def en_rad(n: int, x, p: int) -> bool:
    """¿x ∈ p·O localizado en p? (x ∈ Q(ζ_n), p ∤ n): v_𝔭(x) ≥ 1 en todo 𝔭 | p."""
    return all(val(n, x, q) >= 1 for q in pari().idealprimedec(nf(n), p))


def tarea5_lema_j(ns: list[int]) -> tuple[list[dict], list[dict]]:
    """Lema J (p ≥ 7: J_p(s) ≡ 1/12 mod 𝔮), J_p(0) = −(p²−1)/12, LD₂ y cierre de ceros de J."""
    P = pari()
    filas_j = []
    for p in [q for q in ns if _es_primo(q) and q >= 5]:
        j = nj(p)
        pr = P.idealprimedec(nf(p), p)[0]
        T = P(f"polcyclo({p})")
        j0_ok = a_pari(j[0], 2 * p) == P(f"-({p}^2-1)/12")
        v12 = min(val(p, P.lift(P.Mod(a_pari(j[s], 2 * p) - P("1/12"), T)), pr) for s in range(p))
        vj0 = min(
            val(p, P.lift(P.Mod(a_pari(j[s], 2 * p) - a_pari(j[0], 2 * p), T)), pr)
            for s in range(1, p)
        )
        filas_j.append(
            {
                "p": p,
                "J_p(0)=-(p^2-1)/12": j0_ok,
                "v_min(J_p(s)-1/12)": v12,
                "v_min(J_p(s)-J_p(0)),s!=0": vj0,
                "v_J_p(s)": " ".join(
                    sorted({str(val(p, a_pari(j[s], 2 * p), pr)) for s in range(p) if any(j[s])})
                ),
            }
        )
    # LD₂: J_n(q·s) = q²·J_{n′}(s) − [q ∤ n′]·J_{n′}(q̄·s)
    ld2_compr = ld2_fallos = 0
    for n in ns:
        for q in factorizar(n):
            npr = n // q
            if npr == 1:
                continue
            for s in range(npr):
                ld2_compr += 1
                v = q**3 * emb(n, npr, nj(npr)[s])
                if npr % q:
                    v = v - q * emb(n, npr, nj(npr)[pow(q, -1, npr) * s % npr])
                if reducir(n, v) != nj(n)[q * s % n]:
                    ld2_fallos += 1
    # cierre de ceros: los heredados por LD₂ de J_4(±1) = J_5(±1) = 0 frente a los observados
    pred: dict[int, set[int]] = {}
    obs: dict[int, set[int]] = {}
    for n in ns:
        obs[n] = {s for s in range(n) if not any(nj(n)[s])}
        z = {1, 3} if n == 4 else ({1, 4} if n == 5 else set())
        for q in factorizar(n):
            npr = n // q
            if npr < 4:
                continue
            for s1 in pred.get(npr, set()):
                if npr % q == 0 or pow(q, -1, npr) * s1 % npr in pred[npr]:
                    z.add(q * s1 % n)
        pred[n] = z
    ceros = [
        {
            "comprobaciones_LD2": ld2_compr,
            "fallos_LD2": ld2_fallos,
            "n_con_ceros_no_heredados": " ".join(str(n) for n in ns if obs[n] - pred[n]) or "-",
            "n_con_heredados_no_nulos": " ".join(str(n) for n in ns if pred[n] - obs[n]) or "-",
            "total_ceros": sum(len(v) for v in obs.values()),
        }
    ]
    return filas_j, ceros


def tarea5_certificados(ns: list[int]) -> list[dict]:
    """Certificados de separación por E𝔓 en p ∥ n, p ≥ 5, n′ = n/p ≥ 2 (pares de unidades):
    caso A (r1 ≢ r2 mod n′): d = H_{n′}(β²r1) − H_{n′}(β²r2) ∉ p·O;
    caso B (r1 ≡ r2 mod n′): J_{n′}(β²r1) ∉ p·O.
    Consistencia (puede fallar): certificado A ⇒ min_𝔓 v_𝔓(H(r1) − H(r2)) = 0 y B ⇒ = 2."""
    P = pari()
    filas = []
    for n in ns:
        h = nh(n)
        unid = unidades(n)
        pares = [(r1, r2) for i, r1 in enumerate(unid) for r2 in unid[i + 1 :] if h[r1] != h[r2]]
        if not pares:
            continue
        el = {r: a_pari(h[r], n) for r in unid}
        cert_union: set[tuple[int, int]] = set()
        fila: dict = {"n": n, "pares_valores_distintos": len(pares)}
        for p, a in factorizar(n).items():
            npr = n // p
            if a != 1 or p < 5 or npr < 2:
                continue
            be = pow(p, -1, npr)
            hm, jm = nh(npr), nj(npr)
            prs = P.idealprimedec(nf(n), p)
            cA = cB = incons = 0
            for r1, r2 in pares:
                s1, s2 = be * be * r1 % npr, be * be * r2 % npr
                if s1 == s2:
                    ok = not en_rad(npr, a_pari(jm[s1], 2 * npr), p)
                    esperado = 2
                    cB += ok
                else:
                    ok = not en_rad(npr, a_pari(hm[s1], npr) - a_pari(hm[s2], npr), p)
                    esperado = 0
                    cA += ok
                if ok:
                    cert_union.add((r1, r2))
                    vmin = min(val(n, el[r1] - el[r2], q) for q in prs)
                    if vmin != esperado:
                        incons += 1
            fila[f"p{p}_cert_A"] = cA
            fila[f"p{p}_cert_B"] = cB
            fila[f"p{p}_inconsistencias"] = incons
        fila["certificados_union"] = len(cert_union)
        fila["sin_certificar"] = len(pares) - len(cert_union)
        filas.append(fila)
    return filas


def tarea5_soporte_normas(ns: list[int]) -> list[dict]:
    """Primos que dividen el numerador de N(H_n(r1) − H_n(r2)) (unidades, valores distintos) y de
    N(J_n(s)) (s unidad). Si solo apareciesen primos de n, las diferencias serían S-unidades."""
    from sympy import factorint

    P = pari()
    filas = []
    for n in ns:
        T = P(f"polcyclo({n})")
        h, j = nh(n), nj(n)
        us = unidades(n)
        sop_d: set[int] = set()
        sop_j: set[int] = set()
        vals = sorted({h[r] for r in us})
        for i, x in enumerate(vals):
            for y in vals[i + 1 :]:
                nm = P.norm(P.Mod(a_pari(x, n) - a_pari(y, n), T))
                sop_d |= set(factorint(abs(int(P.numerator(nm)))))
        for s in us:
            if any(j[s]):
                nm = P.norm(P.Mod(a_pari(j[s], 2 * n), T))
                sop_j |= set(factorint(abs(int(P.numerator(nm)))))
        filas.append(
            {
                "n": n,
                "primos_de_n": " ".join(map(str, sorted(factorizar(n)))),
                "primos_normas_diferencias": " ".join(map(str, sorted(sop_d))),
                "primos_normas_J": " ".join(map(str, sorted(sop_j))),
                "solo_primos_de_n": sop_d <= set(factorizar(n)),
            }
        )
    return filas


def cotas_s2(primos: list[int]) -> list[dict]:
    """Umbrales de la proposición S2 (§15.6): C_p = Σ_{u=1}^{p−1} csc(π₀·u/p), (p²−1)/12 y el
    menor primo q > máx(C_p, (p²−1)/12). q es SOLO un umbral: no se calcula ningún H_n ni J_n.

    C_p se calcula por dos vías con mpmath a 50 dígitos: Σ csc y 2·Σ 1/|η_p^u − 1|. El control
    negativo comprueba que el primo anterior a q_min NO cumple la condición (q_min es mínimo)."""
    import mpmath as mp

    mp.mp.dps = 50
    filas = []
    for p in primos:
        if not (_es_primo(p) and p >= 7):
            raise ValueError("S2 exige p primo ≥ 7")
        c_csc = mp.fsum(1 / mp.sin(mp.pi * u / p) for u in range(1, p))
        c_eta = 2 * mp.fsum(1 / abs(mp.expjpi(-2 * mp.mpf(u) / p) - 1) for u in range(1, p))
        cota_j = Fraction(p * p - 1, 12)
        umbral = max(c_csc, mp.mpf(cota_j.numerator) / cota_j.denominator)
        q = int(mp.floor(umbral)) + 1
        while not _es_primo(q) or q == p:
            q += 1
        anterior = q - 1
        while anterior > 1 and (not _es_primo(anterior) or anterior == p):
            anterior -= 1
        filas.append(
            {
                "p": p,
                "C_p": mp.nstr(c_csc, 20),
                "dif_dos_vias_C_p": mp.nstr(abs(c_csc - c_eta), 3),
                "(p^2-1)/12": str(cota_j),
                "q_min": q,
                "primo_anterior": anterior,
                "control_anterior_cumple": bool(anterior > umbral),
            }
        )
    return filas


def coeficientes_formales_J(orden: int = 4) -> list[dict]:
    """Lema LJ4 (§15.5): desarrollo formal de T(X, Y) = ((1+π)^X − 1)·(1+π)^Y/((1+π)^Y − 1)² en
    potencias de π, con X = s/Y. Para cada e = −1..orden da: el término constante en Y del
    coeficiente de π^e (la suma en w ∈ F_p^* vale −CT mod p si p − 1 > máx|exponente de Y|), el
    rango de exponentes de Y y los primos de los denominadores (deben ser primos con p)."""
    import sympy as sp

    X, Y, s, t = sp.symbols("X Y s t")
    M = orden + 1  # se trunca en t^M dentro del corchete (T = Y⁻²·t⁻¹·corchete)

    def binom(z, j):
        return sp.ff(z, j) / sp.factorial(j)

    num = sum(binom(X, j) * t ** (j - 1) for j in range(1, M + 2))  # ((1+t)^X − 1)/t
    e_y = sum(binom(Y, j) * t**j for j in range(0, M + 1))  # (1+t)^Y
    q = sp.expand(sum(sp.cancel(binom(Y, j) / Y) * t ** (j - 1) for j in range(1, M + 2)))
    d = sp.expand(q - 1)  # q = 1 + d, d ∈ t·Q[Y][t]
    inv2 = sum((-1) ** i * (i + 1) * d**i for i in range(0, M + 1))  # (1 + d)^{−2}
    corchete = sp.expand(num * e_y * inv2)
    poly_t = sp.Poly(corchete, t)
    filas = []
    for e in range(-1, orden + 1):
        c = poly_t.coeff_monomial(t ** (e + 1)) if e + 1 <= M else 0
        c = sp.expand(c / Y**2)
        dens: set[int] = set()
        for term in sp.Add.make_args(c):
            dens |= {int(q_) for q_ in sp.factorint(int(sp.fraction(term.as_coeff_Mul()[0])[1]))}
        cy = sp.expand(c.subs(X, s / Y))
        exps = [int(m.as_coeff_exponent(Y)[1]) for m in sp.Add.make_args(cy)]
        ct = sp.factor(sum(m for m in sp.Add.make_args(cy) if not m.has(Y)))
        filas.append(
            {
                "e": e,
                "menos_CT": str(sp.factor(-ct)),
                "exp_Y_min": min(exps),
                "exp_Y_max": max(exps),
                "primos_denominadores": " ".join(map(str, sorted(dens))) or "-",
            }
        )
    return filas


def comprobar_lj4(primos: list[int]) -> list[dict]:
    """LJ4: v_𝔮(J_p(s) − J_p(0) + (s²/480)·π_p⁴) ≥ 5 y v_𝔮(J_p(s) − J_p(0)) = 4 para s ∈ U_p.
    Control: con 240 en vez de 480 el resto NO llega a 5."""
    P = pari()
    filas = []
    for p in primos:
        j = nj(p)
        pr = P.idealprimedec(nf(p), p)[0]
        T = P(f"polcyclo({p})")
        pi4 = P(f"(x^{p - 1}-1)^4")
        j0 = a_pari(j[0], 2 * p)
        vres = vdif = 10**6
        vdif_max = -1
        vctrl = -1
        for s in range(1, p):
            dif = a_pari(j[s], 2 * p) - j0
            vres = min(vres, val(p, P.lift(P.Mod(dif + P(f"{s}^2/480") * pi4, T)), pr))
            v = val(p, P.lift(P.Mod(dif, T)), pr)
            vdif, vdif_max = min(vdif, v), max(vdif_max, v)
            vctrl = max(vctrl, val(p, P.lift(P.Mod(dif + P(f"{s}^2/240") * pi4, T)), pr))
        filas.append(
            {
                "p": p,
                "v_min_resto_s2/480": vres,
                "v_min_J(s)-J(0)": vdif,
                "v_max_J(s)-J(0)": vdif_max,
                "control_240_v_max": vctrl,
            }
        )
    return filas


def constantes_sa_v(primos: list[int]) -> list[dict]:
    """Constantes de la prueba de SA-v (solo enteros; no calcula ningún H_n):
    b1_k = Σ_{a=1}^{p−1} a·C(2a, k) y b2_k = Σ_{a=1}^{p−1} a²·C(2a, k) módulo p.
    Teorema (Wilson): b1_k ≡ 0 para k ≤ p − 3, b1_{p−2} ≡ −1/2; b2_k ≡ 0 para k ≤ p − 4,
    b2_{p−3} ≡ 1/2. Devuelve el primer k no nulo y su valor por p."""
    from math import comb

    filas = []
    for p in primos:
        b1 = [sum(a * comb(2 * a, k) for a in range(1, p)) % p for k in range(p)]
        b2 = [sum(a * a * comb(2 * a, k) for a in range(1, p)) % p for k in range(p)]
        k1 = next(k for k, x in enumerate(b1) if x)
        k2 = next(k for k, x in enumerate(b2) if x)
        filas.append(
            {
                "p": p,
                "k1": k1,
                "b1_k1": b1[k1],
                "esperado_k1=p-2_b1=-1/2": int(k1 == p - 2 and b1[k1] == (-pow(2, -1, p)) % p),
                "k2": k2,
                "b2_k2": b2[k2],
                "esperado_k2=p-3_b2=1/2": int(k2 == p - 3 and b2[k2] == pow(2, -1, p)),
            }
        )
    return filas


def comprobar_sa_v(primos: list[int]) -> list[dict]:
    """SA-v: H_{p²}(r) ≡ −(p·r̄/2)·π_{p²}⁻² (mod p·π_{p²}⁻¹), es decir, v_𝔓 del resto ≥ p² − p − 1,
    con 𝔓 = (π_{p²}), π_{p²} = η_{p²} − 1. Control: con r en lugar de r̄ el resto baja a
    v = p² − p − 2 en algún r si p ≥ 5 (con p = 3, r ≡ r̄ mod 3 y el control no puede fallar)."""
    P = pari()
    filas = []
    for p in primos:
        n = p * p
        h = nh(n)
        pr = P.idealprimedec(nf(n), p)[0]
        T = P(f"polcyclo({n})")
        inv2 = P.lift(P.Mod(P(f"x^{n - 1}-1"), T) ** -2)
        vres, vctrl, vh = 10**6, 10**6, set()
        fallos_cerrada = 0
        for r in unidades(n):
            rb = pow(r, -1, n)
            x = a_pari(h[r], n)
            # fórmula cerrada: H_{p²}(r) = p·Σ_a η_{p²}^{2a}·η_p^{−x_a·α₁(a)}/(η_p^{x_a} − 1),
            # con x_a ≡ r·ā (mod p) y α₁(a) = ⌊⟨a²·r̄⟩_{p²}/p⌋ (paso 1 de la prueba de SA-v)
            cerrada = P(0)
            for a in range(1, p):
                xa = r * pow(a, -1, p) % p
                al1 = (a * a * rb % n) // p
                e1 = (-(2 * a) - p * (-xa * al1)) % n  # η_{p²}^{2a}·η_p^{−x_a·α₁}
                cerrada += P(f"Mod(x^{e1},{T})/Mod(x^{(-p * xa) % n}-1,{T})")
            if P.lift(p * cerrada) != P.lift(P.Mod(x, T)):
                fallos_cerrada += 1
            vh.add(val(n, x, pr))
            vres = min(vres, val(n, P.lift(P.Mod(x + P(f"{p}*{rb}/2") * inv2, T)), pr))
            # control: r en lugar de r̄ (falla si r² ≢ 1 mod p; con p = 3 no puede fallar)
            vctrl = min(vctrl, val(n, P.lift(P.Mod(x + P(f"{p}*{r}/2") * inv2, T)), pr))
        filas.append(
            {
                "p": p,
                "n": n,
                "v_H_unidades": " ".join(map(str, sorted(vh))),
                "esperado_p2-p-2": n - p - 2,
                "v_min_resto": vres,
                "esperado_min_p2-p-1": n - p - 1,
                "control_r_en_vez_de_rinv_v_min": vctrl,
                "fallos_formula_cerrada": fallos_cerrada,
            }
        )
    return filas


def pares_sa_v(p: int) -> dict[str, int]:
    """SA-v (b) y (c) por pares, cruzando dos vías: v_𝔓(H_B(r₁) − H_A(r₂)) para r₁, r₂ ∈ U_{p²}
    (incluido r₁ = r₂), con H_B por el lema K (nh) y H_A por PARI (hdir). Esperado: +∞ si r₁ = r₂,
    p² − 3 si r₁ ≡ r₂ (mod p) y p² − p − 2 si no. Cruzar las vías detecta la mutación r → r + p,
    que deja invariante la estructura de pares de una sola vía."""
    P = pari()
    n = p * p
    h = nh(n)
    pr = P.idealprimedec(nf(n), p)[0]
    T = P(f"polcyclo({n})")
    us = unidades(n)
    ha = {r: h_pari(n, r) for r in us}
    esperado = {"igual": 10**6, "mod_p": n - 3, "distinto_mod_p": n - p - 2}
    cuenta = {"igual": 0, "mod_p": 0, "distinto_mod_p": 0, "fallos": 0}
    for r1 in us:
        hb = a_pari(h[r1], n)
        for r2 in us:
            clase = "igual" if r1 == r2 else ("mod_p" if (r1 - r2) % p == 0 else "distinto_mod_p")
            cuenta[clase] += 1
            if val(n, P.lift(P.Mod(hb - ha[r2], T)), pr) != esperado[clase]:
                cuenta["fallos"] += 1
    return {"p": p, "n": n, **cuenta}


def todos_distintos_p2(p: int) -> dict:
    """SA-v (e): los p² valores H_{p²}(r), r mod p², son distintos (teorema con p = 3 y p ≥ 7;
    con p = 5 debe fallar, porque H_5 repite valores). Comprueba también H_{p²}(p·s) = p·H_p(s)
    (LD con q | n′) y las valoraciones de las no unidades."""
    P = pari()
    n = p * p
    h, hp = nh(n), nh(p)
    pr = P.idealprimedec(nf(n), p)[0]
    distintos = len(set(h.values()))
    ld_fallos = sum(
        reducir(n, p * p * emb(n, p, hp[s % p])) != h[p * s % n] for s in range(p)
    )  # n·H_{p²}(ps) = p²·(p·H_p(s)), con nh(p)[s] = p·H_p(s)
    v_no_u = {val(n, a_pari(h[p * s], n), pr) for s in range(p)}
    v_u = {val(n, a_pari(h[r], n), pr) for r in unidades(n)}
    coinc = sorted((r1, r2) for r1 in range(n) for r2 in range(r1 + 1, n) if h[r1] == h[r2])
    return {
        "p": p,
        "n": n,
        "valores_distintos": distintos,
        "fallos_LD": ld_fallos,
        "v_no_unidades": " ".join(map(str, sorted(v_no_u))),
        "v_unidades": " ".join(map(str, sorted(v_u))),
        "pares_coincidentes": " ".join(f"{a}-{b}" for a, b in coinc[:6]) or "-",
        "num_pares_coincidentes": len(coinc),
    }


def _por_zeta(n: int, x: Elem) -> Elem:
    v = np.zeros(n + 1, dtype=np.int64)
    v[1 : len(x) + 1] = x
    return reducir(n, v)


def tarea5_c2prima(primos: list[int]) -> list[dict]:
    """C2′ (VERIFICADO) reescrito para H: H_p(t) ≡ 1/2 − (t/12)·π² (mod 𝔮³), p ≥ 7."""
    P = pari()
    filas = []
    for p in primos:
        h = nh(p)
        pr = P.idealprimedec(nf(p), p)[0]
        T = P(f"polcyclo({p})")
        pi = P(f"x^{p - 1}-1")
        vmin = 10**6
        for t in range(1, p):
            resto = P.lift(P.Mod(a_pari(h[t], p) - P("1/2") + P(f"{t}/12") * pi**2, T))
            vmin = min(vmin, val(p, resto, pr))
        filas.append({"p": p, "v_min_resto_C2prima_en_H": vmin})
    return filas


# ----------------------------------------------------------------------------- tarea 6


def h_fft(n: int) -> np.ndarray:
    _dominio(n)
    us = np.array(unidades(n))
    seq = np.zeros(n, dtype=np.complex128)
    ub = np.array([pow(int(u), -1, n) for u in us])
    seq[ub] = -0.5 + 0.5j / np.tan(np.pi * us / n)  # a[w] = g(w̄)
    return np.fft.fft(seq)


def h_directa(n: int) -> np.ndarray:
    _dominio(n)
    us = np.array(unidades(n))
    ub = np.array([pow(int(u), -1, n) for u in us])
    g = -0.5 + 0.5j / np.tan(np.pi * us / n)
    r = np.arange(n)
    return np.exp(-2j * np.pi * np.outer(r, ub) / n) @ g


def h_ld(n: int, cache_ld: dict | None = None) -> np.ndarray:
    """Unidades por suma directa; no unidades por LD (y H_n(0) = −φ/2), recursivo."""
    _dominio(n)
    memo = {} if cache_ld is None else cache_ld
    if n in memo:
        return memo[n]
    us = np.array(unidades(n))
    ub = np.array([pow(int(u), -1, n) for u in us])
    g = -0.5 + 0.5j / np.tan(np.pi * us / n)
    out = np.zeros(n, dtype=np.complex128)
    out[us] = np.exp(-2j * np.pi * np.outer(us, ub) / n) @ g
    out[0] = -euler_phi(n) / 2
    for r in range(1, n):
        if gcd(r, n) == 1:
            continue
        q = min(factorizar(gcd(r, n)))
        npr = n // q
        if npr == 1:
            continue
        sub = h_ld(npr, memo)
        s = r // q
        if npr % q == 0:
            out[r] = q * sub[s % npr]
        else:
            out[r] = q * sub[s % npr] - sub[pow(q, -1, npr) * s % npr]
    memo[n] = out
    return out


def tarea6(ns: list[int]) -> list[dict]:
    import mpmath as mp

    mp.mp.dps = 30
    filas = []
    for n in ns:
        ref = np.array([float(mp_valor(n, nh(n)[r], n)) for r in range(n)])
        res = {}
        for nombre, fn in (("fft", h_fft), ("directa", h_directa), ("ld", h_ld)):
            vals = fn(n)
            err = float(np.max(np.abs(vals - ref)))
            t = min(timeit.repeat(lambda fn=fn, n=n: fn(n), number=200, repeat=5)) / 200
            res[nombre] = (t, err)
        filas.append(
            {
                "n": n,
                "t_fft_us": f"{1e6 * res['fft'][0]:.2f}",
                "t_directa_us": f"{1e6 * res['directa'][0]:.2f}",
                "t_ld_us": f"{1e6 * res['ld'][0]:.2f}",
                "err_fft": f"{res['fft'][1]:.2e}",
                "err_directa": f"{res['directa'][1]:.2e}",
                "err_ld": f"{res['ld'][1]:.2e}",
            }
        )
    # coste del algoritmo (sin valores de H): vectores aleatorios con soporte arbitrario
    rng = np.random.default_rng(SEMILLA)
    for N in (64, 256, 1024, 4096):
        x = rng.standard_normal(N) + 1j * rng.standard_normal(N)
        W = np.exp(-2j * np.pi * np.outer(np.arange(N), np.arange(N)) / N)
        t1 = min(timeit.repeat(lambda x=x: np.fft.fft(x), number=50, repeat=5)) / 50
        t2 = min(timeit.repeat(lambda W=W, x=x: W @ x, number=5, repeat=3)) / 5
        filas.append(
            {
                "n": f"aleatorio_N={N}",
                "t_fft_us": f"{1e6 * t1:.2f}",
                "t_directa_us": f"{1e6 * t2:.2f}",
                "t_ld_us": "",
                "err_fft": f"{float(np.max(np.abs(np.fft.fft(x) - W @ x))):.2e}",
                "err_directa": "",
                "err_ld": "",
            }
        )
    return filas


# ----------------------------------------------------------------------------- principal


def escribir(nombre: str, filas: list[dict]) -> Path:
    ruta = DATOS / f"p19_exploracion_{nombre}.csv"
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


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rapido", action="store_true", help="solo n ≤ 20 (prueba de humo)")
    args = ap.parse_args()
    tope = 20 if args.rapido else N_MAX
    ns = list(range(2, tope + 1))
    t0 = time.perf_counter()
    cron: dict[str, float] = {}

    def paso(nombre: str, t: float) -> None:
        cron[nombre] = time.perf_counter() - t
        print(f"[{nombre}] {cron[nombre]:.1f} s", flush=True)

    print("identidades simbólicas (sympy):", identidades_simbolicas())
    t = time.perf_counter()
    f1 = tarea1(ns)
    escribir("lema_k", f1)
    paso("tarea1", t)
    print(
        "  discrepancias A/B:",
        sum(f["discrepancias_via_A_vs_B"] for f in f1),
        "| err C max:",
        max(float(f["error_max_via_C_float64"]) for f in f1),
    )

    t = time.perf_counter()
    f2 = tarea2(ns)
    escribir("galois", f2)
    paso("tarea2", t)
    print(
        "  fallos σ:",
        sum(f["fallos_sigma_k2"] for f in f2),
        "| reflexión:",
        sum(f["fallos_reflexion_general"] for f in f2),
        "| órbitas fórmula≠contadas:",
        sum(f["orbitas_formula"] != f["orbitas_contadas"] for f in f2),
    )

    t = time.perf_counter()
    pares = [(n, r) for n in range(3, tope + 1) for r in range(2, n) if gcd(n, r) == 1]
    f3 = tarea3_pslq(pares)
    escribir("reciprocidad_pslq", f3)
    f3t, T = tarea3_trazas(ns)
    escribir("trazas", f3t)
    f3r = tarea3_relaciones_trazas(T) if tope == N_MAX else []
    escribir("trazas_relaciones", f3r)
    rec = tarea3_reciprocidad_trazas(T)
    escribir("trazas_reciprocidad_cuadratica", [rec])
    paso("tarea3", t)
    print(
        "  PSLQ:",
        Counter(f["pslq"] for f in f3),
        "| dim exacta:",
        Counter(f["dim_relaciones_exacta"] for f in f3),
    )
    print("  trazas:", sum(f["fallos_formula_traza_unidades"] for f in f3t), rec, f3r)

    t = time.perf_counter()
    f4, k4 = tarea4(ns)
    escribir("multiplicatividad", f4)
    paso("tarea4", t)
    print("  ", k4, "| fallos triángulo:", sum(f["fallos_triangulo"] for f in f4))

    t = time.perf_counter()
    res, coinc, expn, salie = tarea5(ns)
    escribir("separacion", res)
    escribir("coincidencias", coinc)
    escribir("expansion", expn)
    escribir("salie", salie)
    vals, cj, pot = tarea5_tablas(ns)
    escribir("valores", vals)
    escribir("ceros_J", cj)
    escribir("potencias_primo", pot)
    print("  ceros de J_n:", [(c["n"], c["s"]) for c in cj])
    fj, cz = tarea5_lema_j(ns)
    escribir("lema_J", fj)
    escribir("ceros_J_herencia", cz)
    print(
        "  lema J:", [(f["p"], f["v_min(J_p(s)-1/12)"], f["v_min(J_p(s)-J_p(0)),s!=0"]) for f in fj]
    )
    print("  LD2 / herencia de ceros:", cz)
    sop = tarea5_soporte_normas([n for n in ns if n <= 20])
    escribir("soporte_normas", sop)
    print("  S-unidades (n ≤ 20):", [(f["n"], f["solo_primos_de_n"]) for f in sop])
    cert = tarea5_certificados(ns)
    escribir("certificados", cert)
    print(
        "  certificados:",
        [
            (c["n"], c["pares_valores_distintos"], c["sin_certificar"])
            for c in cert
            if any(k.startswith("p") for k in c)
        ],
    )
    print("  inconsistencias:", sum(v for c in cert for k, v in c.items() if "incons" in k))
    print(
        "  unidades algebraicas (r unidad):",
        sum(1 for v in vals if v["unidad_algebraica"] and v["mcd"] == 1),
        "de",
        sum(1 for v in vals if v["mcd"] == 1),
    )
    c2 = tarea5_c2prima([p for p in range(7, tope + 1) if _es_primo(p)])
    escribir("c2prima_en_H", c2)
    cs2 = cotas_s2([p for p in range(7, 32) if _es_primo(p)])
    escribir("cotas_s2", cs2)
    escribir("lema_J_orden4_formal", coeficientes_formales_J())
    escribir("lema_J_orden4", comprobar_lj4([p for p in range(7, tope + 1) if _es_primo(p)]))
    escribir("salie_valoracion", comprobar_sa_v([p for p in (3, 5, 7) if p * p <= tope]))
    escribir("salie_pares", [pares_sa_v(p) for p in (3, 5, 7) if p * p <= tope])
    escribir("salie_todos_distintos", [todos_distintos_p2(p) for p in (3, 5, 7) if p * p <= tope])
    escribir(
        "ep_p3_fallos",
        [{"n": n, "fallos": fallos_ep_p3(n)} for n in range(6, tope + 1, 3) if n % 9 and n > 3],
    )
    escribir("salie_constantes", constantes_sa_v([p for p in range(3, tope + 1) if _es_primo(p)]))
    print("  cotas S2:", [(f["p"], f["C_p"][:6], f["(p^2-1)/12"], f["q_min"]) for f in cs2])
    paso("tarea5", t)
    print(
        "  sin explicar:",
        [(c["n"], c["r1"], c["r2"]) for c in coinc if c["explicacion"] == "sin_explicar"],
    )

    t = time.perf_counter()
    f6 = tarea6([7, 12, 30, 59, 60] if tope == N_MAX else [7, 12])
    escribir("tiempos", f6)
    paso("tarea6", t)
    print(
        f"total {time.perf_counter() - t0:.1f} s; cond. no aplica (sin sistemas lineales); "
        f"log10(N_MAX)={log10(N_MAX):.2f}"
    )


if __name__ == "__main__":
    main()
