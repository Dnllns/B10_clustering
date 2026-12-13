"""Utilidades de dibujo de P20: cuadrados de colores y leyenda en forma de rueda."""

from __future__ import annotations

from typing import Any

import numpy as np
from matplotlib.axes import Axes
from matplotlib.colors import ListedColormap
from matplotlib.figure import Figure

from scripts.informes_estilo import TINTA, TINTA_SEC
from scripts.p20_nucleo import Reales, rueda_tonos


def mostrar_cuadrado(
    ax: Axes,
    img: Reales,
    marcas: int | None = None,
    etiquetas: tuple[str, str] = ("i (fila)", "j (columna)"),
    cada: int | None = None,
) -> None:
    """Dibuja una matriz de colores (n, n, 3) con ejes enteros; `cada` = paso de las marcas."""
    n = img.shape[0]
    ax.imshow(img, interpolation="nearest", origin="upper", extent=(-0.5, n - 0.5, n - 0.5, -0.5))
    ax.grid(False)
    paso = cada or (1 if n <= 12 else 9 if n % 9 == 0 else 7)
    ax.set_xticks(range(0, n, paso))
    ax.set_yticks(range(0, n, paso))
    ax.set_xlabel(etiquetas[1])
    ax.set_ylabel(etiquetas[0])
    for lado in ("top", "right", "left", "bottom"):
        ax.spines[lado].set_visible(True)
        ax.spines[lado].set_color(TINTA_SEC)
    if marcas:
        for k in range(marcas, n, marcas):
            ax.axhline(k - 0.5, color="white", lw=0.7)
            ax.axvline(k - 0.5, color="white", lw=0.7)


def rueda_leyenda(
    fig: Figure,
    caja: tuple[float, float, float, float],
    m: int | None = None,
    etiqueta: str = "fase = ángulo",
    tam: float = 7.5,
    titulo: str = "",
) -> Any:
    """Leyenda en forma de rueda en la caja (x, y, ancho, alto) de la figura, en coords. de figura.

    Es el mapa cíclico: ángulo = fase 2πv/m, con el tono 0 a la derecha (eje real) y el sentido
    contrario al de las agujas del reloj (el del plano complejo). Si se da `m`, marca los m tonos
    discretos con su número v (ζ_m^v).
    """
    ax = fig.add_axes(caja, projection="polar")
    n = 360
    th = (np.arange(n) + 0.5) / n * 2 * np.pi
    bordes = np.linspace(0, 2 * np.pi, n + 1)
    ax.pcolormesh(
        bordes,
        [0.55, 1.0],
        np.arange(n)[None, :],
        cmap=ListedColormap(rueda_tonos(th / (2 * np.pi))),
        rasterized=True,
    )
    ax.set_ylim(0, 1.0)
    ax.set_yticks([])
    ax.grid(False)
    ax.spines["polar"].set_visible(False)
    if m is not None:
        for v in range(m):
            ang = 2 * np.pi * v / m
            if m <= 20:
                ax.plot([ang], [1.0], marker="o", ms=1.8, color=TINTA, clip_on=False)
            if m <= 12 or v % max(m // 8, 1) == 0:
                ax.text(ang, 1.2, str(v), ha="center", va="center", fontsize=tam, color=TINTA)
        ax.set_xticks([])
    else:
        ax.set_xticks(np.deg2rad([0, 90, 180, 270]))
        ax.set_xticklabels(["0", "1/4", "1/2", "3/4"], fontsize=tam, color=TINTA)
    if titulo:
        ax.set_title(titulo, pad=26, loc="left")
    ax.text(0, 0, etiqueta, ha="center", va="center", fontsize=tam, color=TINTA)
    return ax
