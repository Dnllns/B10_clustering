"""Transformaciones geométricas de una matriz y su grado de coincidencia.

Convenios (índices ``0..h-1`` × ``0..w-1``; ``n = h = w`` si la matriz es cuadrada):

=====================  =====================================  ================
nombre                 T(M)[i, j]                             exige cuadrada
=====================  =====================================  ================
identidad              M[i, j]                                no
transpuesta            M[j, i]          (diagonal principal)  sí
antitranspuesta        M[n-1-j, n-1-i]  (antidiagonal)        sí
reflexion_horizontal   M[h-1-i, j]      (eje horizontal)      no
reflexion_vertical     M[i, w-1-j]      (eje vertical)        no
rotacion_90            np.rot90(M, 1)   (antihoraria)         sí
rotacion_180           M[h-1-i, w-1-j]                        no
rotacion_270           np.rot90(M, 3)   (antihoraria)         sí
=====================  =====================================  ================

``coincidencia(M, T) = |{(i, j) : M[i, j] = T(M)[i, j]}| / (h·w)`` ∈ [0, 1].
Observación: ``coincidencia(M, rot90) = coincidencia(M, rot270)`` (reindexando por la
inversa), y las transformaciones son vistas de numpy (sin copia) salvo la comparación.
"""

from __future__ import annotations

from collections.abc import Callable

import numpy as np
from numpy.typing import NDArray

Matriz = NDArray[np.int64]
Transformacion = Callable[[Matriz], Matriz]


def identidad(m: Matriz) -> Matriz:
    return m


def transpuesta(m: Matriz) -> Matriz:
    return m.T


def antitranspuesta(m: Matriz) -> Matriz:
    return m[::-1, ::-1].T


def reflexion_horizontal(m: Matriz) -> Matriz:
    return m[::-1, :]


def reflexion_vertical(m: Matriz) -> Matriz:
    return m[:, ::-1]


def rotacion_90(m: Matriz) -> Matriz:
    return np.rot90(m, 1)


def rotacion_180(m: Matriz) -> Matriz:
    return m[::-1, ::-1]


def rotacion_270(m: Matriz) -> Matriz:
    return np.rot90(m, 3)


#: nombre → (transformación, exige matriz cuadrada)
TRANSFORMACIONES: dict[str, tuple[Transformacion, bool]] = {
    "identidad": (identidad, False),
    "transpuesta": (transpuesta, True),
    "antitranspuesta": (antitranspuesta, True),
    "reflexion_horizontal": (reflexion_horizontal, False),
    "reflexion_vertical": (reflexion_vertical, False),
    "rotacion_90": (rotacion_90, True),
    "rotacion_180": (rotacion_180, False),
    "rotacion_270": (rotacion_270, True),
}


def coincidencia(m: Matriz, t: Transformacion) -> float:
    """Fracción de posiciones en que ``M`` y ``T(M)`` coinciden.

    Lanza ``ValueError`` si ``M`` no es 2D o si ``T(M)`` cambia la forma (p. ej. transponer
    una matriz no cuadrada).
    """
    arr = np.asarray(m)
    if arr.ndim != 2:
        raise ValueError(f"se esperaba una matriz 2D, no {arr.ndim}D")
    tm = np.asarray(t(arr))
    if tm.shape != arr.shape:
        raise ValueError(
            f"la transformación cambia la forma {arr.shape} → {tm.shape}: exige matriz cuadrada"
        )
    return float(np.count_nonzero(arr == tm)) / arr.size


def informe_simetrias(m: Matriz) -> dict[str, float]:
    """Coincidencia de ``M`` con cada transformación de :data:`TRANSFORMACIONES`.

    Si ``M`` no es cuadrada, las transformaciones que lo exigen valen ``nan``.
    """
    arr = np.asarray(m)
    cuadrada = arr.ndim == 2 and arr.shape[0] == arr.shape[1]
    return {
        nombre: (float("nan") if (exige and not cuadrada) else coincidencia(arr, t))
        for nombre, (t, exige) in TRANSFORMACIONES.items()
    }
