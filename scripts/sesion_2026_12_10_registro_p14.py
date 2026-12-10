"""Registra H14 verificada (2026-12-10). Idempotente.

Uso: .venv/bin/python -m scripts.sesion_2026_12_10_registro_p14
"""

from scripts.grafo import Grafo

SESION = "2026-12-10"
HID = "hipotesis:h14-rb-resta-transpuesta"
HAUT = "hipotesis:h14b-rb-resta-automatica"
FV = "fuente:verificacion-p14-2026-12-10"
FE = "fuente:experimento-p14"
DID = "dato:h14-confirmada-115-casos"


def _asegurar(g: Grafo, id_: str, tipo: str, etiqueta: str, **attrs: object) -> None:
    if id_ in g.G:
        g.actualizar(id_, etiqueta=etiqueta, **attrs)
    else:
        g.nodo(id_, tipo, etiqueta, False, **attrs)


def main() -> None:
    g = Grafo.cargar()
    _asegurar(
        g,
        FV,
        "fuente",
        "Verificación P14 (RB⁻ resta, transpuesta): informe y scripts",
        url="informes/2026-12-10-verificacion-p14.md",
        fiabilidad="alto",
        sesion=SESION,
    )
    _asegurar(
        g,
        FE,
        "fuente",
        "P14 RB⁻: experimento confirmatorio (script y CSV)",
        url="scripts/p14_rb_resta_h14.py; datos/p14_rb_resta_h14.csv",
        fiabilidad="alto",
        sesion=SESION,
    )
    _asegurar(
        g,
        DID,
        "dato",
        "H14 confirmada y demostrada: transpuesta de RB⁻ por la cifra líder",
        valor="115/115 casos exactos (más 15/15 en la exploración con b=10)",
        estado="VERIFICADO",
        verificado=SESION,
        dominio="k ≥ 1, n0 = 0, w = b^e",
        negativos="k=0 fuera del dominio ((5,1,0): 17 frente a 25); n0≠0 o w≠b^e: no aplica",
        commits="exploración bd1161e; prereg b95f5bc (prereg/h14); exp ba4589b",
        sesion=SESION,
    )
    for f in (FV, FE):
        g.arista(DID, f, "cita")
    g.arista(DID, HID, "apoya")
    g.actualizar(HID, estado="confirmada", nota="confirmada y demostrada para k ≥ 1", sesion=SESION)
    _asegurar(
        g,
        HAUT,
        "hipotesis",
        "H14b. RB⁻ (y RB⁻∘exp_k) es b-automática",
        estado="sin_verificar",
        nota="estado candidato: (L, S mod m, indicador de ceros tras la cifra líder)",
        sesion=SESION,
    )
    g.arista(HAUT, HID, "deriva_de")
    g.arista(HAUT, FV, "cita")
    g.actualizar(
        "pregunta:p8-novedad",
        nota_rb_resta="RB⁻ queda explicada (H14): no es fuente de novedad",
        sesion=SESION,
    )
    print("Problemas:", g.guardar() or "ninguno")
    print("Resumen:", g.resumen())


if __name__ == "__main__":
    main()
