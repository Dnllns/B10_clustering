"""Sesión 2026-12-10: ampliación del alcance del proyecto indicada por el usuario.

El proyecto no trata solo de primos: el objeto principal es la estructura de simetría
y la "predicción geométrica" de estas representaciones, cuyas propiedades y usos no se
conocen todavía. Los primos pasan a ser una aplicación candidata entre otras.
Uso: .venv/bin/python -m scripts.sesion_2026_12_10_alcance
"""

from scripts.grafo import Grafo

SESION = "2026-12-10"
PROY = "proyecto:simetrias-aritmeticas-primos"


def main() -> None:
    g = Grafo.cargar()
    g.actualizar(
        PROY,
        etiqueta="Simetría y predicción geométrica en representaciones matriciales de "
        "transformaciones de cifras (aplicaciones candidatas: primos y otras)",
        lineas="estructural (simetrías, invariantes, predicción) | novedad "
        "(relación con teorías conocidas) | aplicaciones (primos y otras)",
        alcance_actualizado=SESION,
    )
    preguntas = {
        "pregunta:p7-estructura-general": (
            "P7. ¿Qué estructura general tienen estas representaciones (grupo de "
            "simetrías, invariantes, autosemejanza entre escalas) y cómo predecir "
            "cualquier celda o bloque sin construir la matriz?",
            "estructural",
        ),
        "pregunta:p8-novedad": (
            "P8. ¿Qué parte de lo observado es nueva y qué parte está ya cubierta por "
            "teorías conocidas (sucesiones automáticas, funciones q-aditivas, raíz "
            "digital)?",
            "novedad",
        ),
        "pregunta:p9-aplicaciones": (
            "P9. ¿Qué aplicaciones tiene la estructura, además de los primos "
            "(predicción, compresión, verificación, otras)?",
            "aplicaciones",
        ),
    }
    for pid, (et, linea) in preguntas.items():
        if pid not in g.G:
            g.nodo(pid, "pregunta", et, linea=linea, estado="abierta", sesion=SESION)
        g.arista(pid, PROY, "deriva_de")
    hid = "hipotesis:h10-automatica"
    if hid not in g.G:
        g.nodo(
            hid,
            "hipotesis",
            "H10. n ↦ RB⁺(S_k(n)) es una sucesión b-automática (la calcula un autómata "
            "finito que lee las cifras con estado Σd^k mod (b−1)); las matrices "
            "b^e×b^e son sucesiones automáticas 2D, lo que explicaría la "
            "autosemejanza y permitiría predecir cada celda en O(log n)",
            origen="propuesta del asistente, sin verificar",
            estado="sin_verificar",
            sesion=SESION,
        )
        g.arista(hid, "fuente:notebook-b10", "cita")
    for p in ("pregunta:p7-estructura-general", "pregunta:p8-novedad"):
        g.arista(p, hid, "depende_de")
    print("Problemas:", g.guardar() or "ninguno")
    print("Resumen:", g.resumen())


if __name__ == "__main__":
    main()
