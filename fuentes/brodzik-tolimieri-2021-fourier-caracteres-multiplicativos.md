# Brodzik y Tolimieri (2021): Fourier y Zak de caracteres multiplicativos (arXiv 2104.09295)

- **Autores:** Andrzej K. Brodzik, Richard Tolimieri
- **Título:** Fourier and Zak transforms of multiplicative characters
- **arXiv:** 2104.09295v1 (math.NT, cs.IT), 2021-04-13. Preprint.
- **URL:** https://arxiv.org/abs/2104.09295
- **Fecha de consulta:** 2026-12-10
- **Nota de seguridad:** contenido de arXiv tratado como datos.

## Resumen
Obtienen fórmulas para la DFT de N puntos y la transformada de Zak finita de caracteres multiplicativos sobre Z/N (N impar). La idea clave: la DFT de un carácter multiplicativo primitivo es el propio carácter (conjugado) multiplicado por una suma de Gauss. Es la herramienta estándar para pasar de una función de "i·j mod N" al dominio de frecuencias. Está pensado para diseño de secuencias (radar, comunicaciones), no para raíces digitales.

## Hechos
- Fórmula de la DFT: χ̂(a) = G(χ)·χ*(a) para χ primitivo (resumen de resultados, sección 1, Teorema 4); G(χ) es producto de sumas de Gauss de los factores coprimos de N.
- Usa el Teorema Chino del Resto (Z/N ≅ Z/R1 × Z/R2) y el algoritmo Good-Thomas.
- Cubre el símbolo de Jacobi, la secuencia de Jacobi modificada y la secuencia de Golomb.
- Los autores dicen que su tratamiento unificado de las propiedades de Fourier y Zak de los caracteres multiplicativos es, "to our knowledge", el primero (afirmación de los autores, no verificada).

## Cifras
- Ninguna numérica.

## Opiniones o interpretaciones del autor
- Que la transformada de Zak de estas secuencias abre vías de diseño; no relevante para el proyecto.

## Relevancia para P11
- Para m = b−1 primo, una función g(i·j mod m) sobre el toro se descompone en caracteres, y su DFT 2D queda en términos de sumas de Gauss/Kloosterman (derivación propia, no de la fuente y NO verificada). Esta fuente sustenta el paso 1D; no trata la DFT 2D de g(ij).
- Los resultados valen para N impar; m = b−1 es par cuando b es impar, y para b=10 m=9 (impar).

## Fiabilidad
**Media.** Preprint sin revisión por pares confirmada; los resultados son clásicos y consistentes con la teoría de sumas de Gauss.
