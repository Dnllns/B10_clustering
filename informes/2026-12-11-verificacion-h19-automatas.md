# Verificación de H19 (ley de RB⁻ en la reducción por bloques) y de los autómatas de H10 y H14b (2026-12-11)

- **Qué se verifica:**
  - `prereg/h19` (`scripts/p12_h19_rb_resta_paridad.py`) y su experimento (`datos/p12_h19_rb_resta_paridad.csv`, 24/24);
  - `scripts/p12_automatas_h10_h14b.py` (`datos/p12_automatas_h10_h14b.csv`: 165 comprobaciones, 31 307 426 casos y 0 fallos);
  - `scripts/test_p12.py`.
- **Verificador:** agente `verificador`, sobre una copia de edfafa8 y sin escribir en el proyecto. Scripts en `verificacion/2026-12-11-h19-automatas/`.
- **Versiones:** Python 3.12.3, numpy 2.5.5, sympy 1.14.0, PARI/GP 2.17.2 y Wolfram.

## Veredicto

- **H19 VERIFICADA en el dominio preregistrado** (W ∈ {b, 2b}). Las tres leyes por celda son teoremas, y las cláusulas de argmax y de q también lo son en ese dominio. Los 24/24 son una consecuencia de las demostraciones.
- **ERRÓNEO (dominio):** la cláusula de q de (iii) no es un teorema para cualquier W.
  - El dominio teórico declarado (b ≥ 5) no limita W, y la cláusula falla en algunos W < b.
  - Ejemplos: b = 16 con W = 10 (empate) y con W = 11 (61/121 frente a q = 60/121); b = 30 con W = 20.
  - La ley por celda no falla nunca.
- **Autómatas VERIFICADOS**, con imprecisiones menores en el número de estados y en una cita.
- **Regla 9:** nada de esto es nuevo, y no tiene utilidad externa.

## Tabla

| resultado | etiqueta | método | motivo o discrepancia |
|---|---|---|---|
| La etiqueta es anterior al experimento | VERIFICADO (con límite) | Objeto etiqueta, reflog, `merge-base` | Orden de los commits: prereg → etiqueta → exp. Límite: la ejecución dura unos 18 s y el hook unos 12 s, así que la ejecución probablemente empezó antes de crear la etiqueta. Git no puede decidirlo (ver «Procedimiento»). |
| Script y nodo del grafo sin cambios | VERIFICADO | `git diff`; nodo en 6 commits | — |
| Bases 14..25 no usadas en reducciones por bloques | VERIFICADO con matiz | Grep | La frase del docstring «bases nunca usadas con RB⁻» es literalmente falsa: b = 16 se usó con RB⁻ en P2 y en H14, con otras magnitudes. No compromete la separación entre exploración y confirmación. |
| Dominio teórico declarado | DUDOSO (incompleto) | Análisis | Omite W. El argmax único de (ii) exige W ≥ 2, y la cláusula de q de (iii) falla en algunos W < b. |
| q_par reproducible a partir de τ | VERIFICADO | Fracciones exactas | 12/12. q(b, b) = (3 + (m+1)(m+2)/2)/b². |
| CSV reproducido | VERIFICADO | Pipeline literal propio; PARI; copia del script | 24/24 filas idénticas. Byte a byte. |
| (i) Σ(c) = A + τ(c) | VERIFICADO (teorema, b ≥ 2) | Demostración; fuerza bruta (m ≤ 60); Wolfram | — |
| (ii) b impar: R = (m−2−T) mod m, argmax único | VERIFICADO (teorema: b impar ≥ 5, W ≥ 2) | Demostración; `Reduce` de Wolfram; barrido de W | Solo falla con W = 1. |
| (iii) ley por celda en bases pares | VERIFICADO (teorema: b par ≥ 6) | Demostración y Wolfram | — |
| (iii) cláusula de q, W ∈ {b, 2b} | VERIFICADO (teorema: todo b par ≥ 6) | Recuentos cerrados | — |
| (iii) cláusula de q, W cualquiera | **ERRÓNEO** | Barrido con todos los (α, β); pipeline literal | Falla en W = 1, en W = 2 si b ≥ 8, en W = 3 si b ≥ 14, y en W intermedios < b. Condición de fallo: W² = i·b + j con 4 ≤ j ≤ i + 1. |
| (iii) cláusula de q, W ≥ b | VERIFICADO frente a (m−1, m−3); DUDOSO frente al resto | Lema del exceso por filas; cota por clases | Sin fallos con W ∈ [b, 3b] (73 b pares hasta 150), hasta W = 4b (b ≤ 64) ni hasta W = b² (b ≤ 16). Falta la cota general. |
| CSV de los autómatas | VERIFICADO | Reejecución | Idéntico byte a byte. |
| H10: invariante y salida | VERIFICADO con matiz | Tablas propias, exhaustivo, minimización de Moore | Los «2m estados» incluyen m − 1 estados inalcanzables. **El autómata mínimo tiene m + 1 = b estados** (b = 2..16, k = 1..3). |
| H14b: RB⁻ | VERIFICADO | Igual | b + 1 estados, que es el mínimo. |
| RB⁻∘exp_k | VERIFICADO | Exhaustivo (b = 3, 7, 10; k = 1..3); núcleo finito | **b + 1 es una cota superior.** El mínimo suele ser b; con b = 3 y k = 2, 3 son 2 estados. |
| RB⁺∘P | VERIFICADO | Moore | m + 2 estados, que es el mínimo. |
| Invariancia por ceros a la izquierda | VERIFICADO (k ≥ 1) | Exhaustivo | Con k = 0, fuera del dominio, falla. |
| Finitud del núcleo b | VERIFICADO | Clases de a(b^j·n + r) frente a los mapas de la tabla | b = 10: 10, 10, 83, 83, 65 y 20 subsucesiones (RB⁺∘exp1, RB⁺∘exp2, RB⁻, RB⁻∘exp1, RB⁻∘exp2, RB⁺∘P). |
| Cita «teorema 5.2.3 de Allouche–Shallit» | DUDOSO (fuente no leída) | Ficha del libro | La prueba no la necesita, porque la definición usada lee primero la cifra más significativa. La cita se retira. |
| 2D: M_e es la esquina de M_{e+1} (H10 y RB⁻) | VERIFICADO | Demostración; autómata de pares propio | 0 fallos en 130 018 celdas. Para RB⁻, el script solo lo argumentaba. |
| El producto depende de e | VERIFICADO | Comparación literal | — |
| «g_k es q-aditiva» | ERRÓNEO (menor) | Definición | La que es q-aditiva es S_k, no RB⁺∘S_k. Ya corregido. |
| Calidad | VERIFICADO | ruff, pyright, pytest y validadores | 119 tests. No había tests de (ii), de (iii) ni de la cláusula de q; ya están añadidos. |

