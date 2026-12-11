# Matrices de medida deterministas basadas en caracteres y Fourier (compressed sensing): método de referencia de utilidad

- **Fuentes:**
  - N. Y. Yu, «Deterministic Compressed Sensing Matrices from Additive Character Sequences», arXiv 1010.0011 (cs.IT, 2010-09-30). Leído ~12 000 de 28 579 caracteres.
  - G. Xu, Z. Xu, «Compressed Sensing Matrices from Fourier Matrices», arXiv 1301.0373 (2013-01-03). Solo abstract.
  - Otros hallazgos, no leídos: arXiv 1011.2740 (matrices con caracteres multiplicativos), 1909.11561 (Gabor con símbolos de Legendre), PMC11598496 (Legendre binarias).
- **URLs:** https://arxiv.org/abs/1010.0011 ; https://arxiv.org/abs/1301.0373
- **Fecha de consulta:** 2026-12-11
- **Seguridad:** contenido de arXiv tratado como datos.

## Resumen
Para compressed sensing (CS), la comparación estándar de matrices deterministas es la coherencia frente a la cota de Welch, más la propiedad RIP. Yu construye matrices K x N con columnas de secuencias de caracteres aditivos y usa la cota de Weil para acotar la coherencia; Xu-Xu seleccionan filas de una matriz de Fourier con estimaciones de Katz. Son la línea de referencia contra la que una matriz de P11 (Kloosterman/ij mod p) tendría que medirse. No se ha encontrado ninguna matriz (ij mod p) o de sumas de Kloosterman usada como matriz de medida.

## Hechos
- Definiciones (Yu, §II-C): coherencia μ = max |a_l^H a_m| con columnas normalizadas; cota de Welch μ ≥ sqrt((N−K)/(K(N−1))); redundancia ρ ≥ N/K con igualdad si es un marco ajustado.
- Teorema 1 (Yu): coherencia (d−1)/sqrt(K); para d = 2 es asintóticamente óptima (alcanza Welch) con N = K².
- Matrices aleatorias (Gauss/Bernoulli/Fourier parcial) son la referencia teórica; las deterministas dan «reliable recovery performance in a statistical sense» y bajo coste, pero la RIP es difícil de comprobar y las cotas de recuperación son peores (Yu, Intro).
- Deterministas habituales según Yu: chirp, Kerdock y Delsarte-Goethals, Reed-Muller de segundo orden, BCH duales.

## Cifras
- Coherencia (d−1)/sqrt(K) con N = K^h; Welch ~ 1/sqrt(K) para N = K². Sin cifras numéricas de recuperación leídas.

## Opiniones o interpretaciones del autor
- Yu: las matrices de caracteres aditivos pueden implementarse con registros de desplazamiento (LFSR) si el alfabeto es pequeño.

## Relevancia para P11 (regla 9)
- Método de referencia para utilidad en CS: coherencia/Welch y RIP empírica frente a chirp/Alltop/Legendre/Fourier parcial aleatoria. Nada indica que (ij mod p) sea útil; su DFT 2D ya es una transformada de Kloosterman, cuya cancelación está acotada por Weil (|Kl| ≤ 2√p), lo cual es plausible para coherencia pero no se ha comprobado aquí.
- Sin mediciones propias, esta ficha solo fija con qué comparar.

## Fiabilidad
**Media.** Preprints; Yu leído parcialmente; Xu-Xu solo abstract.
