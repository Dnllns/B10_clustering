# Aprendizaje automático y cifras de primos: Kolpakov–Rocke, Lee–Kim (retirado) y Wu et al. 2023

- **Fuentes:**
  - Kolpakov y Rocke, «On the impossibility of discovering a formula for primes using AI», arXiv 2308.10817. SOLO resumen leído: https://arxiv.org/abs/2308.10817
  - Lee y Kim, «Exploring Prime Number Classification: Achieving High Recall Rate and Rapid Convergence with Sparse Encoding», arXiv 2402.03363. SOLO resumen/estado leído: https://arxiv.org/abs/2402.03363
  - Wu, Yang, Ahsan, Wang, «Classification of integers based on residue classes via modern deep learning algorithms», Patterns 4(12):100860 (2023). https://pmc.ncbi.nlm.nih.gov/articles/PMC10724366 (leído a través del extracto de la página).
- **Fecha de consulta:** 2026-12-11

## Resumen
No hay un resultado positivo fiable de predecir primalidad a partir de cifras más allá de lo que da la divisibilidad por primos pequeños. El único positivo concreto (Lee–Kim) fue retirado por sus autores. Wu et al. muestran que redes y AutoML clasifican bien el resto módulo un primo pequeño solo si se les da la representación adecuada (binaria, base 3, suma de cifras), y que con cifras decimales crudas están al azar. Kolpakov–Rocke dan un argumento teórico de imposibilidad.

## Hechos
- Kolpakov–Rocke (solo resumen): argumentan, con probabilidad algorítmica de Kolmogorov, que el aprendizaje automático no puede descubrir una fórmula para los primos; derivan Erdős–Kac y Hardy–Ramanujan por máxima entropía y citan un «Prime Coding Theorem». No vi resultados experimentales ni precisión. El enunciado exacto no se leyó.
- Lee–Kim: reportaban recall >99 % para primos y 79 % para no primos, entrenando con 10^6 enteros y probando en 10^6–3·10^6, con codificación dispersa. La versión está RETIRADA por la autora: «further analysis showed that the proposed direction does not lead to meaningful or valid conclusions» (según la página del resumen). Las cifras no deben usarse.
- Wu et al.: tarea = clasificar n∈[0,2^32−1] por n mod p, con p=2,3,7. Con cifras decimales crudas: ≈0,50 (mod 2) y ≈0,33 (mod 3), es decir, azar. Con binario (mod 2) o base 3 (mod 3): exactitud 1,000. Con regresión de Fourier (senos y cosenos) 1,000 para mod 3 y mod 7 con 150 muestras de entrenamiento. Conclusión de los autores: el rendimiento depende de la representación, no del modelo ni del tamaño de entrenamiento.
- Una búsqueda secundaria (no verificada en la fuente) atribuye a Kolpakov–Rocke que ningún modelo con representación cruda de los enteros logra una tasa de verdaderos positivos claramente superior al azar.

## Cifras
- Lee–Kim: >99 % recall primos, 79 % no primos (RETIRADO). Base de comparación obligatoria: una rueda con primos hasta p da ya una «tasa de no primos descartados» de 1−φ(P)/P (por ejemplo 77 % con {2,3,5,7}), sin entrenamiento.
- Wu et al.: 1,000 con características adecuadas; ≈ 1/p con cifras crudas.

## Opiniones o interpretaciones del autor
- Wu et al.: la ingeniería de características sigue siendo esencial incluso con AutoML y LLM.

## Aplicación a H7/H7b
- Consistente con H7: lo que un modelo puede extraer de las cifras es divisibilidad por divisores de b−1 (suma de cifras) y de b+1 (suma alterna), equivalente a una rueda. Con esos rasgos un clasificador ya alcanza el techo de la rueda.
- Experimento sugerido (hipótesis nueva): tarea «¿es primo?» sobre n≤10^7 con los rasgos (RB⁺, RB⁻, P mod m, última cifra, L); predicción: AUC ≈ la de la regla de la rueda con los primos de b, b−1, b+1; criterio de refutación: ganancia significativa (IC 95 %) sobre la rueda a igual conjunto de primos tras validación cruzada y corrección múltiple. La línea base de la rueda es obligatoria (regla 9).

## Fiabilidad
**Baja a media.** Kolpakov–Rocke: preprint, solo resumen, afirmación teórica de alcance filosófico. Lee–Kim: retirado, no usar. Wu et al.: revista revisada por pares (Patterns), pero lectura de extracto y dominio limitado (p=2,3,7; n<2^32).
