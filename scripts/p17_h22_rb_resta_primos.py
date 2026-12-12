"""H22 · RB⁻ sobre los primos: depende de la primera cifra, oscila con log_b N y no oscila solo si
b − 1 es potencia de 2.

Origen: literatura de la primera cifra de los primos (Whitney 1972, Cohen–Katz 1984, Glunz 2022 y
Adamczewski–Drmota–Müllner; ficha fuentes/primera-cifra-primos-whitney-cohen-katz-glunz.md), más la
forma cerrada de RB⁻ (informes/definiciones-formales.md §3). NO hay exploración con datos: el
código solo se probó con b = 3, 4 y 10, fuera del dominio. Nadie del proyecto ha calculado
RB⁻ sobre primos en las bases de prueba.

Notación:
  b ≥ 3, m = b − 1, L(n) = primera cifra (la más significativa) de n en base b, con L ∈ 1..m.
  Para n > m, RB⁻(n) = (2L(n) − n) mod m ∈ 0..m−1. El valor especial m solo aparece en n = m·b^j,
  que no es primo si n > m.
  c_L(r) = [mcd(2L − r, m) = 1], φ = φ(m), y π*(N) = #{p primo : m < p ≤ N}.

TEOREMA (asintótico; usa el teorema de los números primos en progresiones, Siegel–Walfisz):
  (a) En cada bloque I = [L·b^j, (L+1)·b^j), los primos se equidistribuyen entre las unidades
      mod m. Por eso, #{p ≤ N : L(p) = L, RB⁻(p) = r} = (c_L(r)/φ)·π_L(N) + o(π(N)).
  (b) f_r(N) := #{p ≤ N : RB⁻(p) = r}/π(N) = Σ_L w_L(N)·c_L(r)/φ + o(1), con w_L(N) la fracción
      de primos ≤ N cuya primera cifra es L.
  (c) Sea N = t·b^k con 1 ≤ t < b. Cuando k → ∞, w_L(N) → F_L(t) = (1/m + mín(máx(t − L, 0), 1))/t,
      la misma ley que para los enteros. Por tanto, f_r(N) − Φ_r(t) → 0, con
      Φ_r(t) = Σ_L F_L(t)·c_L(r)/φ.
  (d) Φ_r es constante en t si y solo si c_L(r) es constante en L (Φ_r·t es lineal a trozos).
      Además, c_L(r) es constante en L para todo r si y solo si m es potencia de 2: en ese caso,
      c_L(r) = [r impar]. Si un primo impar q divide a m, con L = (q+1)/2 se tiene 2L − 1 = q, así
      que c_L(1) = 0 mientras que c_1(1) = 1.
  Conclusión: las frecuencias de RB⁻ sobre los primos convergen si y solo si b − 1 es potencia
  de 2. En otro caso, oscilan con periodo 1 en log_b N.
  Corolario para H7b: los filtros unilaterales que da RB⁻ son exactamente la rueda mod m. Si
  mcd(2L − r, m) > 1, todo n con L(n) = L y RB⁻(n) = r tiene un factor común con m; si
  mcd(2L − r, m) = 1, hay primos con ese par (L, r) (por (a)).

DOMINIO DE PRUEBA (todo fijado):
  bases con m = 2^a: b ∈ {5, 9, 17, 33} (m = 4, 8, 16, 32);
  bases con m divisible por un primo impar: b ∈ {6, 7, 11, 13, 14, 19}
    (m = 5, 6, 10, 12, 13, 18).
  k_b = mín{k : b^k ≥ 10^7} y B = b^{k_b}.
  Rejilla de N: N_t = ⌊t·B⌋ con t = 1, 1,5, 2, …, b − 0,5 (2b − 2 puntos).
  Primos m < p ≤ N_max = ⌊(b − 0,5)·B⌋, con criba exacta propia.
DOMINIO DE VALIDEZ (teórico): todo b ≥ 3, en el límite N → ∞ (teorema anterior).

PREDICCIONES (lectura literal; tolerancias fijadas ahora):
  P1 (mecanismo: L y p mod m independientes). Para cada base y cada L, con n_L primos en
      (m, N_max] de primera cifra L: máx_r |f(r | L) − c_L(r)/φ| ≤ ε_L = máx(0,002, 5/√(φ·n_L)).
  P2 (ley con N finito). Para cada base, cada N de la rejilla y cada r:
      |f_r(N) − f̂_r(N)| ≤ ε_N = máx(0,002, 2,5/√π*(N)).
      Aquí f̂_r(N) = Σ_L ŵ_L(N)·c_L(r)/φ, donde ŵ_L(N) se obtiene con li: Σ_j de li(·) sobre los
      bloques de primera cifra L hasta N, normalizado (fichero datos/p17_h22_prediccion.csv,
      escrito en el preregistro).
  P3 (dicotomía; se sigue de P2 y de las amplitudes Â calculadas en el preregistro).
      - Si m = 2^a, la amplitud observada A_r = máx_N f_r − mín_N f_r cumple máx_r A_r ≤ 2·ε_máx.
      - En otro caso, máx_r A_r ≥ máx_r Â_r − 2·ε_máx, con máx_r Â_r > 0,02 en todas esas bases.
      Se usa el máximo en r porque el r de mayor amplitud depende de m: con m par solo hay
      valores impares; con m = 13, el máximo está en r = 2, emparejado con L = 1.
  P4 (H7b para RB⁻, exacto en el rango). Los pares (L, r) que aparecen en los primos de
      (m, N_max] son exactamente {(L, r) : c_L(r) = 1}.
Coherencia: P1 y P2 se apoyan en el mismo mecanismo; P3 es consecuencia de P2. En P4, la ausencia
  de los pares prohibidos es un teorema, y la presencia de los permitidos se sigue de P1 si n_L
  es grande. Ninguna predicción contradice a otra ni a §3.
REFUTACIÓN:
  - H22 queda refutada si falla P1 o P2 en algún caso, o si falta en P4 algún par permitido.
  - Un par prohibido realizado, o un fallo de los controles C1 o C2, indica un error de código:
    el resultado queda DUDOSO hasta corregirlo, sin contar como refutación.
CONTROLES (no son predicciones):
  C1: la forma cerrada coincide con rb_resta literal para todo 1 ≤ n < 10^5 en cada base.
  C2: π*(N) de la criba coincide con primepi de PARI en N = B y N = N_max.
DESCRIPTIVO (sin predicción):
  - modelo nulo de independencia entre L y RB⁻: χ², log10 p y V de Cramér;
  - distancia a la ley asintótica Φ_r(t), que es O(1/k);
  - rueda: f con pesos uniformes, es decir, la rueda mod m sin primos;
  - fracción de primos con L = 1 en t = 1 y t = 2, frente a F_1(1) = 1/m y F_1(2) = (1/m + 1)/2.
    La ficha compara Glunz (1/5–1/2 en base 10) con la derivación propia (1/9–5/9).

Uso: --preregistrar (escribe la predicción en el grafo y en el CSV de predicción) |
     --ejecutar (tras el commit prereg). Sin aleatoriedad.
"""

