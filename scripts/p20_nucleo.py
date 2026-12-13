"""Núcleo de P20 (exploración): el cubo de colores C_d(m)[i₁,…,i_d] = ζ_m^{i₁⋯i_d}.

Convenciones de color (skill `analisis-matrices-color`):
- Tono = fase (v mod m)/m en una rueda OKLCH con L y C fijos (dato cíclico: no sirve la paleta
  categórica ni una rampa secuencial; ver `rueda_tonos`). Origen de la rueda: h₀ = 29° (rojo).
- OKLCH → OKLab → XYZ (D65, observador 2°) → RGB lineal con la matriz DERIVADA del sRGB
  (`use_derived_matrix_*`, no la de IEC de 4 decimales) → `eotf_inverse_sRGB`.
- Fuera de gama (lineal < 0 o > 1): se mide (`fuera_de_gama`) y se recorta; con L y C elegidos
  no hay ningún valor fuera de gama (lo comprueba `test_p20_figuras.py`).
- La simulación de daltonismo es la de Machado 2009 (severidad 1) sobre el sRGB linealizado.
- Todo es determinista: no hay azar.
"""

from __future__ import annotations

import warnings
from typing import Any

import colour
import numpy as np
from numpy.typing import NDArray

L_RUEDA = 0.75  # luminosidad OKLab (constante)
C_RUEDA = 0.12  # croma OKLab (constante); el máximo que cabe en sRGB a L = 0,75 es ≈ 0,125
H0_GRADOS = 29.0  # matiz del tono 0 (rojo)

Reales = NDArray[Any]
Enteros = NDArray[Any]


def versiones() -> str:
    return f"colour {colour.__version__}, numpy {np.__version__}"


def espacio_srgb() -> colour.RGB_Colourspace:
    cs = colour.RGB_COLOURSPACES["sRGB"].copy()
    cs.use_derived_matrix_RGB_to_XYZ = True
    cs.use_derived_matrix_XYZ_to_RGB = True
    return cs


def oklch_a_lineal(L: float, C: float, h_grados: Reales) -> Reales:
    """RGB lineal (sin recortar) de OKLCH(L, C, h) con la matriz derivada."""
    h = np.deg2rad(np.asarray(h_grados, dtype=np.float64))
    lab = np.stack([np.full_like(h, L), C * np.cos(h), C * np.sin(h)], axis=-1)
    xyz = colour.Oklab_to_XYZ(lab)
    return np.asarray(colour.XYZ_to_RGB(xyz, espacio_srgb(), apply_cctf_encoding=False))


def fuera_de_gama(lineal: Reales) -> tuple[int, float]:
    """(número de colores con algún canal < 0 o > 1, desbordamiento máximo en lineal)."""
    exceso = np.maximum(-lineal, lineal - 1).max(axis=-1)
    return int((exceso > 1e-9).sum()), float(max(exceso.max(), 0.0))


def rueda_tonos(fases: Reales, recortar: bool = True) -> Reales:
    """sRGB codificado (en [0, 1]) de los tonos de fase `fases` ∈ [0, 1) (ciclo completo = 1)."""
    h = H0_GRADOS + 360.0 * np.asarray(fases, dtype=np.float64)
    lineal = oklch_a_lineal(L_RUEDA, C_RUEDA, h)
    if recortar:
        lineal = np.clip(lineal, 0.0, 1.0)
    return np.asarray(colour.models.eotf_inverse_sRGB(lineal))


def tonos_modulo(m: int) -> Reales:
    """Tabla (m, 3) de colores sRGB: el tono v/m para v = 0..m−1."""
    return rueda_tonos(np.arange(m) / m)


def simular_cvd(rgb: Reales, tipo: str) -> Reales:
    """Simula protanopía/deuteranopía/tritanopía (Machado 2009, severidad 1) sobre sRGB codificado.

    `tipo` es «Protanomaly», «Deuteranomaly» o «Tritanomaly». Se linealiza, se aplica la matriz y
    se recorta a [0, 1] (el recorte es de la propia simulación).
    """
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        mat = colour.blindness.matrix_cvd_Machado2009(tipo, 1.0)
    lineal = np.asarray(colour.models.eotf_sRGB(rgb))
    lineal = np.clip(lineal @ mat.T, 0.0, 1.0)
    return np.asarray(colour.models.eotf_inverse_sRGB(lineal))


def a_oklab(rgb: Reales) -> Reales:
    """sRGB codificado → OKLab (linealiza antes; matriz derivada)."""
    lineal = np.asarray(colour.models.eotf_sRGB(rgb))
    xyz = colour.RGB_to_XYZ(lineal, espacio_srgb(), apply_cctf_decoding=False)
    return np.asarray(colour.XYZ_to_Oklab(xyz))


