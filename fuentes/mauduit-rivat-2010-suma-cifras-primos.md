# Mauduit y Rivat (2010): la suma de cifras de los números primos

- **Autores:** Christian Mauduit, Joël Rivat
- **Título:** Sur un problème de Gelfond : la somme des chiffres des nombres premiers
- **Revista:** Annals of Mathematics 171(3), 2010, pp. 1591–1646. DOI 10.4007/annals.2010.171.1591
- **URL:** https://annals.math.princeton.edu/2010/171-3/p04 (resumen). Divulgación: https://www.sciencedaily.com/releases/2010/05/100512172533.htm . Reseña de Rivat: https://jtnb.centre-mersenne.org/articles/10.5802/jtnb.678/ (J. Théor. Nombres Bordeaux 21(2), 2009, pp. 415–422)
- **Fecha de consulta:** 2026-12-10

## Resumen
Responden a una pregunta de Gelfond (1968): en cualquier base q≥2 la suma de cifras de los primos se equidistribuye en progresiones aritméticas, salvo los casos degenerados conocidos. Además, α·s_q(p) (p primo) se equidistribuye módulo 1 si y solo si α es irracional. En términos prácticos, la suma de cifras de los primos no distingue a los primos de los demás enteros, salvo por las obstrucciones de divisibilidad.
LIMITACIÓN: solo pude leer el resumen y fuentes secundarias; los PDF completos estaban comprimidos y no se pudieron decodificar. El enunciado exacto del teorema NO se ha leído en el original.

## Hechos
- Equidistribución de s_q(p) en progresiones aritméticas "salvo casos degenerados" (resumen de la revista, parafraseado).
- Equidistribución de α·s_q(p) mod 1 ⇔ α irracional.
- Versión cuantitativa (según una búsqueda que cita a Drmota–Mauduit–Rivat, Compositio Math. 2008, DOI 10.1112/S0010437X08003898; NO verificada en el texto): para (m, q−1)=1 existe σ>0 tal que #{p≤x : s_q(p) ≡ a mod m} = π(x)/m + O(x^(1−σ)).
- Divulgación: los primos con suma de cifras par e impar son, de media, igual de numerosos.

## Cifras
- Ninguna numérica verificada.

## Opiniones o interpretaciones del autor
- Ninguna extraída de la fuente.

## Relevancia para H6 / H7
- Apoya H7 por el lado de la condición de coprimalidad: el caso degenerado es gcd(m, q−1)>1. Ahí hay una identidad elemental (derivación propia, no de la fuente): s_q(n) ≡ n (mod q−1), así que s_q(p) mod m con m | q−1 queda fijado por p mod m, y por Dirichlet los primos solo ocupan las clases coprimas con m. Para gcd(m, q−1)=1 la suma de cifras no aporta información sobre ser primo. Esto es coherente con H7 (la información útil se restringe a divisores de b−1; el de b+1 requiere la suma alterna, no tratada en este resultado).
- Pendiente: confirmar el enunciado exacto de los "casos degenerados" en el texto original.

## Fiabilidad
**Alta** para la existencia y el contenido cualitativo del resultado (revista de primer nivel, DOI verificado en dos consultas). **Media** para el enunciado cuantitativo, que procede de una búsqueda secundaria.

## Citas textuales
- "we answer a question proposed by Gelfond in 1968" (resumen en annals.math.princeton.edu; recogida por el lector de la página, no vista en PDF).
