# Verificación de H19 y de los autómatas de H10 y H14b (2026-12-11)

Scripts y registros del verificador, archivados sin modificar. Se ejecutaron sobre una copia de edfafa8 (`git archive`), así que necesitan esa copia en la ruta que usan.

- `h19_indep.py`: pipeline literal propio, con puertos de las celdas 9, 16, 59, 66, 73 y 120 del notebook y sin `scripts.*`. Reproduce las 24 filas del CSV.
- `h19_pari.py`: 6 casos en PARI/GP.
- `h19_identidad.py`: (i) Σ(c) = A + τ(c), por fuerza bruta de F(δ) con m ≤ 60.
- `h19_barrido_W.py`, `h19_barrido_grande.py`: cláusulas de argmax y de q para W de 1 a 4b (b ≤ 64) y hasta W = b² (b ≤ 16). Contraejemplos con W < b.
- `h19_barrido_cota.py`: cota por clases de restos para W ∈ [b, 3b] en los 73 b pares de 6 a 150.
- `h19_bordes.py`: casos de borde (b = 3, n0 = 1, w = b²).
- `automatas_indep.py`: tablas propias, comprobación exhaustiva y minimización de Moore (estados mínimos).
- `automatas_nucleo_b10.py`: finitud del núcleo b (b = 3, 7, 10; k = 1, 2).
- `automatas_2d.py`: «M_e es la esquina de M_{e+1}» y autómata de pares de RB⁻.
- `nodo_grafo.py`: el nodo de H19 no cambia en 6 commits.

Versiones: Python 3.12.3, numpy 2.5.5, sympy 1.14.0, PARI/GP 2.17.2 (cypari2) y Wolfram.
Informe: `informes/2026-12-11-verificacion-h19-automatas.md`.
