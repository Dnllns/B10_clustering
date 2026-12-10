"""H15 · Utilidad: ¿sirven los operadores del proyecto como dígito de control?

Pregunta de utilidad (regla 9): detección de errores de tecleo frente a los métodos de referencia
Luhn (tarjetas, ISO/IEC 7812) y Verhoeff (grupo diédrico D5).

DOMINIO Y VARIABLES FIJADAS (antes de ejecutar nada):
  - Base 10. Carga útil de L = 4 cifras (todas las 10⁴, con ceros a la izquierda). Un dígito de
    control c(carga) ∈ 0..9 se añade a la derecha. Los errores afectan SOLO a la carga.
  - Un error se detecta ⇔ c(carga errónea) ≠ c(carga original).
  - Clases de error, contadas sobre todas las cargas:
      unica: una cifra a → a′ ≠ a (L·9 eventos por carga);
      adyacente: d_i d_{i+1} → d_{i+1} d_i con d_i ≠ d_{i+1};
      salto: d_i · d_{i+2} → d_{i+2} · d_i con d_i ≠ d_{i+2}.
  - Esquemas del proyecto:
      A = RB⁺(n);
      B = RB⁻ sobre la cadena de 4 cifras (bucle literal del notebook;
          la primera cifra puede ser 0);
      C = RB⁺(exp_3(n));
      D = RB⁺(exp_2(n)).
  - Referencias: S1 = suma de cifras mod 10; LUHN; VERHOEFF.

PREDICCIONES (derivadas de la teoría; tolerancia ±0.001 por efectos de borde, salvo "exacto"):
  P1. A, C, D y S1 son funciones simétricas de las cifras ⇒ detección de adyacente = salto = 0
      (exacto).
  P2. Única. A: 88/90 (se confunden 0 y 9 mod 9). B: 88/90 (9 | Δ o 9 | 2Δ ⇔ Δ = ±9).
      C: 66/90 (clases de x³ mod 9: {0,3,6,9}, {1,4,7}, {2,5,8}).
      D: 72/90 (clases de x² mod 9: {0,3,6,9}, {1,8}, {2,7}, {4,5}).
      S1, LUHN y VERHOEFF: 1 (exacto).
  P3. B (RB⁻): adyacente = (88/90)/3 = 0.32593 (solo detecta si toca la primera cifra);
      salto = (88/90)/2 = 0.48889.
  P4. LUHN: adyacente = 88/90 (exacto; solo falla 09 ↔ 90); salto = 0 (exacto; mismo peso).
      VERHOEFF: adyacente = 1 (exacto). En salto no hay predicción (descriptivo).
  P5 (utilidad).
      - VERHOEFF ≥ todo esquema del proyecto en las tres clases.
      - LUHN > todo esquema del proyecto en única y en adyacente.
      - B > LUHN solo en salto.
  Coherencia: P5 se sigue de P2–P4; ninguna cláusula contradice a otra.
  Refutación: cualquier tasa fuera de la tolerancia o distinta de un valor exacto, o P5 falsa.

Uso: --preregistrar (solo guarda las predicciones en el grafo) | --ejecutar (commit exp, posterior).
"""

from __future__ import annotations

import argparse
import csv
from collections.abc import Callable
from pathlib import Path

SESION = "2026-12-10"
HID = "hipotesis:h15-digitos-control"
L = 4
RAIZ = Path(__file__).resolve().parent.parent
TOL = 1e-3

PRED: dict[str, dict[str, float | None]] = {
    "A": {"unica": 88 / 90, "adyacente": 0.0, "salto": 0.0},
    "B": {"unica": 88 / 90, "adyacente": 88 / 270, "salto": 88 / 180},
    "C": {"unica": 66 / 90, "adyacente": 0.0, "salto": 0.0},
    "D": {"unica": 72 / 90, "adyacente": 0.0, "salto": 0.0},
    "S1": {"unica": 1.0, "adyacente": 0.0, "salto": 0.0},
    "LUHN": {"unica": 1.0, "adyacente": 88 / 90, "salto": 0.0},
    "VERHOEFF": {"unica": 1.0, "adyacente": 1.0, "salto": None},
}
EXACTOS = {("A", "adyacente"), ("A", "salto"), ("C", "adyacente"), ("C", "salto"),
           ("D", "adyacente"), ("D", "salto"), ("S1", "unica"), ("S1", "adyacente"),
           ("S1", "salto"), ("LUHN", "unica"), ("LUHN", "adyacente"), ("LUHN", "salto"),
           ("VERHOEFF", "unica"), ("VERHOEFF", "adyacente")}  # fmt: skip

# ------------------------------------------------------------------ esquemas
_VD = [
    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
    [1, 2, 3, 4, 0, 6, 7, 8, 9, 5],
    [2, 3, 4, 0, 1, 7, 8, 9, 5, 6],
    [3, 4, 0, 1, 2, 8, 9, 5, 6, 7],
    [4, 0, 1, 2, 3, 9, 5, 6, 7, 8],
    [5, 9, 8, 7, 6, 0, 4, 3, 2, 1],
    [6, 5, 9, 8, 7, 1, 0, 4, 3, 2],
    [7, 6, 5, 9, 8, 2, 1, 0, 4, 3],
    [8, 7, 6, 5, 9, 3, 2, 1, 0, 4],
    [9, 8, 7, 6, 5, 4, 3, 2, 1, 0],
]
_VP = [
    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
    [1, 5, 7, 6, 2, 8, 3, 0, 9, 4],
    [5, 8, 0, 3, 7, 9, 6, 1, 4, 2],
    [8, 9, 1, 6, 0, 4, 3, 5, 2, 7],
    [9, 4, 5, 3, 1, 2, 6, 8, 7, 0],
    [4, 2, 8, 6, 5, 7, 3, 9, 0, 1],
    [2, 7, 9, 3, 8, 0, 6, 4, 1, 5],
    [7, 0, 4, 6, 9, 1, 3, 2, 5, 8],
]
_VINV = [0, 4, 3, 2, 1, 5, 6, 7, 8, 9]


