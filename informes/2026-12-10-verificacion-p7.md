# Verificación independiente de H8, H9, H11 y H12

- **Fecha:** 2026-12-10.
- **Agente:** `verificador`.
- **Commits revisados:**
  - bd7990b, `exp(p3)`: H8 y H9;
  - 7534fb4, `exp(p7)`: H11 y H12.
- **Preregistros:** `prereg/h8-h9` (1442c14) y `prereg/h11-h12` (6f60380).
- **Scripts:** `verificacion/2026-12-10-p7/`.
- **Método:**
  - implementaciones propias: exp_k literal con cadenas y enteros exactos, y D4 y B_L por índices;
  - λ calculada con sympy y con PARI;
  - no se importa `scripts.simetrias`.
- **Calidad:** ruff y pyright limpios, pytest 91/91.

## Preregistro
- El orden temporal está VERIFICADO: las dos etiquetas son antecesoras de los commits de los experimentos.
- Las predicciones y los criterios no han cambiado desde la etiqueta: VERIFICADO.
- **Reserva:** los commits de los experimentos se hicieron en lote. Las "lecturas literales" de los scripts, entre ellas la elección de k = 1..4 en H12 e), se fijaron en commits posteriores a la etiqueta. Git no puede probar que no se ejecutara nada antes. Las lecturas elegidas son las más estrictas.

## Resultados

| Resultado | Etiqueta | Nota |
|---|---|---|
| H8: periodo λ(b−1) y arranque k0 en las 30 bases de confirmación; M_i = M_j ⇔ (i ≥ k0 y λ \| j−i) | **VERIFICADO** | Coincide con el teorema de Carmichael con elementos nilpotentes; el método de la primera repetición está justificado (biyección M_k ↔ v_k = (d^k mod m)) |
| H9: 46/46 pares con las 8 coincidencias iguales a las de k = 1; en 32, M_k ≠ M_1 | **VERIFICADO** | M_k = M_1 ⇔ λ \| k−1 |
| H9, control negativo: 11/44 coinciden sin cumplir la condición | **VERIFICADO**, con explicación nueva | Las coincidencias de D4 con k impar solo dependen del multiconjunto {2·d^k mod m}. Criterio H9′ (90/90 casos, exploratorio): si m es impar, el de H9; si m es par, x ↦ x^k biyectiva en Z/(m/2) |
| H11 a), b), c1–c3, d1 (exhaustivo, b = 3..16) | **VERIFICADO** | 0 discrepancias |
| H11 c4 (M = Mᵀ en todo el b×b) | REFUTADA en la lectura literal, VERIFICADO | 2(b−1) celdas en la costura (0, j)/(j, 0); **ya era una consecuencia de a)**. Es un fallo de redacción |
| H11 d2 (fila m constante) | REFUTADA en la lectura literal, VERIFICADO | Solo falla la celda M[m][0] = 0, también consecuencia de a). Es un fallo de redacción |
| H12 a), b), c1 (L = 3 rehecho; L = 4 solo con el CSV) | **VERIFICADO** | |
| H12 c2 | REFUTADA en la lectura literal, VERIFICADO | El exceso es exactamente +2: (0…0) y (m…m), la excepción que no se repitió. Es un fallo de redacción |
| H12 d) (supermatriz de 1000×1000) | **VERIFICADO** | Transpuesta e intercambio de bloques con 0 discrepancias para k = 1..4; con k par, 2 en las otras 6 transformaciones |
| H12 e): cifras (k = 1: 100 %; k = 2/3/4: 13,08 / 52,01 / 13,11 %) | **VERIFICADO** | |
| H12 e): explicación "9973 ≡ 1 (mod 9)" del commit 7534fb4 | **ERRÓNEO** | Con k = 1 la transpuesta es del 100 % **para cualquier offset**: n − n_swap = 9·(11(i−j) + o(p−q)), porque mw = b y w = b² son ≡ 1 (mod b−1). Es un **fallo real de la predicción**: la teoría no vio esta invariancia |
| `rb_suma_exp_k_mod_vec` (k = 91, b = 32 y otros) | **VERIFICADO** | 205/205 |
| `scripts/simetrias/` frente a main | **VERIFICADO** | Solo añadidos |

## Acciones
1. Registrar como `dato` todo lo VERIFICADO.
2. Registrar las refutaciones literales con su causa, sin modificar los nodos preregistrados.
3. Corregir la explicación de H12 e) en el grafo, sin reescribir el commit.
4. Dejar H9′ como hipótesis exploratoria. Su carácter de condición necesaria se confirmará en b = 37..60.
5. **Procedimiento:** el script con la lectura literal y todas las variables fijadas va dentro del commit `prereg`.
6. Preregistrar H11′ y H12′ (c2′, e′) con datos no usados (propuestas en el informe del verificador): H11′ en las bases 17..40 y el cubo con b = 11..20; H12′ con L = 3..5, b ∈ {6, 9, 11, 12, 13}, k ∈ {5, 7} y la supermatriz con b = 11.
