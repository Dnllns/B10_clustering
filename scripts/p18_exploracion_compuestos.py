"""P18 · EXPLORACIÓN (no confirmatoria): valores de la DFT del cuadrado védico con m compuesto.

Pregunta: C2′ (P11) dice que, si m = p es primo ≥ 7, los valores de F son distintos salvo las
simetrías conocidas de P11 (i): F(u·a, u⁻¹·c) = F(a, c), F(a, c) = F(c, a) y F real. ¿Qué pasa con
m compuesto? ¿Qué coincidencias hay, cuáles explican las simetrías y cuáles no?

DOMINIO DE EXPLORACIÓN (fijado y comprobado): m = 2..60. Los m > 60 quedan reservados para la
confirmación (H23) y este script NO los toca. Antes del proyecto se habían usado, para valores de
F, m = 9 y 11 (exploración de P11) y primos 5..113 (H17-C2, H20).

Qué se calcula (todo exacto en Z[ζ_m], scripts/p18_nucleo.py):
  1. El número de órbitas de las simetrías conocidas, G, frente al número de valores distintos.
  2. Si F es constante en las clases (g, t) (g = mcd(a, c, m), t = (a/g)(c/g) mod m/g), en los m²
     pares, y si la fórmula cerrada T1 coincide con la suma directa en cada clase.
  3. Las coincidencias entre clases (g, t) distintas, los ceros y si el valor es racional.

Hallazgos de la exploración (se describen en el informe y en §14 de las definiciones formales):
  - F solo depende de (g, t): hay σ(m) clases, una partición más gruesa que las órbitas de G.
  - Son genéricos (σ(m) valores distintos) los m primos ≥ 7, 3, 2p con p ≥ 5, 35 y 49.
  - Las coincidencias restantes se heredan de los módulos pequeños 3, 4 y 5 (regla 3p, regla 5q).

Salidas: datos/p18_exploracion_compuestos_resumen.csv y
         datos/p18_exploracion_compuestos_coincidencias.csv.
Uso: .venv/bin/python -m scripts.p18_exploracion_compuestos
Sin aleatoriedad (constancia exhaustiva en los m² pares).
"""

from __future__ import annotations

import csv
from pathlib import Path

from sympy import factorint

from scripts.p18_nucleo import (
    clases,
    coincidencias,
    constancia,
    es_cero,
    es_racional,
    formula_coincide,
    numerico,
    orbitas_g,
    sigma,
    valores_por_clase,
)

MS = list(range(2, 61))
RAIZ = Path(__file__).resolve().parent.parent
RESUMEN = RAIZ / "datos" / "p18_exploracion_compuestos_resumen.csv"
COINC = RAIZ / "datos" / "p18_exploracion_compuestos_coincidencias.csv"


def fmt_clases(cls: list[tuple[int, int]]) -> str:
    return " ".join(f"({g},{t})" for g, t in cls)


def main() -> None:
    assert max(MS) <= 60, "los m > 60 están reservados para la confirmación"
    filas, filas_c = [], []
    for m in MS:
        vals = valores_por_clase(m)
        co = coincidencias(vals)
        ceros = sorted(cl for cl, e in vals.items() if es_cero(e))
        extra_no_cero = sum(len(cls) - 1 for e, cls in co if not es_cero(e))
        nval = len({e for e in vals.values()})
        fila = {
            "m": m,
            "factorizacion": "·".join(
                f"{p}^{k}" if k > 1 else str(p) for p, k in factorint(m).items()
            ),
            "sigma": sigma(m),
            "clases_gt": len(clases(m)),
            "orbitas_G": orbitas_g(m),
            "valores_distintos": nval,
            "generico": nval == sigma(m),
            "ceros": len(ceros),
            "clases_cero": fmt_clases(ceros),
            "coincidencias_no_cero": extra_no_cero,
            "formula_discrepancias": formula_coincide(m, vals),
            "constancia_discrepancias": constancia(m, vals, None),
        }
        filas.append(fila)
        print(fila, flush=True)
        for k, (e, cls) in enumerate(sorted(co, key=lambda x: x[1])):
            filas_c.append(
                {
                    "m": m,
                    "grupo": k,
                    "clases": fmt_clases(sorted(cls)),
                    "valor": round(numerico(m, e), 6),
                    "racional": es_racional(e),
                    "cero": es_cero(e),
                }
            )
    for ruta, datos in ((RESUMEN, filas), (COINC, filas_c)):
        with ruta.open("w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(datos[0]))
            w.writeheader()
            w.writerows(datos)
    gen = [f["m"] for f in filas if f["generico"]]
    print("Genéricos:", gen)
    print(
        "Fórmula y constancia sin discrepancias:",
        all(f["formula_discrepancias"] == 0 == f["constancia_discrepancias"] for f in filas),
    )


if __name__ == "__main__":
    main()
