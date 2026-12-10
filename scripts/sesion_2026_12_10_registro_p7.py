"""Registro en el grafo (2026-12-10) de la verificación de H8, H9, H11 y H12 y de la búsqueda P8.

Idempotente: si un nodo existe se actualiza; las aristas se actualizan por (origen, destino, tipo).
Fuente principal: informes/2026-12-10-verificacion-p7.md
No modifica `prediccion` ni `criterio_refutacion` de las hipótesis preregistradas.
Uso: .venv/bin/python -m scripts.sesion_2026_12_10_registro_p7
"""

from typing import Any

from scripts.grafo import Grafo

SESION = "2026-12-10"
VERIF = "fuente:verificacion-p7-2026-12-10"
SCRIPTS = "fuente:scripts-verificacion-p7"
EXP = "fuente:experimentos-p7"
BARRIDO = "fuente:barrido-p3"
EST = {"estado": "VERIFICADO", "verificado": SESION, "sesion": SESION}

H8, H9 = "hipotesis:h8-periodo-carmichael", "hipotesis:h9-k-impar-biyeccion"
H9B = "hipotesis:h9b-criterio-multiconjunto"
H10 = "hipotesis:h10-automatica"
H11, H12 = "hipotesis:h11-cuadrado-vedico", "hipotesis:h12-tensor-hiperoctaedrico"
P8 = "pregunta:p8-novedad"
CONC_AUT = "concepto:sucesiones-automaticas"

FUENTES: dict[str, tuple[str, str, str]] = {
    VERIF: (
        "Verificación independiente de H8, H9, H11 y H12 (2026-12-10)",
        "informes/2026-12-10-verificacion-p7.md",
        "alto",
    ),
    SCRIPTS: (
        "Código de contraste independiente (verificación P7: H8, H9, H11, H12)",
        "verificacion/2026-12-10-p7/",
        "alto",
    ),
    EXP: (
        "Experimentos P7 (H11 y H12): datos y scripts",
        "datos/p7_h11.csv, datos/p7_h12.csv, scripts/p7_h11_vedico.py, scripts/p7_h12_tensor.py",
        "alto",
    ),
    BARRIDO: (
        "Barrido P3 de H8 y H9",
        "datos/p3_barrido_h8_h9.csv",
        "alto",
    ),
    "fuente:allouche-shallit-2000": (
        "Allouche y Shallit (2000): Sums of Digits, Overlaps, and Palindromes",
        "fuentes/allouche-shallit-2000-sums-of-digits-overlaps-palindromes.md",
        "alto",
    ),
    "fuente:allouche-haeseler-peitgen-skordev-1996": (
        "Allouche, von Haeseler, Peitgen y Skordev (1996): autómatas y Pascal",
        "fuentes/allouche-haeseler-peitgen-skordev-1996-pascal-automatas.md",
        "alto",
    ),
    "fuente:gelfond-1968": (
        "Gelfond (1968): funciones q-aditivas y q-multiplicativas (vía fuentes secundarias)",
        "fuentes/gelfond-1968-funciones-q-aditivas.md",
        "medio",
    ),
    "fuente:cuadrado-vedico-lin-2016": (
        "Cuadrado y cubo védicos: Lin (2016) y referencias de Wikipedia",
        "fuentes/cuadrado-vedico-lin-2016-y-referencias-wikipedia.md",
        "medio",
    ),
    "fuente:allouche-shallit-2003": (
        "Allouche y Shallit (2003): Automatic Sequences (libro; sin lectura técnica)",
        "fuentes/allouche-shallit-2003-automatic-sequences-libro.md",
        "alto",
    ),
    "fuente:cobham-1969-semenov-1977": (
        "Teorema de Cobham (1969) y Semenov (1977), vía Wikipedia",
        "fuentes/cobham-1969-semenov-1977-teorema.md",
        "medio",
    ),
}
FUENTES_P8 = [
    f for f in FUENTES if f.split(":")[1].startswith(("allouche", "gelfond", "cuadrado", "cobham"))
]

