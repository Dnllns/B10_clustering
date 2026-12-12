"""Registra H22 (RB⁻ sobre los primos) como VERIFICADA y sus resultados. Idempotente.

Uso: .venv/bin/python -m scripts.sesion_2026_12_12_registro_h22
"""

from scripts.grafo import Grafo

SESION = "2026-12-12"
INFORME = "informes/2026-12-12-verificacion-h22.md"
H22 = "hipotesis:h22-rb-resta-primos-primera-cifra"
H7B = "hipotesis:h7b-filtro-unilateral"
P5 = "pregunta:p5-aporta-sobre-rueda"
FICHA = "fuente:primera-cifra-primos"
VERIF = "fuente:verificacion-h22-2026-12-12"
EXPERIMENTO = "fuente:experimento-h22"
SCRIPT = "scripts/p17_h22_rb_resta_primos.py"


def _dato(g: Grafo, id_: str, etiqueta: str, **attrs) -> None:
    if id_ in g.G:
        g.actualizar(id_, etiqueta=etiqueta, **attrs)
    else:
        g.nodo(id_, "dato", etiqueta, False, **attrs)


def main() -> None:
    g = Grafo.cargar()
    if VERIF in g.G:
        g.actualizar(VERIF, url=INFORME)
    else:
        g.nodo(VERIF, "fuente", "Verificación de H22 (RB⁻ sobre los primos)", False,
               url=INFORME, fiabilidad="alto", sesion=SESION)  # fmt: skip
    if EXPERIMENTO not in g.G:
        g.nodo(EXPERIMENTO, "fuente", "Experimento H22 (script y CSV de P17)", False,
               url=SCRIPT, fiabilidad="alto", sesion=SESION)  # fmt: skip

    # 1. Hipótesis: solo estado y atributos de verificación (preregistro intacto)
    g.actualizar(H22, estado="confirmada (10/10) y VERIFICADA", verificado=SESION,
                 informe_verificacion=INFORME, sesion=SESION)  # fmt: skip

    # 2. Dato principal
    d = "dato:h22-rb-resta-primos-verificada"
    _dato(g, d, "H22 VERIFICADA: RB⁻ sobre los primos",
          valor="RB⁻(p) = (2L − p) mod m para p > m; las frecuencias de RB⁻ sobre los primos "
          "oscilan con periodo 1 en log_b N salvo si m = 2^a (dicotomía exacta, comprobada en "
          "m ≤ 1024); los filtros de RB⁻ son la rueda mod m; recuentos por PARI y criba propia "
          "hasta 1,42·10⁹ (π = 71 080 813 en N = 1 423 082 304, también en Wolfram)",
          estado="VERIFICADO", verificado=SESION, sesion=SESION,
          nota="basta el TNP en progresiones con módulo fijo, sin Siegel–Walfisz")  # fmt: skip
    for f in (EXPERIMENTO, VERIF, FICHA):
        g.arista(d, f, "cita")
    g.arista(d, H22, "apoya")
    g.arista(d, H7B, "apoya", nota="evidencia de que RB⁻ no da un filtro mejor que la rueda")

    # 3. Base 10: 1/9 y 5/9
    d2 = "dato:primera-cifra-primos-base10-limites-1-9-5-9"
    _dato(g, d2, "Base 10: liminf y limsup de π_{10,1}(x)/π(x) = 1/9 y 5/9, como los enteros",
          valor="k = 7: 0,1204 y 0,5399; k = 9: 0,1181 y 0,5434; k = 12: 0,1162 y 0,5466; "
          "li con k = 10⁴: 0,11112 y 0,55555",
          estado="VERIFICADO", verificado=SESION, sesion=SESION,
          nota="contradice la afirmación de Glunz (1/5 y 1/2), errónea")  # fmt: skip
    for f in (EXPERIMENTO, VERIF, FICHA):
        g.arista(d2, f, "cita")
    g.arista(d2, H22, "apoya")
    g.actualizar(FICHA, afirmacion_glunz="afirmación 1/5–1/2 ERRÓNEA; fiabilidad baja para esa "
                 f"afirmación (ver {d2}); 1/9 y 5/9 verificados el {SESION}",
                 sesion=SESION)  # fmt: skip

    # 4. Resultado negativo: contraste χ²
    d3 = "dato:h22-chi2-multinomial-no-calibrado-primos"
    _dato(g, d3, "Negativo: el χ² con nulo multinomial no está calibrado para los primos",
          valor="los primos son infradispersos respecto al nulo multinomial; los p-valores "
          "(log10_p = -inf por subdesbordamiento de scipy; reales de −1,8·10⁵ a −4,8·10⁶) "
          "son solo descriptivos, no inferenciales",
          estado="VERIFICADO", verificado=SESION, sesion=SESION)  # fmt: skip
    for f in (EXPERIMENTO, VERIF):
        g.arista(d3, f, "cita")
    g.arista(d3, H22, "apoya", nota="limitación del contraste, no refuta H22")

    # 5. Pregunta P5
    g.actualizar(P5, nota_h22=f"RB⁻ queda descartado como fuente de filtro (ver {d}); "
                 "su estado no cambia", sesion=SESION)  # fmt: skip
    g.arista(P5, d, "cita")

    print("Problemas:", g.guardar() or "ninguno")
    print("Resumen:", g.resumen())


if __name__ == "__main__":
    main()
