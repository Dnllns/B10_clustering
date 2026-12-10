# Allouche, von Haeseler, Peitgen y Skordev: autómatas celulares lineales, autómatas finitos y el triángulo de Pascal

- **Autores:** J.-P. Allouche, F. v. Haeseler, H.-O. Peitgen, G. Skordev
- **Título:** Linear cellular automata, finite automata and Pascal's triangle
- **Año:** 1996 según el nombre del archivo (ahps96) y la búsqueda; la revista NO figura en las páginas 1-2 que leí, y no la declaro.
- **URL:** https://webusers.imj-prg.fr/~jean-paul.allouche/ahps96.pdf (PDF, leídas las páginas 1-2)
- **Fecha de consulta:** 2026-12-10

## Resumen
Estudian si las secuencias dobles de estados de autómatas celulares lineales sobre Z/mZ (entre ellas los coeficientes binomiales mod m) son automáticas. El resultado cualitativo: son p-automáticas si el estado vive en Z/pZ (p primo) y, más en general, m-automáticas si m es potencia de primo; los binomiales mod m no son automáticos si m no es potencia de primo. Conectan la estructura fractal (autosemejante) del triángulo de Pascal mod d con los autómatas finitos, y señalan que un valor de la secuencia se calcula con las cifras p-ádicas de los índices en tiempo O(log sup(i,j)).

## Hechos
- La secuencia doble de estados de un autómata celular lineal Z/pZ con configuración inicial finita es p-automática.
- Eso permite calcular el nodo i tras j iteraciones usando solo las cifras p-ádicas de i y j, en tiempo O(log sup(i,j)).
- Los binomiales mod m no son automáticos si m no es potencia de primo.
- Los patrones del triángulo de Pascal mod d tienen estructura fractal; esto se refiere a Willson, Culik-Dube, Takahashi, von Haeseler-Peitgen-Skordev, Sved, Holte, Salon (citas internas, no leídas).

## Cifras
- Complejidad del cálculo de una celda: O(log sup(i,j)).

## Opiniones o interpretaciones del autor
- Ninguna reseñable.

## Relevancia para el proyecto
- La "predicción de una celda en O(log n)" a partir de las cifras ya está establecida para toda secuencia doble automática, y el triángulo de Pascal mod p es el ejemplo canónico. No es una aportación nueva de la rama geométrica.
- Un M[i][j] = g(S_k(i) + S_k(j) + c mod m) (con w = b^e) es automático por una construcción directa (derivación propia, no de esta fuente).

## Fiabilidad
**Alta** (investigadores del área; texto parcialmente leído; revista no identificada, por lo que la clasificación de "revisado por pares" no está confirmada).

## Citas textuales
- "In general they are not automatic. For example, the binomial coefficients mod m are not automatic if m is not a prime power." (p. 2).
- "This means that the (double) sequence of states produced by a Z/pZ-state linear cellular automaton and a finite initial configuration is p-automatic" (p. 2; recorte literal).
