"""H23 · P18: valores de la DFT del cuadrado védico con m compuesto (clases (g, t) y genericidad).

Origen: exploración con m = 2..60 (scripts/p18_exploracion_compuestos.py, commit 4952456) y
teoremas de informes/definiciones-formales.md §14 (T1, LD, R, P3p y P5q), con las demostraciones
PENDIENTES de verificación. Generaliza C2′ (m primo ≥ 7, VERIFICADO) a m compuesto.

Notación (§13 y §14): V0[i][j] = i·j mod m; F(a, c) = Σ_{i,j} V0[i][j]·ω^{a·i + c·j}, con
  ω = e^{−2πi/m}. La clase de (a, c) es (g, t): g = mcd(a, c, m), t = (a/g)(c/g) mod m/g.
  «m genérico» significa que F toma exactamente σ(m) valores distintos. Toda igualdad se
  comprueba de forma EXACTA en Z[ζ_m], reduciendo módulo Φ_m (python-flint;
  scripts/p18_nucleo.py).
  Vía a: suma directa (definición). Vía b: fórmula cerrada T1 por niveles.

DOMINIO DE PRUEBA: m > 60, que el proyecto nunca ha usado para valores de F. Ya usados antes
  para valores de F: m ≤ 60 en la exploración, primos 5..113 en H17-C2 y H20.
  C_GEN (conjetura genérica):
    - impares compuestos con mcd(m, 30) = 1 en 61..200, más 343 = 7³ y 1001 = 7·11·13;
    - m = 2k con k impar libre de cuadrados, mcd(k, 30) = 1 y 31 ≤ k ≤ 97.
    98 = 2·7² NO está, porque por R (μ = 0) no puede ser genérico.
  C_3P: m = 3p con p primo, 23 ≤ p ≤ 61. Son 4 con p ≡ 1 y 6 con p ≡ 2 (mod 3).
  C_5Q: m = 5q con q primo, 13 ≤ q ≤ 41. Son 4 con q ≡ ±1 y 4 con q ≡ ±2 (mod 5).
  C_R (solo el teorema R, caso μ = 0): m ∈ {98, 100, 104}.
DOMINIO DE VALIDEZ (teórico):
  - T1 vale para todo m ≥ 1, y R para todo m par.
  - P3p vale para m = 3p con p primo ≠ 3, y P5q para m = 5q con q primo ≡ ±1 (mod 5).
  - Conjetura C1: m impar con mcd(m, 30) = 1, o m = 2k con k impar, libre de cuadrados,
    mcd(k, 30) = 1 y k ≥ 7.
  - Conjeturas C2 y C3: p, q ≥ 7.

PREDICCIONES (lectura literal; todas las variables están fijadas abajo):
  Teoremas (§14, sin verificar). Un fallo refuta la demostración correspondiente:
    T1, en todo m del dominio:
      (a) hay σ(m) clases;
      (b) la vía a coincide con la vía b en el representante (g, g·t) de cada clase;
      (c) F es constante en cada clase: en los m² pares si m ≤ 100; si m > 100, en MUESTRA pares
          aleatorios con la semilla SEMILLA.
    TR: en todo m par del dominio y para todo t ∈ U_m, F(1, m/2 − t) − F(1, t) = m·μ(m).
    T3p: en C_3P,
      - si p ≡ 1 (mod 3), F(p, 2) = F(1, 2p) = 0;
      - si p ≡ 2 (mod 3), F(p, 2) = F(1, p) = 3p².
      Las clases son (p, 2), (1, 2p) y (1, p), con los representantes (g, g·t).
    T5q: en C_5Q con q ≡ ±1 (mod 5), F(q, 1) = F(q, 2), F(q, 3) = F(q, 4), F(1, q) = F(1, 2q) y
      F(1, 3q) = F(1, 4q), por clases.
  Conjeturas (se evalúan con la vía a):
    C1 (genericidad): en cada m de C_GEN hay σ(m) valores distintos y ninguna clase vale 0.
    C2 (3p, exacta): en cada m de C_3P, las coincidencias entre clases distintas son EXACTAMENTE
      un grupo, y hay σ(m) − 1 valores.
      - Si p ≡ 1: el grupo es {(p, 2), (1, 2p)}, con valor 0, y los ceros son exactamente esas dos
        clases.
      - Si p ≡ 2: el grupo es {(p, 2), (1, p)}, con valor 3p², y no hay ceros.
    C3 (5q, exacta): en cada m de C_5Q no hay ceros.
      - Si q ≡ ±2 (mod 5), m es genérico.
      - Si q ≡ ±1 (mod 5), las coincidencias son EXACTAMENTE los cuatro pares de T5q, y hay σ(m) − 4
        valores.
  Coherencia:
    - Los dominios de C1, C2 y C3 son disjuntos (3 ∤ m y 5 ∤ m; 3 | m; 5 | m).
    - T3p y T5q son la parte de «existencia» de C2 y C3.
    - En C_GEN, los m pares tienen μ(m) ≠ 0, así que TR no fuerza coincidencias, lo que es
      coherente con C1. T1 implica que hay como mucho σ(m) valores.
    - Todo lo anterior se cumple en la exploración: 21, 33, 39, 51, 57 (3p), 35, 55 (5q), 49 y 2p.
  Refutación:
    - T1, TR, T3p o T5q quedan refutados si fallan en algún m. Eso señala un error en su
      demostración.
    - C1, C2 y C3 se refutan por separado si falla cualquier m de su dominio, con la lectura
      literal de arriba.
    - Las conjeturas se evalúan con la vía a. Si la vía b discrepa, se refuta T1, no las
      conjeturas.
  Modelo nulo: no se aplica, porque las afirmaciones son exactas y deterministas (no hay
  estadística). La única aleatoriedad es la muestra de pares de T1(c), con la semilla SEMILLA.

Uso: --preregistrar (escribe el nodo en el grafo) | --ejecutar (después del commit prereg).
Salidas: datos/p18_h23_resumen.csv y datos/p18_h23_coincidencias.csv.
"""

