"""Registro en el grafo (2026-12-10) de los resultados R1-R12 de la verificación independiente.

Idempotente: si un nodo existe se actualiza; las aristas se actualizan por (origen, destino, tipo).
Fuente principal: informes/2026-12-10-verificacion-pasos-1-2.md
Uso: .venv/bin/python -m scripts.sesion_2026_12_10_registro_verificados
"""

from typing import Any

from scripts.grafo import Grafo

SESION = "2026-12-10"
VERIF = "fuente:verificacion-2026-12-10"
EST = {"estado": "VERIFICADO", "verificado": SESION, "sesion": SESION}

FUENTES: dict[str, tuple[str, str, str]] = {
    VERIF: (
        "Verificación independiente de los pasos 1 y 2 (2026-12-10)",
        "informes/2026-12-10-verificacion-pasos-1-2.md",
        "alto",
    ),
    "fuente:definiciones-formales": (
        "Definiciones formales (RB, exp_k, S_k, H7-a/b/c)",
        "informes/definiciones-formales.md",
        "alto",
    ),
    "fuente:motor-simetrias": (
        "Motor de simetrías (scripts/simetrias)",
        "scripts/simetrias/",
        "alto",
    ),
    "fuente:emirps-oeis-a006567-conteos": (
        "Emirps: OEIS A006567 y conteos acumulados",
        "fuentes/emirps-oeis-a006567-conteos.md",
        "alto",
    ),
    "fuente:cribas-por-ruedas-pritchard": (
        "Cribas por ruedas (Pritchard, wheel factorization)",
        "fuentes/cribas-por-ruedas-pritchard-wheel-factorization.md",
        "medio",
    ),
    "fuente:mauduit-rivat-2010": (
        "Mauduit y Rivat 2010: suma de cifras de los primos",
        "fuentes/mauduit-rivat-2010-suma-cifras-primos.md",
        "alto",
    ),
    "fuente:raiz-digital-b-1-b-mas-1": (
        "Raíz digital, congruencia y divisibilidad por b−1 y b+1",
        "fuentes/raiz-digital-congruencia-y-divisibilidad-b-1-b-mas-1.md",
        "medio",
    ),
    "fuente:oeis-a003132-a055012": (
        "OEIS A003132 y A055012: sumas de potencias de cifras",
        "fuentes/oeis-a003132-a055012-sumas-potencias-cifras.md",
        "alto",
    ),
}

