# Verificación de H20 (C2′ en primos nuevos) y del corolario P11 (iii) (2026-12-11)

- **Qué se verifica:**
  - `prereg/h20` (`scripts/p11_h20_c2prima.py`) y su experimento (`datos/p11_h20_c2prima.csv`, 15/15);
  - la prueba corta del soporte completo de la DFT (`informes/definiciones-formales.md` §13 (iii)).
- **Verificador:** agente `verificador`, sobre una copia de c39ad56 y sin escribir en el proyecto. Scripts en `verificacion/2026-12-11-h20/`.

## Veredicto

- **H20 CONFIRMADA (15/15) y VERIFICADA por una vía independiente**, incluido el refinamiento P6.
  - La vía es PARI: F(t) por sumas de Kloosterman, que es otra fórmula, y valoraciones con `nfeltval` en los 15 primos y para todo t.
  - P3 se comprueba en los 54 237 pares, no en una muestra.
  - Wolfram coincide en p = 53, 107 y 113.
- **El procedimiento es correcto.**
- **El corolario (iii) está VERIFICADO**, con un matiz: en p = 3 también F(1) = 3 = p, así que la DFT de Vm también tiene ceros, no solo la de V0.

## Tabla

| resultado | etiqueta | método | motivo o discrepancia |
|---|---|---|---|
| La etiqueta es anterior al experimento | VERIFICADO | `git cat-file`, `merge-base`, mtime del CSV y blobs | La etiqueta apunta al padre del commit exp, que solo añade el CSV. El arranque del cálculo coincide con la hora de la etiqueta. Hubo una sola ejecución. |
| Script y módulo importado idénticos | VERIFICADO | blobs | Tanto `p11_h20_c2prima.py` como `p11_demostraciones_c1_c2.py`. |
| Nodo del grafo sin cambios | VERIFICADO | JSON en 4 versiones | Solo cambia `estado`, lo que está permitido. |
| Primos 53..113 no usados antes para F(t) | VERIFICADO | `git grep` de todas las versiones | Dos solapes sin efecto: m = 53 y 59 en C1 (rango, otra magnitud) y 97 como módulo GMP de P16. |
| Dominios declarados | VERIFICADO | Docstring y nodo | — |
| Recuento por clase mod 4 del docstring | ERRÓNEO (menor) | Cálculo directo | Dice «7 con p ≡ 1 y 8 con p ≡ 3». Son **8 con p ≡ 1** (53, 61, 73, 89, 97, 101, 109, 113) y **7 con p ≡ 3** (59, 67, 71, 79, 83, 103, 107). No afecta al resultado. El script del prereg no se toca. |
| Coherencia de P1–P6 | VERIFICADO | Análisis | La cadena es P6 ⟹ P1 ⟹ P2, P3 ⟹ P4, y P4 + L2 ⟹ P5. Es compatible con Galois y con la reflexión. |
| Criterio de refutación por niveles | VERIFICADO (con nota) | `veredicto()` frente al texto | «Viola P1 por cualquier vía» se solapa con «discrepancia entre vías». El código lo resuelve hacia la lectura más estricta. Aquí no influye. |
| Vía (b), normas por determinantes | VERIFICADO (correcta) | Teoría y PARI | (p) = 𝔮^{p−1} con f = 1, así que v_p(N(x)) = v_𝔮(x). |
| Vía (b) como vía independiente | DUDOSO (parcial) | Código | Comparte el cálculo de F(t) con la vía (a), y P3b solo mira los pares (1, s). La independencia la aporta la vía PARI del verificador. |
| P1, P2 y P6 (1250 casos) | VERIFICADO | `nfeltval`, coeficientes y Wolfram | v = p+2, p+1 y p+3 exactos en 1250/1250. |
| P3 | VERIFICADO | `nfeltval` en todos los pares | v = p+1 en 54 237/54 237. |
| P4 y P5 | VERIFICADO | PARI (`minpoly`/`charpoly` para todo t) y Wolfram | Huellas iguales en p = 53. |
| Controles | VERIFICADO | PARI | — |
| Corolario (iii): soporte completo si p ≥ 5 | VERIFICADO | Exacto en Z[ζ] y `fft2` (p = 3, 5, 7, 11, 13 y 47) | Cuatro comprobaciones:<br>- F₀(a, c) = F(ac), con la misma raíz;<br>- desplazamiento −p de Vm exacto;<br>- fórmulas del origen y los ejes exactas (en p = 11: 550, −55, 781 y +55);<br>- en p = 5 la valoración es 6 y las dos escrituras de la congruencia son equivalentes mod 𝔮⁷.<br>**Matiz:** en p = 3, F(1) = 3 = p. |
| Calidad | VERIFICADO | ruff, pyright y pytest | — |

## Acciones tomadas

- §13 (iii) corregido: p = 3 hace perder soporte también a Vm; equivalencia de las dos escrituras en p = 5; dependencia de C2′ si p ≥ 7.
- El recuento mod 4 queda corregido en este informe y en el grafo.
- Regla nueva para los preregistros: fijar qué cláusula manda si una vía falla y la otra no. Para que una segunda vía sea independiente, calcular la magnitud con otra fórmula.
- Propuesta del verificador, **no verificada como demostración**: P6 parece un teorema para p ≥ 7, porque G(ω⁻¹) ≡ −π + π²/2 (mod π³) es elemental. Hasta que se demuestre, sigue siendo hipótesis (comprobada en 15 primos nuevos).