from __future__ import annotations

import argparse
import csv
import math
import time
from collections.abc import Iterator
from math import gcd, isqrt
from pathlib import Path

import mpmath
import numpy as np
from numpy.typing import NDArray

SESION = "2026-12-11"
HID = "hipotesis:h22-rb-resta-primos-primera-cifra"
H7B = "hipotesis:h7b-filtro-unilateral"
CENTRAL = "concepto:aritmetica-modular-grupos-ciclicos"
FUENTE = "fuente:primera-cifra-primos"
FUENTE_URL = "fuentes/primera-cifra-primos-whitney-cohen-katz-glunz.md"
BASES_POT2 = (5, 9, 17, 33)
BASES_IMPAR = (6, 7, 11, 13, 14, 19)
BASES = BASES_POT2 + BASES_IMPAR
B_MIN = 10**7
TOL = 0.002
Z = 5.0
RAIZ = Path(__file__).resolve().parent.parent
SAL_PRED = RAIZ / "datos" / "p17_h22_prediccion.csv"
SAL_MARG = RAIZ / "datos" / "p17_h22_marginal.csv"
SAL_COND = RAIZ / "datos" / "p17_h22_condicional.csv"
SAL_RES = RAIZ / "datos" / "p17_h22_resumen.csv"


# ---------------------------------------------------------------------------
# Teoría (no usa datos)
# ---------------------------------------------------------------------------


