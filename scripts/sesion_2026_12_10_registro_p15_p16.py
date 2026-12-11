"""Registra H15 verificada, P16 (pendiente de verificar) y el nodo central «aritmética modular y
grupos cíclicos» (propuesta del usuario, sueño 2). Idempotente.

Uso: .venv/bin/python -m scripts.sesion_2026_12_10_registro_p15_p16
"""

from scripts.grafo import Grafo

SESION = "2026-12-10"
CENTRAL = "concepto:aritmetica-modular-grupos-ciclicos"


def _asegurar(g: Grafo, id_: str, tipo: str, etiqueta: str, **attrs: object) -> None:
    if id_ in g.G:
        g.actualizar(id_, etiqueta=etiqueta, **attrs)
    else:
        g.nodo(id_, tipo, etiqueta, False, **attrs)


FUENTES = [
    ("fuente:verificacion-p15-2026-12-10", "Verificación P15 dígitos de control: informe",
     "informes/2026-12-10-verificacion-p15.md", "alto"),
    ("fuente:experimento-p15", "P15 dígitos de control: experimento (script y CSV)",
     "scripts/p15_digitos_control.py; datos/p15_digitos_control.csv", "alto"),
    ("fuente:luhn", "Algoritmo de Luhn (Wikipedia; ISO/IEC 7812-1 anexo B)",
     "fuentes/luhn-wikipedia-e-iso-iec-7812-1-anexo-b.md", "medio"),
    ("fuente:verhoeff-1969", "Verhoeff 1969, Error detecting decimal codes",
     "fuentes/verhoeff-1969-error-detecting-decimal-codes-y-wikipedia.md", "alto"),
    ("fuente:damm-2004", "Algoritmo de Damm (2004)",
     "fuentes/damm-2004-y-wikipedia-algoritmo-de-damm.md", "medio"),
    ("fuente:gallian-1996", "Gallian 1996, Error detection methods (no leído)",
     "fuentes/gallian-1996-error-detection-methods-no-confirmado.md", "bajo"),
    ("fuente:gmp-perfect-square", "GMP mpz_perfect_square_p: filtro mod 256 y mod 2^24−1",
     "fuentes/gmp-mpz-perfect-square-p-filtro-de-residuos.md", "alto"),
    ("fuente:prueba-del-nueve", "Prueba del nueve (casting out nines) y beejank",
     "fuentes/prueba-del-nueve-casting-out-nines-y-beejank.md", "medio"),
    ("fuente:aporte-usuario-sueno-beejank", "Aporte usuario (sueño 2): beejank y grupos",
     "fuentes/aporte-usuario-sueno-beejank-grupos-ciclicos-2026-12-10.md", "bajo"),
    ("fuente:script-p16", "P16 filtro de potencias: script y CSV",
     "scripts/p16_filtro_potencias.py; datos/p16_filtro_potencias.csv", "alto"),
]  # fmt: skip


def main() -> None:
    g = Grafo.cargar()
    for fid, et, url, fia in FUENTES:
        _asegurar(g, fid, "fuente", et, url=url, fiabilidad=fia, sesion=SESION)

    # H15
    d15 = "dato:h15-digitos-control"
    _asegurar(
        g, d15, "dato", "H15: los operadores del proyecto no superan a Luhn ni a Verhoeff",
        valor="21/21 tasas; RB⁻ 0,326 adyacente y 0,489 salto (Luhn 0); Verhoeff domina",
        estado="VERIFICADO", verificado=SESION,
        dominio="base 10, L=4, errores solo en la carga",
        matices="la ventaja de RB⁻ en salto = (88/90)/(L−2), se diluye con L; Damm no comparado",
        sesion=SESION,
    )  # fmt: skip
    for f in ("fuente:verificacion-p15-2026-12-10", "fuente:experimento-p15", "fuente:luhn",
              "fuente:verhoeff-1969"):  # fmt: skip
        g.arista(d15, f, "cita")
    g.arista(d15, "hipotesis:h15-digitos-control", "apoya")
    g.actualizar("hipotesis:h15-digitos-control", estado="confirmada",
                 nota="utilidad negativa frente a la referencia", sesion=SESION)  # fmt: skip
    g.arista("hipotesis:h15-digitos-control", "pregunta:p9-aplicaciones", "deriva_de")

    # P16 (pendiente de verificación: hipótesis, no dato)
    h16 = "hipotesis:h16-raiz-digital-potencias-filtro"
    _asegurar(
        g, h16, "hipotesis",
        "H16. Raíces digitales posibles de k-potencias = {x^k mod m}; filtro de no-cuadrados "
        "(55,6 % en base 10; 97,8 % en base 2^24, el que usa GMP)",
        estado="sin_verificar", origen="sueño 2 (beejank) + demostración por restos",
        nota="utilidad real pero conocida: GMP usa mod 2^24−1 (mpn_mod_34lsub1)",
        sesion=SESION,
    )  # fmt: skip
    for f in ("fuente:aporte-usuario-sueno-beejank", "fuente:script-p16",
              "fuente:gmp-perfect-square", "fuente:prueba-del-nueve"):  # fmt: skip
        g.arista(h16, f, "cita")
    g.arista(h16, "pregunta:p9-aplicaciones", "deriva_de")

    # Nodo central
    _asegurar(
        g, CENTRAL, "concepto", "Aritmética modular y grupos cíclicos (nodo central)",
        descripcion="Causa común de los patrones: raíz digital = mod (b−1); 3-6-9 = excluidos "
        "de 2^t mod 9 (H13); periodos de Carmichael (H8); cuadrado védico = tabla de Z_m; "
        "filtros de potencias (H16). Analogías (sin verificar): música mod 12, trifásica.",
        origen="propuesta del usuario (sueño 2), coherente con H8, H13, H14 y H16",
        sesion=SESION,
    )  # fmt: skip
    g.arista(CENTRAL, "fuente:aporte-usuario-sueno-beejank", "cita")
    for c in ("concepto:cuadrado-vedico", "concepto:toro-z-m", "concepto:duplex-vedico",
              "concepto:sucesiones-automaticas"):  # fmt: skip
        g.arista(c, CENTRAL, "depende_de")
    for h in ("hipotesis:h8-periodo-carmichael", "hipotesis:h13-duplicar-base",
              "hipotesis:h14-rb-resta-transpuesta", h16):  # fmt: skip
        g.arista(h, CENTRAL, "depende_de")
    g.arista("proyecto:simetrias-aritmeticas-primos", CENTRAL, "depende_de")
    print("Problemas:", g.guardar() or "ninguno")
    print("Resumen:", g.resumen())


if __name__ == "__main__":
    main()
