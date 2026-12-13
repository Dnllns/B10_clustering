# Berndt, Kim, Zaharescu: Evaluations and Relations for Finite Trigonometric Sums (arXiv 2403.03445)

- **Autores:** Bruce C. Berndt, Sun Kim, Alexandru Zaharescu. arXiv 2403.03445 (v1, marzo 2024; HTML leído completo, 82 000 caracteres). Distinto de arXiv 2210.00180 (ficha berndt-kim-zaharescu-2022-...).
- **URL:** https://arxiv.org/abs/2403.03445
- **Fecha de consulta:** 2026-12-13

## Resumen
Evalúa sumas trigonométricas finitas por integración de contorno y relaciones de tres sumas, demuestra reciprocidades y, en la Sección 3, define análogos de las sumas de Ramanujan añadiendo la condición (ℓ,k)=1 a sumas de senos, que evalúa con Möbius. La Sección 4 da un análogo del criterio de Franel–Landau para la Hipótesis de Riemann con fracciones de Farey. La Sección 7 repasa resultados conocidos de Dedekind–Rademacher, donde sí aparece un inverso, pero en el argumento de la función diente de sierra.

## Hechos
- Búsqueda en el texto: «inverse» y «Kloosterman»: **0 apariciones**.
- La única aparición de un inverso modular es en el repaso de la Sec. 7 (Lema 7.8, citado de otro trabajo): S_{α,β}(h,k) = Σ_{j mod hk} e^{2(jα/h + jβ/k)πi} ((j/hk)) ((jh′/k)), con (h,k)=1 y hh′ ≡ 1 (mod k). Es una suma de Dedekind–Rademacher: h′ multiplica j dentro de ((·)), no está en una fase sobre unidades. Su expresión con cotangentes es 1/(4k) Σ_{j=1}^{k−1} cot((j/k + α/h + β/k)π)…(texto truncado en mi lectura).
- Teor. 3.1: para k impar ≥ 3, S̃(k) = Σ_{1≤ℓ<k, ℓ impar, (ℓ,k)=1} (−1)^{(ℓ−1)/2} sin(πℓ/(2k)) = ((−1)^{(k−1)/2}/2)·μ(k). (ℓ aparece solo como índice, nunca ℓ̄.)
- Ec. (4.1): c_q(1)=Σ_{(k,q)=1} e(k/q)=μ(q); el análogo de Franel–Landau usa Σ_{γ∈F_Q} e(γ) = Σ_{q≤Q} μ(q).
- Cor. 7.7 (Teor. 2.14 de otra referencia): reciprocidad p Σ cot(πnp/q)cot(πnμ/q) + q Σ cot(πnq/p)cot(πnμ'/p) = polinomio, con p, q coprimos y p+q=μc. Sin inverso.

## Cifras
- No hay cifras numéricas propias que usar; resultados simbólicos.

## Opiniones o interpretaciones del autor
- Presentan las sumas con (ℓ,k)=1 como «not studied in the literature» (parafraseado de la introducción).

## Relevancia para P19 (mi lectura)
Cierra la pista pendiente de la tercera ronda: la única «unidad con coprimalidad» (Sec. 3) no lleva inverso en la fase; la única fase con inverso (Lema 7.8) es Dedekind–Rademacher con suma sobre todo j mod hk. Ni H_n(r) ni los resultados de §15 aparecen.

## Fiabilidad
**Media** (preprint; autores de referencia en el tema). Lectura parcial de las Secciones 5–13 (solo busqué las palabras clave en todo el texto).

## Citas textuales
- «we add coprime conditions to the summands and thereby define analogues of Ramanujan sums, which we in turn evaluate.» (Resumen)
