# Verificación de H23 y de las demostraciones de P18 (2026-12-12)

Son los scripts y registros del verificador, archivados sin modificar. Se ejecutaron sobre el commit bda71a2, sin escribir en el proyecto. Las vías propias no importan `scripts/p18_nucleo.py`. Solo `v5` y `v6` usan el script del proyecto, a propósito: son la reejecución y el control negativo de los veredictos.

- `comun.py`: utilidades comunes (H_n por definición directa, clases, huellas mod ℓ).
- `v1_exacto_pari_modl.py`:
  - recorre los 49 módulos de H23, con 343 y 1001 incluidos;
  - calcula los valores exactos con PARI (suma por filas y `lift(Mod(·, polcyclo(m)))`) y las huellas por Z[ζ_m] → F_ℓ, con 2 primos ℓ ≡ 1 (mod m) y 2 raíces;
  - comprueba la constancia exhaustiva mod ℓ en los m² pares;
  - registros: `v1_a.log`, `v1_b.log` y `v1_c_resto_dominio.log`.
- `v2_teoremas_numerico.py`: T1 frente a `fft2` en todos los pares; LD, H_n(0), el corolario de herencia y la reflexión R. Registro: `v2_teoremas_numerico.log`.
- `v3_tr_orbitas_bordes.py`:
  - TR exacto con PARI en los 20 m pares del dominio;
  - órbitas frente a clases, con union-find;
  - bordes m ≤ 60 y m = 2k con k no libre de cuadrados;
  - C1 con m ≤ 500, y C2 y C3 hasta 109;
  - registros: los `v3_*.log`.
- `v4_t1_exacto_pari.py`: T1 exacto en PARI, invirtiendo η^u − 1 en Q(ζ_m), en m = 1, 2, 4, 12, 30, 62, 69, 93, 95, 98, 100, 104, 121 y 155.
- `v5_reejecucion_parcial.log`: reejecución en memoria del script de preregistro con 8 módulos; resultado idéntico al CSV.
- `v6_control_negativo_veredictos.log`: cada cláusula falsa da FALLA, incluidas `np.True_` y `1`.
- `v7_cobertura_muestra_T1c.log`: cobertura de la muestra de 2000 pares (en m = 1001 no toca 471 clases; la comprobación mod ℓ cubre ese hueco).
- `v8_lambda2_racional.log`: σ_k(H_n(r)) = H_n(k²·r), y λ(n) ≤ 2 ⟹ racional.
- `v9_dominio.log`: composición del dominio (49 = 28 + 10 + 8 + 3).
- `v10_wolfram.log`: consultas literales a Wolfram y su salida.
- `versiones.log`: PARI 2.17.2, python-flint 0.9.0, sympy 1.14.0, gmpy2 2.3.2 y numpy 2.5.5.

Informe: `informes/2026-12-12-verificacion-h23.md`.
