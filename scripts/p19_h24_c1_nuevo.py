"""H24 · P19: la conjetura de genericidad C1 de la DFT del cuadrado védico en un dominio nuevo.

Origen: conjetura C1 de H23 (`prereg/h23`, CONFIRMADA y VERIFICADA en 28 módulos; el
verificador la amplió, como información, a 1 < m ≤ 500, 539, 1309 y 2002). Teoremas de
informes/definiciones-formales.md §14 (T1, VERIFICADO) y §15.6 (S2, S3 y SA-v, VERIFICADOS).

NOTACIÓN (§14; un símbolo, un significado):
  V0[i][j] = i·j mod m, con i, j ∈ Z/m.
  ω = e^{−2π₀i/m} (π₀ = 3,14159…) y ζ = ω⁻¹ = e^{2π₀i/m}. Los vectores enteros de este script son
    coeficientes de ζ^e, e = 0..m−1, como en scripts/p18_nucleo.py.
  F(a, c) = Σ_{i,j} V0[i][j]·ω^{a·i + c·j} es el valor en el PAR (a, c).
  Clase de (a, c): g = mcd(a, c, m) (mcd(0, 0, m) = m), n₀ = m/g y t = (a/g)(c/g) mod n₀.
  F[g, t] = F(g, g·t) es el valor en la CLASE (g, t). Hay σ(m) clases. En los CSV, las clases
    se escriben «[g,t]» (columnas ceros y clases), nunca como el par (a, c).
  η_n = e^{−2π₀i/n} = ω^{m/n}; H_n(r) = Σ_{u∈U_n} η_n^{r·ū}/(η_n^u − 1).
  ℓ es un primo con ℓ ≡ 1 (mod m); r_ℓ ∈ F_ℓ tiene orden exacto m y la reducción ρ_{ℓ,r}:
    Z[ζ] → F_ℓ manda ζ ↦ r (así ω ↦ r⁻¹). La HUELLA de una clase es el vector de sus imágenes
    por las 4 reducciones (2 primos ℓ × 2 raíces).

PREDICCIÓN H24 (C1 con su lectura de H23): para cada m del dominio de prueba, F toma exactamente
  σ(m) valores distintos, uno por clase (g, t), y ninguna clase vale 0.

DOMINIO DE PRUEBA (lo cuenta y lo comprueba `comprobar_dominio`; M_MAX = 2047, decidido por el
  usuario el 2026-12-13; todo m < 2¹¹ por la cota de exactitud de `matmul_mod`):
  D1: m compuesto, impar, mcd(m, 30) = 1, 501 ≤ m ≤ M_MAX, sin 539, 1001 ni 1309 → 195 módulos:
      171 pq, 6 p², 13 p²q, 1 p³ (1331) y 4 con tres primos (1463, 1547, 1729, 1771).
  D2: m = 2k, k impar, libre de cuadrados, mcd(k, 30) = 1, k ≥ 7, 501 ≤ m ≤ M_MAX, sin 2002
      → 195 módulos (119 con k primo y 76 con k compuesto).
  Total: 390 módulos (coincide con Wolfram). D1 ∩ D2 = ∅ (paridad). No hay casos triviales.
  Ninguno se ha calculado antes: H23 usó C_GEN (m ≤ 343 y 1001); su verificador, 1 < m ≤ 500,
  539, 1309 y 2002. Búsqueda (2026-12-13): ningún m del dominio aparece en una columna m/n/p/q/k
  de datos/*.csv; las apariciones textuales en datos/, scripts/ y verificacion/, y en `git grep`
  sobre las 151 revisiones, son años (2026 = 2·1013), identificadores de arXiv, números de línea,
  normas o conteos, no módulos (lista en el informe de retorno del matemático).
DOMINIO DE VALIDEZ (de la conjetura C1, no del experimento): m > 1 impar con mcd(m, 30) = 1, o
  m = 2k con k impar, libre de cuadrados, mcd(k, 30) = 1 y k ≥ 7.

YA DEMOSTRADO DENTRO DEL DOMINIO (actúa de CONTROL; un fallo refuta el teorema, no solo C1):
  TEO_p2: m = p² con p ≥ 7 (529, 841, 961, 1369, 1681, 1849; 6 módulos). SA-v (d) y (e),
    VERIFICADOS: las p² clases [1, t],
    t ∈ Z/m, tienen valores distintos dos a dos y ninguno es 0 (F[1, t] = m·H_m(t), T1).
  TEO_S2: m = p·q con 7 ≤ p < q primos y q > máx(C_p, (p²−1)/12), es decir, q ≥ q_min(p) de
    `cotas_s2` (scripts/p19_exploracion.py; no calcula ningún H). S2, VERIFICADO: las clases
    [1, t] con t ∈ U_m tienen valores distintos dos a dos. 138 módulos (33 pq quedan fuera).
  TEO_S3: m = 2p con p ≥ 5 primo. Corolario n′ = 2 de S3, VERIFICADO: las clases [1, t] con
    t ∈ U_m tienen valores distintos dos a dos. 119 módulos.
  Sin ningún teorema: 127 módulos.
  Lo demás (clases con g > 1, no unidades si m ≠ p², comparación entre g distintos, ceros fuera
  de g = 1 en p², todo m que no sea p², pq cubierto o 2p) sigue siendo CONJETURA.

VÍAS (independientes) Y REGLA DE DECISIÓN:
  Vía A (certificado exacto en F_ℓ). Para cada m: los 2 primos ℓ > 10⁹ más pequeños con
    ℓ ≡ 1 (mod m) (ℓ < 2³⁰, primalidad con sympy y PARI); r₁ = γ^{(ℓ−1)/m} con γ la menor raíz
    primitiva mod ℓ, y r₂ = r₁^k con k el menor entero ≥ 2 con mcd(k, m) = 1 y k² ≢ 1 (mod m)
    (con k = −1 la huella se repetiría, porque F es real; con k² ≡ 1, σ_k fija las clases).
    A1 (definición): la matriz completa F mod ℓ = W·V0·Wᵀ, W[a][i] = r^{−a·i}, en los m² pares.
       Aritmética exacta: productos en float64 con miembros de 15 bits; toda suma parcial es un
       entero < 2⁴¹ < 2⁵³ (se comprueba con assert).
    A2 (T1): F[g, t] = m²·Σ_{n₀|n|m, n>1} H_n(t·(n/n₀)²)/n + [g = m]·m²(m−1)/2, con H_n mod ℓ.
    Comprobaciones de A, todas exhaustivas:
      - realización: {clase(a, c) : (a, c) ∈ Z_m²} = clases(m) y |clases(m)| = σ(m) (sympy);
      - constancia: F(a, c) = F[clase(a, c)] mod ℓ en los m² pares y en las 4 reducciones;
      - T1: A2 = A1 en las σ(m) clases y las 4 reducciones;
      - homomorfismo, estratificado por g: para cada g | m, un par (a, c) al azar de nivel g
        (semilla [SEMILLA, m, g]) se calcula EXACTO (vector entero de ζ^e); su imagen por cada
        ρ_{ℓ,r} debe ser A1(a, c), y su valor exacto en Z[ζ] reducido con PARI debe ser igual al
        del representante de su clase (constancia exacta en la muestra).
    Decisión con A: dos clases con huellas distintas son distintas (certeza); una clase con huella
      no nula no vale 0 (certeza). Si dos clases comparten huella en las 4 reducciones, o una
      huella es nula, se calcula F EXACTO en Z[ζ_m] con PARI (lift(Mod(·, polcyclo(m)))).
  Vía B (numérica, sin T1): numpy.fft.fft2(V0) en float64. Da F en los m² pares, el valor por
    clase en el representante, la constancia numérica, la separación mínima entre clases y la
    distancia mínima a 0. TOL_B(m) = 10·ε·log₂(m²)·m·‖V0‖_F es una TOLERANCIA HEURÍSTICA (unas 1000
    veces el error observado frente al valor exacto), inspirada en la estimación típica del error
    de la FFT en norma 2 (‖fft2(V0)‖₂ = m·‖V0‖_F por Parseval; ε = 2⁻⁵²); no es una cota
    demostrada. B «separa» si la separación
    mínima y |F| mínimo superan TOL_B; si no, «no concluye» (no es discrepancia).
  REGLA: manda la vía A. Una igualdad o un cero solo refutan C1 si se confirman de forma exacta
    con PARI. Una colisión de huellas que PARI no confirma es «espuria» y no refuta. Hay
    DISCREPANCIA A–B si: B separa (> TOL_B) dos clases que PARI declara iguales; B da |F| > TOL_B
    en una clase que PARI declara 0; la constancia de B se rompe en más de TOL_B; o el valor de B
    difiere del valor exacto (mpmath, 40 dígitos) de la muestra estratificada en más de TOL_B.
    Si A y B discrepan, se informa y manda la exacta.

LECTURA LITERAL DE CADA CLÁUSULA (en cada m del dominio):
  C1_dist: el número de valores distintos de F, según la partición exacta de la vía A, es σ(m).
  C1_cero: ninguna clase tiene valor exacto 0.
  C1: C1_dist y C1_cero. Refuta: un solo m del dominio con C1 falso.
  T1_ctrl (control, teorema T1): realización, constancia (A, m² pares, 4 reducciones), A2 = A1,
    homomorfismo y constancia exacta de la muestra, sin un solo fallo. Un fallo invalida la vía A
    o refuta T1; se informa y C1 no se evalúa en ese m.
  TEO_p2, TEO_S2, TEO_S3 (control): la parte de C1 ya demostrada (arriba) se cumple. Un fallo
    refuta el teorema (y C1).
  AB: ninguna discrepancia A–B en el dominio (no refuta C1; manda A).
  Coherencia: C1_dist y C1_cero son independientes. Los teoremas solo implican subconjuntos de
    C1 (no la refutan). R no fuerza coincidencias en D2 (μ(m) ≠ 0 porque k es libre de
    cuadrados); P3p y P5q no se aplican (3 ∤ m y 5 ∤ m); la clase [m, 0] vale Σ V0 > 0.
CONTROLES (fuera del dominio de prueba; se ejecutan ANTES y, si uno falla, el experimento se
  declara inválido y no se evalúa el dominio):
  - negativos de C1_dist: m = 25 (SA-v (e) falla con p = 5), 55 (P5q) y 98 (R, μ = 0);
  - negativo de C1_cero: m = 21 (P3p, p ≡ 1: F[7, 2] = F[1, 14] = 0; en el CSV, «[1,14] [7,2]»);
  - negativo de TEO_p2: m = 25; de TEO_S2/S3 (unidades): m = 32 (16 pares de unidades
    coincidentes, §15.7 CO);
  - positivos: m = 49 (TEO_p2), 77 (TEO_S2), 194 (TEO_S3), 121 y 154 (C1 de H23, verificado)
    deben CUMPLIR;
  - mutaciones (en m = 77): alterar en A1 el valor de un par (el de g = 1 de la muestra) debe
    romper la constancia; alterar V0[1][1] en A1 debe romper A2 = A1; sumar 1 al valor B de una
    clase de un grupo exacto (m = 25) debe dar una discrepancia A–B; inyectar en m = 77 una
    colisión de huellas falsa y una huella nula falsa debe dar 2 casos espurios deshechos por PARI
    y C1 = CUMPLE.

GUARDA: ninguna función de este script calcula F, H_n ni la FFT en un m reservado, ni en un m
  con un DIVISOR reservado, salvo dentro de `ejecutar()`. `_guarda` es la primera instrucción de
  `comprobar`, `f_mod_todos`, `f_t1_mod`, `h_mod`, `f_exacto` y `f_fft`, y salta antes de
  calcular. Reservado = m ≥ 501 que cumple D1 o D2 sin tope superior, menos los ya usados 539,
  1001, 1309 y 2002. Ejemplo: 1004 = 2·502 queda bloqueado porque 502 ∈ D2.
  Sin guarda (no calculan F): el dominio, las clases, los parámetros ℓ y r (aritmética de F_ℓ)
  y `cotas_s2`. `ejecutar()` exige la etiqueta git ETIQUETA_PREREG, que este script,
  scripts/p18_nucleo.py y scripts/p19_exploracion.py sean idénticos a los etiquetados y que esos
  tres archivos no tengan cambios sin commitear.
TRANSPARENCIA (preregistro, 2026-12-13): la guarda anterior solo miraba m y, en h_mod, el nivel
  n, así que un m no reservado con un divisor reservado empezaba a calcularse. Durante la
  verificación del preregistro, al demostrar ese hueco, el verificador calculó y descartó sin
  mirarlos A1, la FFT y un vector exacto de m = 1004 (no pertenece al dominio, pero tiene el
  divisor reservado 502). El test antiguo `test_guarda_bloquea_divisores_reservados` calculaba
  A1 (primera reducción) de m = 1004 en cada pytest antes de que saltara la guarda en h_mod, y
  el matemático, al cronometrar, calculó así A1 (primera reducción) de 1004 y de 2001 = 3·667.
  Ningún resultado se imprimió ni se guardó. Ninguno de esos m pertenece al dominio.
VARIABLES FIJADAS: M_MAX = 2047, SEMILLA = 24, ℓ y r por la regla anterior (huella SHA-256 de la
  tabla (m, ℓ, k, r) en SHA256_PARAMETROS), N_PRIMOS_L = 2, TOL_B, controles.
TIEMPO ESTIMADO: 17–30 min para los 390 módulos (ajuste potencial ≈ 19 min; c·m³ ≈ 28 min, según
  el verificador). `--cronometrar` mide con m ya usados (1309 y 2002: 2,5 y 6,9 s; 18,6 y 20,9 min
  en esta máquina); con m = 2010 (7,3 s, no reservado) sale 17,0 min. Los controles tardan < 1 s.
  TOL_B(2047) ≈ 2,4·10⁻⁴.
MODELO NULO: no se aplica; las afirmaciones son exactas. La probabilidad heurística de una
  colisión espuria de huellas es ≈ C(σ(m), 2)/(ℓ₁ℓ₂) < 10⁻¹¹ por módulo, y en ese caso decide PARI.

Uso: .venv/bin/python -m scripts.p19_h24_c1_nuevo
       --mostrar-nodo | --preregistrar | --cronometrar | --controles | --ejecutar
Salidas de --ejecutar: datos/p19_h24_c1_nuevo.csv (una fila por módulo, controles incluidos),
  datos/p19_h24_c1_nuevo_veredictos.csv (veredictos, controles y metadatos: hora de inicio,
  commit prereg, versiones) y datos/p19_h24_c1_nuevo_coincidencias.csv.
"""

