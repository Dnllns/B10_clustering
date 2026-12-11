"""Registra P12 tras su verificación (2026-12-11). Idempotente.

Datos VERIFICADOS:
- H18 (reducción por bloques: autosemejanza, ley afín, producto, cajas);
- H19 en el dominio preregistrado (W ∈ {b, 2b});
- autómatas de H10 y H14b;
- resultado negativo: la cláusula de q de H19 falla con algunos W < b.

Se añade H19′ (dominio en W declarado), que es una hipótesis propuesta y no preregistrada. No se
tocan la predicción ni el criterio de refutación de ninguna hipótesis. La fuente de la primera
cifra de los primos la crea el preregistro de H22 (rama p17), así que aquí no se crea.

Uso: .venv/bin/python -m scripts.sesion_2026_12_11_registro_p12
"""

from scripts.grafo import Grafo

SESION = "2026-12-11"
H10 = "hipotesis:h10-automatica"
H14B = "hipotesis:h14b-rb-resta-automatica"
H18 = "hipotesis:h18-reduccion-bloques-autosemejanza"
H19 = "hipotesis:h19-rb-resta-paridad-base"
H19P = "hipotesis:h19prima-dominio-w"
AUTOM = "concepto:sucesiones-automaticas"
CENTRAL = "concepto:aritmetica-modular-grupos-ciclicos"


def _asegurar(g: Grafo, id_: str, tipo: str, etiqueta: str, **attrs: object) -> None:
    if id_ in g.G:
        g.actualizar(id_, etiqueta=etiqueta, **attrs)
    else:
        g.nodo(id_, tipo, etiqueta, False, **attrs)


FUENTES = [
    ("fuente:verificacion-p12-2026-12-11", "Verificación de P12 / H18 (reducción por bloques)",
     "informes/2026-12-11-verificacion-p12.md", "alto"),
    ("fuente:verificacion-h19-automatas-2026-12-11", "Verificación de H19 y de los autómatas",
     "informes/2026-12-11-verificacion-h19-automatas.md", "alto"),
    ("fuente:experimento-p12-exploracion", "P12 exploración (solo b = 10): script",
     "scripts/p12_reduccion_bloques_exploracion.py", "alto"),
    ("fuente:experimento-h18", "H18 reducción por bloques: script y CSV (prereg/h18)",
     "scripts/p12_h18_reduccion.py; datos/p12_h18_reduccion.csv", "alto"),
    ("fuente:experimento-h19", "H19 ley de RB⁻ por paridad: script y CSV (prereg/h19)",
     "scripts/p12_h19_rb_resta_paridad.py; datos/p12_h19_rb_resta_paridad.csv", "alto"),
    ("fuente:automatas-h10-h14b", "Autómatas explícitos de H10 y H14b: script y CSV",
     "scripts/p12_automatas_h10_h14b.py; datos/p12_automatas_h10_h14b.csv", "alto"),
    ("fuente:definiciones-formales-p12", "Definiciones formales §6: leyes de la reducción",
     "informes/definiciones-formales.md", "alto"),
    ("fuente:informe-p12", "Informe de resultados de P12 (reducción e intuición fractal)",
     "informes/2026-12-11-p12-reduccion-bloques-fractal.md", "alto"),
    ("fuente:maynard-2019", "Maynard 2019, primos con cifras restringidas (§1, conteo)",
     "fuentes/maynard-2019-primos-cifras-restringidas.md", "alto"),
    ("fuente:abram-lagarias-2014", "Abram–Lagarias 2014, path sets: dimensión de Hausdorff",
     "fuentes/abram-lagarias-2014-path-set-fractals-dimension-hausdorff.md", "alto"),
    ("fuente:charlier-karki-rigo-2009", "Charlier–Kärki–Rigo 2009, automaticidad multidimensional",
     "fuentes/charlier-karki-rigo-2009-multidimensional-automatic-salon.md", "medio"),
    ("fuente:allouche-shallit-2000-regular", "Allouche–Shallit, regularidad mod m (aplicación)",
     "fuentes/allouche-shallit-2000-regular-mod-m-automatica-aplicacion.md", "medio"),
    ("fuente:steinberg-2021", "Steinberg 2021, determinante de Dedekind–Frobenius de semigrupos",
     "fuentes/steinberg-2021-determinante-dedekind-frobenius-semigrupo.md", "alto"),
    ("fuente:busquedas-p12", "Búsquedas de P12 sin resultados (literatura)",
     "fuentes/busquedas-p12-resultados-negativos.md", "medio"),
]  # fmt: skip