Rel = list[tuple[str, str, str]]
# id -> (etiqueta, atributos, fuentes adicionales, relaciones con hipótesis)
DATOS: dict[str, tuple[str, dict[str, Any], list[str], Rel]] = {
    "dato:h8-verificado-30-bases": (
        "H8 verificado en las 30 bases de confirmación: M_i = M_j ⇔ (i ≥ k0 y λ(b−1) | j−i)",
        {"valor": "30/30 bases", "unidad": "bases"},
        [BARRIDO, SCRIPTS],
        [(H8, "apoya", "periodo λ(b−1) y arranque k0 coinciden con Carmichael")],
    ),
    "dato:h9-verificado-46-de-46": (
        "H9 verificado: 46/46 pares con las 8 coincidencias iguales a k=1; 32 con M_k ≠ M_1",
        {"valor": "46/46; 32 con M_k distinta de M_1", "unidad": "pares"},
        [BARRIDO, SCRIPTS],
        [(H9, "apoya", "condición suficiente, no necesaria; M_k = M_1 ⇔ λ | k−1")],
    ),
    "dato:h11-abcd1-verificado": (
        "H11 a), b), c1–c3 y d1 verificados exhaustivamente (b = 3..16, 0 discrepancias)",
        {"valor": 0, "unidad": "discrepancias"},
        [EXP, SCRIPTS],
        [(H11, "apoya", "apartados a), b), c1-c3, d1")],
    ),
    "dato:h11-simetria-bloque-costura": (
        "Cuadrado védico simétrico en el bloque 1..m; 2(b−1) celdas asimétricas en la costura "
        "(0,j)/(j,0)",
        {"valor": "2(b-1) celdas asimétricas", "unidad": "celdas"},
        [EXP, SCRIPTS],
        [(H11, "apoya", "c4 y d2 refutadas en lectura literal; consecuencia de a)")],
    ),
    "dato:h12-abc1d-verificado": (
        "H12 a), b), c1 y d) verificados (L=3 rehecho; L=4 solo con el CSV; supermatriz 1000×1000)",
        {"valor": "0 discrepancias", "unidad": "discrepancias"},
        [EXP, SCRIPTS],
        [(H12, "apoya", "apartados a), b), c1, d)")],
    ),
    "dato:h12-e-cifras-transpuesta-offset": (
        "H12 e): transpuesta con offset desalineado: k=1 100 %; k=2/3/4 13,08/52,01/13,11 %. "
        "Con k=1 es 100 % para cualquier offset: n − n_swap = 9·(11(i−j) + o(p−q)) y "
        "mw ≡ w ≡ 1 (mod b−1)",
        {
            "valor": "k=1: 100; k=2: 13.08; k=3: 52.01; k=4: 13.11",
            "unidad": "%",
            "nota": "la explicación «9973 ≡ 1 (mod 9)» del commit 7534fb4 es ERRÓNEA; "
            "la invariancia con k=1 no estaba prevista",
        },
        [EXP, SCRIPTS],
        [(H12, "contradice", "e) refutada con k=1: invariancia no prevista por la teoría")],
    ),
}

NOTAS_HIP: dict[str, tuple[str, str]] = {
    H8: ("confirmada", "Confirmada en las 30 bases de confirmación."),
    H9: ("confirmada", "Condición suficiente, no necesaria (ver H9b)."),
    H11: (
        "confirmada_parcialmente",
        "c4 y d2 refutadas en lectura literal por un fallo de redacción, ya implicado por a).",
    ),
    H12: (
        "confirmada_parcialmente",
        "c2 refutada por no repetir una excepción (fallo de redacción); e) refutada de verdad "
        "con k=1, por una invariancia no prevista.",
    ),
}

