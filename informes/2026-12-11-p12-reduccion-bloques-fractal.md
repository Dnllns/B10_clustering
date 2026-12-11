# P12: reducción por bloques de la supermatriz. ¿Aparece un fractal? (informe de resultados)

- **Fecha:** 2026-12-11.
- **Rama:** `investigacion/p12-reduccion-bloques`.
- **Origen:** intuición del usuario: «aplicando RB a cada matriz de la supermatriz aparecen propiedades fractales en la matriz generada resultado de la reducción» (`fuentes/aporte-usuario-reduccion-fractal-2026-12-11.md`).
- **Estado:** todo VERIFICADO: H18, H19 en el dominio preregistrado y los autómatas de H10 y H14b (`informes/2026-12-11-verificacion-h19-automatas.md`).
- **Leyes y demostraciones:** `informes/definiciones-formales.md` §6.

## Resumen

1. **La intuición es correcta en un sentido preciso: hay autosemejanza exacta.** Con RB⁺ y exp_k, reducir cada bloque b × b de la supermatriz devuelve **la misma matriz desplazada por una constante**: R(c) ≡ T(c) + K_k (mod b − 1). Repetir la reducción vuelve a dar la misma matriz (T + 2K en el nivel 2). Es una autosemejanza por renormalización, demostrada para toda base (H18-a).
2. **El fractal de verdad está en el producto de cifras.** El esqueleto {R ≠ 0} de la reducción del producto es, en el límite, el producto de dos conjuntos de Cantor (las cifras sin el 0). Su dimensión es 2·log(b−1)/log b; en base 10, 1,9085. Los recuentos de cajas siguen una fórmula exacta a toda escala (H18-c y d).
3. **Matiz importante:** ninguna matriz finita tiene dimensión fraccionaria. El fractal es el objeto límite, y lo que se ve en pantalla es su aproximación.
4. **Con RB⁻ también hay ley exacta (H19, demostrada).** El resultado de la reducción depende de la paridad de la base: en las bases impares, R = (m − 2 − T) mod m; en las pares, una ley a trozos. Esto corrige la idea de que la reducción con RB⁻ «no es congruente con nada sencillo». El ajuste afín óptimo de las bases pares es un teorema con W ∈ {b, 2b} y falla con algunos W < b. Ese resultado negativo se ha registrado.
5. **Automaticidad (H10 y H14b, demostrada):** las matrices de RB⁺∘S_k, RB⁻ y RB⁺∘P las genera un autómata finito que lee las cifras, con b, b + 1 y m + 2 estados mínimos. Eso explica, en general, por qué aparecen estructuras autosemejantes: las sucesiones automáticas generan imágenes de tipo fractal.
6. **Novedad:** baja. Todo se sigue de la q-aditividad (Gelfond), de los conjuntos de cifras prohibidas (Maynard 2019, Abram–Lagarias) y de la teoría de sucesiones automáticas (Allouche–Shallit). **Utilidad:** no se encuentra ninguna frente a un método de referencia.

## Pregunta y método

¿Qué propiedades tiene la matriz que resulta de reducir cada bloque de la supermatriz a un número (R = RB(Σ RB(celdas)))? ¿Son fractales?

1. **Exploración**, solo en base 10 (`scripts/p12_reduccion_bloques_exploracion.py`): mapas de R, recuento de cajas y comparación con un modelo nulo.
2. **H18** (`prereg/h18`): las cuatro leyes en 9 bases nuevas y con k = 1..3. Resultado: 81/81, VERIFICADA por cuatro vías.
3. **H19** (`prereg/h19`): la ley de RB⁻, en las bases 14..25. Resultado: 24/24, VERIFICADA con demostración.
4. **Autómatas** (`scripts/p12_automatas_h10_h14b.py`): construcción explícita y comprobación exhaustiva. Resultado: 31,3 millones de casos y 0 fallos, VERIFICADOS con minimización de Moore.

## Resultados

| Resultado | Estado |
|---|---|
| (a) RB⁺∘exp_k: R ≡ T + K_k, con K_k = 2b·Σd^k; el nivel 2 da T + 2K | VERIFICADO (demostración y 4 vías) |
| (b) f = id: ley afín para cualquier disposición | VERIFICADO |
| (c) Producto: R ≡ P(c)·(m(m+1)/2)²; R = 0 ⇔ P(c) = 0; con b ≡ 3 (mod 4), R distingue la paridad de P(c) | VERIFICADO; la celda c = 0 es especial |
| (d) Cajas: N_L(b^s) = A_n·mⁿ + A_n + [s ≥ 1]; la dimensión tiende a 2·log m/log b | VERIFICADO (igualdad exacta) |
| H19: Σ(c) = A + τ(c); bases impares: R = (m−2−T) mod m; bases pares: ley a trozos | VERIFICADA (teorema; la cláusula de q, con W ∈ {b, 2b}) |
| H10 y H14b: autómatas con b, b + 1 y m + 2 estados mínimos; matrices 2D independientes de e (salvo el producto) | VERIFICADO (demostración y minimización) |

## Qué se corrigió por el camino

- **Conclusión negativa de la exploración.** La exploración concluyó que «la dimensión de los ceros es igual a la del nulo». La conclusión se sostiene, pero la justificación era falsa: con un nulo de 500 semillas, los valores caen fuera del IC95. El argumento válido es analítico: un conjunto de densidad positiva tiene dimensión 2.
- **Primera explicación de RB⁻.** Daba la primera cifra como m/2, y en realidad es m/2 − 1. H19 se preregistró con la versión corregida.
- **Convención de agrupación.** El notebook agrupa con `row_len = w` y los scripts con W. Se ha documentado en §6.

## Novedad y utilidad (regla 9)

- **Novedad:** baja.
  - La autosemejanza (a) es la q-aditividad de S_k (Gelfond 1968).
  - La dimensión del esqueleto es la de los conjuntos sin una cifra (Maynard 2019, §1; Abram–Lagarias 2014, Teorema 1.1).
  - La automaticidad es estándar (Allouche–Shallit, cap. 5).
  - Lo propio del proyecto es la forma concreta de las leyes con la reducción RB(Σ RB): la constante K_k, el coeficiente m/2 cuando b ≡ 3 (mod 4) y la ley de RB⁻ por paridad.
- **Utilidad:** ninguna demostrada. La reducción es una suma ponderada módulo m, menos informativa que la propia matriz.

## Reproducibilidad

- **Scripts:**
  - `scripts/p12_reduccion_bloques_exploracion.py`;
  - `scripts/p12_h18_reduccion.py`;
  - `scripts/p12_h19_rb_resta_paridad.py`;
  - `scripts/p12_automatas_h10_h14b.py`.
- **Tests:** `scripts/test_p12.py`.
- **Datos:** `datos/p12_*.csv`.
- **Verificación:** `verificacion/2026-12-11-p12/` e `informes/2026-12-11-verificacion-p12.md`.
