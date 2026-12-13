# Verificación del resultado de H24 (2026-12-13)

Scripts y registros del verificador, archivados sin modificar. Se ejecutaron sobre el commit 444db95, sin escribir en el proyecto y sin importar código del proyecto.

- `nucleo_v.py`: núcleo propio (V0, clases (g, t), huellas en F_ℓ con ℓ ∈ (2¹⁹, 2²¹), distintos de los del script).
- `todos.py`, `todos.csv` y `todos.log`: barrido exhaustivo de los 390 módulos con 3 primos ℓ propios, constancia en los m² pares y scipy.fft. Resultado: 389/390 con σ(m) valores; falla m = 1183.
- `v1183.py`: las 6 clases [13, 13j] de m = 1183 por cuatro vías (PARI exacto, mpmath a 50 dígitos, T1 en Wolfram y huellas).
- `exacto_pari.py`, `exacto.log` y `exacto_ctrl.log`: particiones exactas con PARI de 1183 (1459 valores), 511, 529, 586, 637 y los controles 25 y 77.
- `sha.py`: la tabla de parámetros recalculada (SHA-256 5225b931…1125).
- `casi1727.py`: margen de la vía B en m = 1727 (las clases [11,145] y [1,1612] difieren en −2,22·10⁻⁴).
- `familia*.py`: explicación por T1, LD y R; fórmula F[p, pj] = −m·p·(p−1)·c_{n′}(j) para m = n′p² con p ≡ −1 (mod n′). Comprobada numéricamente fuera de los dominios en m = 75, 36, 392, 11767, 20339 y 137917, con miembros de la familia en 8281, 13013, 15379 y 142373 y los casos p ≡ 1 en 5819 y 5887. **Estos módulos cuentan como usados.**

Informe: `informes/2026-12-13-verificacion-h24.md`.