def a_lab(rgb: Reales) -> Reales:
    """sRGB codificado → CIELab (D65, 2°; matriz derivada)."""
    lineal = np.asarray(colour.models.eotf_sRGB(rgb))
    xyz = colour.RGB_to_XYZ(lineal, espacio_srgb(), apply_cctf_decoding=False)
    d65 = colour.CCS_ILLUMINANTS["CIE 1931 2 Degree Standard Observer"]["D65"]
    return np.asarray(colour.XYZ_to_Lab(xyz, d65))


def de_vecinos_oklab(rgb: Reales, ciclico: bool = True) -> Reales:
    """ΔE en OKLab ×100 entre tonos consecutivos de una tabla (m, 3); cíclico: último → primero."""
    lab = a_oklab(rgb)
    sig = np.roll(lab, -1, axis=0) if ciclico else lab[1:]
    ini = lab if ciclico else lab[:-1]
    return np.linalg.norm(sig - ini, axis=1) * 100


def de2000_vecinos(rgb: Reales) -> Reales:
    lab = a_lab(rgb)
    return np.asarray(colour.delta_E(lab, np.roll(lab, -1, axis=0), method="CIE 2000"))


def de_minimo_pares_oklab(rgb: Reales) -> float:
    """Mínimo ΔE (OKLab ×100) entre todos los pares distintos de una tabla de colores."""
    lab = a_oklab(rgb)
    d = np.linalg.norm(lab[:, None, :] - lab[None, :, :], axis=-1)
    np.fill_diagonal(d, np.inf)
    return float(d.min() * 100)


# --- Cuadrado, cubo y TCR --------------------------------------------------------------------


def exponentes(m: int, dim: int) -> Enteros:
    """Tensor de enteros (i₁⋯i_d) mod m, de forma (m,)*dim."""
    r = np.arange(m, dtype=np.int64)
    t = r
    for _ in range(dim - 1):
        t = (t[..., None] * r) % m
    return t % m


def zeta(expo: Enteros, m: int) -> NDArray[np.complex128]:
    """ζ_m^e = exp(2πi e/m), con el exponente reducido mod m en enteros (sin error de fase)."""
    return np.exp(2j * np.pi * (expo % m) / m)


def zeta_escalada(m: int, u: int, dim: int) -> NDArray[np.complex128]:
    """Tensor ζ_m^{u·i₁⋯i_d}."""
    return zeta((u * exponentes(m, dim)) % m, m)


def permutacion_tcr(m1: int, m2: int) -> Enteros:
    """perm[a·m2 + b] = x ∈ [0, m1·m2) con x ≡ a (mod m1) y x ≡ b (mod m2) (m1, m2 coprimos)."""
    x = np.arange(m1 * m2)
    perm = np.empty(m1 * m2, dtype=np.int64)
    perm[(x % m1) * m2 + (x % m2)] = x
    return perm


def reordenar(t: NDArray[np.complex128], perm: Enteros) -> NDArray[np.complex128]:
    """Reordena todos los ejes de un tensor cúbico con la misma permutación."""
    for eje in range(t.ndim):
        t = np.take(t, perm, axis=eje)
    return t


def kron_torcido(m1: int, m2: int, dim: int) -> NDArray[np.complex128]:
    """⊗ de ζ_{m1}^{u·i⋯} y ζ_{m2}^{v·i⋯}, con u = m2⁻¹ mod m1 y v = m1⁻¹ mod m2.

    Es C_d(m1·m2) en el orden del TCR (índice a·m2 + b ↔ x ≡ a mod m1, x ≡ b mod m2).
    """
    u, v = pow(m2, -1, m1), pow(m1, -1, m2)
    A, B = zeta_escalada(m1, u, dim), zeta_escalada(m2, v, dim)
    # producto de Kronecker generalizado: eje k de la salida = (a_k, b_k) con a_k mayor
    idx_a = "".join(chr(97 + k) for k in range(dim))
    idx_b = "".join(chr(97 + dim + k) for k in range(dim))
    salida = "".join(chr(97 + k) + chr(97 + dim + k) for k in range(dim))
    out = np.einsum(f"{idx_a},{idx_b}->{salida}", A, B)
    n = m1 * m2
    return out.reshape((n,) * dim)


def imagen(expo: Enteros, m: int) -> Reales:
    """Colores sRGB de un tensor de exponentes: el tono (e mod m)/m de cada celda."""
    return tonos_modulo(m)[expo % m]


def expo_de_complejo(z: NDArray[np.complex128], m: int) -> Enteros:
    """Exponente entero e ∈ [0, m) tal que z ≈ ζ_m^e (z debe estar sobre la rejilla de m tonos)."""
    return np.rint(np.angle(z) / (2 * np.pi) * m).astype(np.int64) % m


def sombras(m1: int, m2: int) -> tuple[Enteros, Enteros]:
    """Exponentes de las «sombras» de C₂(m1·m2): (xy mod m2) y (xy mod m1), en orden natural."""
    e = exponentes(m1 * m2, 2)
    return e % m2, e % m1