# id -> (etiqueta, atributos, fuentes del autor, [(hipotesis, tipo, nota)])
H1, H2, H3 = (
    "hipotesis:h1-simetria-diagonal-multibase",
    "hipotesis:h2-paridad-exponente",
    "hipotesis:h3-reflexiones-k2-vs-k3",
)
H4, H5, H6 = (
    "hipotesis:h4-primo-primo-19pct",
    "hipotesis:h5-filtro-multibase",
    "hipotesis:h6-explicacion-d-menos",
)
H7, H7B = "hipotesis:h7-equivale-a-rueda", "hipotesis:h7b-filtro-unilateral"
H8, H9 = "hipotesis:h8-periodo-carmichael", "hipotesis:h9-k-impar-biyeccion"
SIM = "fuente:motor-simetrias"
DEF = "fuente:definiciones-formales"
Rel = list[tuple[str, str, str]]
DATOS: dict[str, tuple[str, dict[str, Any], list[str], Rel]] = {
    "dato:r1-rb-mas-forma-cerrada": (
        "R1: RB⁺_b(n) = 1+((n−1) mod (b−1)) si n > 0, 0 si n = 0; ≡ n (mod b−1)",
        {"valor": "RB+(n) ≡ n mod (b-1)", "unidad": "congruencia"},
        [DEF, "fuente:raiz-digital-b-1-b-mas-1"],
        [],
    ),
    "dato:r2-rb-menos-congruencia": (
        "R2: RB⁻ ≡ 2d₀−S₁ (mod 9); rango {0..9}; no es función de n mod 9",
        {"valor": "RB-(99)=0; RB-(2)=2; RB-(11)=0", "unidad": "congruencia"},
        [DEF],
        [],
    ),
    "dato:r3-rb-mas-exp-k": (
        "R3: RB⁺(exp_k(n)) ≡ S_k(n) (mod b−1); el motor reproduce el notebook",
        {"valor": "k=1..6, 6 bases, n<20000", "unidad": "congruencia"},
        [DEF, SIM, "fuente:oeis-a003132-a055012"],
        [],
    ),
    "dato:r4a-transpuesta-100pct": (
        "R4a: la transpuesta da 100 % de coincidencias para todo k (b=8,10,12,16)",
        {"valor": 100.0, "unidad": "%"},
        [SIM],
        [
            (H1, "apoya", "solo la parte de la diagonal y de las 4 bases"),
            (H6, "apoya", ""),
            (H2, "apoya", ""),
            (H3, "apoya", ""),
        ],
    ),
    "dato:r4b-k-par-dos-celdas": (
        "R4b: con k par fallan exactamente 2 celdas (n = 0 y su imagen)",
        {"valor": 2, "unidad": "celdas"},
        [SIM],
        [(H6, "apoya", ""), (H2, "apoya", ""), (H3, "apoya", "")],
    ),
    "dato:r4c-k3-refl-v-porcentajes": (
        "R4c: k=3, refl_v: 34,3262 / 33,9800 / 9,7126 / 7,0282 % (b=8/10/12/16)",
        {"valor": "34.3262/33.9800/9.7126/7.0282", "unidad": "%"},
        [SIM],
        [
            (H6, "apoya", ""),
            (H2, "apoya", ""),
            (H3, "apoya", ""),
            (H1, "apoya", "solo la parte de la diagonal y de las 4 bases"),
        ],
    ),
    "dato:r4d-coincidencias-identicas-matrices-distintas": (
        "R4d: coincidencias idénticas, matrices distintas (k=3 frente a k=1 en b=12 y 16)",
        {
            "valor": "coincidencias iguales en b=12,16; no en b=8,10; M3≠M1",
            "unidad": "cualitativo",
        },
        [SIM],
        [],
    ),
    "dato:r5-lema-alineacion": (
        "R5: lema de alineación; n₀=1: transpuesta 12,88 %, refl_v 2,24 %, refl_h 99,04 %",
        {
            "valor": "n0=1: 12.88/2.24/99.04; n0=100 refl_v 100; RB- n0=0 transpuesta 17.72",
            "unidad": "%",
        },
        [SIM, DEF],
        [(H6, "apoya", ""), (H2, "apoya", ""), (H3, "apoya", "")],
    ),
    "dato:r6-k-validos-s-k-mod-m": (
        "R6: k válidos para que S_k mod m sea función de n mod m",
        {
            "valor": "b=8:{1,7,13}; b=10:{1}; b=12:{1,11}; b=16:{1,5,9,13} (k<=13)",
            "unidad": "conjunto de k",
        },
        [DEF],
        [(H7, "contradice", "la etiqueta 'solo Σd (k=1)' es falsa")],
    ),
    "dato:r6b-korselt-k-ge-2": (
        "R6′: equivalencia de Korselt válida solo para k ≥ 2",
        {
            "valor": "m libre de cuadrados y (q-1)|(k-1), solo k>=2",
            "unidad": "condición",
            "nota": "con k=1 falla en b=5,9,10,13,17,19,21,25,26,28,29,33",
        },
        [DEF],
        [(H7, "contradice", "versión sin restringir k>=2 era errónea")],
    ),
    "dato:r7-h7c-pares-mismas-cifras": (
        "R7: H7-c, si q∤(b−1) hay n, n′ con mismas cifras no nulas, q|n y q∤n′",
        {"valor": "357 pares (b,q), b=3..36, q<40", "unidad": "pares"},
        [DEF],
        [(H7B, "apoya", "")],
    ),
    "dato:r8-candidatas-seis-cifras": (
        "R8: candidatas de seis cifras; permutar grupos de 2 conserva n mod 99; "
        "rotar r cifras da 10^r·n mod 999999",
        {"valor": "ninguna reproduce 237/1862/15560", "unidad": "recuentos"},
        ["fuente:resumen-proyecto-usuario"],
        [
            (H4, "apoya", "T sin identificar; ninguna candidata reproduce las cifras"),
            (H5, "contradice", "sin evidencia de estructura"),
        ],
    ),
    "dato:r9-compatibilidad-19-624": (
        "R9: cifras del usuario compatibles con 19,624 % = (π(10⁶)−2)/(0,4·10⁶)",
        {
            "valor": 19.624,
            "unidad": "%",
            "nota": "p = 0,80 / 0,61 / 0,16; no con 30,68 % ni 23,98 %",
        },
        ["fuente:resumen-proyecto-usuario"],
        [
            (H4, "apoya", "solo en que no hay desviación respecto del control"),
            (H5, "contradice", "sin evidencia de estructura"),
        ],
    ),
    "dato:r10-emirps-acumulados": (
        "R10: emirps acumulados 240/1646/11184/81658 (10⁴..10⁷); π(10⁷) = 664579",
        {"valor": "240/1646/11184/81658; pi(10^7)=664579", "unidad": "conteos"},
        ["fuente:emirps-oeis-a006567-conteos"],
        [],
    ),
    "dato:r11-ruedas-y-e-menos-gamma": (
        "R11: ruedas 1/3, 8/30, 48/210; e^(−γ) = 0,5614594836",
        {"valor": "1/3, 8/30, 48/210; 0.5614594836", "unidad": "fracciones"},
        ["fuente:cribas-por-ruedas-pritchard"],
        [],
    ),
    "dato:r12-derivacion-h8-h9": (
        "R12: predicciones preregistradas de H8 y H9 bien derivadas (34 y 30 entradas)",
        {"valor": "34 y 30 entradas", "unidad": "entradas", "nota": "no se ejecutó el barrido"},
        ["fuente:motor-simetrias"],
        [(H8, "apoya", "derivación correcta"), (H9, "apoya", "derivación correcta")],
    ),
}

