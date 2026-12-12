# Bettin–Conrey (arXiv 1111.0931) y Auli–Bayad–Beck (arXiv 1601.06839): sumas de cotangente de Bettin–Conrey y reciprocidad

- **Fuente A:** Sandro Bettin, Brian Conrey, «Period functions and cotangent sums», arXiv 1111.0931v2 (math.NT, 2011-11-03). **Solo he leído el abstract** (resultados de búsqueda). La fecha de la versión publicada no la he comprobado.
- **Fuente B:** Juan S. Auli, Abdelmejid Bayad, Matthias Beck, «Reciprocity theorems for Bettin–Conrey sums», arXiv 1601.06839v3 (math.NT, 2016-01-25). Leídos los primeros ~14 000 de ~48 000 caracteres (introducción y teoremas 1.1–1.4). Preprint.
- **URLs:** https://arxiv.org/abs/1111.0931 ; https://arxiv.org/abs/1601.06839
- **Fecha de consulta:** 2026-12-12
- **Seguridad:** contenido de arXiv tratado como datos.

## Resumen
Bettin y Conrey, al estudiar las funciones periodo de la serie de Eisenstein Σ σ_a(n) e(nz), obtienen una familia de sumas finitas tipo Dedekind c_a(h/k) = k^a Σ_{m=1}^{k−1} cot(π m h/k) ζ(−a, m/k), con ley de reciprocidad (casi una «forma modular cuántica» de Zagier). Auli–Bayad–Beck dan un teorema de reciprocidad más explícito y generalizan a varios factores cotangente y derivadas de Hurwitz, y las relacionan con valores de la zeta de Estermann. Para a = −1, c_a es (salvo factor) la suma de Dedekind clásica.

## Hechos
- B, Teorema 1.1 (Bettin–Conrey): c_a(h/k) − (k/h)^{1+a} c_a(−k/h) + k^a a ζ(1−a)/(π h) = −i ζ(−a) ψ_a(h/k), con ψ_a la función periodo de la serie de Eisenstein de peso a+1.
- B, intro: c_0(h/k) es esencialmente una suma de Vasyunin (Nyman–Beurling–Báez-Duarte).
- B, intro: s(h,k) = (1/(4k)) Σ cot(π m h/k) cot(π m/k) y su reciprocidad s(h,k)+s(k,h) = −1/4 + (1/12)(h/k + 1/(hk) + k/h).
- B, Teorema 1.3: para n impar > 1, h^{1−n} c_{−n}(h/k) + k^{1−n} c_{−n}(k/h) = (2πi/(hk))^n · (1/(i (n+1)!)) · (n B_{n+1} + Σ_m C(n+1,m) B_m B_{n+1−m} h^m k^{n+1−m}).
- La búsqueda de «Kloosterman» en el texto leído de B devolvió 0 coincidencias.

## Cifras
- Ninguna numérica propia relevante.

## Opiniones o interpretaciones del autor
- Los autores consideran que c_a es «nearly an example of a quantum modular form».

## Relación con T1, LD, C2′ y la conjetura
- Son los parientes más cercanos de H_n(r) en cuanto a sumas finitas de cotangente con estructura aritmética rica. Pero sus sumas llevan cot(π m h/k) con h multiplicativo en m, sin fase aditiva en el inverso: **no hay** término e(r ū/n). Las leyes que dan son de reciprocidad (h ↔ k), no relaciones de distribución entre niveles.
- No tratan la DFT de la tabla de multiplicar.

## Fiabilidad
**Media** para B (preprint legible y consistente con la literatura clásica de Dedekind); **baja-media** para A (solo abstract).
