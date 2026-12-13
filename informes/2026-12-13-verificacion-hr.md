# Verificación de §15.9: herencia de la reflexión, mecanismo B y C1″ (2026-12-13)

- **Qué se verifica:** el trabajo del matemático tras la refutación de H24 (commit 5b5f546).
- **Verificador:** el agente `verificador`, sin escribir en el proyecto ni importar su código, y calculando solo en módulos ya usados.
- **Scripts:** `verificacion/2026-12-13-hr/`.

## Veredicto

- **Pruebas correctas y VERIFICADAS por vías distintas de las del matemático:**
  - LDg, T1 por niveles, P_p y el lema N;
  - HR (a) y (b) con su valor racional explícito;
  - la proposición 𝔮;
  - el corolario c_{n′} y la fórmula de B.
- **Una afirmación ERRÓNEA, que no afecta a la teoría:** «B exige m ≥ 5929».
  - En D″, m = 4459 = 7³·13 ya tiene la coincidencia F[343, 0] = F[91, 0], porque A_7(3) = 25/6 = A_7(1)·A_13(1).
  - Lo correcto: «B₀ (dos primos al cuadrado) exige m ≥ 5929; el primer caso B en D″ es 4459».
  - Corregido en §15.9.
- **C1″ sigue siendo conjetura.** Su acuerdo con los 440 módulos usados es una retrodicción: se formuló después de ver 1183. Solo queda confirmada si acierta en H25.

## Tabla

| resultado | etiqueta | método | motivo |
|---|---|---|---|
| LDg | VERIFICADO | Exacto en PARI en todo 4 ≤ n ≤ 60, todo e y todo s (1125 casos) | Control con f en lugar de f̄: falla 420 de 503 veces; los que no fallan son casos con s = 0 o nivel racional |
| T1 por niveles; P_p no depende de L \| L₀ | VERIFICADO | Aritmética de índices en 21 066 triples | Hay que tomar x₀ primo con m |
| Lema N y N_A·N_B = \|A ∩ B\|·N_{AB} | VERIFICADO | Álgebra de grupo exacta (3387 casos y 14 770 pares) | Control: ningún caso con γ ≢ −1 es múltiplo de la norma |
| HR (a) y (b) y el valor racional | VERIFICADO | F por la definición en PARI: m ≤ 60, 75, 392 (3992 clases) y las familias de 1183 | 0 fallos |
| 1183: F[13, 13j] = 184 548; 56: 6 clases dan 2 valores | VERIFICADO | Exacto, huellas y Wolfram | — |
| Proposición 𝔮 | VERIFICADO | Valoración propia en una base de Eisenstein, contrastada con `nfeltval`; otros representantes de p (416 pares) | Control κ + 1: valoración 2. «Si y solo si» con p ≢ 0 (mod q) |
| Corolario c_{n′} | VERIFICADO | Derivación analítica; exacto en 36, 75, 392 y 1183; huellas en 11767 y 20339 | — |
| Fórmula de B (A_ℓ) | VERIFICADO | Vía independiente F(g, 0) = −(m/2)·Σ_{d\|m} d·c_{m/d}(g); 2150 clases [g, 0] | Notación: el producto es sobre ℓ \| m (corregido) |
| 8281: 10 420 valores | VERIFICADO | Huellas propias | B más dos familias HR |
| N_HR = observado en los 440 de D″ | VERIFICADO (retrodicción) | Recuento propio frente a los CSV | Prueba débil: la fórmula se hizo después de ver 1183 |
| No hay HR ni B₀ en D″ ∩ [2049, 4000] | VERIFICADO | Aritmética | Los múltiplos de 1183 del rango no están en D″. Con N_HR, todos predicen σ(m) |
| r ≥ 3 exige m ≥ 6517 | VERIFICADO | Aritmética | 6517, 9317 y 25289 |
| **B exige m ≥ 5929** | **ERRÓNEO** | N_HR sin F | 4459 = 7³·13 (corregido) |
| Estrato E de H25: 5929 y 14161 σ − 1; 6517 σ − 12; 9317 σ − 4; 20111 y 22477 σ − 10 (b = 0) | VERIFICADO (aritmética de la fórmula) | N_HR propio | — |
| C1′ no cubre r ≥ 3, B ni 4459 | VERIFICADO | Aritmética | Coincide con HR cuando r = 2 |
| Guarda y tests | VERIFICADO, con reservas (ya resueltas) | 24 tests y 11 mutaciones | Se añadió la guarda a `formula_verificador`, `_valor_racional` y `_expresion`, y ahora se escriben todas las filas exactas (68, 0 fallos) |

## Recomendaciones para H25

1. Añadir 4459 al estrato E con la predicción σ − 1.
2. Predecir con `n_formula` (N_HR), no con `condiciones()`.
3. Fijar por escrito la predicción de cada módulo del estrato E, con b = 0 en 20111 y 22477.
4. Declarar que, en D″ ∩ [2049, 4000], la fórmula predice σ(m). Ese rango solo pone a prueba la genericidad.
5. Recordar en el texto que F[p, pj] es una clase, no el par (p, pj).
