"""Verificación del entorno: versiones de paquetes + cálculos de prueba.

Uso: .venv/bin/python scripts/verificar_entorno.py
"""

import importlib
import importlib.metadata as md

PAQUETES = {  # nombre de distribución -> módulo importable
    "numpy": "numpy",
    "scipy": "scipy",
    "sympy": "sympy",
    "pandas": "pandas",
    "matplotlib": "matplotlib",
    "networkx": "networkx",
    "scikit-image": "skimage",
    "scikit-learn": "sklearn",
    "colour-science": "colour",
    "python-louvain": "community",
    "python-flint": "flint",
    "gmpy2": "gmpy2",
    "cypari2": "cypari2",
    "typst": "typst",  # compilador de los informes formales (scripts/compilar_informe.py)
    "jupyter": None,  # metapaquete, sin módulo propio
    "jupyterlab": "jupyterlab",
    "notebook": "notebook",
    "pytest": "pytest",
    "hypothesis": "hypothesis",
    "ruff": None,  # binarios CLI
    "pyright": None,
    "maturin": None,
}


def versiones() -> None:
    print("== Paquetes ==")
    for dist, mod in PAQUETES.items():
        if mod:
            importlib.import_module(mod)
        print(f"  {dist:15s} {md.version(dist)}")


def sistema_lineal() -> None:
    import numpy as np
    import sympy as sp

    a = np.array([[2.0, 1.0, -1.0], [-3.0, -1.0, 2.0], [-2.0, 1.0, 2.0]])
    b = np.array([8.0, -11.0, -3.0])
    x = np.linalg.solve(a, b)  # solve, nunca inv(a) @ b
    exacta = sp.Matrix(a.astype(int)).LUsolve(sp.Matrix(b.astype(int)))
    x_exacta = np.array(exacta, dtype=float).ravel()
    err = np.linalg.norm(x - x_exacta)
    print("== Sistema lineal 3x3 ==")
    print(f"  numpy  x = {x}")
    print(f"  sympy  x = {list(exacta)}  (exacta)")
    print(f"  |error| = {err:.2e}   cond(A) = {np.linalg.cond(a):.3f}")
    assert err < 1e-12


def blanco_d65() -> None:
    import colour
    import numpy as np

    # Nota: por defecto colour usa la matriz sRGB->XYZ publicada en IEC 61966-2-1
    # (4 decimales; filas suman 0.9505, 1, 1.089), que no reproduce exactamente
    # el blanco D65 y da a* ~ 8e-3. La matriz derivada de primarios + blanco
    # (use_derived_matrix_RGB_to_XYZ) sí lo reproduce a precisión de máquina.
    rgb = np.array([1.0, 1.0, 1.0])  # sRGB codificado
    lineal = colour.models.eotf_sRGB(rgb)  # linealizar primero
    d65 = colour.CCS_ILLUMINANTS["CIE 1931 2 Degree Standard Observer"]["D65"]
    print("== Blanco D65 -> Lab (colour-science) ==")
    for derivada in (False, True):
        cs = colour.RGB_COLOURSPACES["sRGB"].copy()
        cs.use_derived_matrix_RGB_to_XYZ = derivada
        xyz = colour.RGB_to_XYZ(lineal, cs)
        lab = colour.XYZ_to_Lab(xyz, d65)
        etiqueta = "derivada " if derivada else "IEC 4 dec"
        print(f"  [{etiqueta}] XYZ = {xyz}  Lab = {lab}")
    assert abs(lab[0] - 100) < 1e-9 and np.all(np.abs(lab[1:]) < 1e-9)


if __name__ == "__main__":
    versiones()
    sistema_lineal()
    blanco_d65()
    print("OK: entorno Python verificado")
