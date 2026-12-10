"""Sesión 2026-12-10: alta del proyecto, preguntas e hipótesis de partida en el grafo.

Idempotente: si un nodo ya existe, lo actualiza en lugar de duplicarlo.
Uso: .venv/bin/python -m scripts.sesion_2026_12_10_inicio_proyecto
"""

from scripts.grafo import Grafo

SESION = "2026-12-10"
PROY = "proyecto:simetrias-aritmeticas-primos"

FUENTES = {
    "fuente:resumen-proyecto-usuario": (
        "Resumen del proyecto (usuario, 2026-12-10)",
        "fuentes/resumen-proyecto-usuario-2026-12-10.md",
        "medio",
    ),
    "fuente:notebook-b10": (
        "Notebook B10_clustering.ipynb",
        "fuentes/notebook-b10-clustering.md",
        "alto",
    ),
}

PREGUNTAS = {
    "pregunta:p1-formalizacion": (
        "P1. ¿Cuáles son las definiciones matemáticas precisas de las operaciones "
        "del notebook (RB±, exp_k, matrices, supermatrices, reflexiones)?",
        "matematica",
    ),
    "pregunta:p2-motor": (
        "P2. ¿Reproduce un motor modular (base, exponente, cifras, dimensiones, "
        "transformación) los resultados originales?",
        "computacional",
    ),
    "pregunta:p3-simetrias": (
        "P3. ¿Qué regla general predice las simetrías y periodicidades (módulo b−1, "
        "paridad de k, base) sin construir las matrices?",
        "matematica",
    ),
    "pregunta:p4-primos-multibase": (
        "P4. ¿Permiten las clases residuales de las transformaciones en varias bases "
        "descartar candidatos a primo de forma segura (sin eliminar primos)?",
        "algoritmica",
    ),
    "pregunta:p5-aporta-sobre-rueda": (
        "P5. ¿Aporta ese filtro información que no dé ya una criba por ruedas "
        "con los primos que dividen b, b−1 (y b+1)?",
        "algoritmica",
    ),
    "pregunta:p6-comparacion": (
        "P6. ¿Mejora algún filtro derivado a Eratóstenes, la criba segmentada, las "
        "ruedas o las pruebas de primalidad en candidatos descartados, tiempo y memoria?",
        "algoritmica",
    ),
}

# hipótesis: id -> (etiqueta, fuente, preguntas a las que afecta, origen)
HIPOTESIS = {
    "hipotesis:h1-simetria-diagonal-multibase": (
        "H1. La simetría diagonal y la periodicidad aparecen al 100 % en las bases 8, 10, 12 y 16",
        "fuente:resumen-proyecto-usuario",
        ["pregunta:p3-simetrias"],
        "declarada por el usuario",
    ),
    "hipotesis:h2-paridad-exponente": (
        "H2. Exponentes pares conservan clases residuales; impares pueden invertirlas",
        "fuente:resumen-proyecto-usuario",
        ["pregunta:p3-simetrias"],
        "declarada por el usuario",
    ),
    "hipotesis:h3-reflexiones-k2-vs-k3": (
        "H3. Reflexiones H/V coinciden casi al 100 % con k=2 y bastante menos con k=3",
        "fuente:resumen-proyecto-usuario",
        ["pregunta:p3-simetrias"],
        "declarada por el usuario",
    ),
    "hipotesis:h4-primo-primo-19pct": (
        "H4. La transformación de seis cifras lleva primo→primo en un 19,3–19,8 %, "
        "sin desviación significativa frente al control",
        "fuente:resumen-proyecto-usuario",
        ["pregunta:p4-primos-multibase"],
        "declarada por el usuario",
    ),
    "hipotesis:h5-filtro-multibase": (
        "H5. Las transformaciones generan restricciones complementarias entre bases "
        "que permiten descartar candidatos a primo",
        "fuente:resumen-proyecto-usuario",
        ["pregunta:p4-primos-multibase", "pregunta:p5-aporta-sobre-rueda"],
        "hipótesis de trabajo del usuario",
    ),
    "hipotesis:h6-explicacion-d-menos": (
        "H6. Las simetrías se explican por b−1−d ≡ −d (mod b−1): (b−1−d)^k ≡ (−1)^k d^k, "
        "y Σd^k es invariante por permutación de cifras",
        "fuente:notebook-b10",
        ["pregunta:p3-simetrias"],
        "propuesta del asistente, sin verificar",
    ),
    "hipotesis:h7-equivale-a-rueda": (
        "H7. Solo Σd (k=1) es función de n mod (b−1); el filtro multibase se reduce a "
        "una criba por ruedas con los primos de b, b−1 y b+1",
        "fuente:notebook-b10",
        ["pregunta:p4-primos-multibase", "pregunta:p5-aporta-sobre-rueda"],
        "propuesta del asistente (abogado del diablo), sin verificar",
    ),
}


