"""Estilo común de las figuras de los informes (matplotlib).

Todas las figuras de `informes/figuras/` se generan con un script de `scripts/` que llama a
`aplicar_estilo()` y guarda con `guardar()`. Así los informes tienen un aspecto uniforme y cada
figura se puede regenerar. Las reglas de uso están en la skill `informes-calidad`.

Paleta categórica: la de referencia de la skill dataviz, con su orden fijo. La métrica es ΔE en
OKLab ×100 entre series **vecinas**, con la simulación de Machado 2009 (severidad 1) sobre el sRGB
linealizado; la calcula `delta_e_vecinos()` y la comprueba `test_informes.py`:
- visión normal 20,5; protanopía 11,8; deuteranopía 12,6;
- tritanopía 5,6: no se distingue por color y depende de la doble codificación.
Con todos los pares (no solo vecinos) el mínimo baja (normal 9,4; protan 3,7): por eso, como
máximo 3 series en una dispersión. Los tonos 2 a 5 tienen contraste < 3:1 con el blanco, y el
naranja y el aguamarina tienen la misma L, así que cada serie lleva también una
segunda codificación y se rotula directamente: el ciclo por defecto da a cada línea su tipo de
trazo (LINEAS), y en los gráficos de puntos se pasa `marker=MARCADORES[i]`. Así la figura se lee
también impresa en escala de grises. El mensaje de la figura va en el pie del informe, no en un
título dentro de la figura.

Secuencial: una sola rampa azul, de claro a oscuro. Divergente: azul, gris neutro y rojo, con la
misma luminosidad OKLCH en los dos brazos (el rojo se ha derivado del azul con colour-science).
Números a la española: coma decimal y espacio fino para los miles (`formato_es`).
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import matplotlib as mpl
import matplotlib.pyplot as plt
from cycler import cycler
from matplotlib.axes import Axes
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.figure import Figure
from matplotlib.ticker import FuncFormatter, ScalarFormatter

RAIZ = Path(__file__).resolve().parent.parent
DIR_FIGURAS = RAIZ / "informes" / "figuras"

PALETA = (
    "#257de0",  # azul
    "#f47230",  # naranja
    "#00b894",  # aguamarina
    "#f2a600",  # amarillo
    "#ee7fac",  # magenta
    "#008a17",  # verde
    "#6a4ce2",  # violeta
    "#ec4647",  # rojo
)
MARCADORES = ("o", "s", "^", "D", "v", "P", "X", "*")
LINEAS = ("-", "--", "-.", ":", (0, (5, 1)), (0, (3, 1, 1, 1, 1, 1)), (0, (1, 3)), (0, (8, 3)))
TINTA = "#191919"
TINTA_SEC = "#666666"
REJILLA = "#e6e6e6"
SECUENCIAL = (
    "#cce3fd",
    "#9dc8f7",
    "#6aabf1",
    "#338ced",
    "#2370cd",
    "#1757ac",
    "#0e3d7e",
)
DIVERGENTE = ("#1757ac", "#338ced", "#84b9f3", "#efefef", "#ee9b94", "#de5955", "#9d2b2c")

CMAP_SECUENCIAL = LinearSegmentedColormap.from_list("b10_secuencial", SECUENCIAL)
CMAP_DIVERGENTE = LinearSegmentedColormap.from_list("b10_divergente", DIVERGENTE)

ANCHO_TEXTO_CM = 16.0  # A4 con márgenes de 2,5 cm (plantilla informes/plantilla/b10.typ)
ESPACIO_FINO = "\u2009"  # espacio fino (miles)
MENOS = "\u2212"  # signo menos tipográfico
SUPERINDICES = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def delta_e_vecinos(simulacion: str | None = None) -> float:
    """Mínimo ΔE (OKLab ×100) entre colores vecinos de PALETA.

    `simulacion` es None (visión normal) o «Protanomaly», «Deuteranomaly» o «Tritanomaly»
    (Machado 2009, severidad 1, aplicada al sRGB linealizado).
    """
    import warnings

    import colour
    import numpy as np

    rgb = np.array([colour.notation.HEX_to_RGB(h) for h in PALETA])
    lineal = colour.models.eotf_sRGB(rgb)
    if simulacion is not None:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            cvd = colour.blindness.matrix_cvd_Machado2009(simulacion, 1.0)
        lineal = np.clip(lineal @ cvd.T, 0, 1)
    xyz = lineal @ colour.RGB_COLOURSPACES["sRGB"].matrix_RGB_to_XYZ.T
    lab = colour.XYZ_to_Oklab(xyz) * 100
    return float(np.linalg.norm(np.diff(lab, axis=0), axis=1).min())


def aplicar_estilo() -> None:
    """Fija los rcParams: tipografía, tamaños, ejes discretos, paleta y SVG estable."""
    mpl.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "mathtext.fontset": "dejavusans",
            "font.size": 9,
            "axes.titlesize": 9.5,
            "axes.labelsize": 9,
            "xtick.labelsize": 8,
            "ytick.labelsize": 8,
            "legend.fontsize": 8,
            "legend.frameon": False,
            "axes.edgecolor": TINTA_SEC,
            "axes.labelcolor": TINTA,
            "axes.titlecolor": TINTA,
            "axes.titleweight": "bold",  # solo para rotular paneles: (a), (b)…
            "axes.titlelocation": "left",
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.linewidth": 0.6,
            "axes.grid": True,
            "axes.axisbelow": True,
            "axes.unicode_minus": True,
            "grid.color": REJILLA,
            "grid.linewidth": 0.5,
            "xtick.color": TINTA_SEC,
            "ytick.color": TINTA_SEC,
            "xtick.major.width": 0.6,
            "ytick.major.width": 0.6,
            "lines.linewidth": 1.6,
            "lines.markersize": 4.5,
            "patch.linewidth": 0,
            "image.cmap": "b10_secuencial",
            "axes.prop_cycle": cycler(color=PALETA) + cycler(linestyle=LINEAS),
            "figure.facecolor": "white",
            "savefig.facecolor": "white",
            "savefig.bbox": "tight",
            "savefig.pad_inches": 0.03,
            "svg.fonttype": "path",
            "svg.hashsalt": "b10",
        }
    )
    for cmap in (CMAP_SECUENCIAL, CMAP_DIVERGENTE):
        if cmap.name not in mpl.colormaps:
            mpl.colormaps.register(cmap)


def figura(
    ancho: float = 1.0, proporcion: float = 0.62, filas: int = 1, columnas: int = 1, **kw: object
) -> tuple[Figure, Any]:
    """Crea una figura de `ancho` × el ancho del texto (16 cm) y alto = ancho × `proporcion`.

    Usa ancho 1.0 para una figura a toda la página y 0.5 para dos figuras lado a lado. Así el
    texto de la figura sale a 8–9 pt en el PDF, igual que el pie.
    """
    aplicar_estilo()
    w = ANCHO_TEXTO_CM * ancho / 2.54
    fig, ax = plt.subplots(filas, columnas, figsize=(w, w * proporcion), **kw)  # type: ignore[arg-type]
    return fig, ax


def formato_es(x: float, _pos: object = None, decimales: int | None = None) -> str:
    """Número a la española: 1 234,5 (espacio fino para los miles), 0,25 y −3 (signo menos)."""
    a = abs(float(x))
    if decimales is None and (0 < a < 1e-4 or a >= 1e15):  # notación científica: m·10^k
        m, k = f"{a:.3g}".split("e") if "e" in f"{a:.3g}" else (f"{a:.3g}", "0")
        exp = str(int(k)).translate(SUPERINDICES)
        return (MENOS if x < 0 else "") + f"{m.replace('.', ',')}·10{exp}"
    if decimales is None:
        frac = f"{a:.6f}".rstrip("0").split(".")[1]  # hasta 6 decimales, sin ceros finales
        decimales = len(frac)
    s = f"{a:,.{decimales}f}".replace(",", ESPACIO_FINO).replace(".", ",")
    entero = s.split(",")[0].replace(ESPACIO_FINO, "")
    if len(entero) == 4:  # 1234 se escribe sin separar (RAE: solo a partir de 5 cifras)
        s = s.replace(ESPACIO_FINO, "", 1)
    return (MENOS if x < 0 and s.strip("0,") else "") + s


def ejes_es(ax: Axes, x: bool = True, y: bool = True) -> None:
    """Pone formato español en los ejes lineales (los logarítmicos conservan 10^k)."""
    for eje, activo in ((ax.xaxis, x), (ax.yaxis, y)):
        if activo and isinstance(eje.get_major_formatter(), ScalarFormatter):
            eje.set_major_formatter(FuncFormatter(formato_es))


def etiqueta_final(ax: Axes, x: float, y: float, texto: str, color: str) -> None:
    """Rotula una serie al final de su línea (etiqueta directa, en tinta y con marca de color)."""
    ax.annotate(
        texto,
        (x, y),
        xytext=(4, 0),
        textcoords="offset points",
        va="center",
        fontsize=8,
        color=TINTA,
        bbox={"boxstyle": "round,pad=0.15", "fc": "white", "ec": color, "lw": 0.8},
    )


def guardar(fig: Figure, nombre: str, directorio: Path | None = None) -> list[Path]:
    """Guarda `nombre`.svg (vectorial, el que usa el PDF) y `nombre`.png (200 ppp, el del Markdown).

    El SVG no lleva fecha y usa una sal fija, así que dos ejecuciones dan el mismo archivo.
    """
    d = directorio or DIR_FIGURAS
    d.mkdir(parents=True, exist_ok=True)
    rutas = [d / f"{nombre}.svg", d / f"{nombre}.png"]
    fig.savefig(rutas[0], metadata={"Date": None, "Creator": None})
    fig.savefig(rutas[1], dpi=200, metadata={"Software": None})
    plt.close(fig)
    return rutas