from __future__ import annotations

import argparse
import contextlib
import csv
import hashlib
import platform
import subprocess
import time
from collections.abc import Iterator
from datetime import UTC, datetime
from functools import cache
from math import comb, gcd, log2
from pathlib import Path

import numpy as np
from sympy import divisor_sigma, factorint, isprime

from scripts.p18_nucleo import clase, clases, divisores, representante, unidades

SESION = "2026-12-13"
HID = "hipotesis:h24-c1-genericidad-dominio-nuevo"
H23 = "hipotesis:h23-dft-compuestos-clases-genericidad"
C1_H23 = "hipotesis:h23-conjetura-genericidad-c1-c3"
ETIQUETA_PREREG = "prereg/h24"
M_MIN = 501
M_MAX = 2047  # decisión del usuario (2026-12-13); tope de matmul_mod: m < 2¹¹
EXCLUIDOS = (539, 1001, 1309, 2002)  # ya usados (H23 y su verificador)
N_D1, N_D2 = 195, 195
SEMILLA = 24
L_MIN = 10**9
L_TOPE = 2**30
N_PRIMOS_L = 2
MIEMBRO = 15
FACTOR_TOL_B = 10.0
DPS_EXACTO = 40
CONTROLES_NEG_DIST = (25, 55, 98)
CONTROL_NEG_CERO = 21
CONTROL_NEG_P2 = 25
CONTROL_NEG_UNIDADES = 32
CONTROLES_POS = (49, 77, 121, 154, 194)
M_MUTACION = 77
M_MUTACION_B = 25
M_CRONO = (1309, 2002)
SHA256_PARAMETROS = "5225b9311097bb13f1cb4c8135547f4aa36b1372cd8b024a9524e09516c21125"
RAIZ = Path(__file__).resolve().parent.parent
SCRIPT = Path(__file__).resolve()
ARCHIVOS_FIJADOS = (
    "scripts/p19_h24_c1_nuevo.py",
    "scripts/p18_nucleo.py",
    "scripts/p19_exploracion.py",
)
SAL = RAIZ / "datos" / "p19_h24_c1_nuevo.csv"
SAL_VER = RAIZ / "datos" / "p19_h24_c1_nuevo_veredictos.csv"
SAL_COINC = RAIZ / "datos" / "p19_h24_c1_nuevo_coincidencias.csv"
SAL_CRONO = RAIZ / "datos" / "p19_h24_c1_nuevo_tiempos.csv"

