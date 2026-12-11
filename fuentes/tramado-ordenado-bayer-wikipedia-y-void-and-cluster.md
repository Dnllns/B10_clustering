# Tramado ordenado (matriz de Bayer) y void-and-cluster

- Fuentes: (a) Wikipedia, "Ordered dithering" (https://en.wikipedia.org/wiki/Ordered_dithering); (b) resultados de búsqueda sobre Ulichney (void-and-cluster, RAPSD, anisotropía), sin lectura de los PDF originales.
- Referencia original citada por Wikipedia: B. Bayer, "An optimum method for two-level rendition of continuous-tone pictures", IEEE International Conference on Communications, 1973, vol. 1, pp. 11-15. No leída.
- Fecha de consulta: 2026-12-11
- Estado de lectura: (a) leída con WebFetch dirigido; (b) de segunda mano (extractos del buscador).

## Resumen
La matriz de Bayer es el mapa de umbrales de tramado ordenado; se genera recursivamente con productos de Kronecker y admite una fórmula solo con aritmética de bits: entrelazado de bits (de XOR(i, j) con i), inversión de bits y división por n². Es, por tanto, una transformación de cifras en base 2 autosemejante. El método void-and-cluster de Ulichney genera matrices de ruido azul, evaluadas con el espectro de potencia promediado radialmente (RAPSD) y la anisotropía.

## Hechos
- Fórmula en bits (Wikipedia): M(i, j) = bit_reverse(bit_interleave(bitwise_xor(i, j), i)) / n².
- Wikipedia afirma que "for matrices whose side length is a power of two there is an optimal threshold matrix" (no se da la demostración en la página; leída solo la afirmación).
- Wikipedia dice que la matriz de ruido azul "keeps the Bayer's good high frequency content" con cobertura de frecuencias más uniforme y menos patrones visibles.
- De segunda mano (extractos): el RAPSD de Ulichney promedia el espectro 2D en anillos de igual radio; estima el espectro como media de 10 periodogramas de patrones de 256 × 256; la anisotropía justifica resumir con un RAPSD 1D.
- No encontré una comparación directa y cuantitativa Bayer frente a void-and-cluster (RAPSD o anisotropía) en lo consultado.

## Cifras
- Sin cifras propias relevantes (solo el tamaño 256 × 256 y 10 periodogramas citados de segunda mano).

## Opiniones o interpretaciones
- Los patrones de ordenado tienen estructuras periódicas que el ruido azul evita (extracto de búsqueda, de segunda mano).

## Fiabilidad: medio-bajo (Wikipedia + extractos sin lectura de las fuentes primarias; la fórmula de bits se puede comprobar numéricamente, así que no depende de confianza en la fuente).
