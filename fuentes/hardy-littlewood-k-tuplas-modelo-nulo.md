# Hardy–Littlewood: conjetura de k-tuplas y corrección por obstrucciones de divisibilidad

- **Autores:** G. H. Hardy y J. E. Littlewood, "Some problems of 'Partitio numerorum'; III: On the expression of a number as a sum of primes", Acta Mathematica 44 (1923), pp. 1–70 (referencia confirmada por búsqueda; no leída). Resumen vía Wikipedia.
- **URL:** https://en.wikipedia.org/wiki/First_Hardy%E2%80%93Littlewood_conjecture ; https://en.wikipedia.org/wiki/Prime_k-tuple ; https://projecteuclid.org/euclid.acta/1485887559
- **Fecha de consulta:** 2026-12-10

## Resumen
La primera conjetura de Hardy–Littlewood predice el número de primos p<n tales que p+m1,...,p+mk son también primos, para tuplas admisibles. La frecuencia es C_P ∫ dt/(log t)^(k+1), donde C_P (serie singular) corrige la heurística de independencia 1/log^(k+1) mediante los factores locales de cada primo q. Es el modelo nulo estándar para "dos números relacionados son primos a la vez".

## Hechos
- Enunciado (Wikipedia): π_P(n) ~ C_P ∫_2^n dt/(log t)^(k+1), con C_P = 2^k Π_{q≥3 primo} (1 − w(q;m1..mk)/q) / (1 − 1/q)^(k+1), siendo w(q) el número de residuos distintos de 0, m1..mk módulo q.
- Admisibilidad: la tupla no cubre todas las clases módulo ningún primo; si no, algún miembro es siempre divisible por q.
- Gemelos: C_2 = 2 Π_{q≥3}(1 − 1/(q−1)²) ≈ 1,320323632 (constante de primos gemelos ≈ 0,6601618158 = C_2/2).
- Es una conjetura abierta; ninguna k-tupla con k>1 está demostrada. Richards (1974) mostró inconsistencia con la segunda conjetura de Hardy–Littlewood (Wikipedia). Generalización: Bateman–Horn.
- Wikipedia (Prime k-tuple) lleva una etiqueta de disputa de exactitud de enero de 2026: contrastar con la fuente primaria.

## Cifras
- C_2 ≈ 1,320323632 (Wikipedia). Una búsqueda secundaria da 1,3203236316 y 0,6601618158.

## Opiniones o interpretaciones del autor
- Ninguna.

## Relevancia para H7 y para el modelo nulo primo→primo
- Heurística (derivación propia, a verificar): si f(n) es una transformación que conserva n mod q para cierto conjunto de primos q (p. ej. permutación de cifras ⇒ n mod (b−1)), entonces P(f(n) primo | n primo) no es 1/ln n, sino 1/ln n corregida por los factores locales; la corrección más grande viene de los primos q | b−1 (por ejemplo q=3 en base 10, base 16 con 3 y 5). Es el mismo tipo de corrección que la serie singular y que la rueda: ver ficha de ruedas.
- Un control correcto para el 19–20 % del usuario debería usar un modelo nulo con esta corrección (muestrear números del mismo tamaño y misma clase módulo los primos relevantes) en lugar de uno "aproximado".

## Fiabilidad
**Media.** Resultado clásico y bien conocido, pero las fórmulas proceden de Wikipedia (con etiqueta de disputa) y el artículo original no se leyó.

## Citas textuales
- "do not form a complete residue class with respect to any prime" (Wikipedia, Prime k-tuple/First Hardy–Littlewood conjecture; reproducido por el lector de páginas, sin número de página).
