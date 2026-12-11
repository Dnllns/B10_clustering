"""Registra P11 y P16 tras su verificación (2026-12-11). Idempotente.

Datos verificados (VERIFICADO por el verificador):
- H16: P16, raíces digitales posibles de potencias y filtro de no cuadrados de GMP;
- P11 (i)–(v);
- H17: C1 confirmada; C2 refutada en p = 5;
- teoremas C1′ y C2′.

H20 queda como hipótesis confirmada y pendiente de verificación; se actualiza en otro paso.
No se tocan la predicción ni el criterio de refutación de ninguna hipótesis.

Uso: .venv/bin/python -m scripts.sesion_2026_12_11_registro_p11
"""

from scripts.grafo import Grafo

SESION = "2026-12-11"
H16 = "hipotesis:h16-raiz-digital-potencias-filtro"
H17 = "hipotesis:h17-cuadrado-vedico-rango-valores"
H20 = "hipotesis:h20-c2prima-valores-dft-distintos"
CENTRAL = "concepto:aritmetica-modular-grupos-ciclicos"


def _asegurar(g: Grafo, id_: str, tipo: str, etiqueta: str, **attrs: object) -> None:
    if id_ in g.G:
        g.actualizar(id_, etiqueta=etiqueta, **attrs)
    else:
        g.nodo(id_, tipo, etiqueta, False, **attrs)


FUENTES = [
    ("fuente:verificacion-p11-p16-2026-12-11", "Verificación de la exploración de P11 y de P16",
     "informes/2026-12-11-verificacion-p11-p16.md", "alto"),
    ("fuente:verificacion-h17-2026-12-11", "Verificación de H17 y de las demostraciones C1′ y C2′",
     "informes/2026-12-11-verificacion-h17-c1-c2.md", "alto"),
    ("fuente:experimento-p11-exploracion", "P11 exploración espectral (b = 10, 12): script y CSV",
     "scripts/p11_exploracion_espectral.py; datos/p11_exploracion_espectral_dft.csv", "alto"),
    ("fuente:experimento-h17", "H17 rango y valores de la DFT: script y CSV (prereg/h17)",
     "scripts/p11_h17_rango_valores.py; datos/p11_h17_rango_valores.csv", "alto"),
    ("fuente:demostraciones-c1-c2", "Demostraciones de C1′ y C2′ (593/593 comprobaciones)",
     "scripts/p11_demostraciones_c1_c2.py; datos/p11_demostraciones_c1_c2.csv", "alto"),
    ("fuente:experimento-h20", "H20 (C2′) en p = 53..113: script y CSV (prereg/h20)",
     "scripts/p11_h20_c2prima.py; datos/p11_h20_c2prima.csv", "alto"),
    ("fuente:definiciones-formales-p11", "Definiciones formales §13: P11 con enunciados y pruebas",
     "informes/definiciones-formales.md", "alto"),
    ("fuente:shi-2026", "Shi 2026, rango de la matriz de multiplicación modular (preprint)",
     "fuentes/shi-2026-rango-matriz-multiplicacion-modular.md", "medio"),
    ("fuente:fischer-1992", "Fischer 1992, distinción de sumas de Kloosterman (vía secundarias)",
     "fuentes/fischer-1992-distinctness-kloosterman-sums-via-secundarias.md", "medio"),
    ("fuente:hur-lubberts-2014", "Hur–Lubberts 2014, generalizaciones del determinante de Maillet",
     "fuentes/hur-lubberts-2014-generalizations-maillet-determinant.md", "alto"),
    ("fuente:carlitz-olson-1955", "Carlitz–Olson 1955, determinante de Maillet (vía secundarias)",
     "fuentes/carlitz-olson-1955-maillet-determinant-via-fuentes-secundarias.md", "bajo"),
]  # fmt: skip