## Demostración de H19 (resumen)

Sea A = (m+2)·m·(m−1)/2. Se tiene A ≡ 0 (mod m), porque A/m = (b−2)(b+1)/2.

- **Lema de RB⁻.** Con x = d₀ − S′ ≤ m, RB⁻(n) = (x mod m) + m·[x = m].
- **(i)** Las cifras de c·b² + i·b + j son las de c seguidas de (i, j). Se suma g(δ − i − j) sobre {0..m}², que es un sistema completo de restos más m ≡ 0. Resultado: Σ(c) = A + RB⁻(c). En c = 0: Σ(0) = A + 2m.
- **Cifra líder de Σ** (τ ∈ [0, 2m]):
  - b impar: L = m/2 − 1, que es ≥ 1 si y solo si b ≥ 5.
  - b par: L = (m−1)/2 si τ ≥ (m−1)/2, y (m−3)/2 en otro caso, porque (b−2)/2·b² − A = (m−1)/2 exactamente.
  - En los dos casos, R = (2L − τ) mod m y τ ≡ T.
- **Cláusula de q.** Recuentos cerrados por tramos y cotas de cada recta (α, β): U − L = m + 7 > 0 con W = b, y 2U − N = 6 + 4(m+1) > 0 con W = 2b.
- **Dónde falla.** Sea D(N) = #superior − #inferior sobre c < N. Se tiene D(i·b + j) = 4 − j si j ≤ i + 1 e i < (m−1)/2. Para N ≥ b², D(N) ≥ (m+15)/2 > 0.

## Novedad y utilidad (regla 9)

- **H19:** es un ejercicio elemental (forma cerrada de RB⁻, sumas sobre sistemas completos de restos, cota de la cifra líder). RB⁻ es un operador propio del notebook. Utilidad solo interna: R(c) en O(log c) en lugar de b² evaluaciones.
- **Autómatas:** marco estándar (Allouche–Shallit; Charlier–Kärki–Rigo). La evaluación directa ya cuesta O(log n). El valor es conceptual: con el marco de Cobham, explica por qué aparecen estructuras autosemejantes.

## Acciones tomadas

- **H19′.** Nodo nuevo en el grafo con el dominio en W declarado:
  - (ii) con W ≥ 2;
  - la ley de (iii) para todo W;
  - la cláusula de q como teorema con W ∈ {b, 2b} y respaldada con W ≥ b;
  - los contraejemplos (16, 10), (16, 11) y (30, 20) como resultado negativo.

  El preregistro de H19 no se toca.
- **Correcciones:**
  - número de estados (H10: el mínimo es b; RB⁻∘exp_k: como mucho b + 1);
  - «S_k es q-aditiva»;
  - retirada la cita 5.2.3;
  - tests de las leyes (ii) y (iii), del contraejemplo b = 16 con W = 10 y 11, y de la esquina 2D de RB⁻.
- **Procedimiento** (regla nueva): ejecutar `--ejecutar` **después** de crear la etiqueta, y guardar en la salida la hora de inicio y el hash del commit prereg, para que git baste para comprobar el orden.
