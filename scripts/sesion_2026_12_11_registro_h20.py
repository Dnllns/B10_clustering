"""Registra H20 (C2′ en p = 53..113) como VERIFICADA y el corolario (iii). Idempotente.

Uso: .venv/bin/python -m scripts.sesion_2026_12_11_registro_h20
"""

from scripts.grafo import Grafo

SESION = "2026-12-11"
H20 = "hipotesis:h20-c2prima-valores-dft-distintos"
VERIF = "fuente:verificacion-h20-2026-12-11"


def main() -> None:
    g = Grafo.cargar()
    if VERIF in g.G:
        g.actualizar(VERIF, url="informes/2026-12-11-verificacion-h20.md")
    else:
        g.nodo(VERIF, "fuente", "Verificación de H20 (C2′ en primos nuevos) y del corolario (iii)",
               False, url="informes/2026-12-11-verificacion-h20.md", fiabilidad="alto",
               sesion=SESION)  # fmt: skip
    d20 = "dato:h20-c2prima-primos-nuevos"
    attrs = dict(
        valor="15/15 primos (8 con p ≡ 1 y 7 con p ≡ 3 mod 4); P1–P6 por dos vías del script y "
        "por PARI (Kloosterman + nfeltval, 54 237 pares)",
        estado="VERIFICADO",
        verificado=SESION,
        sesion=SESION,
        nota="refinamiento P6 confirmado, aún sin demostración verificada",
    )
    etiqueta = "H20: C2′ y su refinamiento se cumplen en los 15 primos nuevos 53..113"
    if d20 in g.G:
        g.actualizar(d20, etiqueta=etiqueta, **attrs)
    else:
        g.nodo(d20, "dato", etiqueta, False, **attrs)
    for f in ("fuente:experimento-h20", VERIF):
        g.arista(d20, f, "cita")
    g.arista(d20, H20, "apoya")
    g.actualizar(H20, estado="confirmada (15/15) y VERIFICADA", verificado=SESION, sesion=SESION)
    g.actualizar(
        "dato:p11-espectro-cuadrado-vedico",
        nota="(iii) con prueba corta por valoración VERIFICADA; en p = 3, F(2) = 0 y F(1) = p",
    )
    g.arista("dato:p11-espectro-cuadrado-vedico", VERIF, "cita")
    print("Problemas:", g.guardar() or "ninguno")
    print("Resumen:", g.resumen())


if __name__ == "__main__":
    main()