def poner(g: Grafo, id_: str, tipo: str, etiqueta: str, **attrs) -> None:
    if id_ in g.G:
        g.actualizar(id_, etiqueta=etiqueta, **attrs)
    else:
        g.nodo(id_, tipo, etiqueta, **attrs)


def main() -> None:
    g = Grafo.cargar()
    poner(
        g,
        PROY,
        "proyecto",
        "Simetrías aritméticas en representaciones matriciales de sucesiones "
        "y su aplicación potencial a la búsqueda de primos",
        lineas="matematica (simetrías) | algoritmica (filtros para primos)",
        regla="ningún patrón es útil sin explicación matemática y validación independiente",
        sesion=SESION,
    )
    for fid, (et, url, fia) in FUENTES.items():
        poner(g, fid, "fuente", et, url=url, fiabilidad=fia, sesion=SESION)
        g.arista(PROY, fid, "cita")
    for pid, (et, linea) in PREGUNTAS.items():
        poner(g, pid, "pregunta", et, linea=linea, estado="abierta", sesion=SESION)
        g.arista(pid, PROY, "deriva_de")
    for hid, (et, fuente, preguntas, origen) in HIPOTESIS.items():
        poner(g, hid, "hipotesis", et, origen=origen, estado="sin_verificar", sesion=SESION)
        g.arista(hid, fuente, "cita")
        for p in preguntas:
            g.arista(p, hid, "depende_de")
    # H7 pone en duda que H5 aporte algo nuevo frente a una rueda.
    g.arista("hipotesis:h7-equivale-a-rueda", "hipotesis:h5-filtro-multibase", "contradice")
    g.arista("hipotesis:h6-explicacion-d-menos", "hipotesis:h2-paridad-exponente", "apoya")
    g.arista("hipotesis:h6-explicacion-d-menos", "hipotesis:h3-reflexiones-k2-vs-k3", "apoya")

    # Respuesta del usuario: no existe más código ni más información que el notebook
    # y el resumen. H4 queda sin definición operativa de la transformación.
    g.actualizar(
        "fuente:resumen-proyecto-usuario",
        nota="el código de los experimentos multibase/reflexiones/6 cifras no existe; "
        "hay que reconstruirlo desde definiciones",
    )
    g.actualizar(
        "hipotesis:h4-primo-primo-19pct",
        estado="no_reproducible_sin_definicion",
        nota="se proponen definiciones candidatas en el paso 1",
    )
    poner(
        g,
        "decision:plan-investigacion",
        "decision",
        "Plan en 5 pasos: formalizar → motor → simetrías → primos (H7 primero) → comparación",
        estado="aprobada por el usuario",
        fecha_decision=SESION,
        alcance="datasets/ (π, φ, Fibonacci) fuera de alcance por ahora",
    )
    g.arista("decision:plan-investigacion", PROY, "depende_de")

    problemas = g.guardar()
    print("Problemas:", problemas or "ninguno")
    print("Resumen:", g.resumen())
    print("Contradicciones:", g.contradicciones())


if __name__ == "__main__":
    main()
