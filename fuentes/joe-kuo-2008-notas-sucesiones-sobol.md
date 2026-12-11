# Joe y Kuo 2008: Notes on generating Sobol' sequences

- Autores: Stephen Joe, Frances Y. Kuo (UNSW). Agosto de 2008. Notas técnicas, no artículo revisado.
- URL: https://web.maths.unsw.edu.au/~fkuo/sobol/joe-kuo-notes.pdf
- Fecha de consulta: 2026-12-11
- Estado de lectura: leída entera (3 páginas).

## Resumen
Describe cómo se generan las sucesiones de Sobol' en base 2: un polinomio primitivo de grado s_j sobre Z_2 define una recurrencia XOR para los números de dirección m_k, y el punto i-ésimo es el XOR de los v_k = m_k / 2^k correspondientes a los bits de i. La implementación de Antonov-Saleev recorre el código Gray y reordena los puntos en cada bloque de 2^m sin cambiar la uniformidad. Es la presentación operativa de una "matriz generadora" triangular superior sobre F_2.

## Hechos
- Los números de dirección iniciales m_1..m_s deben ser impares y m_k < 2^k; esto da una matriz generadora triangular superior con unos en la diagonal.
- Ejemplo: polinomio x^3 + x + 1, m = (1, 3, 7) da m_4 = 5, m_5 = 7 y los puntos 0, 0.5, 0.75, 0.25, 0.875, 0.375.
- El código Gray gray(i) = i XOR floor(i/2) cambia un solo dígito entre i − 1 e i, y reordena los enteros dentro de cada bloque de 2^m.
- Los criterios de búsqueda de direcciones se remiten a Joe-Kuo 2003 (ACM TOMS 29) y Joe-Kuo 2008 (SIAM J. Sci. Comput. 30), con objetivo de dimensión 21201. Los archivos de números de dirección se publican en la web del autor. No he leído esos dos artículos.
- Opinan que saltarse los primeros puntos (la recomendación de descartar potencias de 2) no les convence.

## Cifras
- Dimensión objetivo: 21201.

## Opiniones o interpretaciones de los autores
- "Less persuaded" sobre la recomendación de saltar puntos iniciales (sección 4).

## Fiabilidad: alto para la definición del algoritmo (notas de los autores de la referencia estándar de direcciones de Sobol'); medio para afirmaciones sobre las propiedades del t-valor (no aparecen aquí).
