# Verificación independiente de los pasos 1 y 2

- **Fecha:** 2026-12-10
- **Agente:** `verificador`, que no participó en el trabajo revisado.
- **Material revisado:**
  - `informes/definiciones-formales.md` y `scripts/p1_*.py` (matemático);
  - `scripts/simetrias/`, `scripts/p2_demo_motor.py` y `datos/p2_coincidencias.csv` (ingeniero);
  - las fichas de `fuentes/` (investigador).
- **Método:**
  - implementaciones propias con cadenas y bucles, sin importar el código revisado;
  - las celdas 5, 9 y 30 del notebook, copiadas literalmente, como oráculo;
  - primalidad comprobada con una criba propia, gmpy2, PARI (cypari2), sympy y FLINT.
- **Scripts:** `verificacion/2026-12-10-pasos-1-2/`.
- **Tests y linters en el momento de la revisión:** pytest 71/71, ruff limpio y pyright sin errores.

## Resultados

| Id | Resultado | Etiqueta | Método o motivo |
|---|---|---|---|
| R1 | RB⁺_b(n) = 0 si n = 0, 1+((n−1) mod (b−1)) si n > 0; ≡ n (mod b−1) | VERIFICADO | Iteración frente a la forma cerrada, con n < b⁴ y 6 bases; la celda 5 con n < 10⁶ |
| R2 | RB⁻ ≡ 2d₀−S₁ (mod 9). Rango {0..9}; da 9 solo con n = 9·10ʲ. RB⁻(99) = 0. No es función de n mod 9 (RB⁻(2) = 2, RB⁻(11) = 0) | VERIFICADO | La celda 9 con n < 10⁶; bases 8, 12 y 16 con n < b⁵ |
| R3 | RB⁺(exp_k(n)) ≡ S_k(n) (mod b−1); el motor reproduce el notebook | VERIFICADO | k = 1..6, 6 bases; la celda 30 con n < 20 000 |
| R4a | La transpuesta da 100 % para todo k (b²×b², n₀ = 0, b = 8, 10, 12, 16) | VERIFICADO | Matriz propia con k = 1..5 |
| R4b | Con k par fallan exactamente 2 celdas (n = 0 y su imagen) | VERIFICADO | En las seis transformaciones |
| R4c | k = 3, refl_v (fliplr): 34,3262 / 33,9800 / 9,7126 / 7,0282 % | VERIFICADO | El 34 % exacto de b = 10 corresponde a n₀ = 10⁴ |
| R4d | Con k = 3, las **coincidencias** (no las matrices) son idénticas a las de k = 1 en b = 12 y 16, pero no en 8 ni en 10 | VERIFICADO con matiz | M₃ ≠ M₁; con b = 16 y k = 5 las matrices sí son iguales |
| R5 | Lema de alineación. n₀ = 1: transpuesta 12,88 %, refl_v 2,24 %, refl_h 99,04 %. n₀ = 100: refl_v 100 %. RB⁻ con n₀ = 0: transpuesta 17,72 % | VERIFICADO con matiz | Con n₀ = 12345, refl_v da 20,1 % frente a c₀ = 11,3 % (texto corregido en 0810329) |
| R6 | k válidos para que S_k mod m sea función de n mod m: b = 8 → {1, 7, 13}; b = 10 → {1}; b = 12 → {1, 11}; b = 16 → {1, 5, 9, 13} (k ≤ 13) | VERIFICADO | Búsqueda exhaustiva |
| R6′ | Equivalencia de Korselt (m libre de cuadrados y (q−1)\|(k−1)) | ERRÓNEO tal como estaba; VERIFICADO con k ≥ 2 | Con k = 1 falla en b = 5, 9, 10, 13, 17, 19, 21, 25, 26, 28, 29 y 33 (corregido en 0810329) |
| R7 | H7-c: si q ∤ (b−1), existen n y n′ con las mismas cifras no nulas, q \| n y q ∤ n′ | VERIFICADO | 357 pares (b, q) con b = 3..36 y q < 40 |
| R8 | Recuentos de las candidatas de seis cifras y congruencias (permutar grupos de 2 conserva n mod 99; rotar r cifras da 10^r·n mod 999999). Ninguna reproduce 237/1862/15560 | VERIFICADO | Implementación propia con `f"{p:06d}"`; no se reprodujo el modelo nulo E1/E2 |
| R9 | Las cifras del usuario son compatibles con 19,624 % = (π(10⁶)−2)/(0,4·10⁶) en los tres N (p = 0,80 / 0,61 / 0,16) y no con las referencias por N (30,68 % y 23,98 %) | VERIFICADO | Wilson y binomial exacta |
| R10 | Emirps acumulados: 240 / 1646 / 11184 / 81658 (10⁴..10⁷); π(10⁷) = 664579 | VERIFICADO | Criba propia, gmpy2, PARI y FLINT |
| R11 | Ruedas: 1/3, 8/30, 48/210. e^(−γ) = 0,5614594836 | VERIFICADO; el 0,5611 es ERRÓNEO | Fraction, mpmath y PARI |
| R12 | Las predicciones preregistradas de H8 y H9 están bien derivadas (34 y 30 entradas) | VERIFICADO (derivación) | λ por fuerza bruta frente a `znstar` de PARI; no se ejecutó el barrido |

## Lo que se puede y no se puede concluir de R9
- **Se puede concluir:** las cifras del usuario son compatibles con que T(p) se comporte como un entero al azar primo con 10 en [0, 10⁶). No hay evidencia de estructura más allá de las congruencias con 2 y 5.
- **No se puede concluir:**
  - qué transformación es T, porque ser compatible no equivale a ser idéntico;
  - nada sobre las candidatas que difieran menos de ±2 puntos en 10⁴;
  - que la subida de 19,28 a 19,82 % signifique algo, porque está dentro del ruido.

## Siguen como hipótesis
- H8 y H9, pendientes del barrido confirmatorio. El verificador esboza una demostración de ambas.
- La identidad de la transformación T del usuario.
- El modelo nulo E1/E2, que no se ha reproducido.
- El uso de H7 como filtro unilateral.