Clase = tuple[int, int]

# ---------------------------------------------------------------- dominio (sin guarda)


def libre_de_cuadrados(n: int) -> bool:
    return all(e == 1 for e in factorint(n).values())


def es_d1(m: int) -> bool:
    return m % 2 == 1 and gcd(m, 30) == 1 and m > 1 and not isprime(m)


def es_d2(m: int) -> bool:
    if m % 2:
        return False
    k = m // 2
    return k % 2 == 1 and gcd(k, 30) == 1 and k >= 7 and libre_de_cuadrados(k)


def reservado(m: int) -> bool:
    """m del dominio de prueba sin tope superior (también protege posibles ampliaciones)."""
    return m >= M_MIN and m not in EXCLUIDOS and (es_d1(m) or es_d2(m))


def dominio(m_max: int = M_MAX) -> tuple[list[int], list[int]]:
    d1 = [m for m in range(M_MIN, m_max + 1) if es_d1(m) and m not in EXCLUIDOS]
    d2 = [m for m in range(M_MIN, m_max + 1) if es_d2(m) and m not in EXCLUIDOS]
    return d1, d2


def comprobar_dominio(m_max: int = M_MAX) -> tuple[list[int], list[int]]:
    """Cuenta el dominio y comprueba que cumple lo declarado (falla antes de calcular si no)."""
    d1, d2 = dominio(m_max)
    assert not set(d1) & set(d2)
    for m in d1:
        assert m % 2 and gcd(m, 30) == 1 and not isprime(m) and M_MIN <= m <= m_max
    for m in d2:
        k = m // 2
        assert k % 2 and gcd(k, 30) == 1 and libre_de_cuadrados(k) and k >= 7
        assert int(divisor_sigma(m, 0)) and M_MIN <= m <= m_max
    assert not set(EXCLUIDOS) & set(d1 + d2)
    assert all(m % 3 and m % 5 for m in d1 + d2)
    usados_antes = {77, 91, 119, 121, 133, 143, 161, 169, 187, 343, 1001, 539, 1309, 2002}
    assert not usados_antes & set(d1 + d2) and min(d1 + d2) > 500
    assert max(d1 + d2) < 2**11  # cota de exactitud de matmul_mod
    assert all(reservado(m) for m in d1 + d2)
    if m_max == M_MAX:
        assert (len(d1), len(d2)) == (N_D1, N_D2), (len(d1), len(d2))
    return d1, d2


@cache
def _q_min_s2(p: int) -> int:
    from scripts.p19_exploracion import cotas_s2

    fila = cotas_s2([p])[0]
    assert not fila["control_anterior_cumple"]
    return int(fila["q_min"])


def teoremas(m: int) -> dict[str, list[Clase]]:
    """Clases de m cuya separación ya es teorema (VERIFICADO). No calcula F."""
    f = factorint(m)
    out: dict[str, list[Clase]] = {}
    if len(f) == 1 and list(f.values()) == [2] and list(f)[0] >= 7:
        out["TEO_p2"] = [(1, t) for t in range(m)]
    elif len(f) == 2 and all(e == 1 for e in f.values()):
        p, q = sorted(f)
        if p >= 7 and q >= _q_min_s2(p):
            out["TEO_S2"] = [(1, t) for t in unidades(m)]
        if p == 2 and q >= 5:
            out["TEO_S3"] = [(1, t) for t in unidades(m)]
    return out


# ---------------------------------------------------------------- guarda

_AUTORIZADO = False


def divisores_reservados(m: int) -> list[int]:
    """Divisores de m (incluido m) que pertenecen al dominio de prueba. No calcula F."""
    return [d for d in divisores(m) if reservado(d)] if m >= M_MIN else []


def _guarda(m: int) -> None:
    """Bloquea, ANTES de calcular nada, todo m reservado y todo m con un divisor reservado
    (p. ej., 1004 = 2·502: F_1004 depende de H_502 por T1)."""
    if _AUTORIZADO:
        return
    malos = divisores_reservados(m)
    if malos:
        raise PermissionError(
            f"m = {m} es del dominio de prueba de H24 o tiene divisores reservados {malos}: "
            "solo ejecutar() lo calcula"
        )


