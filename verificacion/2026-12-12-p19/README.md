# Verificación de las demostraciones de P19 (2026-12-12)

Son los scripts y registros del verificador, archivados sin modificar. Se ejecutaron sobre el commit 04ec599, sin escribir en el proyecto y sin calcular H_n ni J_n con n > 60 (dominio reservado para la confirmación). Las vías propias no usan `nfeltval` ni la fórmula de Kloosterman del proyecto. Semilla de las muestras aleatorias: 20261212.

- `v1_ep_flint.py`: E𝔓 en Z[η_n]/(π_p³) ≅ F_p[x]/(Φ_{n′}³), desde la definición. 28/28 casos (n, p) de n ≤ 60, todo r. También el control sin el término π² y p = 3 fuera de dominio.
- `v1b_ep_pari.py`: E𝔓 por p-integralidad de R/π_p³ en PARI, en 12 casos (35/7, 55/11, 42/7, 60/5…).
- `v2_lj.py`: lema J por dos vías (π²·J en F_p[t]/(t^{p−1}) y PARI exacto), p = 5..59, todo s.
- `v2b_O2_formal.py` y `v2c_coef480.py`: desarrollo formal y comparación de la congruencia J_p(s) − J_p(0) ≡ −(s²/480)·π_p⁴ (mod 𝔮⁵), p = 11..59.
- `v3_s2_s3.py`: cotas de conjugados, tabla de C_p y q mínimo (mpmath, gmpy2, sympy).
- `v3b_huellas.py`: corolarios 2p y 3p, distinción exacta con huellas mod ℓ.
- `v4_pruebas_cortas.py`: LK, G1–G4, RC1 (rangos con `matrank`), RC3, RC4, M1, M2, LJ1, LD₂ y SA.
- `v5_csv.py` y `v5b_tol.py`: muestra estratificada de los CSV (por n, unidad/no unidad y tarea).
- `v6_mutaciones.py`: 9 mutaciones de `test_p19.py`, todas detectadas; inspección de la guarda `_dominio`.
- `v7_dominios_O.py`: solapamiento de los dominios de O1–O6 con H23 y con los teoremas (solo índices, sin valores).
- `pytest_p19.log`, `wolfram.log`, `versiones.log` (Python 3.12.3, python-flint 0.9.0, PARI 2.17.2, mpmath 1.3.0, sympy 1.14.0, numpy 2.5.5, gmpy2 2.3.2).

Informe: `informes/2026-12-12-verificacion-p19.md`.
