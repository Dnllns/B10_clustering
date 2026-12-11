# Métodos de referencia: criba de Atkin–Bernstein, primesieve (Eratóstenes segmentada con ruedas) y BPSW

- **Fuentes:**
  - Atkin y Bernstein, «Prime sieves using binary quadratic forms», Math. Comp. 73 (2004) 1023–1030, DOI 10.1090/S0025-5718-03-01501-1. NO leído el artículo: solo el resumen citado por una búsqueda y https://en.wikipedia.org/wiki/Sieve_of_Atkin (leído).
  - primesieve (Kim Walisch): https://github.com/kimwalisch/primesieve (README leído).
  - Baillie–PSW: https://en.wikipedia.org/wiki/Baillie%E2%80%93PSW_primality_test (leído).
- **Fecha de consulta:** 2026-12-11
- **Relación:** complementa cribas-por-ruedas-pritchard-wheel-factorization.md.

## Resumen
Los métodos de referencia para producir o reconocer primos no usan cifras. La criba segmentada de Eratóstenes con ruedas (primesieve) es la referencia práctica para listar primos; Atkin–Bernstein baja la cota asintótica pero no gana en la práctica según Wikipedia; BPSW es la referencia para decidir la primalidad de un número aislado. Cualquier filtro por cifras se mediría contra la rueda ya incluida en estos métodos.

## Hechos
- Atkin–Bernstein (resumen): primos hasta N con O(N/log log N) sumas y N^{1/2+o(1)} bits de memoria. Usa formas cuadráticas binarias irreducibles.
- Wikipedia (Sieve of Atkin): formas mod 60. Restos 1, 13, 17, 29, 37, 41, 49, 53: se cuenta soluciones de 4x²+y²=n (número impar). Restos 7, 19, 31, 43: 3x²+y²=n. Restos 11, 23, 47, 59: 3x²−y²=n con x>y. Además, libre de cuadrados. Se descartan los restos divisibles por 2, 3, 5 (rueda de 2·3·5 incorporada).
- Wikipedia: la versión básica tiene O(N) operaciones y O(N) bits; la segmentada O(N) operaciones y O(√N/log N) bits; la variante O(N/log log N) «rara vez se implementa». Según Wikipedia (citando medidas de Bernstein), para rangos prácticos grandes la criba por ruedas hace algo más de operaciones pero cada una cuesta unas tres veces menos, así que NO supera a Eratóstenes con ruedas. El cuello de botella de Atkin segmentada es eliminar múltiplos de cuadrados.
- primesieve (README): criba de Eratóstenes segmentada con rueda; para primos por encima de 2^32 añade bucket sieve. Tiempo O(n log log n), memoria O(√n); 8 bytes por primo de criba y por hilo. Multihilo por defecto; dimensiona la criba según la caché L1/L2.
- BPSW (Wikipedia): prueba de Fermat fuerte en base 2 (un Miller–Rabin) más prueba de Lucas fuerte. Ningún compuesto por debajo de 2^64 la pasa (verificado, Greathouse 2011); no se conocen pseudoprimos BPSW; Pomerance da una heurística de que existen infinitos.

## Cifras
- Fracción que sobrevive a la rueda (ver ficha de ruedas): 2·3·5 → 8/30 ≈ 26,7 %; 2·3·5·7 → 48/210 ≈ 22,9 %.
- primesieve: unos 17 a 32 s por intervalo de 10^11 de ancho cerca de 10^13 y por hilo, con 14 hilos (README, prueba de estrés). No hay cifras para 10^10 o 10^12 en el README.
- Atkin: constante 0,2587 operaciones por unidad de rango en la versión básica (Wikipedia).

## Opiniones o interpretaciones del autor
- Wikipedia: Atkin «no es más rápida en la práctica» que una criba por ruedas bien hecha (afirmación del artículo, no un teorema).

## Aplicación a la utilidad
- Método de referencia para cualquier «filtro por cifras o raíz digital»: el coste es el de descartar múltiplos de 3 (RB⁺ en base 10), 11 (suma alterna) y similares; una rueda 2·3·5·7·11·13 hace lo mismo con una sola búsqueda en tabla. El benchmark relevante: fracción de candidatos que sobrevive (%) y tiempo (ns por candidato) frente a una rueda con los mismos primos, y frente a primesieve para listar todos los primos hasta N.
- Atkin–Bernstein es el único método «geométrico» de referencia: sus formas cuadráticas mod 60 son clases de restos, igual que los filtros por RB; no es un método por cifras.

## Fiabilidad
**Media.** Wikipedia y README leídos; el artículo de Atkin–Bernstein, Crandall–Pomerance y Pomerance–Selfridge–Wagstaff NO se leyeron. Las cifras de primesieve son de una prueba de estrés, no un benchmark comparable.

## Citas textuales
- «Step 2 is, in effect, a single application of the Miller–Rabin primality test» (Wikipedia, Baillie–PSW; cita de la página).
