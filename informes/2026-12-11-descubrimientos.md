# Descubrimientos del proyecto hasta el 2026-12-11 (informe consolidado)

- **Proyecto:** «Simetría y predicción geométrica en representaciones matriciales de transformaciones de cifras».
- **Fuente de los datos:** el grafo de conocimiento (`grafo/grafo_conocimiento.json`). Aquí solo figura como hallazgo firme lo VERIFICADO por una vía independiente; lo pendiente se marca.
- **Informes de cada línea:**
  - `informes/2026-12-11-p11-espectro-cuadrado-vedico.md`;
  - `informes/2026-12-11-p12-reduccion-bloques-fractal.md`;
  - `informes/2026-12-11-p17-h22-rb-resta-primos.md`;
  - y las verificaciones `informes/*verificacion*`.

## ¿Se ha descubierto algo nuevo?

**Sí, aunque es modesto, y la utilidad práctica sigue sin aparecer.**

1. **Un teorema no publicado (C2′, P11).** Si p ≥ 7 es primo, los p − 1 valores de la transformada de Fourier del cuadrado védico módulo p son todos distintos. La prueba es una congruencia p-ádica exacta: 2F(t) − p ≡ −(p/6)·t·π². La conjetura inicial («p ≥ 5») falló en p = 5, donde F(1) = F(2) = 5φ, y se explicó por qué solo falla ahí. El teorema está demostrado, se ha confirmado en 15 primos nuevos (53–113) y lo ha verificado una vía independiente.
2. **Leyes exactas de los operadores propios del notebook.** RB⁻, la «resta» de cifras, no es una congruencia, porque depende de la primera cifra. Aun así, se han encontrado y demostrado sus leyes:
   - coincidencias de la transpuesta (H14);
   - reducción por bloques (H19);
   - comportamiento sobre los primos (H22): oscila con la escala, salvo si b − 1 es potencia de 2. **H22 VERIFICADA** (`informes/2026-12-12-verificacion-h22.md`).

   Son nuevas en el sentido débil de que el operador es propio del proyecto. Sus pruebas son elementales.
3. **P18 (2026-12-12): la DFT con m compuesto.** Informe: `informes/2026-12-12-p18-dft-compuestos.md`.
   - F(a, c) solo depende de la clase (g, t), con g = mcd(a, c, m) y t = (a/g)(c/g) mod m/g, y hay σ(m) clases (T1).
   - Con una relación de distribución (LD) se heredan las excepciones de los módulos pequeños: el cero de m = 3 pasa a m = 3p (P3p) y la coincidencia de m = 5 pasa a m = 5q con q ≡ ±1 (mod 5) (P5q). Si m es par y μ(m) = 0, m no es genérico (R).
   - **VERIFICADO:** T1, LD, herencia, R, P3p, P5q, y que λ(n) ≤ 2 implica H_n racional (`informes/2026-12-12-verificacion-h23.md`).
   - **H23 CONFIRMADA** en 49 módulos nuevos (todos con m > 60). Las conjeturas de genericidad C1–C3 se cumplen, pero **siguen sin demostrar**.
   - **Novedad:** no se halló precedente, con fiabilidad baja como prueba de ausencia. Falta leer Lewis–Zagier (arXiv 1903.09470). **Utilidad:** ninguna medida frente a un método de referencia; queda como pregunta abierta.
   - **Refinamiento P6 de C2′:** 2F(t) − p ≡ −(p/6)·t·(π² − π³) (mod 𝔮^{p+3}) es ahora un **teorema VERIFICADO para p ≥ 7** (`informes/2026-12-12-verificacion-p6.md`). La optimalidad (v = p + 3 salvo p = 11) está comprobada en p = 7..31; su explicación solo está esbozada.
4. **Todo lo demás es redescubrimiento.** Es la teoría conocida aplicada con rigor:
   - los periodos de Carmichael (H8);
   - la q-aditividad de Gelfond (H18);
   - los conjuntos de cifras prohibidas de Maynard y los path sets de Abram–Lagarias (la dimensión 2·log m/log b);
   - las sucesiones automáticas (H10 y H14b);
   - el filtro de cuadrados de GMP (H16).

   Cada caso queda identificado con su fuente.

## Tabla de hallazgos

