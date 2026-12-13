"""Figuras del informe formal `informes/2026-12-13-dft-cuadrado-vedico.typ`.

Solo lee CSV que ya existen; no calcula F ni H_n en ningún módulo (regla de dominio de H25):
- `datos/p19_h24_c1_nuevo.csv` (H24, `prereg/h24` = c0b5321, resultados en 444db95): σ(m) y el
  número de valores distintos observados en los 390 módulos del dominio de prueba.
- `datos/p19_fallo_1183_qadico.csv` (`scripts/p19_fallo_1183.py`, §15.9): número de valores
  distintos de la familia [p, p·j], j ∈ U_q, de m = q·p², en los 416 pares (q, p mod q) con
  7 ≤ q ≤ 59. Ese script solo evalúa H_q con q ≤ 59 (proposición 𝔮); no calcula F en q·p².

Salidas (con `guardar`): informes/figuras/dft_cv_h24.{svg,png} y
informes/figuras/dft_cv_familia.{svg,png}. No hay azar.

Uso: .venv/bin/python -m scripts.figuras_dft_cuadrado_vedico
"""

from __future__ import annotations

import csv
from pathlib import Path

from scripts.informes_estilo import (
    MARCADORES,
    PALETA,
    TINTA_SEC,
    ejes_es,
    figura,
    guardar,
)

RAIZ = Path(__file__).resolve().parent.parent
CSV_H24 = RAIZ / "datos" / "p19_h24_c1_nuevo.csv"
CSV_QADICO = RAIZ / "datos" / "p19_fallo_1183_qadico.csv"
M_FALLO = 1183


def leer_h24() -> list[tuple[int, int, int]]:
    """(m, σ(m), valores observados) de los 390 módulos de H24."""
    with CSV_H24.open(encoding="utf-8") as f:
        filas = [(int(r["m"]), int(r["sigma"]), int(r["valores"])) for r in csv.DictReader(f)]
    assert len(filas) == 390, len(filas)
    return filas


def leer_qadico() -> list[tuple[int, int, int, int]]:
    """(q, p, p mod q, valores distintos de la familia) de los 416 pares de la proposición 𝔮."""
    with CSV_QADICO.open(encoding="utf-8") as f:
        filas = [
            (int(r["q"]), int(r["p"]), int(r["p_mod_q"]), int(r["valores"]))
            for r in csv.DictReader(f)
        ]
    assert len(filas) == 416, len(filas)
    return filas


def figura_h24() -> None:
    """(a) valores observados frente a σ(m); (b) déficit σ(m) − valores frente a m."""
    filas = leer_h24()
    resto = [f for f in filas if f[0] != M_FALLO]
    fallo = [f for f in filas if f[0] == M_FALLO]
    assert len(fallo) == 1 and fallo[0][1:] == (1464, 1459), fallo
    assert all(s == v for _, s, v in resto)

    fig, (ax1, ax2) = figura(1.0, proporcion=0.40, columnas=2)

    # (a) dispersión con la diagonal valores = σ(m) como referencia
    lo, hi = 500, 3450
    ax1.plot([lo, hi], [lo, hi], color=TINTA_SEC, lw=0.8, ls="--", zorder=1, label="valores = σ(m)")
    ax1.scatter(
        [s for _, s, _ in resto],
        [v for _, _, v in resto],
        s=9,
        marker=MARCADORES[0],
        facecolor="none",
        edgecolor=PALETA[0],
        lw=0.7,
        zorder=2,
        label="389 módulos",
    )
    _, s_f, v_f = fallo[0]
    ax1.scatter(
        [s_f],
        [v_f],
        s=42,
        marker=MARCADORES[2],
        color=PALETA[1],
        edgecolor="black",
        lw=0.6,
        zorder=3,
        label="m = 1183",
    )
    ax1.set_xlim(lo, hi)
    ax1.set_ylim(lo, hi)
    ax1.set_xlabel("σ(m), número de clases")
    ax1.set_ylabel("valores distintos observados")
    ax1.set_title("(a)")
    ax1.legend(loc="upper left", handletextpad=0.3)
    ejes_es(ax1)

    # (b) déficit: 0 en 389 módulos, 5 en 1183
    ax2.axhline(0, color=TINTA_SEC, lw=0.8, ls="--", zorder=1)
    ax2.scatter(
        [m for m, _, _ in resto],
        [s - v for _, s, v in resto],
        s=9,
        marker=MARCADORES[0],
        facecolor="none",
        edgecolor=PALETA[0],
        lw=0.7,
        zorder=2,
    )
    ax2.scatter(
        [M_FALLO],
        [s_f - v_f],
        s=42,
        marker=MARCADORES[2],
        color=PALETA[1],
        edgecolor="black",
        lw=0.6,
        zorder=3,
    )
    ax2.annotate(
        "m = 1183 = 7·13²\n6 clases [13, 13j] valen 184\u2009548",
        (M_FALLO, s_f - v_f),
        xytext=(12, -6),
        textcoords="offset points",
        fontsize=7.5,
        va="top",
    )
    ax2.set_xlim(480, 2080)
    ax2.set_ylim(-0.8, 6.2)
    ax2.set_yticks(range(0, 7))
    ax2.set_xlabel("módulo m")
    ax2.set_ylabel("σ(m) − valores distintos")
    ax2.set_title("(b)")
    ejes_es(ax2)

    fig.tight_layout(w_pad=2.0)
    guardar(fig, "dft_cv_h24")


