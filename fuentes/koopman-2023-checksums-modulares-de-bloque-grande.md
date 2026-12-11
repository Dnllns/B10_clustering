# Koopman 2023: Large-Block Modular Addition Checksum Algorithms

- Autor: Philip Koopman (Carnegie Mellon University). Año: 2023 (el nombre del archivo indica 2023; el PDF no trae otra fecha visible en las páginas leídas).
- URL: https://users.ece.cmu.edu/~koopman/pubs/koopman2023-Large_Block_Checksums.pdf
- Fecha de consulta: 2026-12-11
- Estado de lectura: leídas las páginas 1 a 6 (resumen, terminología, definiciones de single-sum y dual-sum, línea base y metodología). No leídas las secciones de resultados sobre módulos óptimos (253 y 65525 según el resumen) y la explicación del mecanismo.
- Aplicación: complementa a maxino-koopman-2009-efectividad-checksums.md.

## Resumen
Introduce el tamaño de bloque como parámetro de diseño de los checksums de suma modular y busca de forma empírica módulos mejores. Define el vocabulario (palabra de datos, valor de comprobación, palabra de código, BER, HD, P_ud) y fija el protocolo de evaluación por simulación Monte Carlo. Resultado anunciado en el resumen: bloques grandes con módulo adecuado dan rendimiento "Hamming Distance 3" en longitudes de palabra mucho mayores que Fletcher y Adler.

## Hechos
- Parametrización: el módulo debe estar en [2^(k-1) + 1, 2^k]. Los casos clásicos son Twos (módulo 2^k), Ones (2^k − 1), Prime (mayor primo por debajo de 2^k: 251 para 8 bits, 65521 para 16 bits en la tabla de la sección II.C; la tabla también recoge 65 521 como Adler-32).
- Complemento a uno: se incrementa la suma si hay acarreo de salida; el "wrap" del acarreo hace que sea "less vulnerable to bit faults on the top-most bit of a block" (sección II.C).
- Dual-sum (Fletcher y Adler): la segunda suma es la suma ponderada Σ (n − i)·SumA_i; los pesos son periódicos mod M, por lo que hay una "rollover length" igual al módulo. Más allá de esa longitud, dos errores de 2 bits separados exactamente M bloques se cancelan en SumB y solo queda la protección de SumA.
- Protocolo: generador PCG de 32 bits, inyección de 1 a 5 bits invertidos, cientos de millones de experimentos por punto, BER de 10^-6 (y 10^-5 en la figura de referencia); P_ud ≈ combin(c, HD)·fracción_no_detectada_HD·BER^HD·(1 − BER)^(c − HD) + el término HD + 1.
- Definición de referencia ideal: "Idealized HD=1/2/3" con probabilidad 1/65536 de error no detectado por encima de la HD, útil como línea base de comparación.

## Cifras
- BER 10^-6, palabras de hasta 32 Kbits: errores de 1 bit ≈ 1 de cada 31,5 palabras de código; de 2 bits ≈ 1 de 1923; de 3 bits ≈ 1 de 175 971 (sección II.A).
- Módulos que el resumen identifica como especialmente buenos: 253 (8 bits) y 65525 (16 bits). No he leído los resultados que lo respaldan.

## Opiniones o interpretaciones del autor
- Argumenta que la métrica importante es la P_ud y que los resultados relativos entre algoritmos se mantienen aunque cambie el BER.

## Fiabilidad: medio-alto (artículo del mismo grupo de Maxino 2009, leído solo en parte; no he confirmado si tiene versión revisada por pares; el PDF alojado en la web del autor no indica sede de publicación).
