# Verificación de H22 (RB⁻ sobre los primos) (2026-12-12)

Son los scripts y registros del verificador, archivados sin modificar. Se ejecutaron sobre una copia de `investigacion/p17-literatura-aplicada` (`git archive` de 1ee0c09), sin escribir en el proyecto. No se archiva la copia (21 MB) ni los CSV originales, que son idénticos a los de `datos/`.

- `v1_forma_cerrada.py`: RB⁻ literal propio (§3) frente a (2L − n) mod m. Usa b = 3..40, n aleatorios < 10¹⁸ (semilla 20261212) y las excepciones n = m·b^j.
- `v2_recuentos.py`: PARI `forprime` y una criba segmentada propia de impares, en las 10 bases y toda la rejilla. Los recuentos quedan en `recuentos_v2.npz`.
- `v3_teoria.py`: la dicotomía m = 2^a, comprobada de forma exacta en m = 2..1024.
- `v4_comparar_csv.py`: compara con `datos/p17_h22_*.csv` y recalcula P1–P4.
- `v5_prediccion.py`: li con mpmath (dps = 40) y con `quad`, para las 4316 filas.
- `v6_base10.py`: primera cifra 1 en N = 10^k y N = 2·10^k, que resuelve la contradicción de la ficha.
- `v7_bordes.py`: bases fuera del dominio (3, 4, 10, 31 y 65).
- `v8_tabla_glunz.py`: tabla de densidad logarítmica de Glunz.
- `v9_chi2.py`: χ² y V de Cramér recalculados, con log10 p por mpmath.
- `wolfram.log`, `calidad.log` y `rerun/`: Wolfram, linters y tests, y la reejecución del script del proyecto (reproduce los CSV byte a byte).

Versiones: PARI 2.17.2 (cypari2), python-flint 0.9.0, gmpy2 2.3.2, sympy 1.14.0, mpmath 1.3.0, numpy 2.5.5 y scipy 1.18.1.
Informe: `informes/2026-12-12-verificacion-h22.md`.
