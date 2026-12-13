"""P20: uniformidad de la rueda de tonos y lectura con protanopía y deuteranopía (exploración).

- Valida el blanco D65 con la matriz derivada: sRGB (1, 1, 1) → Lab = (100, 0, 0) a 1e−9.
- Mide ΔE en OKLab (×100) y ΔE2000 entre tonos vecinos de m = 7, 9 y 63, y el ΔE mínimo entre
  todos los pares, con visión normal y simulada (Machado 2009, severidad 1).
- Cuenta los colores fuera de gama (lineal < 0 o > 1) de la rueda: ninguno.
Salidas: datos/p20_fig_daltonismo.csv, informes/figuras/p20_daltonismo.{svg,png}.

Uso: .venv/bin/python -m scripts.p20_fig_daltonismo
"""

from __future__ import annotations

import csv
from pathlib import Path

import numpy as np

from scripts.informes_estilo import figura, guardar
from scripts.p20_dibujo import mostrar_cuadrado
from scripts.p20_nucleo import (
    C_RUEDA,
    H0_GRADOS,
    L_RUEDA,
    a_lab,
    a_oklab,
    de2000_vecinos,
    de_minimo_pares_oklab,
    de_vecinos_oklab,
    exponentes,
    fuera_de_gama,
    imagen,
    oklch_a_lineal,
    permutacion_tcr,
    simular_cvd,
    tonos_modulo,
    versiones,
)

RAIZ = Path(__file__).resolve().parent.parent
CSV_SALIDA = RAIZ / "datos" / "p20_fig_daltonismo.csv"
CONDICIONES = (
    ("visión normal", None),
    ("protanopía", "Protanomaly"),
    ("deuteranopía", "Deuteranomaly"),
)


def validar_blanco() -> float:
    """Desviación máxima de Lab(blanco sRGB) respecto de (100, 0, 0) con la matriz derivada."""
    lab = a_lab(np.ones(3))
    return float(np.abs(lab - np.array([100.0, 0.0, 0.0])).max())


def tabla() -> list[dict[str, object]]:
    filas: list[dict[str, object]] = []
    for m in (7, 9, 63):
        base = tonos_modulo(m)
        for nombre, tipo in CONDICIONES:
            rgb = base if tipo is None else simular_cvd(base, tipo)
            dok = de_vecinos_oklab(rgb)
            d00 = de2000_vecinos(rgb)
            filas.append(
                {
                    "m": m,
                    "condicion": nombre,
                    "dE_ok_vec_min": round(float(dok.min()), 3),
                    "dE_ok_vec_max": round(float(dok.max()), 3),
                    "dE00_vec_min": round(float(d00.min()), 3),
                    "dE00_vec_max": round(float(d00.max()), 3),
                    "dE_ok_pares_min": round(de_minimo_pares_oklab(rgb), 3),
                }
            )
    return filas


def main() -> None:
    print(versiones())
    desv = validar_blanco()
    print(f"blanco sRGB (matriz derivada): máx |Lab − (100, 0, 0)| = {desv:.2e}")
    assert desv < 1e-9
    h = H0_GRADOS + np.linspace(0, 360, 3600, endpoint=False)
    n_fuera, exceso = fuera_de_gama(oklch_a_lineal(L_RUEDA, C_RUEDA, h))
    print(
        f"rueda OKLCH L={L_RUEDA}, C={C_RUEDA}: {n_fuera} de 3600 tonos fuera de gama "
        f"(exceso {exceso})"
    )
    filas = tabla()
    CSV_SALIDA.parent.mkdir(exist_ok=True)
    with CSV_SALIDA.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)
    for fila in filas:
        print(fila)

    perm = permutacion_tcr(7, 9)
    e63 = exponentes(63, 2)[np.ix_(perm, perm)]
    fig, ax = figura(
        1.0, 0.8, 4, 3, gridspec_kw={"width_ratios": [1.1, 1, 1], "hspace": 0.35, "wspace": 0.25}
    )
    t63 = tonos_modulo(63)
    for fila, (nombre, tipo) in enumerate(CONDICIONES + (("grises (L de OKLab)", "gris"),)):

        def aplicar(img: np.ndarray, tipo: str | None = tipo) -> np.ndarray:
            if tipo is None:
                return img
            if tipo == "gris":
                g = np.clip(a_oklab(img)[..., 0], 0, 1)
                return np.repeat(g[..., None], 3, axis=-1)
            return simular_cvd(img, tipo)

        a0, a1, a2 = ax[fila]
        a0.imshow(aplicar(t63[None, :, :]), aspect="auto", interpolation="nearest")
        a0.set_yticks([])
        a0.grid(False)
        a0.set_xticks([0, 9, 18, 27, 36, 45, 54, 62])
        a0.tick_params(labelbottom=fila == 3)
        a0.set_xlabel("tono v (de 63)" if fila == 3 else "")
        a0.set_ylabel(nombre, rotation=0, ha="right", va="center", fontsize=8)
        mostrar_cuadrado(a1, aplicar(imagen(exponentes(9, 2), 9)), etiquetas=("", ""), cada=3)
        mostrar_cuadrado(a2, aplicar(imagen(e63, 63)), etiquetas=("", ""), cada=18)
        for a in (a1, a2):
            a.tick_params(labelsize=6)
    ax[0, 0].set_title("(a) los 63 tonos")
    ax[0, 1].set_title("(b) ζ₉$^{ij}$")
    ax[0, 2].set_title("(c) ζ₆₃$^{xy}$ en orden TCR")
    guardar(fig, "p20_daltonismo")


if __name__ == "__main__":
    main()
