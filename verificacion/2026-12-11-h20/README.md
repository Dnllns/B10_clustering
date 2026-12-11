# Verificación de H20 (C2′ en p = 53..113) y del corolario de soporte completo (2026-12-11)

Scripts y registros del verificador, archivados sin modificar. Se ejecutaron sobre una copia de c39ad56 (`git archive`).

- `nodo_h20.py`: el nodo del grafo no cambia (predicción, criterio y dominio).
- `pari_h20.py` (salida en `pari_h20_dominio.log`): vía independiente. F(t) por sumas de Kloosterman y valoraciones con `nfinit`/`nfeltval` en los 15 primos y para todo t. P3 en los 54 237 pares.
- `cruce_flint_pari.py`: v_p(N(x)) = v_𝔮(x); |det FLINT| = |norm PARI|; `matriz_mult_rapida` y `base_pi` frente a PARI.
- `huella_y_igualdad.py`: P5 (polinomios mínimos para todo t; huellas en p = 53).
- `corolario.py`: soporte completo de V0 y Vm (exacto y con `fft2`) en p = 3, 5, 7, 11, 13 y 47.
- `bordes.py`: p = 5, p = 3, t = 0 y desplazamiento p.
- `reejecucion.log`: reejecución del script del proyecto.

Versiones: PARI 2.17.2, cypari2 2.2.4, python-flint 0.9.0, gmpy2 2.3.2 y sympy 1.14.0. Wolfram en línea.
Informe: `informes/2026-12-11-verificacion-h20.md`.
