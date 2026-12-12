# Verificación de la demostración del refinamiento P6 de C2′ (2026-12-12)

Son los scripts y registros del verificador, archivados sin modificar. Se ejecutaron sobre el commit 09c547b, sin escribir en el proyecto.

- `v1_padico_pari.py`: Z_p[π] en PARI, con su `teichmuller`. Comprueba los pasos 1 y 2, las cotas y el enunciado en p = 5..31.
- `v2_exacto_nf_flint.py`: cálculo exacto en Z[ζ]. Obtiene F(t) por Kloosterman y la valoración con `nfeltval` y con normas de FLINT, en tres convenios de signo.
- `v3_siguiente_orden_y_teich.py`:
  - Teichmüller propio, por Newton con gmpy2, frente al de PARI.
  - u por tres vías.
  - Coeficiente del orden siguiente (optimalidad y caso p = 11).
- `v4_control_negativo_l3.py`: variantes incorrectas de L3, que deben fallar.
- `v5_algebra_sympy.py`: identidades simbólicas, como log(1 + π)².
- `v6_bordes_t.py`: t = 0 y otros representantes de t.
- `v7_wolfram.log`: consultas literales a Wolfram y su salida.
- `versiones.log`: PARI 2.17.2, python-flint 0.9.0, sympy 1.14.0, gmpy2 2.3.2 y Python 3.12.3.

Informe: `informes/2026-12-12-verificacion-p6.md`.
