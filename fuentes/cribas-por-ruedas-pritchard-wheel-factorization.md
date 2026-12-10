# Cribas por ruedas (wheel factorization), Pritchard y fracción Π(1−1/p)

- **Organización/autores:** Wikipedia "Wheel factorization" (secundaria); Paul Pritchard (obras primarias, solo referencias); teorema de Mertens (vía búsqueda)
- **URL:** https://en.wikipedia.org/wiki/Wheel_factorization ; https://en.wikipedia.org/wiki/Sieve_of_Pritchard ; https://cr.yp.to/bib/1983/pritchard.bibtex ; https://arxiv.org/pdf/2110.04302 (cita de Mertens; no leído completo)
- **Fecha de consulta:** 2026-12-10

## Resumen
La rueda genera solo enteros coprimos con los primeros primos base, evitando probar o tachar múltiplos de ellos. Una rueda con primos hasta p conserva una fracción φ(P)/P = Π(1−1/q) de los enteros, que decae como e^(−γ)/ln p. Pritchard formalizó la criba por ruedas y sus versiones compactas y lineales.
Los textos primarios (Pritchard, Crandall & Pomerance) NO se leyeron: de Crandall & Pomerance solo he confirmado que existe (Springer 2005, 2ª ed., DOI 10.1007/0-387-28979-8); no he podido verificar qué sección trata las ruedas ni la criba segmentada (el enlace de Springer pide autenticación y no lo seguí).

## Hechos
- Referencias de Pritchard (listadas por Wikipedia, no leídas): "A sublinear additive sieve for finding prime numbers", Commun. ACM 24 (1981); "Explaining the wheel sieve", Acta Informatica 17 (1982); "Fast compact prime number sieves (among others)", J. Algorithms 4 (1983), pp. 332–344 (confirmado en BibTeX de cr.yp.to); "Linear prime-number sieves: a family tree", Sci. Comput. Programming 9 (1987).
- Wikipedia: Pritchard llama "wheel sieve" a su criba. Una fuente (Sorenson 2015) atribuye a Atkin y Bernstein la primera criba compacta sublineal; no resuelto.
- Fracción restante: φ(n)/n.
- Mertens (1874): lim ln x · Π_{p≤x}(1−1/p) = e^(−γ) = 0,5614594836… (VERIFICADO por el verificador con mpmath y PARI, 2026-12-10). El 0,5611 del resumen de búsqueda es ERRÓNEO; probablemente procede del valor de Π(1−1/p)·ln x en un x finito (0,5613 en x = 10⁵).

## Cifras
- Rueda {2,3}: circunferencia 6, quedan 2 de 6 (1/3, "< 34 %"). {2,3,5}: 8 de 30 ("< 27 %"). {2,3,5,7}: 48 de 210 ("< 23 %"). (Wikipedia.)
- Cálculo propio de la fracción que sobrevive si solo se filtran los primos que dividen b−1, b o b+1 (aritmética sencilla, no de una fuente):
  - base 8: primos 7, 2, 3 → (1/2)(2/3)(6/7) = 2/7 ≈ 28,6 %
  - base 10: primos 3, 2, 5, 11 → (1/2)(2/3)(4/5)(10/11) ≈ 24,2 %
  - base 12: primos 11, 2, 3, 13 → (1/2)(2/3)(10/11)(12/13) ≈ 28,0 %
  - base 16: primos 3, 5, 2, 17 → (1/2)(2/3)(4/5)(16/17) ≈ 25,1 %
  - Unión de las cuatro bases: primos {2,3,5,7,11,13,17}.

## Opiniones o interpretaciones del autor
- Ninguna destacable.

## Relevancia para H7
- Apoya H7 desde el lado computacional: un filtro basado en raíz digital/suma alterna en base b equivale a descartar múltiplos de los divisores primos de b−1, b y b+1, es decir, a una rueda sobre ese conjunto de primos. El resto (primos mayores) queda sin información. Ver ficha Mauduit–Rivat para el lado analítico.
- Un filtro multibase solo añade los primos que dividen cada b−1, b, b+1; no hay "nueva información" más allá de esa rueda ampliada.

## Fiabilidad
**Media.** Wikipedia es correcta en las cifras de ruedas pequeñas (comprobables); las fuentes primarias (Pritchard, Crandall & Pomerance) están solo identificadas bibliográficamente.

## Citas textuales
- "the reduction is to 1/3 < 34%" (Wikipedia, Wheel factorization, tabla de ruedas).
