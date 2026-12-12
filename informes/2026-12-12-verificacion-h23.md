# Verificación de H23 y de las demostraciones de P18 (2026-12-12)

- **Qué se verifica:**
  - el experimento confirmatorio H23 (`prereg/h23`, f391dad; resultados en bda71a2): la DFT del cuadrado védico con m compuesto en 49 módulos nuevos;
  - las demostraciones de `informes/definiciones-formales.md` §14: T1, LD, el corolario de herencia, R, P3p y P5q.
- **Verificador:** el agente `verificador`, sin escribir en el proyecto. Sus scripts están en `verificacion/2026-12-12-h23/`.

## Veredicto

- **No hay nada ERRÓNEO.**
- **Demostraciones:** T1, LD, el corolario, R, P3p y P5q pasan a ser **VERIFICADOS**. Se han revisado paso a paso y se han comprobado de forma exacta con PARI y por huellas mod ℓ.
- **Experimento:** los 49 módulos se reprodujeron completos, no solo en muestra, por vías propias. Coinciden con los dos CSV fila a fila.
- **H23 queda CONFIRMADA:** T1, TR, T3p, T5q, C1, C2 y C3 se cumplen. Las cláusulas de genericidad C1–C3 siguen siendo **conjeturas** (regla 4).
- **Correcciones de redacción, ya aplicadas en §14:**
  - **Notación F[g, t] para el valor en la clase.** «F(p, 2)» se leía también como el par (p, 2), que es la clase [1, 2p]. Con esa lectura, P3p es falso si p ≡ 2 (en m = 69, F(23, 2) = −69). El enunciado correcto es F[p, 2] = 3p².
  - **T1, paso 4:** «si y solo si d | c», y solo contribuyen los d | g.
  - **H_n(0) = −φ(n)/2:** argumento por partes reales; el caso n = 2 es degenerado.
  - **Corolario de herencia:** es una inducción sobre los primos de k con LD, más Σ_{f|N} μ(f)/f = φ(N)/N, no una «inversión de Möbius». Las hipótesis son necesarias.
  - **R:** depende de T1 y de §13 (ii). Se añade el argumento de que [1, t] y [1, m/2 − t] son clases distintas.
  - **λ(n) ≤ 2 ⟹ H_n racional:** queda demostrado (σ_k(H_n(r)) = H_n(k²r)).
  - **C1 se lee con m > 1:** en m = 1, F(0, 0) = 0 y la lectura literal falla. Es un caso trivial. No se toca el preregistro; consta aquí y en el grafo.

## Tabla

| resultado | etiqueta | método | motivo o discrepancia |
|---|---|---|---|
| La etiqueta `prereg/h23` es anterior al experimento, y el commit exp solo añade los 2 CSV | VERIFICADO | `git cat-file`, reflog y `git diff f391dad bda71a2 -- scripts/` (0 líneas) | Que hubiera una sola ejecución no se puede comprobar, pero los tiempos son coherentes |
| El dominio m > 60 no se había usado para valores de F | VERIFICADO | `git grep` de todos los módulos en todas las revisiones anteriores a f391dad | El grep no detecta cálculos que no se hayan commiteado |
| Composición del dominio | VERIFICADO | Recuento con PARI, gmpy2 y FLINT | La cifra correcta es 49 = 28 + 10 + 8 + 3. El «46» del mensaje prereg omite C_R; el script y el nodo están bien |
| Coherencia de las cláusulas | VERIFICADO, con observación | Revisión lógica | El dominio de C1 incluye m = 1, que es trivial. La etiqueta del nodo es más laxa que su atributo `dominio` |
| `comprobar()` y `veredictos()` no pueden dar CUMPLE con una cláusula falsa | VERIFICADO | Control negativo y reejecución con 8 módulos | Dos debilidades de diseño, sin falsos CUMPLE: T1a es tautológico, y la muestra de T1(c) no cubre clases grandes en m = 1001 (lo cubre la comprobación mod ℓ) |
| T1 | VERIFICADO | Revisión paso a paso; Wolfram; `fft2` en todos los pares (m ≤ 60 y 7 más); PARI exacto en 14 módulos | Redacción del paso 4 corregida |
| LD | VERIFICADO | Revisión, serie formal y Wolfram (q = 2..7 y 11); 20 421 casos numéricos | Requiere n′ > 1, que ya está en el enunciado |
| H_n(0) = −φ(n)/2 | VERIFICADO | n = 2..300 | Argumento de n = 2 añadido |
| Corolario de herencia | VERIFICADO | Identidad intermedia, numérica con n₀k ≤ 400; corolario frente a T1 con m ≤ 200 | Prueba reescrita como inducción. Las hipótesis son necesarias (5012 fallos fuera de ellas) |
| R y su corolario sobre m par con μ(m) = 0 | VERIFICADO | TR exacto con PARI en los 20 m pares del dominio (1178 valores de t) | Añadido el argumento de que las clases son distintas |
| P3p | VERIFICADO, con un problema de notación | PARI exacto en los 10 módulos de C_3P; Wolfram (m = 69, 87 y 93) | Resuelto con la notación F[g, t] |
| P5q | VERIFICADO | PARI exacto en 95, 145, 155 y 205; Wolfram en 95 y 155 | — |
| Valores distintos, ceros y grupos en los 49 módulos | VERIFICADO | PARI exacto y huellas mod ℓ | Coincide con los CSV; las diferencias numéricas (≤ 5·10⁻⁷) son de redondeo |
| F constante en las clases | VERIFICADO | Comprobación mod ℓ exhaustiva en los m² pares de los 49 módulos (0 fallos) | Más cobertura que la del proyecto en m > 100 |
| C1, C2 y C3 en el dominio de prueba | VERIFICADO como confirmación | Lo anterior | Siguen siendo conjeturas |
| Calidad del código | VERIFICADO | ruff, pyright y pytest (220 pasados) | — |

## Información adicional (no es confirmación)

- **m ≤ 60:** los módulos genéricos son exactamente 3, los primos ≥ 7, los 2p con p ≥ 5, 35 y 49. Los ceros solo aparecen si 3 | m o 4 | m.
- **m = 2k con k no libre de cuadrados** (18, 50, 98, 242 y 338): ninguno es genérico, como predice R, y ninguno tiene ceros.
- **C1 resiste** en los 195 módulos de su dominio con 1 < m ≤ 500 y en m = 539, 1309 (1728 valores) y 2002 (4032 valores). Solo falla m = 1.
- **C2 y C3** se cumplen con p y q de 7 a 109.

## Recomendaciones para los próximos preregistros

- Sustituir las comprobaciones tautológicas, como T1a, por una de realización: {clase(m, a, c)} = clases(m).
- Comprobar la constancia con una muestra estratificada por g, o con la comprobación exhaustiva mod ℓ (F = W·V0·Wᵀ en F_ℓ, unos 35 s en m = 1001).
