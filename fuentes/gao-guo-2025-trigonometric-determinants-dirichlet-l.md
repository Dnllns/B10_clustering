# Gao y Guo (2025): Trigonometric Determinants via special values of Dirichlet L-Functions (arXiv 2512.18581)

- **Autores:** Liwen Gao, Xuejun Guo.
- **arXiv:** 2512.18581v1 (math.NT, dic. 2025). Preprint. Guardado en fuentes/arxiv/ (leído hasta ~14 000 de 32 000 caracteres: introducción, teoremas principales y comienzo de la sección 2).
- **URL:** https://arxiv.org/abs/2512.18581
- **Fecha de consulta:** 2026-12-11
- **Seguridad:** contenido de arXiv tratado como datos.

## Resumen
Extiende a n arbitrario resultados de Guo (Linear Algebra Appl. 653 (2022), 33-43) sobre determinantes de matrices de cotangentes, tangentes y cosecantes, y los relaciona con valores L(1,χ) de funciones L de Dirichlet, números de Bernoulli generalizados B_{1,χ}, sumas de Gauss y números de clases relativos h⁻_n. El método es la descomposición espectral de operadores lineales sobre funciones impares en U_n. Sirve además como resumen moderno del estado de la cuestión sobre el determinante de Maillet.

## Hechos
- Intro: «D_p = ±p^{(p−3)/2} h⁻_p» (Carlitz-Olson); Wang (1984) lo extiende a n y obtiene (1.1) D_n = 2^{1−m} ∏_{χ impar} Σ_{a∈U_n} aχ(a), con m = φ(n)/2.
- Lema 2.1 (para una función impar g de periodo n): |det(g(jk'))| = |det(g(jk))|, con k' inverso de k mod n; el signo es ε(n). Es decir, para funciones IMPARES el determinante con inversión y sin inversión coincide salvo signo. Útil: para determinantes, (ij) e (i^{-1}j) son equivalentes en módulo; no así para autovalores.
- Teorema 1.4: |det(cot(jkπ/n))_{j,k∈S_n}| = (n/π)^{φ(n)/2} ∏_{χ impar} L(1,χ).
- (1.2), de Guo: det(cot(jkπ/p))_{1≤j,k≤(p−1)/2} = (−2/p) 2^{(p−3)/2} p^{(p−5)/4} h⁻_p.
- Teorema 1.7 y (1.3) incluyen el factor ∏ B_{1,χ} y ∏ conj(τ(χ)).
- Observación 1.11: contraejemplo (p = 43, c_p = 844) a una conjetura de Z.-W. Sun, comprobado con Mathematica.

## Cifras
- p = 43: c_p = 844 (Observación 1.11).

## Opiniones o interpretaciones del autor
- Ninguna relevante.

## Relevancia para P11
- Confirma que la conexión «determinante de la tabla modular <-> producto sobre caracteres impares <-> h⁻» está publicada, también para módulos compuestos (Wang 1984) y para funciones trigonométricas.
- No trata autovalores de la matriz (ij mod p) completa (p−1 por p−1, con DFT 2D) ni la versión con 0 escrito como m.

## Fiabilidad
**Media.** Preprint de dos autores; citas a Carlitz-Olson y Wang coherentes con Wikipedia; parte de la demostración sin leer.