NOTA_H7 = (
    "La etiqueta 'solo Σd (k=1)' es falsa (R6, R6′). La reformulación correcta es "
    "H7-a/H7-b/H7-c de informes/definiciones-formales.md."
)
NOTA_H4 = (
    "cifras compatibles con T(p) como entero al azar coprimo con 10 en [0,10⁶); "
    "T sin identificar; ninguna de 19 candidatas la reproduce"
)


def asegurar_nodo(g: Grafo, id_: str, tipo: str, etiqueta: str, **attrs: Any) -> str:
    """Actualiza si existe; si no, comprueba con buscar() y crea."""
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
        log.append(f"{id_}: {asegurar_nodo(g, id_, 'fuente', etq, url=url, fiabilidad=fiab)}")

    log.append(
        "hipotesis:h7b-filtro-unilateral: "
        + asegurar_nodo(
            g,
            H7B,
            "hipotesis",
            "H7b: las reducciones de cifras no permiten un filtro unilateral "
            "más allá de una rueda con los primos de b, b−1 y b+1",
            estado="sin_verificar",
            sesion=SESION,
            descripcion="Un filtro 'si S_k = v entonces n es compuesto' no existe salvo el "
            "de una rueda; heurísticamente claro tras H7-c (R7), sin demostrar.",
        )
    )
    for id_, (etq, attrs, fuentes, rels) in DATOS.items():
        est = dict(EST)
        log.append(f"{id_}: {asegurar_nodo(g, id_, 'dato', etq, **attrs, **est)}")
        g.arista(id_, VERIF, "cita", sesion=SESION)
        for f in fuentes:
            g.arista(id_, f, "cita", sesion=SESION)
        for h, tipo, nota in rels:
            g.arista(id_, h, tipo, sesion=SESION, **({"nota": nota} if nota else {}))
            log.append(f"  {id_} -{tipo}-> {h}")

    g.actualizar(H7, estado="refutada_parcialmente", nota=NOTA_H7, sesion=SESION)
    g.actualizar(H4, estado="compatible_con_control", nota=NOTA_H4, sesion=SESION)
    for p in ("pregunta:p1-formalizacion", "pregunta:p2-motor"):
        g.actualizar(p, estado="respondida", sesion=SESION)
        g.arista(p, VERIF, "cita", sesion=SESION)
    for h in (H8, H9):
        g.actualizar(h, sesion=SESION)  # sin tocar estado, prediccion ni criterio_refutacion

    # Scripts de la verificación independiente (evidencia archivada), fuente de R8-R11.
    scripts_verif = "fuente:scripts-verificacion-2026-12-10"
    asegurar_nodo(
        g,
        scripts_verif,
        "fuente",
        "Scripts de la verificación independiente de los pasos 1 y 2",
        url="verificacion/2026-12-10-pasos-1-2/",
        fiabilidad="alto",
        sesion=SESION,
    )
    for d in (
        "dato:r8-candidatas-seis-cifras",
        "dato:r9-compatibilidad-19-624",
        "dato:r10-emirps-acumulados",
        "dato:r11-ruedas-y-e-menos-gamma",
    ):
        g.arista(d, scripts_verif, "cita", sesion=SESION)

    problemas = g.guardar()
    print("\n".join(log))
    print("Problemas de validación:", problemas)
    print("Resumen:", g.resumen())
    print("Contradicciones:", g.contradicciones())


if __name__ == "__main__":
    main()