def main() -> None:
    g = Grafo.cargar()
    for fid, et, url, fia in FUENTES:
        _asegurar(g, fid, "fuente", et, url=url, fiabilidad=fia, sesion=SESION)

    # P16 / H16: verificada (informe p11-p16)
    d16 = "dato:h16-raiz-digital-potencias"
    _asegurar(
        g, d16, "dato",
        "H16: raíces digitales posibles de k-potencias = {x^k mod m}; filtros de cuadrados",
        valor="68/68 filas (bases 3..36); rechazo mod 9 = 5/9, mod 256 = 212/256, "
        "mod 2^24−1 = 0,978190, combinado = 0,996251; GMP 32 bits usa 9·5·7·13·17 (95,66 %)",
        estado="VERIFICADO", verificado=SESION,
        nota="utilidad real pero conocida: segundo filtro de mpz_perfect_square_p de GMP",
        sesion=SESION,
    )  # fmt: skip
    for f in ("fuente:verificacion-p11-p16-2026-12-11", "fuente:script-p16",
              "fuente:gmp-perfect-square"):  # fmt: skip
        g.arista(d16, f, "cita")
    g.arista(d16, H16, "apoya")
    g.actualizar(H16, estado="confirmada", verificado=SESION, sesion=SESION,
                 nota="VERIFICADA; utilidad real pero conocida (GMP)")  # fmt: skip

    # P11 (i)–(v): datos verificados
    d_esp = "dato:p11-espectro-cuadrado-vedico"
    _asegurar(
        g, d_esp, "dato",
        "P11: DFT del cuadrado védico: F real, invariante (ua, u⁻¹c), reflexión con suma de "
        "Ramanujan, soporte completo (p ≥ 5), bloques por caracteres, D4 toroidal",
        valor="(i) todo m; (ii) F(a,c)+F(a,−c) = ∓m·c_m(a), c unidad; (iii) p ≥ 5 (p = 3 "
        "falla); (iv) pares ±σ y bloques nulos de caracteres pares no principales; (v) energía "
        "solo en A1 ⊕ B_diag con D4 toroidal (falso con D4 visual)",
        estado="VERIFICADO", verificado=SESION,
        dominio="(i), (ii), (iv), (v): todo m; (iii): p primo ≥ 5",
        nota="la prueba corta de (iii) por valoración está en verificación con H20",
        sesion=SESION,
    )  # fmt: skip
    for f in ("fuente:verificacion-p11-p16-2026-12-11", "fuente:experimento-p11-exploracion",
              "fuente:definiciones-formales-p11"):  # fmt: skip
        g.arista(d_esp, f, "cita")
    g.arista(d_esp, "concepto:cuadrado-vedico", "depende_de")
    g.arista(d_esp, CENTRAL, "depende_de")
    g.arista(d_esp, "pregunta:p7-estructura-general", "apoya")

    # H17: C1 confirmada; C2 refutada en p = 5 (sin tocar prediccion ni criterio)
    d17a = "dato:h17-c1-confirmada"
    _asegurar(
        g, d17a, "dato",
        "H17-C1: rango(Vm) = ⌊(m−1)/2⌋ + d(m) confirmado en 55/55 valores de m (4..60)",
        valor="55/55 (PARI, sympy y Wolfram); con m arbitrario depende de Shi 2026 (preprint)",
        estado="VERIFICADO", verificado=SESION, sesion=SESION,
    )  # fmt: skip
    d17b = "dato:h17-c2-refutada-p5"
    _asegurar(
        g, d17b, "dato",
        "H17-C2 refutada en p = 5: F(1) = F(2) = 5φ y F(3) = F(4), exacto en Z[ζ5]",
        valor="11/12 primos cumplen; p = 5 falla de forma literal y genuina (gap 3,9e-61); "
        "excepción estructural: ω y ω⁻¹ empatan en valoración (2p − 4 = p + 1)",
        estado="VERIFICADO", verificado=SESION,
        nota="«C2 ⇔ grado (p−1)/2» es falso salvo p ≡ 3 mod 4; «salvo si F(t) = p/2» es "
        "imposible (no entero algebraico)",
        sesion=SESION,
    )  # fmt: skip
    for d in (d17a, d17b):
        for f in ("fuente:experimento-h17", "fuente:verificacion-h17-2026-12-11",
                  "fuente:verificacion-p11-p16-2026-12-11"):  # fmt: skip
            g.arista(d, f, "cita")
    g.arista(d17a, H17, "apoya")
    g.arista(d17b, H17, "contradice")
    g.arista(H20, d17b, "deriva_de")
    g.actualizar(H17, estado="parcial: C1 confirmada, C2 refutada (p = 5)", verificado=SESION,
                 sesion=SESION)  # fmt: skip

    # Teoremas C1′ y C2′
    c1p = "dato:teorema-c1-prima"
    _asegurar(
        g, c1p, "dato",
        "Teorema C1′: fila(Vm) = fila(V0) ⊕ ⟨𝟙⟩, rango(Vm) = rango(V0) + 1 (todo m ≥ 1)",
        valor="demostrado; con Shi (2026) da C1 para todo m; V_g: +1 ⇔ g ∉ {0, m/2} (m ≥ 2)",
        estado="VERIFICADO", verificado=SESION,
        novedad="baja: especialización del determinante de semigrupo (Steinberg 2021)",
        sesion=SESION,
    )  # fmt: skip
    for f in ("fuente:demostraciones-c1-c2", "fuente:verificacion-h17-2026-12-11",
              "fuente:shi-2026"):  # fmt: skip
        g.arista(c1p, f, "cita")
    g.arista(c1p, H17, "apoya")
    c2p = "dato:teorema-c2-prima"
    _asegurar(
        g, c2p, "dato",
        "Teorema C2′: 2F(t) − p ≡ −(p/6)·t·π² (mod 𝔮^{p+2}) para p ≥ 7; los p−1 valores "
        "F(t) son distintos",
        valor="demostrado (L3 + Stickelberger + prueba elemental de Σx^{p+1} ≡ p/12 mod p²); "
        "v_𝔮(F(t) − F(t′)) = p + 1; refinamiento con π² − π³ (mod 𝔮^{p+3})",
        estado="VERIFICADO", verificado=SESION, dominio="p primo ≥ 7 (p = 5 es la excepción)",
        novedad="no publicado; técnica de Wan/Lin (Kloosterman), no corolario",
        utilidad="ninguna frente a Rader/Good–Thomas/Paley",
        sesion=SESION,
    )  # fmt: skip
    for f in ("fuente:demostraciones-c1-c2", "fuente:verificacion-h17-2026-12-11",
              "fuente:fischer-1992", "fuente:hur-lubberts-2014"):  # fmt: skip
        g.arista(c2p, f, "cita")
    g.arista(c2p, H20, "apoya")
    g.arista(H20, c2p, "depende_de")
    g.actualizar(H20, estado="confirmada (15/15), pendiente de verificación", sesion=SESION)
    g.arista(H20, "fuente:experimento-h20", "cita")
    print("Problemas:", g.guardar() or "ninguno")
    print("Resumen:", g.resumen())


if __name__ == "__main__":
    main()