def main() -> None:
    g = Grafo.cargar()
    for fid, et, url, fia in FUENTES:
        _asegurar(g, fid, "fuente", et, url=url, fiabilidad=fia, sesion=SESION)

    d18 = "dato:h18-reduccion-bloques"
    _asegurar(
        g, d18, "dato",
        "H18: reducción por bloques autosemejante (R ≡ T + K_k, iterable); producto con esqueleto "
        "Cantor × Cantor de dimensión 2·log m/log b; cajas exactas",
        valor="81/81; demostraciones para b ≥ 2; N_L(b^s) = A_n·mⁿ + A_n + [s ≥ 1]; base 10: "
        "dimensión límite 1,9085",
        estado="VERIFICADO", verificado=SESION,
        novedad="no nuevo: Gelfond (q-aditividad), Maynard 2019 §1, Abram–Lagarias",
        utilidad="ninguna demostrada",
        matices="ninguna matriz finita tiene dimensión fraccionaria; c = 0 especial en (c); R "
        "de tres valores si b ≡ 3 (mod 4)",
        sesion=SESION,
    )  # fmt: skip
    for f in ("fuente:experimento-h18", "fuente:verificacion-p12-2026-12-11",
              "fuente:definiciones-formales-p12", "fuente:gelfond-1968", "fuente:maynard-2019",
              "fuente:abram-lagarias-2014"):  # fmt: skip
        g.arista(d18, f, "cita")
    g.arista(d18, H18, "apoya")
    g.actualizar(H18, estado="confirmada", verificado=SESION, sesion=SESION)

    d19 = "dato:h19-ley-rb-resta-reduccion"
    _asegurar(
        g, d19, "dato",
        "H19: Σ(c) = A + τ(c); bases impares R = (m−2−T) mod m; bases pares ley a trozos "
        "(dominio preregistrado W ∈ {b, 2b})",
        valor="24/24; teoremas: leyes por celda (b ≥ 5, todo W), argmax único (W ≥ 2), "
        "cláusula de q (W ∈ {b, 2b})",
        estado="VERIFICADO", verificado=SESION,
        novedad="no nuevo (ejercicio elemental sobre un operador propio)",
        utilidad="solo interna: R(c) en O(log c)",
        sesion=SESION,
    )  # fmt: skip
    for f in ("fuente:experimento-h19", "fuente:verificacion-h19-automatas-2026-12-11",
              "fuente:definiciones-formales-p12"):  # fmt: skip
        g.arista(d19, f, "cita")
    g.arista(d19, H19, "apoya")
    g.actualizar(H19, estado="confirmada en el dominio preregistrado", verificado=SESION,
                 sesion=SESION)  # fmt: skip

    dneg = "dato:h19-clausula-q-falla-w-menor-b"
    _asegurar(
        g, dneg, "dato",
        "Resultado negativo: la cláusula de q de H19 falla con algunos W < b (b = 16, W = 10 y "
        "11; b = 30, W = 20)",
        valor="condición de fallo: W² = i·b + j con 4 ≤ j ≤ i+1 (i < (m−1)/2); con W ≥ b sin "
        "fallos en los barridos",
        estado="VERIFICADO", verificado=SESION,
        causa="dominio teórico de H19 sin declarar W (el preregistro no se toca)",
        sesion=SESION,
    )  # fmt: skip
    g.arista(dneg, "fuente:verificacion-h19-automatas-2026-12-11", "cita")
    g.arista(dneg, H19, "contradice")

    _asegurar(
        g, H19P, "hipotesis",
        "H19′. Cláusula de q de H19 con W declarado: teorema si W ∈ {b, 2b}; vale para todo "
        "W ≥ b; falla en algunos W < b",
        origen="verificador de H19 (2026-12-11); propuesta, no preregistrada",
        estado="propuesta: demostrada con W ∈ {b, 2b}, respaldada con W ≥ b",
        prediccion="para todo b par ≥ 6 y todo W ≥ b, (m−1, m−1) es el ajuste afín único "
        "con acierto q",
        criterio_refutacion="algún b par ≥ 6 y W ≥ b donde otra recta (α, β) iguale o supere "
        "el acierto de (m−1, m−1)",
        sesion=SESION,
    )  # fmt: skip
    g.arista(H19P, H19, "deriva_de")
    g.arista(H19P, dneg, "depende_de")

    daut = "dato:automatas-h10-h14b"
    _asegurar(
        g, daut, "dato",
        "H10 y H14b: RB⁺∘S_k, RB⁻, RB⁻∘exp_k y RB⁺∘P son b-automáticas (estados mínimos b, b+1, "
        "≤ b+1, m+2); matrices 2D independientes de e salvo el producto",
        valor="165 comprobaciones, 31 307 426 casos, 0 fallos; núcleo b finito (b = 10: 10, "
        "10, 83, 83, 65, 20)",
        estado="VERIFICADO", verificado=SESION,
        novedad="no nuevo (marco estándar: Allouche–Shallit, Charlier–Kärki–Rigo)",
        utilidad="conceptual (Cobham); la evaluación directa ya es O(log n)",
        sesion=SESION,
    )  # fmt: skip
    fuentes_aut = (
        "fuente:automatas-h10-h14b",
        "fuente:verificacion-h19-automatas-2026-12-11",
        "fuente:allouche-shallit-2000-regular",
        "fuente:charlier-karki-rigo-2009",
    )
    for f in fuentes_aut:
        g.arista(daut, f, "cita")
    for h in (H10, H14B):
        g.arista(daut, h, "apoya")
        g.actualizar(h, estado="confirmada (demostrada por construcción)", verificado=SESION,
                     sesion=SESION)  # fmt: skip
    g.arista(daut, AUTOM, "depende_de")
    g.arista(d18, AUTOM, "depende_de")
    g.arista(d18, CENTRAL, "depende_de")
    g.arista(H18, "fuente:informe-p12", "cita")
    g.arista("pregunta:p7-estructura-general", d18, "depende_de")
    g.arista(d18, "pregunta:p8-novedad", "apoya")
    print("Problemas:", g.guardar() or "ninguno")
    print("Resumen:", g.resumen())


if __name__ == "__main__":
    main()
