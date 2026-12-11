# Verificación independiente de P12 / H18 (2026-12-11)

Scripts del verificador, archivados sin modificar. Necesitan rutas como argumentos, porque se ejecutaron sobre una copia del código de `prereg/h18`:

- `indep.py`: reimplementación independiente en Python puro. Incluye exp_k concatenado literal, RB⁺ iterado, RB⁻ literal y `reduce_matrix` celda a celda, como en el notebook. Cubre las partes (a)–(d) en las 9 bases.
- `compare_vec.py`: comprueba la reducción vectorizada del script frente a la reducción celda a celda y frente a la vía independiente (327 972 bloques).
- `compare_S.py` / `compare_S.log`: comprueba S celda a celda frente a exp_k literal (42 247 860 celdas, 0 discrepancias).
- `h18.gp`: vía PARI/GP 2.15.4 (b = 4…7 para (a); b = 4…9 para (d)).
- `nulo_dim.py`: modelo nulo de 500 semillas para la «dimensión» de los conjuntos de ceros de la exploración (b = 10).
- `bordes.py`: bordes fuera del dominio (k = 0, n0 = 1, offset = b² + 1, e = 2, b = 2 y 3).
- `rbm_analisis.py`, `rbm_h19_check.py`: análisis de RB⁻ (solo b = 4…13) y comprobación de la ley propuesta para H19.

Informe: `informes/2026-12-11-verificacion-p12.md`.