from __future__ import annotations

import argparse
import csv
import time
from math import gcd
from pathlib import Path

import numpy as np
from sympy import isprime, mobius

from scripts.p18_nucleo import (
    clases,
    coincidencias,
    constancia,
    es_cero,
    f_bruto,
    formula_coincide,
    numerico,
    reducir,
    representante,
    sigma,
    valores_por_clase,
)

SESION = "2026-12-12"
HID = "hipotesis:h23-dft-compuestos-clases-genericidad"
H20 = "hipotesis:h20-c2prima-valores-dft-distintos"
C_GEN = [77, 91, 119, 121, 133, 143, 161, 169, 187, 343, 1001]
C_GEN += [62, 74, 82, 86, 94, 106, 118, 122, 134, 142, 146, 154, 158, 166, 178, 182, 194]
C_3P = [3 * p for p in (23, 29, 31, 37, 41, 43, 47, 53, 59, 61)]
C_5Q = [5 * q for q in (13, 17, 19, 23, 29, 31, 37, 41)]
C_R = [98, 100, 104]
SEMILLA = 23
MUESTRA = 2000
M_EXHAUSTIVO = 100
RAIZ = Path(__file__).resolve().parent.parent
SAL_RES = RAIZ / "datos" / "p18_h23_resumen.csv"
SAL_COINC = RAIZ / "datos" / "p18_h23_coincidencias.csv"


def _libre_de_cuadrados(n: int) -> bool:
    return all(n % (d * d) for d in range(2, int(n**0.5) + 1))


