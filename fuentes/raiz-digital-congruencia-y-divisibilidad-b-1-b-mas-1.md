# Raíz digital, congruencia mod b−1 y criterio de b+1 (Wikipedia: Digital root y Divisibility rule)

- **Organización:** Wikipedia (artículos "Digital root" y "Divisibility rule"; edición vigente, sin autor individual)
- **Año:** s. f. (consultado en vivo)
- **URL:** https://en.wikipedia.org/wiki/Digital_root ; https://en.wikipedia.org/wiki/Divisibility_rule
- **Fecha de consulta:** 2026-12-10

## Resumen
La raíz digital en base b de n>0 es 1+((n−1) mod (b−1)), es decir, el residuo de n módulo b−1 (con 0 representado por b−1). Es un homomorfismo de anillos: conserva suma, resta, multiplicación y potencias módulo b−1. Como b ≡ −1 (mod b+1), la suma alterna de cifras da n mod (b+1); es una técnica distinta de la raíz digital. Son fuentes de referencia general; los libros primarios (Hardy & Wright, Niven) NO se han consultado directamente.

## Hechos
- dr_b(n) = 0 si n=0; si no, 1+((n−1) mod (b−1)). Equivalente: b−1 si (b−1)|n, y n mod (b−1) en otro caso. Forma con suelo: n − (b−1)⌊(n−1)/(b−1)⌋.
- Idempotencia y compatibilidad con +, −, ×, potencias (mod b−1).
- Raíz digital = b−1 equivale a divisibilidad por b−1.
- Divisibilidad por 3, 9 (suma de cifras) y 11 (suma alterna) en base 10; la regla de la suma de cifras se generaliza a cualquier base con divisor b−1 (ejemplo del artículo: base 12 y divisor 11).
- El artículo "Divisibility rule" NO enuncia la generalización de b+1 a otras bases; solo el caso 11 = 10+1. El de "Digital root" sí afirma b ≡ −1 (mod b+1) y la suma alterna.

## Cifras
- Ninguna relevante.

## Opiniones o interpretaciones del autor
- Ninguna destacable; contenido expositivo. El artículo declara carecer de citas en línea.

## Relevancia para H6 / H7
- Apoya la base de H6 y H7: la raíz digital solo transporta información de n mod (b−1) (y, con suma alterna, mod (b+1)). Cualquier función de las cifras que se reduzca mod b−1 y sea polinómica en las cifras queda determinada por esas clases.
- Derivación propia (no de la fuente, verificable en una línea): b−1−d ≡ −d (mod b−1), luego las reflexiones d → b−1−d actúan como negación en Z/(b−1); con k par, (b−1−d)^k ≡ d^k.

## Referencias bibliográficas listadas por Wikipedia (no consultadas)
Averbach y Chein, *Problem Solving Through Recreational Mathematics* (Dover 1999, pp. 125–127); Hall, *An Introduction into Abstract Algebra* vol. 1 (CUP 1980, p. 101); Apostol, *Introduction to Analytic Number Theory* (1976, p. 108); Rouse Ball y Coxeter, *Mathematical Recreations and Essays*.

## Fiabilidad
**Media.** Enciclopedia colaborativa, correcta en estas afirmaciones elementales, pero no es fuente primaria; falta contrastar con Hardy & Wright o Niven.

## Citas textuales
- "can be generalized to any standard positional system, in which the divisor in question then becomes one less than the radix" (Divisibility rule, sección sobre sumas de cifras).