def verhoeff(s: str) -> int:
    c = 0
    for i, ch in enumerate(reversed(s)):
        c = _VD[c][_VP[(i + 1) % 8][int(ch)]]
    return _VINV[c]


def luhn(s: str) -> int:
    t = 0
    for i, ch in enumerate(reversed(s)):
        d = int(ch)
        if i % 2 == 0:
            d = 2 * d
            d = d - 9 if d > 9 else d
        t += d
    return (10 - t % 10) % 10


def rb_resta_cadena(s: str) -> int:
    rb = int(s[0])
    for ch in s[1:]:
        rb -= int(ch)
        while rb < 0:
            rb += 9
    return rb


def esquemas() -> dict[str, Callable[[str], int]]:
    from scripts.simetrias.cifras import exp_k, rb_suma

    return {
        "A": lambda s: rb_suma(int(s), 10),
        "B": rb_resta_cadena,
        "C": lambda s: rb_suma(exp_k(int(s), 3, 10), 10),
        "D": lambda s: rb_suma(exp_k(int(s), 2, 10), 10),
        "S1": lambda s: sum(map(int, s)) % 10,
        "LUHN": luhn,
        "VERHOEFF": verhoeff,
    }


# ------------------------------------------------------------------ errores
def eventos(s: str):
    for i in range(L):
        for a in "0123456789":
            if a != s[i]:
                yield "unica", s[:i] + a + s[i + 1 :]
    for i in range(L - 1):
        if s[i] != s[i + 1]:
            yield "adyacente", s[:i] + s[i + 1] + s[i] + s[i + 2 :]
    for i in range(L - 2):
        if s[i] != s[i + 2]:
            yield "salto", s[:i] + s[i + 2] + s[i + 1] + s[i] + s[i + 3 :]


def preregistrar() -> None:
    from scripts.grafo import Grafo

    g = Grafo.cargar()
    if HID in g.G:
        raise SystemExit(f"{HID} ya existe: un preregistro no se sobrescribe")
    g.nodo(
        HID,
        "hipotesis",
        "H15. Operadores del proyecto como dígito de control: no superan a Luhn ni a Verhoeff "
        "(salvo RB⁻ frente a Luhn en transposiciones con salto)",
        False,
        origen="pregunta de utilidad (regla 9); teoría; scripts/p15_digitos_control.py",
        estado="preregistrada",
        prediccion={
            "tasas": PRED,
            "exactos": sorted(f"{a}:{b}" for a, b in EXACTOS),
            "tolerancia": TOL,
            "P5": "Verhoeff ≥ proyecto (3 clases); Luhn > proyecto "
            "(única, adyacente); B > Luhn solo en salto",
        },  # fmt: skip
        criterio_refutacion="alguna tasa fuera de ±0.001 (o distinta en los exactos), o P5 falsa",
        dominio="base 10, L=4, todas las cargas, errores solo en la carga, control a la derecha",
        sesion=SESION,
    )
    g.arista(HID, "pregunta:p8-novedad", "deriva_de")
    print("Problemas:", g.guardar() or "ninguno")


def ejecutar() -> None:
    from scripts.grafo import Grafo

    pred = Grafo.cargar().G.nodes[HID]["prediccion"]["tasas"]
    cargas = [f"{n:0{L}d}" for n in range(10**L)]
    filas, fallos = [], []
    tasas: dict[str, dict[str, float]] = {}
    for nombre, f in esquemas().items():
        tabla = {s: f(s) for s in cargas}
        tot = {"unica": 0, "adyacente": 0, "salto": 0}
        det = dict.fromkeys(tot, 0)
        for s in cargas:
            for clase, e in eventos(s):
                tot[clase] += 1
                det[clase] += tabla[e] != tabla[s]
        tasas[nombre] = {c: det[c] / tot[c] for c in tot}
        for c in tot:
            p, o = pred[nombre][c], tasas[nombre][c]
            if p is None:
                ok = True
            elif (nombre, c) in EXACTOS:
                ok = o == p
            else:
                ok = abs(o - p) <= TOL
            filas.append({"esquema": nombre, "clase": c, "detectados": det[c], "eventos": tot[c],
                          "tasa": round(o, 6), "predicho": p, "ok": ok})  # fmt: skip
            if not ok:
                fallos.append((nombre, c, o, p))
    proyecto = ["A", "B", "C", "D"]
    clases = ["unica", "adyacente", "salto"]
    p5 = (
        all(tasas["VERHOEFF"][c] >= tasas[x][c] for x in proyecto for c in clases)
        and all(tasas["LUHN"][c] > tasas[x][c] for x in proyecto for c in clases[:2])
        and [x for x in proyecto if tasas[x]["salto"] > tasas["LUHN"]["salto"]] == ["B"]
    )
    with (RAIZ / "datos" / "p15_digitos_control.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)
    for r in filas:
        print(r)
    print("Fallos:", fallos or "ninguno", "| P5:", p5)
    print("Resultado:", "CONFIRMADA" if not fallos and p5 else "REFUTADA")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    gr = ap.add_mutually_exclusive_group(required=True)
    gr.add_argument("--preregistrar", action="store_true")
    gr.add_argument("--ejecutar", action="store_true")
    preregistrar() if ap.parse_args().preregistrar else ejecutar()