def comprobar_dominio() -> None:
    """El dominio cumple lo que dice el docstring (falla antes de calcular si no)."""
    todos = C_GEN + C_3P + C_5Q + C_R
    assert min(todos) > 60 and len(set(todos)) == len(todos)
    for m in C_GEN:
        if m % 2:
            assert gcd(m, 30) == 1 and not isprime(m)
        else:
            k = m // 2
            assert k % 2 and gcd(k, 30) == 1 and _libre_de_cuadrados(k) and 31 <= k <= 97
    assert all(isprime(m // 3) and m // 3 >= 7 for m in C_3P)
    assert all(isprime(m // 5) and m // 5 >= 7 and m % 3 for m in C_5Q)
    assert all(m % 2 == 0 and mobius(m) == 0 for m in C_R)


def _par_por_clase(m: int, g: int, t: int):
    return reducir(m, f_bruto(m, *representante(m, g, t)))


def _pares_muestra(m: int) -> list[tuple[int, int]] | None:
    if m <= M_EXHAUSTIVO:
        return None
    rng = np.random.default_rng(SEMILLA + m)
    return [(int(a), int(c)) for a, c in rng.integers(0, m, size=(MUESTRA, 2))]


def familia(m: int) -> str:
    if m in C_GEN:
        return "GEN"
    if m in C_3P:
        return "3P"
    if m in C_5Q:
        return "5Q"
    return "R"


def comprobar(m: int) -> tuple[dict[str, object], list[dict[str, object]]]:
    t0 = time.time()
    vals = valores_por_clase(m)
    co = coincidencias(vals)
    grupos = sorted(sorted(cls) for _, cls in co)
    ceros = sorted(cl for cl, e in vals.items() if es_cero(e))
    nval = len(set(vals.values()))
    f: dict[str, object] = {
        "m": m,
        "familia": familia(m),
        "sigma": sigma(m),
        "valores": nval,
        "ceros": " ".join(f"({g},{t})" for g, t in ceros),
        "grupos": " | ".join(" ".join(f"({g},{t})" for g, t in gr) for gr in grupos),
        "T1a": len(clases(m)) == sigma(m),
        "T1b_discrepancias": formula_coincide(m, vals),
        "T1c_discrepancias": constancia(m, vals, _pares_muestra(m)),
        "T1c_pares": m * m if m <= M_EXHAUSTIVO else MUESTRA,
    }
    if m % 2 == 0:
        mu = int(mobius(m))
        uno = reducir(m, np.eye(1, m, 0, dtype=np.int64)[0])
        fallos = 0
        for t in range(1, m):
            if gcd(t, m) == 1:
                a = reducir(m, f_bruto(m, 1, (m // 2 - t) % m))
                b = reducir(m, f_bruto(m, 1, t))
                fallos += a != tuple(x + m * mu * y for x, y in zip(b, uno, strict=True))
        f["TR_fallos"] = fallos
    else:
        f["TR_fallos"] = ""
    fam = familia(m)
    if fam == "GEN":
        f["C1"] = nval == sigma(m) and not ceros
    elif fam == "3P":
        p = m // 3
        cero = tuple([0] * len(vals[(1, 0)]))
        tres_p2 = tuple([3 * p * p] + [0] * (len(cero) - 1))
        if p % 3 == 1:
            f["T3p"] = vals[(p, 2)] == vals[(1, 2 * p)] == cero
            esperado_g, esperado_c = [[(1, 2 * p), (p, 2)]], [(1, 2 * p), (p, 2)]
        else:
            f["T3p"] = vals[(p, 2)] == vals[(1, p)] == tres_p2
            esperado_g, esperado_c = [[(1, p), (p, 2)]], []
        f["C2"] = grupos == esperado_g and ceros == esperado_c and nval == sigma(m) - 1
    elif fam == "5Q":
        q = m // 5
        pares = [((q, 1), (q, 2)), ((q, 3), (q, 4)), ((1, q), (1, 2 * q)), ((1, 3 * q), (1, 4 * q))]
        if q % 5 in (1, 4):
            f["T5q"] = all(vals[x] == vals[y] for x, y in pares)
            esperado = sorted(sorted([x, y]) for x, y in pares)
            f["C3"] = grupos == esperado and not ceros and nval == sigma(m) - 4
        else:
            f["T5q"] = ""
            f["C3"] = nval == sigma(m) and not ceros
    f["segundos"] = round(time.time() - t0, 1)
    filas_c = [
        {
            "m": m,
            "clases": " ".join(f"({g},{t})" for g, t in sorted(cls)),
            "valor": round(numerico(m, e), 6),
            "cero": es_cero(e),
        }
        for e, cls in co
    ]
    return f, filas_c


def veredictos(filas: list[dict[str, object]]) -> dict[str, str]:
    def ok(col: str, cond=lambda v: v is True) -> str:
        vs = [f[col] for f in filas if col in f and f[col] != ""]
        return "CUMPLE" if vs and all(cond(v) for v in vs) else ("SIN_DATOS" if not vs else "FALLA")

    return {
        "T1": "CUMPLE"
        if all(f["T1a"] and f["T1b_discrepancias"] == 0 == f["T1c_discrepancias"] for f in filas)
        else "FALLA",
        "TR": ok("TR_fallos", lambda v: v == 0),
        "T3p": ok("T3p"),
        "T5q": ok("T5q"),
        "C1": ok("C1"),
        "C2": ok("C2"),
        "C3": ok("C3"),
    }


def preregistrar() -> None:
    from scripts.grafo import Grafo

    comprobar_dominio()
    g = Grafo.cargar()
    if HID in g.G:
        raise SystemExit(f"{HID} ya existe: un preregistro no se sobrescribe")
    g.nodo(
        HID,
        "hipotesis",
        "H23. DFT del cuadrado védico con m compuesto: F solo depende de (g, t) (σ(m) clases) y, "
        "si mcd(m, 30) = 1 (o m = 2k, k libre de cuadrados), los σ(m) valores son distintos; "
        "excepciones heredadas de 3 y 5",
        False,
        origen="exploración m = 2..60 (scripts/p18_exploracion_compuestos.py); teoremas T1, LD, "
        "R, P3p y P5q de definiciones-formales §14 (sin verificar); generaliza C2′; "
        "scripts/p18_h23_compuestos.py",
        estado="preregistrada",
        prediccion={
            "T1": "σ(m) clases; vía directa = fórmula; constancia: m² pares (m ≤ 100) o 2000",
            "TR": "m par: F(1, m/2 − t) − F(1, t) = m·μ(m) para t ∈ U_m",
            "T3p": "p≡1: F(p,2)=F(1,2p)=0; p≡2: F(p,2)=F(1,p)=3p²",
            "T5q": "q≡±1: (q,1)~(q,2), (q,3)~(q,4), (1,q)~(1,2q), (1,3q)~(1,4q)",
            "C1": "C_GEN: σ(m) valores distintos y sin ceros",
            "C2": "C_3P: exactamente un grupo de coincidencia (el de T3p), σ(m)−1 valores; ceros "
            "exactamente (p,2),(1,2p) si p≡1, ninguno si p≡2",
            "C3": "C_5Q: q≡±2 genérico; q≡±1 exactamente los 4 pares de T5q, σ(m)−4 valores; "
            "sin ceros",
        },
        criterio_refutacion="T1/TR/T3p/T5q: cualquier fallo refuta la demostración. C1, C2, C3: "
        "cualquier m de su dominio que no cumpla la lectura literal. Las conjeturas se evalúan "
        "con la vía directa; una discrepancia de la fórmula refuta T1, no las conjeturas",
        dominio="prueba: C_GEN = {77, 91, 119, 121, 133, 143, 161, 169, 187, 343, 1001} ∪ "
        "{2k: k impar libre de cuadrados, mcd(k,30)=1, 31 ≤ k ≤ 97}; C_3P = 3p, p = 23..61; "
        "C_5Q = 5q, q = 13..41; C_R = {98, 100, 104}. Validez: C1 m impar con mcd(m,30)=1 o "
        "m = 2k (k impar libre de cuadrados, mcd(k,30)=1, k ≥ 7); C2/C3 p, q ≥ 7",
        sesion=SESION,
    )
    g.arista(HID, H20, "deriva_de")
    g.arista(HID, "concepto:aritmetica-modular-grupos-ciclicos", "depende_de")
    print("Problemas:", g.guardar() or "ninguno")


def ejecutar() -> None:
    comprobar_dominio()
    filas, filas_c = [], []
    for m in sorted(C_GEN + C_3P + C_5Q + C_R):
        f, fc = comprobar(m)
        filas.append(f)
        filas_c.extend(fc)
        print(f, flush=True)
    campos = list(dict.fromkeys(k for f in filas for k in f))
    with SAL_RES.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=campos)
        w.writeheader()
        w.writerows(filas)
    with SAL_COINC.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["m", "clases", "valor", "cero"])
        w.writeheader()
        w.writerows(filas_c)
    v = veredictos(filas)
    print("Veredictos:", v)
    print("Resultado:", "CONFIRMADA" if all(x == "CUMPLE" for x in v.values()) else "VER CLÁUSULAS")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    gr = ap.add_mutually_exclusive_group(required=True)
    gr.add_argument("--preregistrar", action="store_true")
    gr.add_argument("--ejecutar", action="store_true")
    preregistrar() if ap.parse_args().preregistrar else ejecutar()
