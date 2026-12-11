# Müllner (2017): sucesiones automáticas, Sarnak y teorema de los números primos (aplicación)

- **Autor:** Clemens Müllner
- **Título:** Automatic sequences fulfill the Sarnak conjecture
- **Revista:** Duke Mathematical Journal 166(17), 2017, pp. 3219–3290, DOI 10.1215/00127094-2017-0024 (dato de una búsqueda, no vi la página de la revista)
- **URL:** https://arxiv.org/abs/1602.03042 (v3; HTML descargado en fuentes/arxiv/). Registro de la revista: https://projecteuclid.org/euclid.dmj/1507169019
- **Fecha de consulta:** 2026-12-11
- **Relación:** complementa mauduit-rivat-2010-suma-cifras-primos.md (aquel solo leyó el resumen).

## Resumen
Müllner demuestra que toda sucesión automática es ortogonal a la función de Möbius (conjetura de Sarnak). Además, para autómatas fuertemente conexos cuyo estado inicial queda fijo con la transición 0, prueba que las frecuencias de cada letra a lo largo de los primos existen. Leí la introducción, los teoremas 1.2 y 1.3 y las observaciones; NO leí las demostraciones (secciones 2 a 5).

## Hechos (leídos en la introducción)
- Teorema 1.2: para toda sucesión automática compleja, Σ_{n≤N} ξ(n)μ(n) = o(N). Sin término de error explícito.
- Teorema 1.3: para un DFAO fuertemente conexo con δ'(q0,0)=q0, las frecuencias de las letras en (a_p), p primo, EXISTEN.
- Observación literal: la demostración permite calcular esas frecuencias.
- Observación: para una función bloque-aditiva f mod m con (k−1,m)=1 y (mcd de los valores de f, m)=1, todas las letras aparecen con la MISMA frecuencia a lo largo de los primos.
- Contraejemplo explícito (base 3): una sucesión de dos letras cuyo valor depende de la paridad de la suma de cifras y de la PRIMERA cifra. Está equidistribuida en los enteros, pero a lo largo de los impares (y por el TNP a lo largo de los primos) es constante en los intervalos [3^m, 2·3^m) y [2·3^m, 3^(m+1)); las densidades NO existen. Ahí la dependencia de la primera cifra rompe la densidad.
- Cubre como casos particulares: Thue–Morse (Mauduit–Rivat), autómatas invertibles y sincronizantes, y funciones digitales especiales.

## Cifras
- Ninguna numérica propia. Condición clave: (k−1, m) = 1 (k = base).

## Opiniones o interpretaciones del autor
- Dice que los requisitos del Teorema 1.3 son suficientes, no necesarios, y que la existencia de frecuencias de la sucesión no garantiza frecuencias en los primos.

## Aplicación a nuestros objetos (derivación PROPIA, no de la fuente)
- RB⁺∘exp_k mod m es una función digital aditiva con autómata invertible (cada cifra suma d^k mod m: permutación de estados). Entra en el caso de «autómatas invertibles» que Müllner cita como ya conocido: la densidad natural existe a lo largo de los primos.
- OJO con la condición (b−1, m)=1: aquí el módulo es m=b−1, así que mcd(b−1,m)=m y el caso de equidistribución NO se aplica. La frecuencia no es uniforme: ya lo muestra RB⁺ (k=1), que es n mod m y por Dirichlet solo ocupa las clases coprimas con m.
- RB⁻ depende de la primera cifra L: es del tipo del contraejemplo de Müllner. La densidad natural de cada valor de RB⁻ a lo largo de los primos NO existe en general; ver la ficha primera-cifra-primos-whitney-cohen-katz-glunz.md.
- P(n) mod m es automática (estado = producto mod m; el 0 es absorbente), no aditiva.

## Fiabilidad
**Alta** para los enunciados (revista Duke, preprint de autor leído en su introducción). **Media** para la aplicación a nuestros objetos (derivación propia, sin verificar).

## Citas textuales
- "the Sarnak conjecture for all automatic sequences" (Introducción, antes del Teorema 1.2).
- "For the residue of any block-additive function f mod m satisfying (k-1,m)=1 and (gcd(f(n)_{n∈N}),m)=1 one finds that all letters appear with the same frequencies along the primes." (Observaciones tras el Teorema 1.3).
