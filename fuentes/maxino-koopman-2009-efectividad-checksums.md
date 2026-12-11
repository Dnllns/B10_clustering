# Maxino y Koopman 2009: The Effectiveness of Checksums for Embedded Control Networks

- Autores: Theresa C. Maxino, Philip J. Koopman. IEEE Trans. Dependable and Secure Computing, vol. 6, n.º 1, pp. 59-72, enero-marzo 2009. DOI 10.1109/TDSC.2007.70216 (DOI impreso en la primera página del PDF).
- URL: https://users.ece.cmu.edu/~koopman/pubs/maxino09_checksums.pdf
- Fecha de consulta: 2026-12-11
- Estado de lectura: leídas las páginas 1 a 8 del PDF (secciones 1 a 4.1 y las figuras 1 a 6). No leídos los apéndices A y B (derivaciones) ni las secciones 4.2 en adelante.

## Resumen
Compara XOR, suma en complemento a dos, suma en complemento a uno, Fletcher, Adler y CRC como detección de errores en redes embebidas, con inyección simulada de errores y análisis. Los modelos de error son bits independientes en un canal binario simétrico (BER) y ráfagas. La métrica central es la distancia de Hamming (HD), la fracción de errores no detectados en la HD y la probabilidad de error no detectado P_ud. Conclusión: CRC si se puede pagar; Fletcher como compromiso; complemento a uno para redes muy limitadas.

## Hechos
- La suma en complemento a uno (módulo 2^k − 1, es decir RB⁺ en base 2^k) detecta todos los errores de 1 bit, tiene HD = 2 para todas las longitudes y detecta todas las ráfagas de hasta k − 1 bits.
- Orden de bloques irrelevante para XOR, complemento a dos y complemento a uno (la suma es conmutativa). Fletcher y Adler sí dependen del orden gracias a la segunda suma.
- Fuentes de errores no detectados en sumas aditivas: (1) un par de bits en la misma posición de dos bloques, uno 0→1 y otro 1→0; (2) inversión del MSB de dos bloques cualesquiera (en complemento a dos, el acarreo de salida se pierde); (3) un bit del dato invertido y el bit correspondiente del checksum también invertido.
- En complemento a uno el acarreo del MSB se reinyecta en el LSB, y por eso los errores en el MSB se detectan "salvo" el caso de pares de ceros o de unos; el resto del comportamiento coincide con el complemento a dos (sección 3.3).
- Fletcher (complemento a uno, módulo 255 o 65535, segunda suma ponderada por posición) tiene HD = 3 hasta una longitud dependiente del módulo y HD = 2 más allá. Adler usa módulo primo (65521 para 32 bits).
- Verificación experimental citada en el texto: Fletcher-8 tiene HD = 2 desde 68 bits en adelante, HD = 3 por debajo; Adler-8 tiene HD = 3 por debajo de 60 bits; Adler-16 por debajo de 2024 bits.
- Los CRC son independientes de los datos; las sumas (y Fletcher) dependen de los datos: el peor caso es el de igual número de ceros y unos en cada posición de bit, y los datos aleatorios casi lo alcanzan.
- Una creencia extendida es que todo checksum detecta con probabilidad 1/2^k. El artículo muestra que es falsa para sumas y Fletcher en longitudes grandes (P_ud mayor que 1/2^k), y que citas anteriores lo atribuyen a la no uniformidad de los datos.
- Los autores no consideran un checksum que use "la cifra más significativa" como tal; su tratamiento del MSB es solo sobre la propagación del acarreo.

## Cifras
- Fracción de errores de 2 bits no detectados, XOR: (n − k) / (k (n − 1)), tendiendo a 1/k para n grande (12,5 % para k = 8; 3,125 % para k = 32).
- Complemento a dos, caso de datos peor: aproximadamente (k + 1) / (2 k²) de los errores de 2 bits no se detectan.
- Complemento a uno, datos peores: el texto dice que "aproximadamente 1/2k" de los errores de 2 bits se detectan, y lo compara con XOR. La frase es ambigua o está mal redactada (por contexto parece querer decir "no detectan", pues se dice que es la mitad de la razón de XOR, que es 1/k). Marcado como dudoso; consultar el apéndice A.
- Datos todo ceros o todo unos: P_ud asintótica de errores de 2 bits tiende a 2/n (n = longitud de la palabra de código en bits) para complemento a uno.
- Fletcher-32: se espera HD = 2 a partir de 1 048 592 bits (por la ecuación del artículo); Adler-32 HD = 3 por debajo de 1 048 368 bits (idem).
- BER usada: 10^-5 en las figuras de P_ud.

## Opiniones o interpretaciones de los autores
- "One's complement addition checksums should be used for very lightweight checksums."
- Recomiendan CRC siempre que sea posible.

## Fiabilidad: alto (artículo revisado por pares en IEEE TDSC, leído en el original, con simulación y análisis; la ambigüedad indicada es de redacción y no cambia las conclusiones generales).
