"""Motor experimental de simetrías aritméticas en matrices de sucesiones de cifras.

Paquete parametrizable por base ``b``, exponente ``k``, dimensiones y transformación.
Módulos: :mod:`.cifras`, :mod:`.matrices` y :mod:`.transformaciones`.
"""

from scripts.simetrias.cifras import (
    desde_digitos,
    digitos,
    digitos_vec,
    exp_k,
    producto,
    producto_vec,
    rb_resta,
    rb_resta_cerrada,
    rb_suma,
    rb_suma_exp_k_vec,
    rb_suma_iterativa,
    rb_suma_vec,
    suma_potencias,
    suma_potencias_vec,
)
from scripts.simetrias.matrices import (
    ensamblar,
    matriz,
    matriz_vectorizada,
    reducir,
    supermatriz,
    supermatriz_vectorizada,
)
from scripts.simetrias.transformaciones import (
    TRANSFORMACIONES,
    antitranspuesta,
    coincidencia,
    identidad,
    informe_simetrias,
    reflexion_horizontal,
    reflexion_vertical,
    rotacion_90,
    rotacion_180,
    rotacion_270,
    transpuesta,
)

__all__ = [
    "TRANSFORMACIONES",
    "antitranspuesta",
    "coincidencia",
    "desde_digitos",
    "digitos",
    "digitos_vec",
    "ensamblar",
    "exp_k",
    "identidad",
    "informe_simetrias",
    "matriz",
    "matriz_vectorizada",
    "producto",
    "producto_vec",
    "rb_resta",
    "rb_resta_cerrada",
    "rb_suma",
    "rb_suma_exp_k_vec",
    "rb_suma_iterativa",
    "rb_suma_vec",
    "reducir",
    "reflexion_horizontal",
    "reflexion_vertical",
    "rotacion_180",
    "rotacion_270",
    "rotacion_90",
    "supermatriz",
    "supermatriz_vectorizada",
    "suma_potencias",
    "suma_potencias_vec",
    "transpuesta",
]
