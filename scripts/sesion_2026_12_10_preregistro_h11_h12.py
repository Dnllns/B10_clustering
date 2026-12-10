"""Preregistro (2026-12-10) de H11 y H12 ANTES de ejecutar los experimentos de P7.

H11 · cuadrado y cubo védicos dentro del motor (producto de cifras + RB⁺).
H12 · las matrices son aplanados 2D de un tensor de L ejes (uno por cifra); sus simetrías
      se heredan del grupo hiperoctaédrico B_L (permutar ejes + complementar cifras).
Las predicciones se derivan de las definiciones; no se ha ejecutado ningún experimento.
Uso: .venv/bin/python -m scripts.sesion_2026_12_10_preregistro_h11_h12
"""

from scripts.grafo import Grafo

SESION = "2026-12-10"
FUENTE_USUARIO = "fuente:aporte-usuario-raiz-vedica"

H11 = {
    "etiqueta": "H11. Producto de cifras + RB⁺ en matriz b×b (n0=0) contiene el cuadrado "
    "védico de Z/(b−1) y, en un cubo b×b×b, el cubo védico, con 'costuras' por los ceros "
    "a la izquierda",
    "prediccion": {
        "a_matriz": "Para todo b en 3..16: M[i][j] = RB⁺(i·j) si i ≥ 1; M[0][j] = RB⁺(j) "
        "(fila 0 = identidad, no ceros). Igualdad exacta en todas las celdas.",
        "b_cubo": "T[a][c][e] (n = a·b²+c·b+e) = RB⁺(a·c·e) si a ≥ 1; RB⁺(c·e) si a=0, "
        "c ≥ 1; RB⁺(e) si a=c=0. Igualdad exacta.",
        "c_simetrias_b10": "En el bloque i,j ∈ 1..9 de b=10: fila 9 = todo 9; filas 3 y 6 ⊂ "
        "{3,6,9}; M[9−i][j] = M[i][9−j] para i,j ∈ 1..8 (fila 9−i = fila i invertida); "
        "M simétrica (M = Mᵀ) en todo el b×b.",
        "d_general": "Para todo b: M[m−i][j] = M[i][m−j] con m=b−1 e i,j ∈ 1..m−1; "
        "la fila m es constante = m.",
    },
    "criterio_refutacion": "Cualquier celda que no cumpla a), b), c) o d) en las bases "
    "indicadas (comprobación exhaustiva, sin muestreo).",
}

H12 = {
    "etiqueta": "H12. Las matrices y supermatrices de exp_k + RB⁺ son aplanados de un tensor "
    "T[d_1..d_L] = RB⁺(Σ d_i^k); sus simetrías se heredan de B_L (permutar ejes y "
    "complementar cifras d → b−1−d), lo que predice las simetrías de cualquier aplanado",
    "prediccion": {
        "a_permutaciones": "Para L=3,4, b ∈ {5,7,8,10}, k=1..4: T es invariante bajo las L! "
        "permutaciones de ejes (100 %).",
        "b_complemento_k_par": "k par: complementar cualquier subconjunto no vacío A de ejes "
        "deja T invariante salvo exactamente 2 celdas (el origen 0…0 y su imagen), por la "
        "convención RB⁺(0)=0.",
        "c_complemento_k_impar": "k impar: complementar TODOS los ejes lleva la clase s a −s "
        "(mod b−1) en todas las celdas salvo el origen y su imagen; la coincidencia es la "
        "fracción de celdas con 2·S_k ≡ 0 (mod b−1).",
        "d_supermatriz": "Supermatriz b=10, bloques 100×100, mw=mh=10, offset=10⁴, n0=0 "
        "(imagen 1000×1000 = tensor de 6 cifras): transpuesta global 100 % para k=1..4; "
        "con k=2 y k=4, las otras 6 transformaciones de D4 fallan en exactamente 2 celdas; "
        "intercambiar bloques (p,q)↔(q,p) sin transponer su interior también es 100 % "
        "(permutación de ejes).",
        "e_desalineado": "Con offset no múltiplo de 10⁴ (p. ej. 9973) se pierde la "
        "garantía: la transpuesta global baja de 100 %.",
    },
    "criterio_refutacion": "Cualquier caso de a)-d) con un número de discrepancias distinto "
    "del predicho, o e) con transpuesta global al 100 %.",
}


def main() -> None:
    g = Grafo.cargar()
    if FUENTE_USUARIO not in g.G:
        g.nodo(
            FUENTE_USUARIO,
            "fuente",
            "Aporte del usuario: raíz védica, cuadrado védico y 3D (2026-12-10)",
            url="fuentes/aporte-usuario-raiz-vedica-2026-12-10.md",
            fiabilidad="bajo",
            nota="fiabilidad baja como evidencia; alta como origen de hipótesis",
            sesion=SESION,
        )
    conceptos = {
        "concepto:cuadrado-vedico": "Cuadrado védico: dr(i·j) en Z₉×Z₉ (tabla de "
        "multiplicar de Z/9 con 9 en lugar de 0)",
        "concepto:toro-z-m": "Toro Z_m×Z_m como espacio natural de tablas periódicas mod m",
        "concepto:duplex-vedico": "Dúplex védico: D(a)=a², D(a,b)=2ab, D(a,b,c)=2ac+b² "
        "(autoconvolución de las cifras; raíz cuadrada cifra a cifra)",
    }
    for cid, et in conceptos.items():
        if cid not in g.G:
            g.nodo(cid, "concepto", et, sesion=SESION)
        g.arista(cid, FUENTE_USUARIO, "cita")
    if "pregunta:p10-duplex" not in g.G:
        g.nodo(
            "pregunta:p10-duplex",
            "pregunta",
            "P10. ¿Qué relación concreta hay entre el dúplex védico (autoconvolución de "
            "cifras) y las tablas de simetría del proyecto?",
            linea="estructural",
            estado="abierta",
            sesion=SESION,
        )
    g.arista("pregunta:p10-duplex", "concepto:duplex-vedico", "depende_de")
    g.arista("pregunta:p10-duplex", "proyecto:simetrias-aritmeticas-primos", "deriva_de")

    for hid, h, conceptos_h in [
        ("hipotesis:h11-cuadrado-vedico", H11, ["concepto:cuadrado-vedico", "concepto:toro-z-m"]),
        ("hipotesis:h12-tensor-hiperoctaedrico", H12, ["concepto:toro-z-m"]),
    ]:
        if hid in g.G:
            raise SystemExit(f"{hid} ya existe: un preregistro no se sobrescribe")
        g.nodo(
            hid,
            "hipotesis",
            h["etiqueta"],
            origen="intuición del usuario + derivación del asistente; sin verificar",
            estado="preregistrada",
            prediccion=h["prediccion"],
            criterio_refutacion=h["criterio_refutacion"],
            sesion=SESION,
        )
        g.arista(hid, FUENTE_USUARIO, "cita")
        g.arista(hid, "fuente:notebook-b10", "cita")
        g.arista("pregunta:p7-estructura-general", hid, "depende_de")
        for c in conceptos_h:
            g.arista(hid, c, "depende_de")
    g.arista(
        "hipotesis:h12-tensor-hiperoctaedrico", "hipotesis:h6-explicacion-d-menos", "deriva_de"
    )
    print("Problemas:", g.guardar() or "ninguno")
    print("Resumen:", g.resumen())


if __name__ == "__main__":
    main()
