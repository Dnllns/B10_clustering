# Verificación de H17 y de las demostraciones C1′ y C2′ (2026-12-11)

Scripts del verificador, archivados sin modificar. Necesitan rutas como argumentos, porque se ejecutaron sobre copias del código.

- `nodo_h17.py`, `v7_pred_grafo.py`: procedimiento del preregistro y predicciones del nodo del grafo en 6 versiones.
- `v1_rangos.py`: rangos de V0 y Vm con `matrank` de PARI y `DomainMatrix` de sympy, para m = 1..60.
- `v9_c1prima.py`: C1′, con [V0;𝟙], [Vm;V0], [Vm;z_q], [Vm;𝟙] y la generalización V_g (9 valores de g).
- `v2_c2_pari.py`: C2, C3 y C2′ exactos en Q(ζ_p), con `nfinit`/`idealval` de PARI.
- `v3_l3_exacto.py`: L3, exacto en Q(ζ_{p(p−1)}) con caracteres complejos (14 primos).
- `v4_stickelberger_exacto.py`, `v5_padico.py`: L4 (Stickelberger) y L5, por la vía exacta y por la p-ádica con `teichmuller`.
- `v6_props.py`: proposiciones A y B.
- `v8_refinamiento.py`: refinamiento 2F − p ≡ −(p/6)·t·(π² − π³) (mod 𝔮^{p+3}).
- `copia_demostraciones.py`: reproducción del CSV de demostraciones (idéntico byte a byte).

Versiones: PARI 2.17.2, python-flint 0.9.0, gmpy2 2.3.2, sympy 1.14.0, mpmath 1.3.0 y Wolfram.
Informe: `informes/2026-12-11-verificacion-h17-c1-c2.md`.
