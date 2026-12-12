# ruff: noqa: E501
"""Registra H23 (confirmada y verificada), los teoremas de P18 y el refinamiento P6. Idempotente.

Uso: .venv/bin/python -m scripts.sesion_2026_12_12_registro_p18
"""

from scripts.grafo import Grafo

S = "2026-12-12"
H23 = "hipotesis:h23-dft-compuestos-clases-genericidad"
H20 = "hipotesis:h20-c2prima-valores-dft-distintos"
C2P = "dato:teorema-c2-prima"
DEF = "fuente:definiciones-formales"


def put(g: Grafo, id_: str, tipo: str, etiqueta: str, **attrs) -> None:
    if id_ in g.G:
        g.actualizar(id_, etiqueta=etiqueta, **attrs)
    else:
        g.nodo(id_, tipo, etiqueta, False, **attrs)


def main() -> None:
    g = Grafo.cargar()
    # Fuentes
    VH = "fuente:verificacion-h23-2026-12-12"
    EX = "fuente:experimento-h23"
    BU = "fuente:busquedas-p18-novedad"
    VP = "fuente:verificacion-p6-2026-12-12"
    put(g, VH, "fuente", "Verificación de H23 y de las demostraciones de §14 (P18): informe y scripts",
        url="informes/2026-12-12-verificacion-h23.md; verificacion/2026-12-12-h23/", fiabilidad="alto",
        sesion=S, recomendaciones="Sustituir comprobaciones tautológicas (T1a) por una de realización "
        "{clase(m,a,c)} = clases(m); constancia con muestra estratificada por g o exhaustiva mod l.")  # fmt: skip
    put(g, EX, "fuente", "H23: experimento confirmatorio en 49 módulos compuestos (script y CSV)",
        url="scripts/p18_h23_compuestos.py", fiabilidad="alto", sesion=S,
        nota="datos/p18_h23_resumen.csv, datos/p18_h23_coincidencias.csv; prereg f391dad (etiqueta prereg/h23), exp bda71a2")  # fmt: skip
    put(g, BU, "fuente", "P18: búsquedas de novedad y resultados negativos (DFT del cuadrado védico, H_n)",
        url="fuentes/busquedas-p18-novedad-resultados-negativos.md", fiabilidad="bajo", sesion=S,
        nota="Baja como prueba de ausencia. Más cercano: Shi 2026, Vasyunin, Maier-Rassias, "
        "Dedekind-Knopp; Lewis-Zagier 1903.09470 citado y NO leído.")  # fmt: skip
    put(g, VP, "fuente", "Verificación P6: demostración del refinamiento de C2′",
        url="informes/2026-12-12-verificacion-p6.md; verificacion/2026-12-12-p6/", fiabilidad="alto", sesion=S)  # fmt: skip

    # Hipótesis H23: solo estado y observaciones (prediccion y criterio_refutacion intactos)
    obs = (
        "C1 se lee con m > 1: en m = 1, F(0,0) = 0 y la lectura literal falla (caso trivial; el "
        "preregistro no se cambia). La etiqueta del nodo es más laxa que el atributo dominio. "
        "Cifra correcta del dominio: 49 = 28 + 10 + 8 + 3 (el «46» del mensaje prereg omite C_R). "
        "C1-C3 siguen siendo conjeturas confirmadas con datos nuevos, sin demostrar. Información "
        "adicional del verificador, NO confirmación preregistrada: C1 resiste en los 195 módulos de "
        "su dominio con 1 < m ≤ 500 y en m = 539, 1309 y 2002; C2 y C3 con p, q de 7 a 109; "
        "m = 2k con k no libre de cuadrados (18, 50, 98, 242, 338) no son genéricos, como predice R."
    )
    g.actualizar(H23, estado="confirmada (49/49) y VERIFICADA 2026-12-12", verificado=S, sesion=S,
                 observaciones=obs, prereg="f391dad (prereg/h23); experimento bda71a2; verificación e1b35ab")  # fmt: skip
    for f in (EX, VH):
        g.arista(H23, f, "cita")

    # Datos: teoremas
    nota_not = ("Notación F[g, t] = valor en la clase. Trampa: el par (p, 2) es la clase [1, 2p]; "
                "en m = 69, F(23, 2) = −69 mientras F[23, 2] = 3·23².")  # fmt: skip
    teoremas = {
        "dato:p18-t1-clases": (
            "T1 (P18): F solo depende de la clase (g, t); hay σ(m) clases; fórmula con H_n",
            "F constante en clases; nº de clases = σ(m); F[g,t] por fórmula con H_n",
        ),
        "dato:p18-ld-distribucion-hn": (
            "LD (P18): relación de distribución de H_n, con H_n(0) = −φ(n)/2",
            "H_{qn'}(qs) = q H_{n'}(s) − H_{n'}(q⁻¹ s) (n' > 1); H_n(0) = −φ(n)/2 (n = 2 degenerado)",
        ),
        "dato:p18-herencia": (
            "Corolario de herencia (P18): F de m = n₀·g desde el de n₀",
            "Hipótesis necesarias: g libre de cuadrados, mcd(g, n₀) = 1, n₀ > 1 (5012 fallos fuera). "
            "Inducción sobre los primos de g con LD y Σ_{f|N} μ(f)/f = φ(N)/N",
        ),
        "dato:p18-r-reflexion": (
            "R (P18): H_n(t) + H_n(−t) = −μ(n); antiperiodicidad; m par con μ(m) = 0 y m ≥ 8 no es genérico",
            "TR: F(1, m/2 − t) − F(1, t) = m·μ(m); clases [1,t] y [1,m/2−t] distintas",
        ),
        "dato:p18-p3p": (
            "P3p (P18): m = 3p; F[p,2] = F[1,2p] = 0 si p ≡ 1 (mod 3); F[p,2] = F[1,p] = 3p² si p ≡ 2",
            "Verificado exacto con PARI en los 10 módulos de C_3P y Wolfram (69, 87, 93). "
            + nota_not,
        ),
        "dato:p18-p5q": (
            "P5q (P18): m = 5q, q ≡ ±1 (mod 5): los 4 pares de coincidencias",
            "(q,1)~(q,2), (q,3)~(q,4), (1,q)~(1,2q), (1,3q)~(1,4q); PARI exacto en 95, 145, 155, 205",
        ),
        "dato:p18-lambda-racional": (
            "λ(n) ≤ 2 implica H_n racional (P18)",
            "Demostrado: σ_k(H_n(r)) = H_n(k² r)",
        ),
    }
    for id_, (et, val) in teoremas.items():
        put(g, id_, "dato", et, valor=val, estado="VERIFICADO", verificado=S, sesion=S,
            dominio="demostración en definiciones-formales §14", unidad="teorema")  # fmt: skip
        for f in (VH, DEF):
            g.arista(id_, f, "cita")
        g.arista(id_, H23, "apoya")
    g.arista("dato:p18-herencia", "dato:p18-ld-distribucion-hn", "depende_de")
    g.arista("dato:p18-r-reflexion", "dato:p18-t1-clases", "depende_de")
    for t in ("dato:p18-p3p", "dato:p18-p5q", "dato:p18-herencia", "dato:p18-r-reflexion",
              "dato:p18-ld-distribucion-hn"):  # fmt: skip
        g.arista(t, "dato:p18-t1-clases", "depende_de")
    g.arista(H23, C2P, "deriva_de")  # generaliza C2′ a m compuesto

    # Dato del experimento
    DX = "dato:h23-experimento-49-modulos"
    put(g, DX, "dato", "H23: T1, TR, T3p, T5q, C1, C2 y C3 se cumplen en los 49 módulos nuevos",
        valor="49/49 módulos (28 C_GEN + 10 C_3P + 8 C_5Q + 3 C_R); constancia exhaustiva en los m² pares",
        unidad="módulos", estado="VERIFICADO", verificado=S, sesion=S,
        nota="Reproducido por el verificador con PARI exacto y huellas mod l")  # fmt: skip
    for f in (EX, VH):
        g.arista(DX, f, "cita")
    g.arista(DX, H23, "apoya")

    # Conjetura C1-C3
    CJ = "hipotesis:h23-conjetura-genericidad-c1-c3"
    put(g, CJ, "hipotesis",
        "Conjetura de genericidad C1-C3 (P18): σ(m) valores distintos y sin ceros en m genérico; excepciones 3p y 5q",
        estado="conjetura confirmada con datos nuevos, sin demostrar", sesion=S,
        origen="H23; verificación 2026-12-12",
        enunciado="C1: mcd(m,30)=1 o m=2k (k impar libre de cuadrados, mcd(k,30)=1, k ≥ 7), m > 1 => σ(m) valores distintos y sin ceros. "
        "C2: 3p; C3: 5q")  # fmt: skip
    g.arista(CJ, H23, "deriva_de")
    g.arista(DX, CJ, "apoya")
    g.arista(CJ, VH, "cita")

    # Novedad
    PQ = "pregunta:p18-novedad-dft-compuestos"
    put(g, PQ, "pregunta", "P18: ¿es nueva la DFT del cuadrado védico con m compuesto y las sumas H_n? (abierta)",
        estado="abierta", sesion=S,
        nota="No se halló precedente; no se afirma novedad. Sin MathSciNet/zbMATH/MathOverflow/libros.")  # fmt: skip
    g.arista(PQ, BU, "cita")
    g.arista(H23, PQ, "apoya")

    # P6
    P6 = "dato:teorema-p6-refinamiento-c2prima"
    put(g, P6, "dato", "Teorema P6: 2F(t) − p ≡ −(p/6)·t·(π² − π³) (mod 𝔮^{p+3}) para p ≥ 7",
        valor="demostrado (Gauss/Teichmüller, c_χ, cotas por término); reproducido por 4 vías en p = 7..31 (194 pares)",
        unidad="teorema", estado="VERIFICADO", verificado=S, sesion=S, dominio="p primo ≥ 7",
        bordes="p = 5: v = p + 1; p = 3: v = 2; t = 0: v = 2p − 2",
        nota="Antes: refinamiento confirmado numéricamente en H20 (p = 53..113) sin demostración")  # fmt: skip
    for f in (VP, DEF):
        g.arista(P6, f, "cita")
    g.arista(P6, H20, "apoya")
    g.arista(P6, C2P, "deriva_de")
    g.actualizar(C2P, verificado=S, sesion=S,
                 nota="Refinamiento (π² − π³, mod 𝔮^{p+3}) demostrado y VERIFICADO el 2026-12-12 (dato:teorema-p6-refinamiento-c2prima)")  # fmt: skip
    g.arista(C2P, VP, "cita")
    g.actualizar(
        H20,
        nota_p6="P6 demostrado y VERIFICADO 2026-12-12 (dato:teorema-p6-refinamiento-c2prima)",
        sesion=S,
    )

    OPT = "hipotesis:p6-optimalidad-valoracion"
    put(g, "dato:p6-optimalidad-datos", "dato",
        "P6: la congruencia es óptima (v = p + 3 exacto) en p = 7..31 salvo p = 11 (v = p + 4)",
        valor="v = p + 3 exacto en p = 7..31, p ≠ 11; p = 11: v = p + 4 (11/12 ≡ 0)", unidad="valoración",
        estado="VERIFICADO", verificado=S, sesion=S)  # fmt: skip
    for f in (VP, "fuente:experimento-h20"):
        g.arista("dato:p6-optimalidad-datos", f, "cita")
    g.arista("dato:p6-optimalidad-datos", P6, "deriva_de")
    put(g, OPT, "hipotesis", "P6: explicación de la optimalidad de v = p + 3 (esbozo sin revisar)",
        estado="esbozo sin revisar", sesion=S,
        nota="Los datos están VERIFICADOS en p = 7..31; la explicación general no")  # fmt: skip
    g.arista(OPT, P6, "deriva_de")
    g.arista("dato:p6-optimalidad-datos", OPT, "apoya")
    g.arista(OPT, VP, "cita")

    print("Problemas:", g.guardar() or "ninguno")
    print("Resumen:", g.resumen())


if __name__ == "__main__":
    main()
