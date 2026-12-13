"""P20, figura 2: la fusión de los cuadrados de 7 y de 9 en el de 63 por el TCR (exploración).

C₂(63)[x, y] = ζ_63^{xy}. Con x ↔ (a, b) = (x mod 7, x mod 9) e y ↔ (c, d):
    ζ_63^{xy} = ζ_7^{u·ac} · ζ_9^{v·bd},  u = 9⁻¹ mod 7 = 4,  v = 7⁻¹ mod 9 = 4.
Es un producto de Kronecker «torcido» (u y v reescalan los índices: son permutaciones de la rueda).
Cada bloque 9×9 (a, c) es el cuadrado de 9 (con b reescalado) multiplicado por la fase ζ_7^{u·ac}.
Multiplicar números de módulo 1 = sumar sus ángulos (panel f).

Salida: informes/figuras/p20_fusion_tcr.{svg,png}. La igualdad (error ≤ 1e−12, en 2D y 3D) se
comprueba también en `scripts/test_p20_figuras.py`.

Uso: .venv/bin/python -m scripts.p20_fig_fusion_tcr
"""

from __future__ import annotations

import numpy as np
from matplotlib.patches import Rectangle

from scripts.informes_estilo import TINTA, figura, guardar
from scripts.p20_dibujo import mostrar_cuadrado, rueda_leyenda
from scripts.p20_nucleo import (
    expo_de_complejo,
    exponentes,
    imagen,
    kron_torcido,
    permutacion_tcr,
    reordenar,
    rueda_tonos,
    versiones,
    zeta,
)

M1, M2 = 7, 9
M = M1 * M2
A, C_, B, D = 1, 2, 2, 5  # bloque y celda del ejemplo del panel (f)


def resaltar_bloque(ax, a: int, c: int) -> None:
    ax.add_patch(
        Rectangle((c * M2 - 0.5, a * M2 - 0.5), M2, M2, fill=False, ec=TINTA, lw=1.6, clip_on=False)
    )


def main() -> None:
    perm = permutacion_tcr(M1, M2)
    z63 = zeta(exponentes(M, 2), M)
    z_tcr = reordenar(z63, perm)
    kron = kron_torcido(M1, M2, 2)
    error = float(np.abs(z_tcr - kron).max())
    print(f"error máx. |C63 (orden TCR) − kron torcido| = {error:.3e}")
    mantisa, exp10 = f"{error:.1e}".replace(".", ",").split("e-")
    exp10 = str(int(exp10)).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹"))
    u, v = pow(M2, -1, M1), pow(M1, -1, M2)

    fig, ax = figura(1.0, 0.66, 2, 4, gridspec_kw={"hspace": 0.7, "wspace": 0.5})
    mostrar_cuadrado(ax[0, 0], imagen(exponentes(M1, 2), M1), etiquetas=("a", "c"))
    ax[0, 0].set_title("(a) ζ₇$^{ac}$")
    mostrar_cuadrado(ax[0, 1], imagen(exponentes(M2, 2), M2), etiquetas=("b", "d"))
    ax[0, 1].set_title("(b) ζ₉$^{bd}$")
    mostrar_cuadrado(ax[0, 2], imagen(exponentes(M, 2), M), etiquetas=("x", "y"), cada=18)
    ax[0, 2].set_title("(c) ζ₆₃$^{xy}$")
    mostrar_cuadrado(
        ax[1, 0],
        imagen(expo_de_complejo(z_tcr, M), M),
        marcas=M2,
        etiquetas=("x ↔ (a, b)", "y ↔ (c, d)"),
        cada=18,
    )
    ax[1, 0].set_title("(d) (c) en\norden TCR")
    resaltar_bloque(ax[1, 0], A, C_)
    mostrar_cuadrado(
        ax[1, 1],
        imagen(expo_de_complejo(kron, M), M),
        marcas=M2,
        etiquetas=("(a, b)", "(c, d)"),
        cada=18,
    )
    ax[1, 1].set_title("(e) Kronecker\ntorcido")
    resaltar_bloque(ax[1, 1], A, C_)
    ax[1, 1].text(
        0.5,
        -0.6,
        f"error máx. (d) − (e) = {mantisa}·10⁻{exp10}",
        transform=ax[1, 1].transAxes,
        ha="center",
        fontsize=7,
        color=TINTA,
    )
    # (g) bloque (a, c) de (d), y (h) el cuadrado de 9 (reescalado) con los mismos tonos de 63
    bloque = z_tcr[A * M2 : (A + 1) * M2, C_ * M2 : (C_ + 1) * M2]
    mostrar_cuadrado(ax[1, 2], imagen(expo_de_complejo(bloque, M), M), etiquetas=("b", "d"))
    ax[1, 2].set_title(f"(g) bloque ({A}, {C_})\nde (d)")
    e9 = (M1 * ((v * exponentes(M2, 2)) % M2)) % M  # ζ_9^{v·bd} = ζ_63^{7·(v·bd mod 9)}
    mostrar_cuadrado(ax[1, 3], imagen(e9, M), etiquetas=("b", "d"))
    ax[1, 3].set_title("(h) ζ₉$^{4bd}$\nsin la fase")
    for a_ in (ax[1, 2], ax[1, 3]):
        a_.add_patch(Rectangle((D - 0.5, B - 0.5), 1, 1, fill=False, ec=TINTA, lw=1.6))

    # (f) multiplicar colores = sumar ángulos, con el bloque (a, c) y la celda (b, d) elegidos
    ax[0, 3].remove()
    pos = ax[0, 2].get_position()
    pos3 = ax[0, 3].get_position()
    w = rueda_leyenda(
        fig,
        (pos3.x0 + 0.005, pos3.y0 + 0.01, pos3.width * 0.85, pos.height * 0.75),
        etiqueta="",
        titulo="(f) ζ₆₃³⁷ = ζ₇¹·ζ₉⁴",
        tam=7,
    )
    f1 = (u * A * C_) % M1 / M1
    f2 = (v * B * D) % M2 / M2
    ft = (f1 + f2) % 1
    e_celda = int(expo_de_complejo(np.asarray(z_tcr[A * M2 + B, C_ * M2 + D]), M))
    assert e_celda == round(ft * M), (e_celda, ft)
    for fase, txt, ls in (
        (f1, f"ζ₇$^{{{(u * A * C_) % M1}}}$ (fase)", "-"),
        (f2, f"ζ₉$^{{{(v * B * D) % M2}}}$ (h)", "-"),
        (ft, f"ζ₆₃$^{{{round(ft * M)}}}$ (g)", "--"),
    ):
        ang = 2 * np.pi * fase
        col = rueda_tonos(np.array([fase]))[0]
        w.plot([ang], [1.1], "o", ms=9, mfc=col, mec=TINTA, mew=1.0, clip_on=False)
        w.annotate(
            "",
            (ang, 1.0),
            (0, 0),
            arrowprops={"arrowstyle": "-|>", "color": TINTA, "lw": 1.0, "ls": ls},
        )
        w.text(ang, 1.62, txt, ha="center", va="center", fontsize=7, color=TINTA)
    guardar(fig, "p20_fusion_tcr")
    print(f"fases del ejemplo: {f1:.6f} + {f2:.6f} = {ft:.6f} (mod 1) = {round(ft * M)}/63")


if __name__ == "__main__":
    print(versiones())
    main()
