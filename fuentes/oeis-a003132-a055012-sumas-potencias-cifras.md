# OEIS A003132 y A055012: suma de cuadrados y de cubos de las cifras

- **Organización:** The On-Line Encyclopedia of Integer Sequences (OEIS)
- **Año:** s. f. (entradas vivas)
- **URL:** https://oeis.org/A003132 ; https://oeis.org/A055012
- **Fecha de consulta:** 2026-12-10

## Resumen
A003132 es la suma de los cuadrados de las cifras decimales de n (el "mapa de los números felices"); A055012 es la suma de los cubos. Ambas satisfacen a(10n+k)=a(n)+k^e para 0≤k<10 y por tanto son invariantes por permutación de cifras (aditivas sobre cifras). Su iteración termina en puntos fijos o ciclos cortos. La página no da una periodicidad modular propia.

## Hechos
- A003132: a(10n+k) = a(n)+k². Puntos fijos únicos: 0 y 1. Ciclo no trivial único: el que contiene al 4 (según las referencias cruzadas). Felices = A007770. Cota de Steinerberger: a(n) < 81·(log10 n + 1).
- A055012: a(10n+k) = a(n)+k³. Para n>1999, a(n)<n. La iteración llega a punto fijo (A046197) o a un ciclo de periodo 2 o 3: {55,250,133}, {136,244}, {160,217,352}, {919,1459}.
- La página de A003132 no da periodo directo; remite a A031176 para periodos de iteradas.

## Cifras (términos exactos)
- A003132 (offset 0), n=0..19: 0, 1, 4, 9, 16, 25, 36, 49, 64, 81, 1, 2, 5, 10, 17, 26, 37, 50, 65, 82.
- A055012 (offset 0), n=0..59: 0, 1, 8, 27, 64, 125, 216, 343, 512, 729, 1, 2, 9, 28, 65, 126, 217, 344, 513, 730, 8, 9, 16, 35, 72, 133, 224, 351, 520, 737, 27, 28, 35, 54, 91, 152, 243, 370, 539, 756, 64, 65, 72, 91, 128, 189, 280, 407, 576, 793, 125, 126, 133, 152, 189, 250, 341, 468, 637, 854.

## Opiniones o interpretaciones del autor
- Ninguna relevante (entradas de referencia).

## Relevancia para H6 / H7
- Apoya la parte "Σd^k es invariante por permutación de cifras" de H6 (consecuencia directa de la recurrencia aditiva). Las fichas no tratan clases residuales mod b−1; eso es derivación propia: mod b−1 se tiene Σd^k ≡ Σ (d mod (b−1))^k, y para k=1 coincide con n mod (b−1).
- No dicen nada sobre primos.

## Fiabilidad
**Alta** para los términos y fórmulas (OEIS, curado, verificable por cómputo directo); **no** aporta análisis de periodicidad modular.

## Citas textuales
- "this is the only nontrivial limit cycle" (A003132, referencias cruzadas; la fuente lo atribuye al ciclo con 4).
