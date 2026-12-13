"""P20, figura 1: el cuadrado de colores ζ_9^{ij} y el cubo C₃(9) = ζ_9^{ijk} (exploración).

Color = fase (ijk mod 9)/9 en la rueda OKLCH de `p20_nucleo` (L = 0,75; C = 0,12; sin recorte).
Salidas: informes/figuras/p20_cuadrado_cubo.{svg,png} y p20_cortes_cubo.{svg,png}.
El corte k del cubo es ζ^{(k·i)·j}: el cuadrado con la fila i sustituida por la fila k·i mod 9.

Uso: .venv/bin/python -m scripts.p20_fig_cuadrado_cubo
"""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np

from scripts.informes_estilo import TINTA, figura, guardar
from scripts.p20_dibujo import mostrar_cuadrado, rueda_leyenda
from scripts.p20_nucleo import exponentes, imagen, tonos_modulo, versiones

M = 9


def fig_cuadrado_cubo() -> None:
    fig, ax = figura(1.0, 0.42, 1, 3, gridspec_kw={"width_ratios": [1, 1.25, 0.8]})
    mostrar_cuadrado(ax[0], imagen(exponentes(M, 2), M))
    ax[0].set_title("(a) cuadrado ζ₉$^{ij}$")
    # (b) cubo en vóxeles «explotados» (rejilla 17³: los vóxeles ocupan los índices pares)
    fig.delaxes(ax[1])
    a3 = fig.add_subplot(1, 3, 2, projection="3d")
    cubo = exponentes(M, 3)
    n = 2 * M - 1
    lleno = np.zeros((n, n, n), dtype=bool)
    col = np.zeros((n, n, n, 4))
    tab = tonos_modulo(M)
    for i in range(M):
        for j in range(M):
            for k in range(M):
                lleno[2 * i, 2 * j, 2 * k] = True
                col[2 * i, 2 * j, 2 * k] = (*tab[cubo[i, j, k]], 1.0)
    a3.voxels(lleno, facecolors=col, edgecolor="#00000022", linewidth=0.2)
    marcas = [2 * v + 0.5 for v in range(0, M, 2)]
    etq = [str(v) for v in range(0, M, 2)]
    a3.set_xticks(marcas)
    a3.set_xticklabels(etq, fontsize=7)
    a3.set_yticks(marcas)
    a3.set_yticklabels(etq, fontsize=7)
    a3.set_zticks(marcas)  # pyright: ignore[reportCallIssue]
    a3.set_zticklabels(etq, fontsize=7)  # pyright: ignore[reportCallIssue]
    a3.set(xlabel="i", ylabel="j", zlabel="k")
    a3.view_init(elev=22, azim=-58)
    a3.set_title("(b) cubo ζ₉$^{ijk}$, vóxeles separados", loc="center")
    ax[2].axis("off")
    rueda_leyenda(
        fig,
        (0.80, 0.16, 0.19, 0.5),
        m=M,
        etiqueta="v/9\nζ₉$^{v}$",
        titulo="(c) leyenda: tono = fase",
    )
    guardar(fig, "p20_cuadrado_cubo")


def fig_cortes() -> None:
    fig, ax = figura(1.0, 0.72, 3, 4, gridspec_kw={"width_ratios": [1, 1, 1, 0.9], "hspace": 0.3})
    for k in range(M):
        a = ax[k // 3, k % 3]
        mostrar_cuadrado(a, imagen(exponentes(M, 3)[:, :, k], M), etiquetas=("i", "j"))
        a.tick_params(labelsize=6)
        a.set_xlabel("j" if k >= 6 else "", labelpad=1)
        if k < 6:
            a.tick_params(labelbottom=False)
        a.set_ylabel("i" if k % 3 == 0 else "", labelpad=1)
        d = np.gcd(k, M) if k else M
        a.set_title(
            f"k = {k}"
            + (
                " (cuadrado)"
                if k == 1
                else " (1 tono)"
                if k == 0
                else f" ({M // d} tonos)"
                if d > 1
                else ""
            ),
            fontsize=7.5,
        )
    for r in range(3):
        ax[r, 3].axis("off")
    rueda_leyenda(fig, (0.80, 0.52, 0.19, 0.38), m=M, etiqueta="v/9", titulo="leyenda: tono = fase")
    fig.text(
        0.895,
        0.36,
        "corte k:\nfila i del corte =\nfila (k·i mod 9)\ndel cuadrado\n"
        "(k = 0: todo tono 0;\nk = 3, 6: 3 tonos;\nk = 8: cuadrado\ninvertido en i)",
        ha="center",
        va="top",
        fontsize=7.5,
        color=TINTA,
    )
    guardar(fig, "p20_cortes_cubo")


if __name__ == "__main__":
    print(versiones())
    plt.rcParams["figure.dpi"] = 100
    fig_cuadrado_cubo()
    fig_cortes()
    print("hecho")
