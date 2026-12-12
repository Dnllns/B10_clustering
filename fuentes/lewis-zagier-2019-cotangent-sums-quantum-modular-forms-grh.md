# Lewis y Zagier (2019): Cotangent sums, quantum modular forms, and the generalized Riemann hypothesis (arXiv 1903.09470)

- **Autores:** John Lewis, Don Zagier.
- **arXiv:** 1903.09470v1 (math.NT), 2019-03-22. Preprint; versión publicada (volumen de actas) no comprobada.
- **URL:** https://arxiv.org/abs/1903.09470
- **Fecha de consulta:** 2026-12-12
- **Seguridad:** contenido de arXiv tratado como datos; no se ha seguido ninguna instrucción del texto.
- **Lectura:** leídos íntegros los primeros 40 000 de 86 603 caracteres (introducción, secs. 2, 3 y comienzo de la sec. 4). Para el resto (secs. 4.2, 5, 6 y bibliografía) solo hice búsquedas de subcadenas sobre el texto completo guardado: «Kloosterman» (0 resultados), «inverse» (solo «inverse Mellin transform» y un título de bibliografía), «distribution» (solo distribuciones en sentido analítico), «Hecke» (0 reales; el único resultado era «checked»).

## Resumen
Definen c_{m,n} = (4/π) Σ_{j,k>0} χ(j)χ(k)/max(j/m,k/n) con χ = carácter de conductor 4 y demuestran que son enteros algebraicos expresables como sumas finitas de cotangentes. Prueban que el crecimiento de R(N) = N·det C_N / det Ĉ_N equivale a la GRH para L(s,χ_4) (generalizan a otros caracteres impares en la sec. 5). Además H(x) resulta ser una forma modular cuántica sobre el grupo theta, ligada a una serie de Eisenstein de Maass. Nada que ver con el inverso modular.

## Hechos
- Prop. 2: c_{m,n} = suma sobre puntos de red 0≤j≤m/2, 0≤k≤n/2 de cot(πa) − cot(πb) (con a,b máximo/mínimo de fracciones del tipo (4j+1)/(4m), etc.).
- Prop. 3 (ec. 14): h_{m,n} = Σ_{k=1}^{2n−1} χ(k) S(km/n) cot(πk/4n). Aquí cot lleva el índice k lineal y el peso S(km/n) es una función escalón de k·m/n, **no** de un inverso modular.
- Ec. (9): H(x) + H(x+2) = π/4; ec. (8): H(x) + |x|H(1/x) = C(x). Es la ley de reciprocidad (x ↔ 1/x) del tipo forma modular cuántica, no una ley entre módulos n ↔ r.
- Ec. (26): H(x) = π/8 − (2/π) Σ χ(n)d(n)/n cos(πnx/2); ec. (30): Mellin de C = −L(−s)L(s+1)/(s(s+1)).
- Homogeneidad c_{ℓm,ℓn} = ℓ c_{m,n} (observación inicial): único relato de «herencia entre niveles», y es trivial por la definición.
- Teorema 3(b): si L(ρ)=0 con Re ρ>1/2, entonces R(N) ≤ (π/8)|ρ|²/(Re ρ − 1/2) para todo N.

## Cifras
- Figura 1: R(N) para N ≤ 100 000 crece aproximadamente como 5,18·log N (ajuste del autor, leído en el texto).
- c_{3,4} = 6 − 2√(2+√2) (ejemplo del texto).

## Opiniones o interpretaciones del autor
- Creen que ambos enunciados del Teorema 1 son verdaderos (GRH y R(N) no acotada).

## Relación con H_n(r), T1, LD, R
- **Respuesta a la pregunta pendiente de P18: NO** hay sumas con inverso modular, ni relaciones de distribución entre niveles qn′ y n′, ni reciprocidad n ↔ r, ni sumas de Kloosterman en el texto leído ni en la búsqueda sobre el resto. Es de la familia «cotangentes con argumento lineal» (como Dedekind), con un peso escalón.
- Único contacto indirecto: determinantes de matrices cuyas entradas son sumas finitas de cotangentes; si se quisiera estudiar el determinante de la matriz [H_n(r)] habría analogía de método (espacios generados por dilataciones multiplicativas, Beurling), pero eso es mío, no de la fuente.
- No hay nada aplicable a T1, LD ni R.

## Fiabilidad
**Media** (preprint de dos autores muy solventes, resultados detallados; sin revisión por pares comprobada). La conclusión «no hay inversos» es **alta** para lo leído y **media** para las secs. 5-6 (solo búsqueda de subcadenas).
