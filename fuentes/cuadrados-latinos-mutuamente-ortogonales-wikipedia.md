# Cuadrados latinos mutuamente ortogonales (MOLS) y matrices ortogonales

- Fuente: Wikipedia, "Mutually orthogonal Latin squares". URL: https://en.wikipedia.org/wiki/Mutually_orthogonal_Latin_squares
- Fecha de consulta: 2026-12-11
- Estado de lectura: leídos los primeros 100 000 de 112 273 caracteres (con WebFetch dirigido). Fuente terciaria.

## Resumen
Para orden q potencia de primo existe un conjunto completo de q − 1 cuadrados latinos mutuamente ortogonales, construido en el cuerpo GF(q) con L_r(i, j) = α_i + α_r · α_j. Para primo p la fórmula es L_r(i, j) = i + r·j mod p. Un conjunto de n − 1 MOLS(n) equivale a un plano afín de orden n, y un arreglo ortogonal OA(s + 2, n) equivale a s MOLS(n).

## Hechos
- "A complete set of MOLS(q) exists whenever q is a prime or prime power" (cita literal de la página).
- "A set of n − 1 MOLS(n) is equivalent to a finite affine plane of order n."
- "An OA(s + 2, n) is equivalent to s MOLS(n)" (arreglo ortogonal de fuerza 2 e índice 1).
- Para n = 10: "No set of three MOLS(10) has ever been found"; la no existencia del plano proyectivo de orden 10 implica que no hay nueve MOLS de orden 10, y el resultado de Shrikhande implica menos de siete.
- Euler (36 oficiales): existe un cuadrado grecolatino para todo n > 1 salvo n = 2 y n = 6 (Tarry 1901 para n = 6; Bose, Shrikhande, Parker 1959 para n ≥ 7).
- La página no menciona un resultado de Bose de 1938; sus referencias a Bose son de 1959 y 1960. No he confirmado la cita de Bose 1938 del encargo.

## Consecuencia para nuestros objetos (inferencia mía, no de la fuente)
- La tabla de multiplicar mod m (m = b − 1) es un cuadrado latino sobre los residuos no nulos solo si m es primo; el cuadrado védico (tabla de RB⁺ con 0 sustituido por m) en base 10 (m = 9, compuesto) no lo es. Para m primo, el bloque de los m − 1 restos no nulos es la tabla de Cayley del grupo cíclico de orden m − 1 y cualquier conjunto L_r da MOLS con la fórmula lineal.

## Fiabilidad: medio-bajo (Wikipedia como fuente terciaria; los enunciados son clásicos y comprobables).