def es_pot2(m: int) -> bool:
    return m >= 1 and m & (m - 1) == 0


def phi(m: int) -> int:
    return sum(1 for a in range(1, m + 1) if gcd(a, m) == 1)


def c(L: int, r: int, m: int) -> int:
    return 1 if gcd((2 * L - r) % m, m) == 1 else 0


def k_base(b: int) -> int:
    k = 1
    while b**k < B_MIN:
        k += 1
    return k


def rejilla(b: int) -> list[int]:
    """N_t = ⌊t·B⌋ con t = 1, 1,5, …, b − 0,5."""
    B = b ** k_base(b)
    return [(2 + i) * B // 2 for i in range(2 * b - 2)]


def masas_li(b: int, N: int) -> list[float]:
    """Masa de li de los bloques de primera cifra L (j ≥ 1) hasta N; índice L = 1..m."""
    m = b - 1
    out = [0.0] * (m + 1)
    j = 1
    while b**j <= N:
        for L in range(1, m + 1):
            lo, hi = L * b**j, min((L + 1) * b**j, N + 1)
            if hi > lo:
                out[L] += float(mpmath.li(hi) - mpmath.li(lo))
        j += 1
    return out


def masas_enteros(b: int, N: int) -> list[int]:
    m = b - 1
    out = [0] * (m + 1)
    j = 1
    while b**j <= N:
        for L in range(1, m + 1):
            lo, hi = L * b**j, min((L + 1) * b**j, N + 1)
            out[L] += max(0, hi - lo)
        j += 1
    return out


def ley(masas: list[float] | list[int], m: int) -> list[float]:
    """f_r = Σ_L w_L·c_L(r)/φ para unas masas por primera cifra."""
    tot, ph = float(sum(masas)), phi(m)
    return [sum(masas[L] / tot * c(L, r, m) for L in range(1, m + 1)) / ph for r in range(m)]


def phi_asint(b: int, t: float) -> list[float]:
    m = b - 1
    F = [0.0] + [(1 / m + min(max(t - L, 0.0), 1.0)) / t for L in range(1, m + 1)]
    return ley(F, m)


def prediccion(b: int) -> list[list[float]]:
    mpmath.mp.dps = 30
    return [ley(masas_li(b, N), b - 1) for N in rejilla(b)]


def amplitudes(tabla: list[list[float]]) -> list[float]:
    return [max(f[r] for f in tabla) - min(f[r] for f in tabla) for r in range(len(tabla[0]))]


# ---------------------------------------------------------------------------
# RB⁻ y criba
# ---------------------------------------------------------------------------


def rb_resta_cerrada(n: int, b: int) -> int:
    m = b - 1
    if n == 0:
        return 0
    j = 0
    while b ** (j + 1) <= n:
        j += 1
    L = n // b**j
    if n == m * b**j:
        return m
    return (2 * L - n) % m


def criba(n_max: int, seg: int = 1 << 24) -> Iterator[NDArray[np.int64]]:
    """Primos ≤ n_max, por segmentos (criba de Eratóstenes segmentada, exacta)."""
    r = isqrt(n_max)
    peq = np.ones(r + 1, dtype=bool)
    peq[:2] = False
    for i in range(2, isqrt(r) + 1):
        if peq[i]:
            peq[i * i :: i] = False
    base = [int(x) for x in np.flatnonzero(peq)]
    for lo in range(0, n_max + 1, seg):
        hi = min(lo + seg, n_max + 1)
        marca = np.ones(hi - lo, dtype=bool)
        for p in base:
            if p * p >= hi:
                break
            ini = max(p * p, -(-lo // p) * p)
            marca[ini - lo :: p] = False
        if lo == 0:
            marca[: min(2, hi)] = False
        yield np.flatnonzero(marca).astype(np.int64) + lo


def acumular(ps: NDArray[np.int64], b: int, rej: NDArray[np.int64], cuentas: NDArray) -> None:
    m = b - 1
    ps = ps[(ps > m) & (ps <= rej[-1])]
    if ps.size == 0:
        return
    pot = np.array([b**j for j in range(64) if b**j <= 4 * int(rej[-1]) * b], dtype=np.int64)
    j = np.searchsorted(pot, ps, side="right") - 1
    L = ps // pot[j]
    r = (2 * L - ps % m) % m
    idx = np.searchsorted(rej, ps, side="left")
    comb = (idx * (m + 1) + L) * m + r
    cuentas += np.bincount(comb, minlength=cuentas.size)


def contar(bases: tuple[int, ...]) -> dict[int, NDArray[np.int64]]:
    """cuentas[b][i, L, r] = #{p primo, m < p ≤ N_i : L(p) = L, RB⁻(p) = r} (acumulado en i)."""
    rejs = {b: np.array(rejilla(b), dtype=np.int64) for b in bases}
    planas = {b: np.zeros(len(rejs[b]) * b * (b - 1), dtype=np.int64) for b in bases}
    n_max = max(int(r[-1]) for r in rejs.values())
    for ps in criba(n_max):
        for b in bases:
            acumular(ps, b, rejs[b], planas[b])
    return {b: np.cumsum(planas[b].reshape(len(rejs[b]), b, b - 1), axis=0) for b in bases}


# ---------------------------------------------------------------------------
# Preregistro y ejecución
# ---------------------------------------------------------------------------


def escribir_prediccion() -> dict[int, dict[str, float]]:
    resumen: dict[int, dict[str, float]] = {}
    with SAL_PRED.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["base", "m", "N", "t", "r", "f_pred_li", "phi_asint", "f_rueda"])
        for b in BASES:
            m, B = b - 1, b ** k_base(b)
            tabla = prediccion(b)
            for N, f in zip(rejilla(b), tabla, strict=True):
                t = N / B
                fa = phi_asint(b, t)
                fr = ley(masas_enteros(b, N), m)
                for r in range(m):
                    w.writerow([b, m, N, f"{t:.1f}", r, f"{f[r]:.8f}", f"{fa[r]:.8f}",
                                f"{fr[r]:.8f}"])  # fmt: skip
            a = amplitudes(tabla)
            resumen[b] = {"A_max": max(a), "A_1": a[1]}
    return resumen


def preregistrar() -> None:
    from scripts.grafo import Grafo

    amp = escribir_prediccion()
    for b, v in amp.items():
        print(b, {k: round(x, 5) for k, x in v.items()})
    assert all(amp[b]["A_max"] < 1e-12 for b in BASES_POT2)
    assert all(amp[b]["A_max"] > 0.02 for b in BASES_IMPAR)
    g = Grafo.cargar()
    if HID in g.G:
        raise SystemExit(f"{HID} ya existe: un preregistro no se sobrescribe")
    if FUENTE not in g.G:
        g.nodo(FUENTE, "fuente", "Primera cifra de los primos: Whitney, Cohen–Katz, Glunz",
               False, url=FUENTE_URL, fiabilidad="medio", sesion=SESION)  # fmt: skip
    g.nodo(
        HID,
        "hipotesis",
        "H22. RB⁻ sobre primos: (2L − p) mod m; L y p mod m independientes; frecuencias que "
        "oscilan con log_b N salvo si b − 1 es potencia de 2; filtros RB⁻ = rueda mod m",
        False,
        origen="literatura (primera cifra de los primos) + forma cerrada de RB⁻; sin exploración "
        "con datos; scripts/p17_h22_rb_resta_primos.py",
        estado="preregistrada",
        prediccion={
            "P1": "máx_r |f(r|L) − c_L(r)/φ| ≤ máx(0,002, 5/√(φ n_L)) en cada base y L",
            "P2": "|f_r(N) − f̂_r(N)| ≤ máx(0,002, 2,5/√π*(N)), f̂ con li (CSV de predicción)",
            "P3": "m = 2^a: máx_r A_r ≤ 2ε; resto: máx_r A_r ≥ máx_r Â_r − 2ε",
            "P4": "pares (L, r) en primos de (m, N_max] = {c_L(r) = 1}",
            "amplitud_max_predicha": {str(b): round(amp[b]["A_max"], 5) for b in BASES},
        },
        criterio_refutacion="refutada si falla P1 o P2 en algún caso o falta un par permitido "
        "(P4); par prohibido o fallo de C1/C2 = error de código (DUDOSA)",
        dominio="b ∈ {5, 9, 17, 33} (m = 2^a) y {6, 7, 11, 13, 14, 19}; N = ⌊t·b^k⌋, b^k ≥ 10^7 "
        "mínimo, t = 1..b − 0,5 paso 0,5; validez teórica: todo b ≥ 3, N → ∞",
        sesion=SESION,
    )
    g.arista(HID, FUENTE, "cita")
    g.arista(HID, H7B, "deriva_de")
    g.arista(HID, CENTRAL, "depende_de")
    print("Problemas:", g.guardar() or "ninguno")


def _chi2(tabla: NDArray[np.int64]) -> tuple[float, float, float]:
    from scipy.stats import chi2

    t = tabla[np.ix_(tabla.sum(axis=1) > 0, tabla.sum(axis=0) > 0)].astype(float)
    n = t.sum()
    esp = np.outer(t.sum(axis=1), t.sum(axis=0)) / n
    est = float(((t - esp) ** 2 / esp).sum())
    gl = (t.shape[0] - 1) * (t.shape[1] - 1)
    v = math.sqrt(est / (n * (min(t.shape) - 1)))
    return est, float(chi2.logsf(est, gl) / math.log(10)), v


def ejecutar() -> None:
    import cypari2

    pari = cypari2.Pari()
    pari.allocatemem(2 * 10**9, silent=True)
    t0 = time.perf_counter()
    cuentas = contar(BASES)
    print(f"criba y recuento: {time.perf_counter() - t0:.0f} s", flush=True)
    pred = {}
    with SAL_PRED.open(encoding="utf-8") as fh:
        for f in csv.DictReader(fh):
            pred[(int(f["base"]), int(f["N"]), int(f["r"]))] = f
    fm = SAL_MARG.open("w", newline="", encoding="utf-8")
    fc = SAL_COND.open("w", newline="", encoding="utf-8")
    wm, wc = csv.writer(fm), csv.writer(fc)
    wm.writerow(["base", "m", "N", "t", "pi_estrella", "r", "f_obs", "f_pred_li", "desv", "tol",
                 "phi_asint", "f_rueda"])  # fmt: skip
    wc.writerow(["base", "m", "L", "n_L", "r", "f_obs", "f_pred", "desv", "tol"])
    filas = []
    for b in BASES:
        m, ph, B = b - 1, phi(b - 1), b ** k_base(b)
        rej, cu = rejilla(b), cuentas[b]
        tot = cu.sum(axis=(1, 2))
        # P2 y P3
        f2_fallos, obs = 0, []
        eps_max = 0.0
        for i, N in enumerate(rej):
            fr = cu[i].sum(axis=0) / tot[i]
            obs.append(fr)
            eps = max(TOL, 2.5 / math.sqrt(tot[i]))
            eps_max = max(eps_max, eps)
            for r in range(m):
                p = pred[(b, N, r)]
                d = float(fr[r]) - float(p["f_pred_li"])
                f2_fallos += abs(d) > eps
                wm.writerow([b, m, N, p["t"], int(tot[i]), r, f"{fr[r]:.8f}", p["f_pred_li"],
                             f"{d:.2e}", f"{eps:.5f}", p["phi_asint"], p["f_rueda"]])  # fmt: skip
        a_obs = [max(f[r] for f in obs) - min(f[r] for f in obs) for r in range(m)]
        a_pred = amplitudes([[float(pred[(b, N, r)]["f_pred_li"]) for r in range(m)] for N in rej])
        if es_pot2(m):
            p3 = max(a_obs) <= 2 * eps_max
        else:
            p3 = max(a_obs) >= max(a_pred) - 2 * eps_max
        dist_asint = max(
            abs(float(obs[i][r]) - float(pred[(b, N, r)]["phi_asint"]))
            for i, N in enumerate(rej)
            for r in range(m)
        )
        # P1 y P4 (en N_max)
        tab = cu[-1]
        f1_fallos, p4_ok = 0, True
        for L in range(1, b):
            nL = int(tab[L].sum())
            eps = max(TOL, Z / math.sqrt(ph * nL))
            for r in range(m):
                f = tab[L, r] / nL
                e = c(L, r, m) / ph
                f1_fallos += abs(f - e) > eps
                p4_ok &= (tab[L, r] > 0) == (c(L, r, m) == 1)
                wc.writerow([b, m, L, nL, r, f"{f:.8f}", f"{e:.8f}", f"{f - e:.2e}", f"{eps:.5f}"])
        chi, log10p, v = _chi2(tab[1:])
        # Controles
        c1 = all(rb_resta_cerrada(n, b) == _rb_literal(n, b) for n in range(1, 10**5))
        c2 = all(
            int(tot[i]) == int(pari.primepi(rej[i])) - int(pari.primepi(m))
            for i in (0, len(rej) - 1)
        )
        i2 = rej.index(2 * B)
        fila = {
            "base": b, "m": m, "potencia_2": es_pot2(m), "k": k_base(b), "N_max": rej[-1],
            "pi_estrella_Nmax": int(tot[-1]), "P1_fallos": f1_fallos, "P2_fallos": f2_fallos,
            "P3": p3, "P4": p4_ok, "A1_pred": round(a_pred[1], 6), "A1_obs": round(a_obs[1], 6),
            "Amax_pred": round(max(a_pred), 6), "Amax_obs": round(max(a_obs), 6),
            "eps_max": round(eps_max, 5), "dist_asint_max": round(dist_asint, 5),
            "chi2": round(chi, 1), "log10_p": round(log10p, 1), "V_cramer": round(v, 5),
            "frac_L1_t1": round(float(cu[0][1].sum() / tot[0]), 5),
            "frac_L1_t2": round(float(cu[i2][1].sum() / tot[i2]), 5),
            "F1_t1": round(1 / m, 5), "F1_t2": round((1 / m + 1) / 2, 5),
            "C1_literal": c1, "C2_primepi": c2,
        }  # fmt: skip
        fila["veredicto"] = (
            "DUDOSO_codigo"
            if not (c1 and c2)
            or any(
                tab[L, r] > 0 and not c(L, r, m) for L in range(1, b) for r in range(m)
            )  # fmt: skip
            else ("CUMPLE" if f1_fallos == f2_fallos == 0 and p4_ok and p3 else "REFUTA")
        )
        filas.append(fila)
        print(fila, flush=True)
    fm.close()
    fc.close()
    with SAL_RES.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)
    ver = [f["veredicto"] for f in filas]
    if "DUDOSO_codigo" in ver:
        print("Resultado: DUDOSO (control o par prohibido)")
    elif "REFUTA" in ver:
        print(f"Resultado: REFUTADA ({ver.count('REFUTA')} bases)")
    else:
        print(f"Resultado: CONFIRMADA ({len(ver)}/{len(ver)})")


def _rb_literal(n: int, b: int) -> int:
    from scripts.simetrias.cifras import rb_resta

    return rb_resta(n, b)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    gr = ap.add_mutually_exclusive_group(required=True)
    gr.add_argument("--preregistrar", action="store_true")
    gr.add_argument("--ejecutar", action="store_true")
    preregistrar() if ap.parse_args().preregistrar else ejecutar()
