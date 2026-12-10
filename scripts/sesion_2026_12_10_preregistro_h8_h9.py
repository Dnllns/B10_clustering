"""Preregistro (2026-12-10) de H8 y H9 ANTES de ejecutar el barrido de bases 2..36.

Las predicciones se derivan de la teoría (función de Carmichael λ), no de datos.
Las bases 8, 10, 12 y 16 ya se exploraron: la confirmación se hace con las demás.
Uso: .venv/bin/python -m scripts.sesion_2026_12_10_preregistro_h8_h9
"""

from sympy import factorint, gcd
from sympy.functions.combinatorial.numbers import reduced_totient

from scripts.grafo import Grafo

SESION = "2026-12-10"
BASES_EXPLORADAS = [8, 10, 12, 16]
BASES_CONFIRMACION = [b for b in range(3, 37) if b not in BASES_EXPLORADAS]


def prediccion_periodo(b: int) -> tuple[int, int]:
    """(periodo λ(b−1), exponente inicial k0 = máximo exponente en la factorización de b−1)."""
    m = b - 1
    if m == 1:
        return 1, 1
    return int(reduced_totient(m)), max(factorint(m).values())


def potencia_biyectiva(b: int, k: int) -> bool:
    """x ↦ x^k es biyección de Z/(b−1) ⇔ b−1 libre de cuadrados y gcd(k, λ(b−1)) = 1."""
    m = b - 1
    if m == 1:
        return True
    libre = all(e == 1 for e in factorint(m).values())
    return libre and gcd(k, reduced_totient(m)) == 1


def main() -> None:
    tabla_h8 = {b: prediccion_periodo(b) for b in range(3, 37)}
    tabla_h9 = {b: [k for k in (3, 5, 7) if potencia_biyectiva(b, k)] for b in BASES_CONFIRMACION}
    print("H8 periodo y k0:", tabla_h8)
    print("H9 k impares con tasa igual a k=1:", tabla_h9)

    g = Grafo.cargar()
    preg = "pregunta:p3-simetrias"
    for hid, etiqueta, prediccion, refutacion in [
        (
            "hipotesis:h8-periodo-carmichael",
            "H8. Las matrices M_k (exp_k + rb_suma, b²×b²) son periódicas en k con "
            "periodo exacto λ(b−1) (Carmichael) a partir de k0 = máx. exponente de b−1",
            {str(b): {"periodo": p, "k0": k0} for b, (p, k0) in tabla_h8.items()},
            "alguna base de confirmación con periodo mínimo o k0 observado distinto "
            "del predicho (k = 1..3·λ+k0)",
        ),
        (
            "hipotesis:h9-k-impar-biyeccion",
            "H9. Con k impar, si x↦x^k es biyección de Z/(b−1) (b−1 libre de cuadrados "
            "y gcd(k, λ(b−1)) = 1), las coincidencias de todas las transformaciones "
            "son idénticas a las de k=1",
            {str(b): ks for b, ks in tabla_h9.items()},
            "alguna base/k de confirmación que cumpla la condición con alguna "
            "coincidencia distinta de la de k=1 (igualdad exacta, no aproximada)",
        ),
    ]:
        if hid in g.G:
            raise SystemExit(f"{hid} ya existe: un preregistro no se sobrescribe")
        g.nodo(
            hid,
            "hipotesis",
            etiqueta,
            origen="derivación teórica del asistente (H6 + Carmichael), sin verificar",
            estado="preregistrada",
            prediccion=prediccion,
            criterio_refutacion=refutacion,
            bases_exploradas=BASES_EXPLORADAS,
            bases_confirmacion=BASES_CONFIRMACION,
            sesion=SESION,
        )
        g.arista(hid, "fuente:notebook-b10", "cita")
        g.arista(preg, hid, "depende_de")
        g.arista(hid, "hipotesis:h6-explicacion-d-menos", "deriva_de")
    print("Problemas:", g.guardar() or "ninguno")


if __name__ == "__main__":
    main()
