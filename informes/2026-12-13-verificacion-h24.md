# Verificación del resultado de H24 (2026-12-13)

- **Qué se verifica:** el experimento confirmatorio H24. Preregistro en c0b5321 con la etiqueta `prereg/h24`; resultados en 444db95.
- **Hipótesis:** la conjetura de genericidad C1 de H23 en 390 módulos nuevos (501 ≤ m ≤ 2047).
- **Verificador:** el agente `verificador`, sin escribir en el proyecto y sin importar código del proyecto. Scripts en `verificacion/2026-12-13-h24/`.

## Veredicto

- **H24 queda REFUTADA, y la refutación es correcta.** C1_dist falla en m = 1183 = 7·13²: las 6 clases [13, 13j] valen 184 548, y hay 1459 valores en lugar de σ = 1464. El resultado se ha reproducido por cuatro vías: PARI exacto, mpmath, Wolfram y huellas con otros ℓ.
- **Los otros 389 módulos cumplen C1.** Se comprobaron de forma exhaustiva, no por muestra, con huellas propias y particiones exactas en cinco de ellos. C1_cero, T1_ctrl, TEO_p2, TEO_S2, TEO_S3 y AB también cumplen.
- **El procedimiento es correcto:**
  - la etiqueta y el push son anteriores a la ejecución, con un margen de 2 o 3 s;
  - el commit exp solo añade datos;
  - el CSV lleva el hash del commit prereg;
  - los 34 controles salieron bien;
  - la tabla de parámetros mantiene el mismo SHA.
- **Clasificación: fallo real de la teoría.**
  - No es un problema de redacción (la cláusula tiene una sola lectura) ni una excepción aislada.
  - Es una familia infinita que se deduce de T1, LD y R, ya VERIFICADOS. Si m = n′p², con p ∤ n′, n′ ≥ 3 y p ≡ −1 (mod n′), entonces F[p, pj] = −m·p·(p−1)·c_{n′}(j) (c_{n′}: suma de Ramanujan). La fórmula es constante en j coprimo con n′.
  - Con q primo se pierden exactamente q − 2 valores: en 1183, 1464 − 5 = 1459.
  - El análisis de coherencia del preregistro revisó R, P3p y P5q, pero no la combinación de LD y R en p²q: fue incompleto, no contradictorio.
- **Por qué no salió antes:** 1183 es el único impar con mcd(m, 30) = 1, m ≤ 2047, p² | m, q | m y p ≡ −1 (mod q). No había ninguno en los datos de H23 ni en m ≤ 60.
- **Consecuencias:**
  - la C1 de H23 es falsa en general en su dominio de validez («m > 1 impar con mcd(m, 30) = 1»);
  - los datos de H23 y todos los teoremas siguen siendo válidos.

## Tabla

| resultado | etiqueta | método | motivo |
|---|---|---|---|
| Orden etiqueta → push → ejecución | VERIFICADO | Fecha de la etiqueta, reflog, API de GitHub y CSV | 09:41:11Z etiqueta; 09:41:20Z push de la rama; 09:41:23Z inicio; 09:57:13Z fin. El push de la etiqueta no deja traza, pero hoy apunta a c0b5321 |
| El commit exp solo añade datos | VERIFICADO | `git diff --stat` | 4 archivos en `datos/`, 0 borrados |
| Hash del prereg en el CSV; SHA de los parámetros | VERIFICADO | Lectura; recálculo con gmpy2, FLINT y PARI | — |
| 34 controles | VERIFICADO | CSV y los negativos rehechos con código propio | — |
| m = 1183: 6 clases iguales a 184 548 y 1459 valores | VERIFICADO | PARI exacto (partición completa), mpmath, Wolfram y huellas | La clase [13, 1] es distinta |
| Explicación por T1, LD y R | VERIFICADO | Cada igualdad con mpmath a 40 dígitos y Wolfram | Fórmula general de la familia comprobada numéricamente fuera de los dominios |
| «Las clases [p, pj] de qp² son distintas si y solo si p ≢ −1 (mod q)» | DUDOSO (esbozo 𝔮-ádico con C2′) | Derivación | Falta la prueba escrita y su verificación |
| Los otros 389 módulos cumplen C1 | VERIFICADO (exhaustivo) | Huellas propias, constancia en los m² pares, scipy.fft, y PARI en 511, 529, 586 y 637 | — |
| Vía B en m = 1727 | Información | PARI y mpmath | Separa con un margen de solo 1,5 sobre TOL_B; manda la vía A |
| Tests | VERIFICADO | pytest | 54 pasan |

## Acciones

1. En el grafo, H24 se marca REFUTADA, solo en C1_dist y en m = 1183. La C1 de H23 se marca falsa en general, sin invalidar sus datos.
2. El matemático demuestra el teorema de la familia y formaliza el esbozo 𝔮-ádico; después, verificación.
3. Las extensiones a p^a y a múltiplos (8281, 13013 y 15379) quedan como hipótesis.
4. La conjetura corregida C1′ va como hipótesis nueva H25, con datos nuevos y un método válido para m ≥ 2048.
5. **Módulos ya usados por esta verificación**, que H25 debe excluir: 36, 75, 392, 5819, 5887, 8281, 11767, 13013, 15379, 20339, 137917 y 142373.
