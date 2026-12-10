"""P2 · Demostración del motor ``scripts.simetrias``.

Para b ∈ {8, 10, 12, 16} y k ∈ {1, 2, 3, 4} se construye ``M ∈ {0..b-1}^{b²×b²}`` con
``M[i, j] = rb(exp_k(i·b² + j, k, b))`` (n0 = 0, w = h = b²), y se mide la coincidencia de M
con cada transformación del grupo diédrico (más la identidad).

* ``rb = rb_suma`` es la tabla principal (vía vectorizada, contrastada con la vía exacta).
* ``rb = rb_resta`` se añade como contraste (vía exacta; no tiene atajo vectorizado aquí).

Salidas: tabla por pantalla, ``datos/p2_coincidencias.csv`` y tiempos de la línea base
(matriz 100×100 y supermatriz 10×10 bloques de 100×100, b = 10, k = 2, rb_suma), sin Rust.

Uso: ``.venv/bin/python -m scripts.p2_demo_motor``
"""

from __future__ import annotations

import csv
import platform
import timeit
from functools import partial
from pathlib import Path

import numpy as np

from scripts.simetrias import (
    TRANSFORMACIONES,
    exp_k,
    informe_simetrias,
    matriz,
    matriz_vectorizada,
    rb_resta,
    rb_suma,
    rb_suma_exp_k_vec,
    supermatriz,
    supermatriz_vectorizada,
)

BASES = (8, 10, 12, 16)
EXPONENTES = (1, 2, 3, 4)
SALIDA = Path(__file__).resolve().parent.parent / "datos" / "p2_coincidencias.csv"
ABREV = {
    "identidad": "id",
    "transpuesta": "T",
    "antitranspuesta": "antiT",
    "reflexion_horizontal": "refl_H",
    "reflexion_vertical": "refl_V",
    "rotacion_90": "rot90",
    "rotacion_180": "rot180",
    "rotacion_270": "rot270",
}


def tabla_coincidencias() -> list[dict[str, object]]:
    filas: list[dict[str, object]] = []
    for rb_nombre in ("rb_suma", "rb_resta"):
        for b in BASES:
            lado = b * b
            for k in EXPONENTES:
                f = partial(exp_k, k=k, b=b)
                if rb_nombre == "rb_suma":
                    m = matriz_vectorizada(partial(rb_suma_exp_k_vec, k=k, b=b), 0, lado, lado)
                    exacta = matriz(f, partial(rb_suma, b=b), 0, lado, lado)
                    if not np.array_equal(m, exacta):  # verificación: vía exacta = vectorizada
                        raise AssertionError(f"vías distintas en b={b}, k={k}")
                else:
                    m = matriz(f, partial(rb_resta, b=b), 0, lado, lado)
                fila: dict[str, object] = {"rb": rb_nombre, "base": b, "k": k, "w": lado, "h": lado}
                fila.update(informe_simetrias(m))
                filas.append(fila)
    return filas


def imprimir(filas: list[dict[str, object]]) -> None:
    nombres = list(TRANSFORMACIONES)
    cab = f"{'rb':<8} {'b':>3} {'k':>2} " + " ".join(f"{ABREV[t]:>7}" for t in nombres)
    print(cab)
    print("-" * len(cab))
    for f in filas:
        valores = " ".join(f"{float(f[t]):7.2%}" for t in nombres)  # type: ignore[arg-type]
        print(f"{f['rb']:<8} {f['base']:>3} {f['k']:>2} {valores}")


def guardar(filas: list[dict[str, object]]) -> None:
    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    campos = ["rb", "base", "k", "w", "h", *TRANSFORMACIONES]
    with SALIDA.open("w", newline="", encoding="utf-8") as fh:
        escritor = csv.DictWriter(fh, fieldnames=campos)
        escritor.writeheader()
        for f in filas:
            escritor.writerow(
                {c: (f"{f[c]:.6f}" if c in TRANSFORMACIONES else f[c]) for c in campos}
            )


def medir(etiqueta: str, fn: object, repeticiones: int, numero: int = 1) -> float:
    tiempos = timeit.repeat(fn, repeat=repeticiones, number=numero)  # type: ignore[arg-type]
    mejor = min(tiempos) / numero
    print(f"  {etiqueta:<52} {mejor * 1e3:10.2f} ms (mejor de {repeticiones})")
    return mejor


def linea_base() -> None:
    print(f"\nLínea base (Python {platform.python_version()}, numpy {np.__version__}, sin Rust)")
    b, k = 10, 2
    f = partial(exp_k, k=k, b=b)
    rb = partial(rb_suma, b=b)
    g = partial(rb_suma_exp_k_vec, k=k, b=b)
    medir("matriz 100x100, vía exacta (int de Python)", lambda: matriz(f, rb, 0, 100, 100), 5)
    medir("matriz 100x100, vía vectorizada (numpy)", lambda: matriz_vectorizada(g, 0, 100, 100), 20)
    medir(
        "supermatriz 10x10 de 100x100, vía exacta",
        lambda: supermatriz(f, rb, 0, 100, 100, 10, 10, 10_000),
        3,
    )
    medir(
        "supermatriz 10x10 de 100x100, vía vectorizada",
        lambda: supermatriz_vectorizada(g, 0, 100, 100, 10, 10, 10_000),
        10,
    )


def main() -> None:
    filas = tabla_coincidencias()
    imprimir(filas)
    guardar(filas)
    print(f"\nTabla guardada en {SALIDA.relative_to(SALIDA.parent.parent)}")
    linea_base()


if __name__ == "__main__":
    main()
