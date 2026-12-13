"""P20, figura 3: las «sombras» de C₂(63) al quedarse con un factor (exploración).

Con 63 = 7·9, el tono (xy mod 63)/63 pierde información al reducir:
- mod 9 (la raíz digital, RB): ζ_9^{xy mod 9}, solo 9 tonos; periódica de periodo 9 en x e y;
- mod 7: ζ_7^{xy mod 7}, solo 7 tonos; periódica de periodo 7.
Arriba, en orden natural (las sombras son mosaicos); abajo, en orden TCR (las sombras son los
factores del Kronecker: ζ_9^{bd} constante por bloques de 9×9 en y ζ_7^{ac} constante dentro de
cada bloque). El factor real del producto es la sombra con la rueda girada (×u, ×v): panel (c).

Salida: informes/figuras/p20_sombras.{svg,png}.

Uso: .venv/bin/python -m scripts.p20_fig_sombras
"""

from __future__ import annotations

import numpy as np

from scripts.informes_estilo import figura, guardar
from scripts.p20_dibujo import mostrar_cuadrado, rueda_leyenda
from scripts.p20_nucleo import (
    exponentes,
    imagen,
    permutacion_tcr,
    sombras,
    versiones,
)

M1, M2 = 7, 9
M = M1 * M2


def main() -> None:
    perm = permutacion_tcr(M1, M2)
    e63 = exponentes(M, 2)
    s9, s7 = sombras(M1, M2)  # exponentes mod 9 y mod 7 de xy
    print(
        f"tonos distintos: C63 = {len(np.unique(e63))}, sombra mod 9 = {len(np.unique(s9))}, "
        f"sombra mod 7 = {len(np.unique(s7))}"
    )
    por_orden = lambda t: t[np.ix_(perm, perm)]  # noqa: E731
    fig, ax = figura(
        1.0, 0.62, 2, 4, gridspec_kw={"width_ratios": [1, 1, 1, 0.8], "hspace": 0.55, "wspace": 0.3}
    )
    datos = (
        ("ζ₆₃$^{xy}$\n ", e63, M),
        ("sombra mod 9\n(raíz digital)", s9, M2),
        ("sombra mod 7\n ", s7, M1),
    )
    for col, (nombre, t, m) in enumerate(datos):
        mostrar_cuadrado(ax[0, col], imagen(t, m), etiquetas=("x", "y"), cada=18)
        if col:
            ax[0, col].set_ylabel("")
            ax[0, col].set_yticklabels([])
        ax[0, col].set_title(f"({'abc'[col]}) {nombre}")
        mostrar_cuadrado(
            ax[1, col],
            imagen(por_orden(t), m),
            marcas=M2,
            etiquetas=("x ↔ (a, b)", "y ↔ (c, d)"),
            cada=18,
        )
        ax[1, col].set_title(f"({'def'[col]}) orden TCR")
        if col:
            ax[1, col].set_ylabel("")
            ax[1, col].set_yticklabels([])
    for r in range(2):
        ax[r, 3].axis("off")
    x0, ancho = 0.80, 0.18
    rueda_leyenda(fig, (x0, 0.68, ancho, 0.22), m=M, etiqueta="v/63", titulo="tono = fase", tam=6)
    rueda_leyenda(fig, (x0, 0.38, ancho, 0.22), m=M2, etiqueta="v/9", tam=6)
    rueda_leyenda(fig, (x0, 0.08, ancho, 0.22), m=M1, etiqueta="v/7", tam=6)
    guardar(fig, "p20_sombras")


if __name__ == "__main__":
    print(versiones())
    main()
