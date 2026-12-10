# Verificación de H14: fórmula exacta de la transpuesta de RB⁻

- **Fecha:** 2026-12-10.
- **Agente:** `verificador`.
- **Commits:** exploración bd1161e (solo b = 10), preregistro b95f5bc (`prereg/h14`, con el script incluido) y experimento ba4589b.
- **Scripts:** `verificacion/2026-12-10-p14/`.

## Enunciado
En el bloque n = w·i + j, con 0 ≤ i, j < w = b^e, k ≥ 1 y n0 = 0, el número de celdas con M = Mᵀ para M[i][j] = RB⁻(exp_k(n)) es

T(b, e, k) = (2w − 1) + c²·#{(L, L′) ∈ [1, m]²: m | 2(f_k(L) − f_k(L′))},

donde c = (w−1)/m y f_k(L) es la cifra más significativa de L^k en base b.

## Resultado
- **Procedimiento: VERIFICADO.**
  - La etiqueta es anterior al experimento.
  - El script es idéntico en el preregistro y en HEAD.
  - La predicción no ha cambiado.
  - La base 10 queda excluida de la confirmación.
- **115/115 casos: VERIFICADO.**
  - Implementación propia: el bucle literal del notebook, contrastado con `rb_10_subtraction` para todo n < 2·10⁵.
  - Wolfram, con la fórmula en (7,3,5), (16,2,6), (9,3,2) y (13,2,3), y por fuerza bruta en (7,2,5), (16,1,6) y (9,2,2).
- **Demostración: VERIFICADO (completa)** para k ≥ 1, n0 = 0 y w = b^e. Los pasos:
  - RB⁻ ≡ 2·L − S_1 (mod m);
  - L(exp_k(n)) = f_k(L(n)) y S_1(exp_k(n)) ≡ S_k(n);
  - las celdas con i, j ≥ 1 no tocan la excepción del valor m;
  - la fila 0 y la columna 0 coinciden siempre;
  - cada cifra líder aparece c veces.

## Límites y resultados negativos
- **k = 0 queda fuera del dominio**, porque 0⁰ = 1 hace que los ceros de relleno cuenten. Contraejemplos: (5,1,0) da 17 frente a 25 predichos; (7,2,0) da 1801 frente a 2401; (10,2,0) da 8182 frente a 10000. No afecta al preregistro, que solo fijó k ∈ {1, 2, 3, 5, 6}.
- **Offsets n0 ≠ 0 y w ≠ b^e:** la fórmula no aplica (por ejemplo, (10,2,2) con n0 = 1 da 1126). Si n0 ≡ 0 (mod w²) y n0 > 0, la simetría es del 100 %, porque la cifra líder es constante.
- **Casos (5, e, 5):** predicen el 100 % y no discriminan, porque en b = 5 se cumple f_5 ≡ L (mod 4).
- **«RB⁻ es b-automática»: DUDOSO**, porque no está demostrado. Además, el estado (L, S mod m) es insuficiente: hace falta un indicador de «todo cero tras la cifra líder». Queda como hipótesis.

## Lectura
RB⁻, el operador que parecía escapar a la teoría conocida, tiene simetrías exactamente predecibles a partir de la estadística de la primera cifra de L^k. Como fuente de una «rama nueva», queda cerrado.