def figura_familia() -> None:
    """(a) q = 7: valores de la familia según p mod 7; (b) todos los q: colapso solo si p ≡ −1."""
    filas = leer_qadico()
    q7 = sorted((r, p, v) for q, p, r, v in filas if q == 7)
    assert [r for r, _, _ in q7] == [1, 2, 3, 4, 5, 6]
    assert dict((r, p) for r, p, _ in q7)[6] == 13  # el representante de p ≡ −1 es 13: m = 1183

    fig, (ax1, ax2) = figura(1.0, proporcion=0.40, columnas=2)

    # (a) barras para q = 7, con la de p ≡ −1 (p = 13, m = 1183) destacada por color y trama
    for r, _p, v in q7:
        menos1 = r == 6
        ax1.bar(
            r,
            v,
            width=0.62,
            color=PALETA[1] if menos1 else PALETA[0],
            hatch="///" if menos1 else None,
            edgecolor="black" if menos1 else "none",
            lw=0.6,
            zorder=2,
        )
    ax1.axhline(6, color=TINTA_SEC, lw=0.8, ls="--", zorder=1)
    ax1.annotate(
        "q − 1 = 6 clases",
        (6.55, 6),
        xytext=(0, 3),
        textcoords="offset points",
        ha="right",
        va="bottom",
        fontsize=7.5,
        color=TINTA_SEC,
    )
    ax1.annotate(
        "1 valor",
        (6, 1),
        xytext=(0, 3),
        textcoords="offset points",
        ha="center",
        va="bottom",
        fontsize=7.5,
    )
    ax1.set_xticks(range(1, 7), [f"{r}\n({p})" for r, p, _ in q7])
    ax1.set_xlim(0.4, 6.6)
    ax1.set_ylim(0, 7.6)
    ax1.set_xlabel("p mod 7 (entre paréntesis, el primo p)")
    ax1.set_ylabel("valores distintos de la familia")
    ax1.set_title("(a) q = 7")
    ax1.grid(axis="x", visible=False)
    ejes_es(ax1)

    # (b) todos los q: p ≢ −1 da q − 1 valores; p ≡ −1 da 1
    qs = sorted({q for q, *_ in filas})
    no = [(q, v) for q, _, r, v in filas if r != q - 1]
    si = [(q, v) for q, _, r, v in filas if r == q - 1]
    assert all(v == q - 1 for q, v in no) and all(v == 1 for _, v in si)
    ax2.plot(qs, [q - 1 for q in qs], color=TINTA_SEC, lw=0.8, ls="--", zorder=1)
    ax2.scatter(
        [q for q, _ in no],
        [v for _, v in no],
        s=16,
        marker=MARCADORES[0],
        facecolor="none",
        edgecolor=PALETA[0],
        lw=0.8,
        zorder=2,
        label=f"p ≢ −1: q − 1 valores ({len(no)} pares)",
    )
    ax2.scatter(
        [q for q, _ in si],
        [v for _, v in si],
        s=30,
        marker=MARCADORES[2],
        color=PALETA[1],
        edgecolor="black",
        lw=0.6,
        zorder=3,
        label=f"p ≡ −1: 1 valor ({len(si)} pares)",
    )
    ax2.set_xlabel("primo q")
    ax2.set_ylabel("valores distintos en la familia")
    ax2.set_title("(b) 7 ≤ q ≤ 59")
    ax2.set_ylim(-3, 76)
    ax2.legend(loc="upper left", handletextpad=0.3)
    ejes_es(ax2)

    fig.tight_layout(w_pad=2.0)
    guardar(fig, "dft_cv_familia")


def main() -> None:
    figura_h24()
    figura_familia()
    for nombre in ("dft_cv_h24", "dft_cv_familia"):
        print(f"informes/figuras/{nombre}.svg")


if __name__ == "__main__":
    main()