@contextlib.contextmanager
def _autorizar() -> Iterator[None]:
    global _AUTORIZADO
    _AUTORIZADO = True
    try:
        yield
    finally:
        _AUTORIZADO = False


# ---------------------------------------------------------------- F_ℓ (parámetros, sin guarda)


def _es_primo_doble(n: int) -> bool:
    from scripts.p19_exploracion import pari

    a, b = bool(isprime(n)), bool(pari().isprime(n))
    assert a == b, n
    return a


def primos_l(m: int) -> list[int]:
    """Los N_PRIMOS_L primos ℓ ≡ 1 (mod m) más pequeños con ℓ > L_MIN (y ℓ < L_TOPE)."""
    out: list[int] = []
    ell = (L_MIN // m + 1) * m + 1
    while len(out) < N_PRIMOS_L:
        if _es_primo_doble(ell):
            out.append(ell)
        ell += m
    assert all(L_MIN < x < L_TOPE and x % m == 1 for x in out)
    return out


def raiz_primitiva_minima(ell: int) -> int:
    qs = list(factorint(ell - 1))
    g = 2
    while any(pow(g, (ell - 1) // q, ell) == 1 for q in qs):
        g += 1
    return g


def exponente_segunda_raiz(m: int) -> int:
    k = 2
    while gcd(k, m) != 1 or (k * k) % m == 1:
        k += 1
    return k


def reducciones(m: int) -> list[tuple[int, int, int]]:
    """[(ℓ, k, r)]: 2 primos × 2 raíces de orden exacto m (k = 1 y k = exponente_segunda_raiz)."""
    out = []
    k2 = exponente_segunda_raiz(m)
    for ell in primos_l(m):
        r1 = pow(raiz_primitiva_minima(ell), (ell - 1) // m, ell)
        assert pow(r1, m, ell) == 1 and all(pow(r1, m // q, ell) != 1 for q in factorint(m))
        out += [(ell, 1, r1), (ell, k2, pow(r1, k2, ell))]
    return out


def tabla_parametros(ms: list[int]) -> tuple[list[dict[str, int]], str]:
    filas = [{"m": m, "l": e, "k": k, "r": r} for m in ms for e, k, r in reducciones(m)]
    texto = "\n".join(f"{f['m']},{f['l']},{f['k']},{f['r']}" for f in filas)
    return filas, hashlib.sha256(texto.encode()).hexdigest()


# ---------------------------------------------------------------- clases (sin guarda)


def mapa_clases(m: int) -> tuple[np.ndarray, list[Clase], np.ndarray, np.ndarray]:
    """ids[a, c] = índice de clase(a, c); lista de clases; filas y columnas del representante."""
    a = np.arange(m, dtype=np.int64)[:, None]
    c = np.arange(m, dtype=np.int64)[None, :]
    g = np.gcd(np.gcd(a, c), m)
    n0 = m // g
    t = ((a // g) * (c // g)) % n0
    lista = [(d, s) for d in divisores(m) for s in range(m // d)]
    desplaz = {}
    acum = 0
    for d in divisores(m):
        desplaz[d] = acum
        acum += m // d
    tabla = np.zeros(m + 1, dtype=np.int64)
    for d, o in desplaz.items():
        tabla[d] = o
    ids = tabla[g] + t
    reps = [representante(m, d, s) for d, s in lista]
    fa = np.array([x for x, _ in reps], dtype=np.int64)
    fc = np.array([y for _, y in reps], dtype=np.int64)
    return ids, lista, fa, fc


def realizacion(m: int, ids: np.ndarray, lista: list[Clase]) -> bool:
    """{clase(a, c)} = clases(m), |clases(m)| = σ(m), y el mapa vectorial = clase() en una
    muestra estratificada por g (un par por g)."""
    ok = len(lista) == int(divisor_sigma(m)) == len(set(lista)) and set(lista) == set(clases(m))
    ok = ok and np.unique(ids).size == len(lista) and int(ids.min()) == 0
    for a, c in _pares_por_g(m):
        ok = ok and lista[int(ids[a, c])] == clase(m, a, c)
    return bool(ok)


def _pares_por_g(m: int) -> list[tuple[int, int]]:
    """Un par (a, c) al azar de cada nivel g | m (semilla [SEMILLA, m, g])."""
    out = []
    for g in divisores(m):
        n0 = m // g
        rng = np.random.default_rng([SEMILLA, m, g])
        while True:
            u, w = (int(x) for x in rng.integers(0, n0, size=2))
            if n0 == 1 or gcd(gcd(u, w), n0) == 1:
                break
        out.append(((g * u) % m, (g * w) % m))
    return out


# ---------------------------------------------------------------- vía A (con guarda)


def _miembros(x: np.ndarray) -> list[tuple[int, np.ndarray]]:
    base = (1 << MIEMBRO) - 1
    return [(0, x & base), (MIEMBRO, x >> MIEMBRO)]


def matmul_mod(a: np.ndarray, b: np.ndarray, ell: int) -> np.ndarray:
    """(a @ b) mod ℓ EXACTO, con a, b enteros en [0, 2³⁰) y dimensión interior < 2¹¹.
    Cada producto de miembros es < 2³⁰ y cada suma < 2⁴¹ < 2⁵³: float64 es exacto."""
    n = a.shape[1]
    assert n < 2**11 and ell < L_TOPE
    assert a.min() >= 0 and b.min() >= 0 and a.max() < L_TOPE and b.max() < L_TOPE
    out = np.zeros((a.shape[0], b.shape[1]), dtype=np.int64)
    for sa, am in _miembros(a):
        if not am.any():
            continue
        af = am.astype(np.float64)
        for sb, bm in _miembros(b):
            if not bm.any():
                continue
            p = af @ bm.astype(np.float64)
            assert float(p.max()) < 2.0**53
            pi = p.astype(np.int64) % ell
            out = (out + ((pi << (sa + sb)) % ell)) % ell
    return out


def v0(m: int) -> np.ndarray:
    i = np.arange(m, dtype=np.int64)
    return (i[:, None] * i[None, :]) % m


def f_mod_todos(m: int, ell: int, r: int, matriz: np.ndarray | None = None) -> np.ndarray:
    """A1: F(a, c) mod ℓ en los m² pares, F = W·V0·Wᵀ con W[a][i] = r^{−a·i} (ω ↦ r⁻¹).
    `matriz` sustituye a V0 (solo para los controles de mutación)."""
    _guarda(m)
    rinv = pow(r, -1, ell)
    pot = np.array([pow(rinv, e, ell) for e in range(m)], dtype=np.int64)
    idx = np.arange(m, dtype=np.int64)
    w = pot[(idx[:, None] * idx[None, :]) % m]
    x = v0(m) if matriz is None else matriz
    return matmul_mod(matmul_mod(w, x, ell), np.ascontiguousarray(w.T), ell)


def h_mod(n: int, ell: int, eta: int) -> np.ndarray:
    """H_n(r) mod ℓ para r = 0..n−1, con η_n ↦ eta (orden exacto n)."""
    _guarda(n)
    u = np.array(unidades(n), dtype=np.int64)
    ub = np.array([pow(int(x), -1, n) for x in u], dtype=np.int64)
    pot = np.array([pow(eta, e, ell) for e in range(n)], dtype=np.int64)
    cu = np.array([pow((int(pot[int(x)]) - 1) % ell, -1, ell) for x in u], dtype=np.int64)
    rr = np.arange(n, dtype=np.int64)
    e = (rr[:, None] * ub[None, :]) % n
    return ((pot[e] * cu[None, :]) % ell).sum(axis=1) % ell


def f_t1_mod(m: int, ell: int, r: int, lista: list[Clase]) -> np.ndarray:
    """A2: F[g, t] mod ℓ por la fórmula T1, en el orden de `lista`."""
    _guarda(m)
    rinv = pow(r, -1, ell)
    hs = {n: h_mod(n, ell, pow(rinv, m // n, ell)) for n in divisores(m) if n > 1}
    m2 = m * m % ell
    inv_n = {n: pow(n, -1, ell) for n in hs}
    out = np.zeros(len(lista), dtype=np.int64)
    for idx, (g, t) in enumerate(lista):
        n0 = m // g
        s = (m2 * (m - 1) * pow(2, -1, ell)) % ell if g == m else 0
        for n, h in hs.items():
            if n % n0 == 0:
                s += m2 * int(h[(t * (n // n0) ** 2) % n]) * inv_n[n]
        out[idx] = s % ell
    return out


def f_exacto(m: int, a: int, c: int) -> np.ndarray:
    """Coeficientes enteros de ζ^e (e < m) de F(a, c), por la definición (sin reducir)."""
    _guarda(m)
    x = v0(m)
    i = np.arange(m, dtype=np.int64)
    e = (-(a * i[:, None] + c * i[None, :])) % m
    return np.bincount(e.ravel(), weights=x.ravel(), minlength=m).astype(np.int64)


def evaluar_mod(v: np.ndarray, ell: int, r: int) -> int:
    return sum(int(x) * pow(r, e, ell) for e, x in enumerate(v) if x) % ell


@cache
def _ciclotomico(m: int):
    from scripts.p19_exploracion import pari

    return pari().polcyclo(m)


def reducir_pari(m: int, v: np.ndarray):
    """Forma canónica EXACTA en Z[ζ_m]: lift(Mod(Σ v_e x^e, Φ_m)) con PARI."""
    from scripts.p19_exploracion import pari

    pp = pari()
    return pp.lift(pp.Mod(pp.Polrev([int(x) for x in v]), _ciclotomico(m)))


def valor_mp(m: int, v: np.ndarray) -> float:
    """Valor real de Σ v_e ζ^e a DPS_EXACTO dígitos (F es real, §13 (i))."""
    import mpmath as mp

    with mp.workdps(DPS_EXACTO):
        return float(mp.fsum(int(x) * mp.cospi(mp.mpf(2 * e) / m) for e, x in enumerate(v) if x))


# ---------------------------------------------------------------- vía B (con guarda)


def f_fft(m: int) -> np.ndarray:
    """F(a, c) en float64: numpy.fft.fft2(V0)[a, c] = Σ V0[i][j]·e^{−2π₀i(a·i + c·j)/m}."""
    _guarda(m)
    return np.fft.fft2(v0(m).astype(np.float64))


def tol_b(m: int) -> float:
    norma = float(np.sqrt(np.sum(v0(m).astype(np.float64) ** 2)))
    return FACTOR_TOL_B * 2.0**-52 * log2(m * m) * m * norma


# ---------------------------------------------------------------- comprobación de un módulo


def _distintos(cls: list[Clase], bloque: dict[Clase, int]) -> bool:
    return len({bloque[x] for x in cls}) == len(cls)


def comprobar(m: int, mutacion: str = "") -> tuple[dict[str, object], list[dict[str, object]]]:
    """Vías A y B en un módulo. `mutacion` ∈ {"", "A1_par", "V0", "B", "huella"} solo se usa en
    los controles. Devuelve la fila del CSV y las filas de coincidencias."""
    _guarda(m)
    t0 = time.time()
    ids, lista, fa, fc = mapa_clases(m)
    sig = len(lista)
    real_ok = realizacion(m, ids, lista)
    red = reducciones(m)
    huella = np.zeros((sig, len(red)), dtype=np.int64)
    fallos_const = fallos_t1 = 0
    matrices = []
    for col, (ell, _, r) in enumerate(red):
        x = None
        if mutacion == "V0" and col == 0:
            x = v0(m)
            x[1, 1] += 1
        mat = f_mod_todos(m, ell, r, x)
        if mutacion == "A1_par" and col == 0:
            a0, c0 = _pares_por_g(m)[0]
            mat[a0, c0] = (mat[a0, c0] + 1) % ell
        rep = mat[fa, fc]
        fallos_const += int(np.count_nonzero(mat != rep[ids]))
        fallos_t1 += int(np.count_nonzero(f_t1_mod(m, ell, r, lista) != rep))
        huella[:, col] = rep
        matrices.append(mat)
    # muestra estratificada por g: homomorfismo, constancia exacta y enlace con B
    fft = f_fft(m)
    fre, fim = np.real(fft), np.imag(fft)
    tb = tol_b(m)
    fallos_hom = fallos_const_ex = 0
    err_b_exacto = 0.0
    for a, c in _pares_por_g(m):
        k = int(ids[a, c])
        v = f_exacto(m, a, c)
        vr = f_exacto(m, int(fa[k]), int(fc[k]))
        for col, (ell, _, r) in enumerate(red):
            fallos_hom += evaluar_mod(v, ell, r) != int(matrices[col][a, c])
        fallos_const_ex += reducir_pari(m, v) != reducir_pari(m, vr)
        err_b_exacto = max(err_b_exacto, abs(float(fre[a, c]) - valor_mp(m, v)))
    t1_ok = real_ok and fallos_const == 0 == fallos_t1 and fallos_hom == 0 == fallos_const_ex
    if mutacion == "huella":
        # colisión y cero FALSOS: la clase 1 copia la huella de la clase 0 y la clase 2 se anula;
        # PARI debe deshacer ambos (espurios) y C1 debe seguir cumpliéndose.
        huella[1] = huella[0]
        huella[2] = 0
    # partición: huellas distintas ⇒ clases distintas; colisión o huella nula ⇒ PARI
    _, inv, cuenta = np.unique(huella, axis=0, return_inverse=True, return_counts=True)
    inv = inv.ravel()
    bloque: dict[Clase, int] = {}
    exacto: dict[int, object] = {}
    colisiones_huella = espurias = 0
    filas_c: list[dict[str, object]] = []
    siguiente = 0
    for h in range(len(cuenta)):
        miembros = [int(i) for i in np.flatnonzero(inv == h)]
        if len(miembros) == 1:
            bloque[lista[miembros[0]]] = siguiente
            siguiente += 1
            continue
        colisiones_huella += 1
        subgrupos: list[list[int]] = []
        claves: list[object] = []
        for i in miembros:
            exacto[i] = reducir_pari(m, f_exacto(m, int(fa[i]), int(fc[i])))
            for s, cl in enumerate(claves):
                if cl == exacto[i]:
                    subgrupos[s].append(i)
                    break
            else:
                claves.append(exacto[i])
                subgrupos.append([i])
        espurias += len(subgrupos) > 1
        for s in subgrupos:
            for i in s:
                bloque[lista[i]] = siguiente
            if len(s) > 1:
                filas_c.append(
                    {
                        "m": m,
                        "clases": " ".join(f"[{lista[i][0]},{lista[i][1]}]" for i in s),
                        "valor_B": round(float(fre[fa[s[0]], fc[s[0]]]), 6),
                        "cero_exacto": bool(s[0] in exacto and exacto[s[0]] == 0),
                    }
                )
            siguiente += 1
    # ceros: huella nula ⇒ PARI
    ceros: list[int] = []
    huellas_nulas = 0
    for i in (int(x) for x in np.flatnonzero(~huella.any(axis=1))):
        huellas_nulas += 1
        e = exacto.get(i)
        if e is None:
            e = reducir_pari(m, f_exacto(m, int(fa[i]), int(fc[i])))
        if e == 0:
            ceros.append(i)
    nval = len(set(bloque.values()))
    # vía B
    vb = fre[fa, fc].copy()
    imag_max = float(np.abs(fim).max())
    const_b = float(np.abs(fre - vb[ids]).max())
    if mutacion == "B" and filas_c:
        primero = filas_c[0]["clases"]
        assert isinstance(primero, str)
        g0, t0_ = (int(z) for z in primero.split()[0].strip("[]").split(","))
        vb[lista.index((g0, t0_))] += 1.0
    orden = np.sort(vb)
    sep_min = float(np.diff(orden).min()) if sig > 1 else float("inf")
    cero_min = float(np.abs(vb).min())
    discrep = int(const_b > tb) + int(err_b_exacto > tb)
    por_bloque: dict[int, list[int]] = {}
    for i, cl in enumerate(lista):
        por_bloque.setdefault(bloque[cl], []).append(i)
    for s in por_bloque.values():
        if len(s) > 1 and float(np.ptp(vb[s])) > tb:
            discrep += 1
    discrep += sum(abs(float(vb[i])) > tb for i in ceros)
    fila: dict[str, object] = {
        "m": m,
        "familia": "D1" if m % 2 else "D2",
        "sigma": sig,
        "reducciones": " ".join(f"{e}:{k}:{r}" for e, k, r in red),
        "valores": nval,
        "ceros": " ".join(f"[{lista[i][0]},{lista[i][1]}]" for i in ceros),
        "colisiones_huella": colisiones_huella,
        "colisiones_espurias": espurias,
        "huellas_nulas": huellas_nulas,
        "realizacion": real_ok,
        "fallos_constancia_A": fallos_const,
        "pares_constancia_A": m * m * len(red),
        "fallos_T1_A": fallos_t1,
        "fallos_homomorfismo": fallos_hom,
        "fallos_constancia_exacta": fallos_const_ex,
        "muestra_por_g": len(divisores(m)),
        "T1_ctrl": t1_ok,
        "C1_dist": nval == sig if t1_ok else "",
        "C1_cero": (not ceros) if t1_ok else "",
        "C1": (nval == sig and not ceros) if t1_ok else "",
        "tol_B": tb,
        "sep_min_B": sep_min,
        "cero_min_B": cero_min,
        "B_separa": sep_min > tb and cero_min > tb,
        "imag_max_B": imag_max,
        "constancia_max_B": const_b,
        "err_B_exacto": err_b_exacto,
        "discrepancias_AB": discrep,
        "esperadas_espurias": comb(sig, 2) / (red[0][0] * red[2][0]),
    }
    g1 = [(1, t) for t in range(m)]
    us = [(1, t) for t in unidades(m)]
    fila["g1_distintas_no_nulas"] = (
        (_distintos(g1, bloque) and not any(lista[i][0] == 1 for i in ceros)) if t1_ok else ""
    )
    fila["unidades_distintas"] = _distintos(us, bloque) if t1_ok else ""
    for nombre, cls in teoremas(m).items():
        fila[nombre] = fila["g1_distintas_no_nulas" if nombre == "TEO_p2" else "unidades_distintas"]
        fila["pares_teorema"] = comb(len(cls), 2)
    fila["pares_total"] = comb(sig, 2)
    fila["segundos"] = round(time.time() - t0, 2)
    return fila, filas_c


# ---------------------------------------------------------------- controles y veredictos


def controles() -> list[dict[str, object]]:
    """Controles fuera del dominio; cada uno con su expectativa. Ninguno toca un m reservado."""
    filas: list[dict[str, object]] = []

    def reg(nombre: str, m: int, clausula: str, esperado: object, obtenido: object) -> None:
        filas.append(
            {
                "control": nombre,
                "m": m,
                "clausula": clausula,
                "esperado": esperado,
                "obtenido": obtenido,
                "ok": esperado == obtenido,
            }
        )

    for m in CONTROLES_NEG_DIST:
        f, _ = comprobar(m)
        reg("negativo", m, "C1_dist", False, f["C1_dist"])
        reg("negativo_T1", m, "T1_ctrl", True, f["T1_ctrl"])
        reg("negativo_AB", m, "AB", 0, f["discrepancias_AB"])
        if m == CONTROL_NEG_P2:
            reg("negativo_teorema", m, "TEO_p2 (p = 5)", False, f["g1_distintas_no_nulas"])
    f, _ = comprobar(CONTROL_NEG_CERO)
    reg("negativo", CONTROL_NEG_CERO, "C1_cero", False, f["C1_cero"])
    reg("negativo_ceros", CONTROL_NEG_CERO, "ceros", "[1,14] [7,2]", f["ceros"])
    f, _ = comprobar(CONTROL_NEG_UNIDADES)
    reg("negativo", CONTROL_NEG_UNIDADES, "TEO_S2/S3", False, f["unidades_distintas"])
    for m in CONTROLES_POS:
        f, _ = comprobar(m)
        reg("positivo", m, "C1", True, f["C1"])
        reg("positivo_AB", m, "AB", 0, f["discrepancias_AB"])
        for nombre in teoremas(m):
            reg("positivo", m, nombre, True, f[nombre])
    f, _ = comprobar(M_MUTACION, "A1_par")
    reg("mutacion_A1_par", M_MUTACION, "T1_ctrl", False, f["T1_ctrl"])
    reg("mutacion_A1_par", M_MUTACION, "TEO_S2 vacía", "", f["TEO_S2"])
    reg(
        "mutacion_A1_par", M_MUTACION, "veredicto TEO_S2", "NO_EVALUABLE", veredictos([f])["TEO_S2"]
    )
    reg("mutacion_A1_par", M_MUTACION, "veredicto C1", "NO_EVALUABLE", veredictos([f])["C1"])
    f, _ = comprobar(M_MUTACION, "V0")
    reg("mutacion_V0", M_MUTACION, "fallos_T1_A>0", True, int(str(f["fallos_T1_A"])) > 0)
    f, _ = comprobar(M_MUTACION_B, "B")
    reg("mutacion_B", M_MUTACION_B, "discrepancias_AB>0", True, int(str(f["discrepancias_AB"])) > 0)
    f, _ = comprobar(M_MUTACION, "huella")
    reg(
        "mutacion_huella",
        M_MUTACION,
        "espurias, ceros, C1",
        (2, "", True),
        (int(str(f["colisiones_espurias"])) + int(str(f["huellas_nulas"])), f["ceros"], f["C1"]),
    )
    return filas


CLAUSULAS = {
    "C1_dist": "valores = σ(m) (partición exacta de la vía A)",
    "C1_cero": "ninguna clase con valor exacto 0",
    "C1": "C1_dist y C1_cero",
    "T1_ctrl": "realización, constancia (m² pares × 4), A2 = A1, homomorfismo y constancia exacta",
    "TEO_p2": "m = p², p ≥ 7: [1, t] distintas y no nulas (SA-v (d), (e))",
    "TEO_S2": "m = pq, q ≥ q_min(p): [1, t], t ∈ U_m, distintas (S2)",
    "TEO_S3": "m = 2p: [1, t], t ∈ U_m, distintas (S3, n′ = 2)",
    "AB": "sin discrepancias A–B",
}
CONTROL_DE = {
    "C1_dist": "negativos 25, 55 y 98 dan FALLA; positivos 49, 77, 121, 154 y 194 CUMPLEN",
    "C1_cero": "negativo 21 da FALLA con ceros [1,14] [7,2]",
    "C1": "positivos CUMPLEN; mutación huella (colisión y cero falsos) no refuta",
    "T1_ctrl": "mutaciones A1_par y V0 en m = 77 la rompen",
    "TEO_p2": "negativo m = 25 (p = 5) FALLA; positivo m = 49",
    "TEO_S2": "negativo m = 32 (unidades) FALLA; positivo m = 77; con T1_ctrl roto (mutación "
    "A1_par en 77) NO_EVALUABLE",
    "TEO_S3": "negativo m = 32 (unidades) FALLA; positivo m = 194 = 2·97",
    "AB": "mutación B en m = 25 da discrepancia",
}


def veredictos(filas: list[dict[str, object]]) -> dict[str, str]:
    """CUMPLE / FALLA / NO_EVALUABLE / SIN_DATOS por cláusula, con las filas del dominio.

    Una fila con la columna presente y vacía ("") es un m de la cláusula en el que T1_ctrl falló.
    FALLA domina; si no hay fallos pero hay alguna fila vacía, NO_EVALUABLE; sin filas,
    SIN_DATOS."""

    def ok(col: str, cond=lambda v: v is True) -> str:
        todos = [f[col] for f in filas if col in f]
        if not todos:
            return "SIN_DATOS"
        vs = [x for x in todos if x != ""]
        if not all(cond(x) for x in vs):
            return "FALLA"
        return "NO_EVALUABLE" if len(vs) < len(todos) else "CUMPLE"

    v = {c: ok(c) for c in ("C1_dist", "C1_cero", "C1", "T1_ctrl", "TEO_p2", "TEO_S2", "TEO_S3")}
    v["AB"] = ok("discrepancias_AB", lambda x: x == 0)
    return v


# ---------------------------------------------------------------- preregistro


def texto_nodo() -> dict[str, object]:
    d1, d2 = comprobar_dominio()
    p2 = [m for m in d1 + d2 if "TEO_p2" in teoremas(m)]
    s2 = [m for m in d1 + d2 if "TEO_S2" in teoremas(m)]
    s3 = [m for m in d1 + d2 if "TEO_S3" in teoremas(m)]
    return {
        "etiqueta": "H24. Genericidad C1 de la DFT del cuadrado védico en un dominio nuevo "
        f"(501 ≤ m ≤ {M_MAX}, {len(d1) + len(d2)} módulos): σ(m) valores distintos y sin ceros",
        "prediccion": {
            "C1_dist": "en cada m del dominio, F toma exactamente σ(m) valores distintos, uno por "
            "clase (g, t) (partición exacta de la vía A: huellas en F_ℓ y PARI en colisiones)",
            "C1_cero": "en cada m del dominio, ninguna clase vale 0 (exacto)",
            "T1_ctrl": "control (T1 VERIFICADO): realización, constancia en los m² pares × 4 "
            "reducciones, fórmula = definición, homomorfismo y constancia exacta por g: 0 fallos",
            "TEO": f"control (VERIFICADO): TEO_p2 en {p2} (SA-v d, e), TEO_S2 en {len(s2)} "
            f"módulos pq (S2), TEO_S3 en {len(s3)} módulos 2p (S3)",
            "AB": "fft2 float64 sin T1 concuerda con A dentro de TOL_B, tolerancia heurística "
            "(≈ 1000 veces el error observado; no decide)",
        },
        "criterio_refutacion": "C1 queda refutada si en algún m del dominio la partición exacta "
        "tiene menos de σ(m) bloques o alguna clase vale 0, con la igualdad o el cero confirmados "
        "en Z[ζ_m] con PARI. Una colisión de huellas no confirmada no refuta. Un fallo de T1_ctrl "
        "invalida ese m (o refuta T1). Un fallo de TEO_* refuta el teorema correspondiente. Una "
        "discrepancia A–B se informa; manda la vía exacta. Si un control (negativos 21, 25, 32, "
        "55, 98; positivos 49, 77, 121, 154, 194; mutaciones) no da lo esperado, el experimento es "
        "inválido",
        "dominio": f"prueba: D1 = m compuesto impar, mcd(m,30)=1, {M_MIN} ≤ m ≤ {M_MAX}, sin 539, "
        f"1001 ni 1309 ({len(d1)} módulos); D2 = 2k, k impar libre de cuadrados, mcd(k,30)=1, "
        f"k ≥ 7, {M_MIN} ≤ m ≤ {M_MAX}, sin 2002 ({len(d2)} módulos); total {len(d1) + len(d2)} "
        f"(ya usados antes: 539, 1001, 1309 y 2002). Validez de C1: "
        "m > 1 impar con mcd(m,30)=1, o m = 2k con k impar libre de cuadrados, mcd(k,30)=1, k ≥ 7",
        "variables": f"M_MAX={M_MAX}, SEMILLA={SEMILLA}, ℓ: los {N_PRIMOS_L} primos ℓ≡1 (mod m) "
        f"más pequeños > 10⁹ (< 2³⁰); r₁ = γ^((ℓ−1)/m) con γ la menor raíz primitiva, r₂ = r₁^k, "
        f"k mínimo ≥ 2 con mcd(k,m)=1 y k²≢1; SHA-256 de la tabla (m, ℓ, k, r): "
        f"{SHA256_PARAMETROS}; TOL_B = {FACTOR_TOL_B}·ε·log₂(m²)·m·‖V0‖_F (tolerancia "
        "heurística, no cota)",
        "observaciones": OBSERVACION_GUARDA,
    }


OBSERVACION_GUARDA = (
    "Transparencia: la guarda anterior no bloqueaba los m no reservados con un divisor reservado. "
    "Durante la verificación del preregistro, al demostrar el hueco, se calcularon y descartaron "
    "sin mirarlos A1, la FFT y un vector exacto de m = 1004 (no pertenece al dominio, pero tiene "
    "el divisor reservado 502). El test antiguo test_guarda_bloquea_divisores_reservados calculaba "
    "A1 (primera reducción) de m = 1004 en cada pytest, y el matemático, al cronometrar, calculó "
    "A1 (primera reducción) de 1004 y de 2001 = 3·667. Nada se imprimió ni se guardó. La guarda "
    "actual comprueba todos los divisores antes de calcular."
)


def preregistrar() -> None:
    from scripts.grafo import Grafo

    t = texto_nodo()
    g = Grafo.cargar()
    if HID in g.G:
        raise SystemExit(f"{HID} ya existe: un preregistro no se sobrescribe")
    g.nodo(
        HID,
        "hipotesis",
        str(t["etiqueta"]),
        False,
        origen="conjetura C1 de H23 (prereg/h23, VERIFICADA); teoremas T1 (§14), S2, S3 y SA-v "
        "(§15.6, VERIFICADOS); scripts/p19_h24_c1_nuevo.py",
        estado="preregistrada",
        prediccion=t["prediccion"],
        criterio_refutacion=t["criterio_refutacion"],
        dominio=t["dominio"],
        variables=t["variables"],
        observaciones=t["observaciones"],
        sesion=SESION,
    )
    g.arista(HID, H23, "deriva_de")
    g.arista(HID, C1_H23, "evalua")
    print("Problemas:", g.guardar() or "ninguno")


# ---------------------------------------------------------------- ejecución


def _git(*args: str) -> str:
    return subprocess.run(
        ["git", *args], cwd=RAIZ, capture_output=True, text=True, check=True
    ).stdout.strip()


def versiones() -> str:
    import mpmath
    import sympy

    from scripts.p19_exploracion import pari

    return (
        f"python {platform.python_version()}; numpy {np.__version__}; sympy {sympy.__version__}; "
        f"mpmath {mpmath.__version__}; PARI {'.'.join(map(str, pari().version()))}; "
        f"{platform.platform()}"
    )


def _escribir(ruta: Path, filas: list[dict[str, object]]) -> None:
    campos = list(dict.fromkeys(k for f in filas for k in f)) or ["m"]
    with ruta.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=campos)
        w.writeheader()
        w.writerows(filas)


def cronometrar() -> None:
    """Mide comprobar() en m YA USADOS (fuera del dominio) y extrapola con T ≈ c·m³."""
    d1, d2 = comprobar_dominio()
    filas = []
    for m in M_CRONO:
        assert not reservado(m)
        f, _ = comprobar(m)
        filas.append({"m": m, "sigma": f["sigma"], "segundos": f["segundos"]})
        print(filas[-1], flush=True)
    xs = np.log([float(str(f["m"])) for f in filas])
    ys = np.log([float(str(f["segundos"])) for f in filas])
    pend, ordo = np.polyfit(xs, ys, 1)
    c3 = max(float(str(f["segundos"])) / float(str(f["m"])) ** 3 for f in filas)
    est_pot = sum(float(np.exp(ordo) * m**pend) for m in d1 + d2)
    est_c3 = sum(c3 * m**3 for m in d1 + d2)
    print(
        f"exponente ajustado {pend:.2f}; estimación (ajuste) {est_pot / 60:.1f} min; "
        f"(c·m³, c máximo) {est_c3 / 60:.1f} min"
    )
    filas.append({"m": "estimacion_min_ajuste", "sigma": "", "segundos": round(est_pot / 60, 1)})
    filas.append({"m": "estimacion_min_c_m3", "sigma": "", "segundos": round(est_c3 / 60, 1)})
    _escribir(SAL_CRONO, filas)


def ejecutar() -> None:
    hora_inicio = datetime.now(UTC).isoformat(timespec="seconds")
    try:
        commit_prereg = _git("rev-list", "-n", "1", ETIQUETA_PREREG)
    except subprocess.CalledProcessError as exc:
        raise SystemExit(f"falta la etiqueta {ETIQUETA_PREREG}: no se ejecuta") from exc
    for rel in ARCHIVOS_FIJADOS:
        if _git("status", "--porcelain", "--", rel):
            raise SystemExit(f"{rel} tiene cambios sin commitear: no se ejecuta")
        if subprocess.run(
            ["git", "diff", "--quiet", ETIQUETA_PREREG, "--", rel], cwd=RAIZ
        ).returncode:
            raise SystemExit(f"{rel} difiere de {ETIQUETA_PREREG}: no se ejecuta")
    d1, d2 = comprobar_dominio()
    _, sha = tabla_parametros(d1 + d2)
    if sha != SHA256_PARAMETROS:
        raise SystemExit(f"tabla de parámetros distinta de la preregistrada: {sha}")
    meta = {"hora_inicio": hora_inicio, "commit_prereg": commit_prereg, "versiones": versiones()}
    ctl = controles()
    if not all(c["ok"] for c in ctl):
        _escribir(SAL_VER, [{**c, **meta} for c in ctl])
        raise SystemExit("EXPERIMENTO INVÁLIDO: algún control no da lo esperado (ver CSV)")
    filas: list[dict[str, object]] = []
    filas_c: list[dict[str, object]] = []
    with _autorizar():
        for m in d1 + d2:
            f, fc = comprobar(m)
            filas.append({**f, "commit_prereg": commit_prereg, "hora_inicio": hora_inicio})
            filas_c.extend(fc)
            print({k: f[k] for k in ("m", "sigma", "valores", "C1", "segundos")}, flush=True)
            _escribir(SAL, filas)
    _escribir(SAL_COINC, filas_c)
    v = veredictos(filas)
    hora_fin = datetime.now(UTC).isoformat(timespec="seconds")
    salida = [
        {"clausula": c, "lectura": CLAUSULAS[c], "veredicto": x, "control": CONTROL_DE[c]}
        for c, x in v.items()
    ]
    salida += [{"clausula": f"control:{c['control']}", **c} for c in ctl]
    _escribir(SAL_VER, [{**s, **meta, "hora_fin": hora_fin} for s in salida])
    print("Veredictos:", v)
    print("Resultado:", "CONFIRMADA" if v["C1"] == "CUMPLE" else "VER CLÁUSULAS")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    gr = ap.add_mutually_exclusive_group(required=True)
    for op in ("mostrar-nodo", "preregistrar", "cronometrar", "controles", "ejecutar"):
        gr.add_argument(f"--{op}", action="store_true")
    a = ap.parse_args()
    if a.mostrar_nodo:
        import json

        print(json.dumps(texto_nodo(), ensure_ascii=False, indent=2))
    elif a.preregistrar:
        preregistrar()
    elif a.cronometrar:
        cronometrar()
    elif a.controles:
        for c in controles():
            print(c, flush=True)
    else:
        ejecutar()