NOTA_P8 = (
    "casi todo lo demostrado se sigue de la q-aditividad y de las sucesiones automáticas "
    "(Allouche–Shallit, Gelfond); cuadrado y cubo védicos estudiados (Lin 2016); novedad posible "
    "en RB⁻, offsets no alineados y la formalización con B_L; búsquedas limitadas "
    "(sin MathSciNet ni zbMATH)"
)


def asegurar_nodo(g: Grafo, id_: str, tipo: str, etiqueta: str, **attrs: Any) -> str:
    """Actualiza si existe; si no, comprueba con buscar() y crea. Devuelve el estado."""
    if id_ in g.G:
        g.actualizar(id_, etiqueta=etiqueta, **attrs)
        return "actualizado"
    parecidos = [r for r in g.buscar(etiqueta, tipo=tipo, umbral=0.85) if r[1] != id_]
    if parecidos:
        raise RuntimeError(f"posible duplicado de {id_}: {parecidos}")
    g.nodo(id_, tipo, etiqueta, **attrs)
    return "creado"


def main() -> None:
    g = Grafo.cargar()
    log: list[str] = []
    for id_, (etq, url, fiab) in FUENTES.items():
        est = asegurar_nodo(g, id_, "fuente", etq, url=url, fiabilidad=fiab, sesion=SESION)
        log.append(f"{id_}: {est}")

    for id_, (etq, attrs, fuentes, rels) in DATOS.items():
        log.append(f"{id_}: {asegurar_nodo(g, id_, 'dato', etq, **attrs, **EST)}")
        for f in [VERIF, *fuentes]:
            g.arista(id_, f, "cita", sesion=SESION)
        for h, tipo, nota in rels:
            g.arista(id_, h, tipo, sesion=SESION, nota=nota)
            log.append(f"  {id_} -{tipo}-> {h}")

    for h, (estado, nota) in NOTAS_HIP.items():
        g.actualizar(h, estado=estado, nota=nota, sesion=SESION)
        log.append(f"{h}: estado={estado}")

    log.append(
        f"{H9B}: "
        + asegurar_nodo(
            g,
            H9B,
            "hipotesis",
            "H9b. Las coincidencias D4 con k impar son iguales a las de k=1 si m es impar y "
            "x↦x^k es biyectiva en Z/m, o si m es par y x↦x^k es biyectiva en Z/(m/2)",
            estado="exploratoria",
            origen="generada con los 90 casos del barrido P3; sin confirmar con datos nuevos",
            nota="Las coincidencias D4 con k impar solo dependen del multiconjunto "
            "{2·d^k mod m}. Su carácter necesario se confirmará en b = 37..60.",
            sesion=SESION,
        )
    )
    g.arista(H9B, H9, "deriva_de", sesion=SESION)
    g.arista(H9B, VERIF, "cita", sesion=SESION)
    g.arista(H9B, BARRIDO, "cita", sesion=SESION)

    log.append(
        f"{CONC_AUT}: "
        + asegurar_nodo(
            g,
            CONC_AUT,
            "concepto",
            "Sucesiones automáticas y funciones q-aditivas",
            descripcion="Sucesiones calculables por un autómata finito que lee las cifras en base "
            "b (Cobham); las sumas de cifras son q-aditivas (Gelfond). Marco teórico que cubre "
            "gran parte de lo observado en P7.",
            sesion=SESION,
        )
    )
    for f in FUENTES_P8:
        g.arista(CONC_AUT, f, "cita", sesion=SESION)
    g.arista(H10, CONC_AUT, "depende_de", sesion=SESION)
    g.actualizar(H10, sesion=SESION)  # sigue sin verificar: ningún dato lo confirma aún

    g.actualizar(P8, estado="respondida_provisionalmente", nota=NOTA_P8, sesion=SESION)
    for f in [*FUENTES_P8, VERIF]:
        g.arista(P8, f, "cita", sesion=SESION)

    problemas = g.guardar()
    print("\n".join(log))
    print("Problemas de validación:", problemas)
    print("Resumen:", g.resumen())
    print("Contradicciones:", g.contradicciones())


if __name__ == "__main__":
    main()
