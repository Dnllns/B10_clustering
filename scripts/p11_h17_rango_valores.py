"""H17 · Conjeturas C1 y C2 de la exploración espectral del cuadrado védico (P11).

Objetos sobre Z_m (índices 0..m−1):
  V0[i][j] = i·j mod m (la matriz C_m de Shi 2026);
  Vm[i][j] = g(i·j mod m), con g(0) = m y g(x) = x: el cuadrado védico de raíces digitales
             (m = b−1), reindexado con m ↦ 0.
Exploración previa: SOLO m = 9 y m = 11 (scripts/p11_exploracion_espectral.py, commit 96f9e1d).

PREDICCIONES (lectura literal; todas las variables fijadas antes de ejecutar):
  C0 (control, teorema de Shi 2026): rango(V0) = ⌊(m−1)/2⌋ + d(m) − 1, con d(m) el número de
     divisores de m. Si falla, el cálculo (no la conjetura) es sospechoso.
  C1 (conjetura): rango(Vm) = ⌊(m−1)/2⌋ + d(m).
     Dominio de confirmación: m ∈ {4, …, 60} sin 9 ni 11. Se excluye m = 3 porque se comprobó a
     mano al redactar este preregistro. Rango exacto sobre Z con FLINT (fmpz_mat.rank).
  C2 (conjetura): para p primo ≥ 5, los p−1 valores F(t) = F_{V0}(1, t), t ∈ {1..p−1}, son
     distintos dos a dos, con F(a, c) = Σ_{i,j} V0[i][j]·ω^(a·i + c·j) y ω = e^(−2πi/p).
     Dominio: p ∈ {5, 7, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47} (sin 11).
     Cálculo con mpmath a 60 dígitos: dos valores se consideran IGUALES si |F(t) − F(t′)| < 1e-40.
  C3 (consecuencia demostrada en la exploración; aquí solo control): F_{V0}(1, t) es real
     (|Im| < 1e-40) y distinto de 0 para todo t en esos p.
  Coherencia:
    - C1 y C0 difieren exactamente en 1, como en m = 9 y m = 11 (7 frente a 6);
    - C2 no contradice F(t) + F(−t) = p (demostrado), salvo si F(t) = p/2, que C2 no impone.
  Refutación:
    - C1: cualquier m del dominio con un rango distinto;
    - C2: cualquier p del dominio con dos valores iguales.
    - C0 o C3 falsos invalidan el cálculo, no refutan la conjetura.

Uso: --preregistrar (solo guarda las predicciones en el grafo) | --ejecutar (commit exp, posterior).
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

SESION = "2026-12-11"
HID = "hipotesis:h17-cuadrado-vedico-rango-valores"
MS = [m for m in range(4, 61) if m not in (9, 11)]
PS = [5, 7, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
DPS = 60
UMBRAL = 1e-40
RAIZ = Path(__file__).resolve().parent.parent


def _d(m: int) -> int:
    from sympy import divisor_count

    return int(divisor_count(m))


def pred_rango_vm(m: int) -> int:
    return (m - 1) // 2 + _d(m)


def pred_rango_v0(m: int) -> int:
    return (m - 1) // 2 + _d(m) - 1


def _rango(m: int, cero_como_m: bool) -> int:
    import flint

    vals = []
    for i in range(m):
        for j in range(m):
            x = (i * j) % m
            vals.append(m if (cero_como_m and x == 0) else x)
    return int(flint.fmpz_mat(m, m, vals).rank())


def _valores_f(p: int) -> list:
    import mpmath as mp

    mp.mp.dps = DPS
    w = [mp.exp(-2j * mp.pi * k / p) for k in range(p)]
    out = []
    for t in range(1, p):
        s = mp.mpc(0)
        for i in range(p):
            for j in range(p):
                v = (i * j) % p
                if v:
                    s += v * w[(i + t * j) % p]
        out.append(s)
    return out


def preregistrar() -> None:
    from scripts.grafo import Grafo

    g = Grafo.cargar()
    if HID in g.G:
        raise SystemExit(f"{HID} ya existe: un preregistro no se sobrescribe")
    g.nodo(
        HID,
        "hipotesis",
        "H17. Cuadrado védico Vm: rango = ⌊(m−1)/2⌋ + d(m) (C1); valores de la DFT F(t) "
        "distintos para p primo ≥ 5 (C2)",
        False,
        origen="exploración P11 (m = 9, 11); scripts/p11_h17_rango_valores.py",
        estado="preregistrada",
        prediccion={
            "C1_rango_vm": {str(m): pred_rango_vm(m) for m in MS},
            "C0_rango_v0_control": {str(m): pred_rango_v0(m) for m in MS},
            "C2_valores_distintos": {str(p): p - 1 for p in PS},
            "C3_control": "F(1,t) real y no nulo",
            "umbral_igualdad": UMBRAL,
            "dps": DPS,
        },
        criterio_refutacion="C1: algún m del dominio con rango(Vm) distinto; "
        "C2: algún p del dominio con dos F(t) iguales (|Δ| < 1e-40)",
        dominio="C1: m = 4..60 sin 9 ni 11 (m = 3 excluido por visto); C2: p primo 5..47 sin 11",
        sesion=SESION,
    )
    g.arista(HID, "pregunta:p8-novedad", "deriva_de")
    g.arista(HID, "concepto:cuadrado-vedico", "depende_de")
    g.arista(HID, "concepto:aritmetica-modular-grupos-ciclicos", "depende_de")
    print("Problemas:", g.guardar() or "ninguno")


def ejecutar() -> None:
    from scripts.grafo import Grafo

    pred = Grafo.cargar().G.nodes[HID]["prediccion"]
    filas, fallos_c1, fallos_c0 = [], [], []
    for m in MS:
        rvm, rv0 = _rango(m, True), _rango(m, False)
        ok1 = rvm == pred["C1_rango_vm"][str(m)]
        ok0 = rv0 == pred["C0_rango_v0_control"][str(m)]
        filas.append({"tipo": "C1", "n": m, "obs": rvm, "pred": pred["C1_rango_vm"][str(m)],
                      "ok": ok1, "control_v0_obs": rv0, "control_ok": ok0})  # fmt: skip
        if not ok1:
            fallos_c1.append((m, rvm))
        if not ok0:
            fallos_c0.append((m, rv0))
    fallos_c2, fallos_c3 = [], []
    for p in PS:
        vals = _valores_f(p)
        reales = all(abs(v.imag) < UMBRAL for v in vals)
        no_nulos = all(abs(v) > UMBRAL for v in vals)
        gap = min(abs(vals[a] - vals[b]) for a in range(len(vals)) for b in range(a))
        distintos = gap >= UMBRAL
        filas.append({"tipo": "C2", "n": p, "obs": f"gap_min={float(gap):.6g}", "pred": p - 1,
                      "ok": distintos, "control_v0_obs": f"real={reales},no_nulo={no_nulos}",
                      "control_ok": reales and no_nulos})  # fmt: skip
        if not distintos:
            fallos_c2.append((p, float(gap)))
        if not (reales and no_nulos):
            fallos_c3.append(p)
    with (RAIZ / "datos" / "p11_h17_rango_valores.csv").open(
        "w", newline="", encoding="utf-8"
    ) as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)
    print(f"C1: {len(MS) - len(fallos_c1)}/{len(MS)} | fallos {fallos_c1 or 'ninguno'}")
    print(f"C0 (control Shi): fallos {fallos_c0 or 'ninguno'}")
    print(f"C2: {len(PS) - len(fallos_c2)}/{len(PS)} | fallos {fallos_c2 or 'ninguno'}")
    print(f"C3 (control): fallos {fallos_c3 or 'ninguno'}")
    if fallos_c0 or fallos_c3:
        print("Resultado: CÁLCULO SOSPECHOSO (fallan los controles)")
    else:
        print("C1:", "CONFIRMADA" if not fallos_c1 else "REFUTADA",
              "| C2:", "CONFIRMADA" if not fallos_c2 else "REFUTADA")  # fmt: skip


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    gr = ap.add_mutually_exclusive_group(required=True)
    gr.add_argument("--preregistrar", action="store_true")
    gr.add_argument("--ejecutar", action="store_true")
    preregistrar() if ap.parse_args().preregistrar else ejecutar()