| Hallazgo | Estado | ¿Nuevo? | ¿Útil frente a la referencia? |
|---|---|---|---|
| Teorema C2′ y soporte completo de la DFT del cuadrado védico (P11, H20) | VERIFICADO | **Sí** (no publicado; técnica de Wan/Lin) | No (Rader, Good–Thomas) |
| Refinamiento P6 de C2′ (p ≥ 7) | VERIFICADO (teorema) | Sí, como C2′ | No |
| P18: F por clases (g, t), LD, herencia de m = 3 y m = 5, R | VERIFICADO | Sin precedente hallado (búsqueda de fiabilidad baja) | Sin medir |
| P18: genericidad C1–C3 (H23, 49 módulos) | CONFIRMADA, **conjetura sin demostrar** | Ídem | Sin medir |
| Excepción estructural de p = 5 (refuta H17-C2) | VERIFICADO | Sí | No |
| C1′: escribir 0 como m suma 1 al rango | VERIFICADO | Bajo (Steinberg 2021) | No |
| Estructura de la DFT: reflexión con la suma de Ramanujan, bloques por caracteres, D4 toroidal | VERIFICADO | Bajo (Carlitz–Olson, Hur–Lubberts) | No |
| H14: coincidencias de la transpuesta de RB⁻ por la cifra líder | VERIFICADO | Débil (operador propio) | No |
| H19: ley exacta de la reducción de RB⁻ por paridad de la base | VERIFICADO | Débil | Solo interna (R(c) en O(log c)) |
| H22: RB⁻ sobre primos, oscilación y dicotomía m = 2^a | VERIFICADO | Bajo-moderado (corolario del TNP en progresiones y de la primera cifra de los primos) | Negativa: los filtros de RB⁻ son la rueda mod m |
| H18: autosemejanza exacta de la reducción; esqueleto fractal del producto | VERIFICADO | No (Gelfond, Maynard, Abram–Lagarias) | No |
| H10 y H14b: automaticidad, con estados mínimos b, b + 1 y m + 2 | VERIFICADO | No (Allouche–Shallit) | Conceptual |
| H8: periodicidad en k con periodo λ(b − 1) | VERIFICADO | No (Carmichael) | No |
| H9: biyección x ↦ x^k e igualdad de coincidencias | VERIFICADO | No | No |
| H13: duplicar y reducir (el 3-6-9 que no aparece en base 10) | VERIFICADO | No (orden de 2 mod m) | No |
| H16: raíces digitales de potencias como filtro de cuadrados | VERIFICADO | No | **Sí, pero ya se usa:** es el segundo filtro de GMP |
| H15: operadores del proyecto como dígito de control | VERIFICADO | — | **No:** no superan a Luhn ni a Verhoeff |

## Lo que se descartó (resultados negativos, que también cuentan)

- **H7.** «Solo Σd es función de n mod (b − 1)» es falsa, y se reformuló.
  - La información de divisibilidad de las reducciones de cifras se limita a los primos de b − 1 (H7-c).
  - El filtro multibase se reduce a una criba por ruedas.
  - H22 lo extiende a RB⁻: depender de la primera cifra no aporta nada sobre la primalidad.
- **H4.** La transformación de seis cifras lleva primo a primo en un 19,6 %, lo mismo que un control aleatorio. No hay efecto.
- **H17-C2.** Refutada en p = 5.
- **H19.** La cláusula de q falla con algunos W < b, porque no se declaró el dominio en W.
- **Exploración de P12.** El nulo del recuento de cajas estaba mal justificado; la conclusión se sostiene por un argumento analítico.

## Respuesta a las intuiciones del usuario

- **3-6-9:** en base 10, duplicar y reducir nunca visita 3, 6 ni 9, porque las potencias de 2 mod 9 no son múltiplos de 3 (H13). Vale para toda base: el conjunto excluido es predecible.
- **Cuadrado védico, grupos cíclicos y nodo central:** la aritmética modular explica casi todos los patrones. El cuadrado védico tiene una estructura espectral rica, que es lo que dio el resultado nuevo (C2′).
- **«Al reducir por bloques aparecen fractales»:**
  - es cierto como autosemejanza exacta: la matriz reducida es la original más una constante;
  - con el producto de cifras aparece un fractal de verdad (Cantor × Cantor) en el límite;
  - ninguna matriz finita es fractal en sentido estricto.
- **Beejank (prueba del nueve):** se generaliza a filtros de potencias (H16). Útil, pero ya está en GMP.

## Qué queda abierto

1. ~~Demostrar el refinamiento P6 de C2′~~: **VERIFICADO el 2026-12-12** como teorema para p ≥ 7. Queda abierta la explicación general de su optimalidad (v = p + 3 salvo p = 11), solo esbozada.
   - Nuevo: demostrar C1–C3 de P18, leer Lewis–Zagier (1903.09470) y buscar una aplicación medida frente a Rader, Good–Thomas o Paley.
2. ~~Verificar H22~~: VERIFICADA el 2026-12-12. Además, la contradicción de la ficha se resolvió a favor de 1/9 y 5/9, y Glunz se equivoca.
3. H19′: la cláusula de q con todo W ≥ b (respaldada, sin cota general).
4. Hipótesis sacadas de la literatura y aún sin hacer:
   - espectro de dimensiones de los conjuntos de nivel de RB⁺∘P (path sets);
   - constante de Maynard κ = b/(b − 1) para primos sin la cifra 0 en las bases 12–16;
   - frecuencias de RB⁺∘exp_k sobre los primos;
   - RB⁻ como checksum frente a Fletcher, con baja expectativa.
5. Líneas antiguas pendientes: P10 (el dúplex védico) y el paso 4 (H7b como teorema de densidad).

## Valoración de la utilidad (regla 9)

- Ningún resultado supera a un método de referencia establecido.
- Lo más cercano a la utilidad es H16, el filtro de cuadrados, y ya lo usa GMP.
- Las líneas de primos (H7, H22) acaban siempre en lo mismo: las transformaciones de cifras solo aportan congruencias módulo b − 1, b y b + 1, que una criba por ruedas ya contiene.
- Si se busca utilidad, la vía más prometedora no son los primos. Habría que ir a la estructura algebraica (P11) o a la detección de errores, aunque H15 ya fue negativa.
