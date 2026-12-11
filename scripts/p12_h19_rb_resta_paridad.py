"""H19 · Reducción por bloques con RB⁻: ley exacta según la paridad de la base.

Origen: patrón descriptivo de H18 (el mejor ajuste afín vale 1 en las bases impares 5..13 y menos de
1 en las pares 4..12) y ley exacta deducida por el verificador de P12 SOLO con b = 4..13
(informes/2026-12-11-verificacion-p12.md). Mi explicación anterior (L(Σ) = m/2) era errónea; esta
hipótesis usa la corregida (L(Σ) = m/2 − 1).

Disposición (fija): f = id, RB⁻ literal (rb_resta, rama del notebook), n0 = 0, w = h = b,
  offset = b², W = H; el bloque c = P·W + Q contiene n = c·b² + l con 0 ≤ l < b². No hay
  agrupación de segundo nivel, así que la convención W frente a row_len = w no interviene.
  Σ(c) = Σ_{l<b²} RB⁻(c·b² + l) (suma de las celdas), R(c) = RB⁻(Σ(c)) (reducción del notebook),
  T(c) = RB⁻(c), m = b − 1 y A = (m+2)·m·(m−1)/2.
  τ(0) = 2m; para c ≥ 1, τ(c) = ((2·d₀(c) − S₁(c)) mod m) + m·[c = m·b^j] (es T(c)).

PREDICCIONES (exactas, en todas las celdas c ∈ [0, W²); lectura literal):
  (i)   Σ(c) = A + τ(c).
  (ii)  b impar: R(c) = (m − 2 − T(c)) mod m, como enteros. El mejor ajuste afín
        #{c : (α·T(c) + β) ≡ R(c) mod m}/W², con α, β ∈ {0..m−1}, vale 1 y SOLO en
        (α, β) = (m−1, m−2).
  (iii) b par: R(c) = (m − 1 − T(c)) mod m si τ(c) ≥ (m−1)/2, y (m − 3 − T(c)) mod m en otro caso,
        como enteros. El mejor ajuste afín es < 1, se alcanza SOLO en (m−1, m−1) y vale exactamente
        q = #{c : τ(c) ≥ (m−1)/2}/W², que se calcula aquí antes de ejecutar (prediccion.q_par).
  Dominio de prueba: b ∈ {14, …, 25} (6 pares y 6 impares), W ∈ {b, 2b}; bases nunca usadas con RB⁻.
  Dominio teórico declarado: la disposición fija de arriba con b ≥ 5. No se afirma nada para b ≤ 4,
  n0 ≠ 0, offset ≠ b² ni w ≠ b.
  Coherencia: (ii) y (iii) se aplican a bases disjuntas, y ambas se deducen de (i) con
  RB⁻(x) ≡ 2·L(x) − x (mod m) y A ≡ 0 (mod m). La cláusula de q en (iii) está argumentada pero no
  demostrada en general: si ganase otro (α, β), la cláusula quedaría refutada.
  Refutación: cualquier celda que viole (i), (ii) o (iii); en una base impar, un ajuste ≠ 1 o un
  argmax ≠ {(m−1, m−2)}; en una base par, un ajuste ≠ q o un argmax ≠ {(m−1, m−1)}.

Uso: --preregistrar | --ejecutar. Sin aleatoriedad. Salida: datos/p12_h19_rb_resta_paridad.csv
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

from scripts.simetrias.cifras import digitos, rb_resta

SESION = "2026-12-11"
HID = "hipotesis:h19-rb-resta-paridad-base"
H18 = "hipotesis:h18-reduccion-bloques-autosemejanza"
BASES = list(range(14, 26))
RAIZ = Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "datos" / "p12_h19_rb_resta_paridad.csv"


def tau(c: int, b: int) -> int:
    m = b - 1
    if c == 0:
        return 2 * m
    ds = digitos(c, b)
    es_m_bj = ds[0] == m and not any(ds[1:])
    return (2 * ds[0] - sum(ds)) % m + m * es_m_bj


def q_par(b: int, W: int) -> float:
    m = b - 1
    return sum(1 for c in range(W * W) if tau(c, b) >= (m - 1) // 2) / (W * W)


def bloque(c: int, b: int) -> tuple[int, int]:
    """(Σ(c), R(c)) con RB⁻ literal sobre las b² celdas del bloque c."""
    s = sum(rb_resta(c * b * b + x, b) for x in range(b * b))
    return s, rb_resta(s, b)


def comprobar(b: int, W: int) -> dict[str, object]:
    from scripts.simetrias.matrices import reducir, supermatriz

    m, A = b - 1, (b + 1) * (b - 1) * (b - 2) // 2
    # El atajo coincide con el motor (supermatriz + reducir) en los 3 primeros bloques.
    S = supermatriz(lambda n: n, lambda n: rb_resta(n, b), 0, b, b, W, W, b * b)
    for q in range(3):
        assert reducir(S[0, q], lambda x: rb_resta(x, b)) == bloque(q, b)[1]
    viol_i = viol_ley = 0
    T, R = [], []
    for c in range(W * W):
        s, r = bloque(c, b)
        t, ta = rb_resta(c, b), tau(c, b)
        viol_i += s != A + ta
        if b % 2:
            pred = (m - 2 - t) % m
        else:
            pred = (m - 1 - t) % m if ta >= (m - 1) // 2 else (m - 3 - t) % m
        viol_ley += r != pred
        T.append(t)
        R.append(r)
    ajustes = {
        (a, be): sum((a * t + be) % m == r % m for t, r in zip(T, R, strict=True)) / (W * W)
        for a in range(m)
        for be in range(m)
    }
    mejor = max(ajustes.values())
    argmax = sorted(k for k, v in ajustes.items() if v == mejor)
    return {"b": b, "W": W, "viol_i": viol_i, "viol_ley": viol_ley, "mejor_ajuste": mejor,
            "argmax": argmax}  # fmt: skip


def preregistrar() -> None:
    from scripts.grafo import Grafo

    g = Grafo.cargar()
    if HID in g.G:
        raise SystemExit(f"{HID} ya existe: un preregistro no se sobrescribe")
    pred = {
        "viol_i": 0,
        "viol_ley": 0,
        "impar": "ajuste 1.0 solo en (m−1, m−2)",
        "par": "ajuste = q_par solo en (m−1, m−1)",
        "q_par": {f"{b},{W}": q_par(b, W) for b in BASES if b % 2 == 0 for W in (b, 2 * b)},
    }
    g.nodo(
        HID,
        "hipotesis",
        "H19. Reducción por bloques con RB⁻: Σ(c) = A + τ(c); en bases impares R = (m−2−T) mod m "
        "(ajuste afín exacto) y en pares ley a trozos según τ ≥ (m−1)/2",
        False,
        origen="patrón descriptivo de H18 + ley deducida por el verificador con b = 4..13; "
        "scripts/p12_h19_rb_resta_paridad.py",
        estado="preregistrada",
        prediccion=pred,
        criterio_refutacion="alguna celda viola (i)–(iii); impar: ajuste ≠ 1 o argmax ≠ "
        "{(m−1, m−2)}; par: ajuste ≠ q_par o argmax ≠ {(m−1, m−1)}",
        dominio="b ∈ {14..25}, W ∈ {b, 2b}; f = id, RB⁻, n0 = 0, w = h = b, offset = b² "
        "(teórico: b ≥ 5)",
        sesion=SESION,
    )
    g.arista(HID, H18, "deriva_de")
    print("Problemas:", g.guardar() or "ninguno")


def ejecutar() -> None:
    from scripts.grafo import Grafo

    q = Grafo.cargar().G.nodes[HID]["prediccion"]["q_par"]
    filas = []
    for b in BASES:
        m = b - 1
        for W in (b, 2 * b):
            f = comprobar(b, W)
            if b % 2:
                f["pred_ajuste"], f["pred_argmax"] = 1.0, [(m - 1, m - 2)]
            else:
                f["pred_ajuste"], f["pred_argmax"] = q[f"{b},{W}"], [(m - 1, m - 1)]
            f["cumple"] = (
                f["viol_i"] == 0
                and f["viol_ley"] == 0
                and f["mejor_ajuste"] == f["pred_ajuste"]
                and f["argmax"] == f["pred_argmax"]
            )
            filas.append(f)
            print(f, flush=True)
    with SALIDA.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)
    n = sum(1 for f in filas if f["cumple"])
    print(f"Cumplen: {n}/{len(filas)}")
    print("Resultado:", "CONFIRMADA" if n == len(filas) else "REFUTADA")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    gr = ap.add_mutually_exclusive_group(required=True)
    gr.add_argument("--preregistrar", action="store_true")
    gr.add_argument("--ejecutar", action="store_true")
    preregistrar() if ap.parse_args().preregistrar else ejecutar()
