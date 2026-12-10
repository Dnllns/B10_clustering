# Emirps: OEIS A006567, A048054 y Wikipedia (conteos hasta 10^4, 10^5, 10^6)

- **Organización:** OEIS; Wikipedia (Emirp)
- **URL:** https://oeis.org/A006567 ; https://oeis.org/A048054 ; https://en.wikipedia.org/wiki/Emirp ; foro de referencia: https://mail.primepuzzles.net/puzzles/puzz_1267.htm (no leído directamente; citado por el buscador)
- **Fecha de consulta:** 2026-12-10

## Resumen
Un emirp es un primo cuya inversión decimal es otro primo distinto. A006567 lista los emirps, pero NO da conteos acumulados. Wikipedia da el número de emirps por cantidad de cifras, de donde se derivan los acumulados (sumas mías). OEIS A048054 cuenta primos reversibles (incluye palindrómicos) por número de cifras.

## Hechos
- A006567, términos: 13, 17, 31, 37, 71, 73, 79, 97, 107, 113, 149, 157, 167, 179, 199, 311, 337, 347, 359, 389, 701, 709, 733, 739, 743, 751, 761, 769, 907, 937, 941, 953, 967, 971, 983, 991, 1009, 1021, 1031, ...
- Se desconoce si hay infinitos emirps (Wikipedia).
- A048054 incluye palindrómicos: 5 cifras: 1499 = 1406 emirps + 93 palindrómicos (comprobación propia consistente).

## Cifras
Emirps por número de cifras (Wikipedia): 2→8; 3→28; 4→204; 5→1.406; 6→9.538; 7→70.474; 8→535.578.
A048054 (primos reversibles, n=1..): 4, 9, 43, 204, 1499, 9538, 71142, 535578, 4197196, 33619380.
Acumulados (suma propia de la tabla de Wikipedia; **VERIFICADOS por cálculo directo** del verificador, 2026-12-10, con criba propia, gmpy2, PARI y FLINT):
- < 10^4: 240 de 1.229 primos = 19,53 %
- < 10^5: 1.646 de 9.592 = 17,16 %
- < 10^6: 11.184 de 78.498 = 14,25 %
- < 10^7: 81.658 de 664.579 = 12,29 %

(Los π(x) 1.229, 9.592, 78.498, 664.579 son valores estándar; los dos primeros son los que usa el usuario. π(10⁷) = 664.579 VERIFICADO con PARI y criba, 2026-12-10.)

## Opiniones o interpretaciones del autor
- Ninguna. La tasa decrece porque la inversión de un primo es un entero de tamaño similar, con probabilidad ~1/ln(n) de ser primo (heurística; ver ficha de Hardy–Littlewood).

## Relevancia para la referencia primo→primo del usuario
- Tasa de emirps: 19,5 % (10^4), 17,2 % (10^5), 14,3 % (10^6): decreciente. La del usuario (237/1.229=19,3 %; 1.862/9.592=19,4 %; 15.560/78.498=19,8 %) es plana o creciente. Son transformaciones distintas (la del usuario es de seis cifras; los primos pequeños tienen ceros a la izquierda, lo que puede cambiar la comparación), así que no son comparables sin definir la transformación. Una tasa plana frente a una decreciente es algo que debe explicarse (p. ej. si la transformación conserva n mod (b−1) y mod (b+1), o si se mide sobre un conjunto de longitud fija).
- La inversión de cifras conserva n mod (b−1) (permutación de cifras), así que un emirp comparte clase mod 3 y mod 9 con su inverso; eso eleva P(inverso primo | n primo, coprimo con 3) respecto del azar ingenuo. Derivación propia, no de la fuente.

## Fiabilidad
**Alta** para A006567 y A048054 (OEIS) y para la tabla por cifras (Wikipedia, consistente con A048054 tras restar palindrómicos). **Alta** para los acumulados hasta 10⁷: los verificó el verificador por cálculo directo el 2026-12-10 (también 20/113/113/781 primos palíndromos, coherentes con A048054).

## Discrepancias
- A048054 (7 cifras: 71.142; 9: 4.197.196) y Wikipedia (7: 70.474; 9: 4.192.024) difieren porque A048054 incluye palindrómicos. No es una contradicción. Los valores de 11, 13 y 15 cifras difieren más allá de los palindrómicos; no se investigó.
