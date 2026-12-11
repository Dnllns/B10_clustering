# Charlier, Kärki y Rigo: sucesiones automáticas multidimensionales (definición de Salon) y palabras shape-simétricas

- **Autores:** Emilie Charlier, Tomi Kärki, Michel Rigo
- **Título:** Multidimensional Generalized Automatic Sequences and Shape-Symmetric Morphic Words
- **Año:** 2009 (arXiv v1 enviado en 2009; revista no comprobada en lo leído)
- **arXiv:** 0907.0615 (copia local en fuentes/arxiv/)
- **URL:** https://arxiv.org/abs/0907.0615 (PDF: https://arxiv.org/pdf/0907.0615)
- **Fecha de consulta:** 2026-12-11
- **Leído:** resumen, introducción, definiciones 1-32 y el enunciado del teorema 24 (primeros ~30 000 de 63 100 caracteres). No leí la segunda mitad (parte 2 de la prueba).
- **Referencia secundaria localizada por buscador (no leída):** O. Salon, «Suites automatiques à multi-indices», Séminaire de théorie des nombres de Bordeaux, Exp. 4 (1986-1987), con apéndice de J. Shallit (EuDML: https://eudml.org/doc/182226).

## Resumen
Fijan la definición operativa de palabra infinita d-dimensional S-automática (construcción de Salon): un autómata finito determinista con salida recibe la d-tupla de representaciones de (n_1,…,n_d) rellenadas a la izquierda con un símbolo # hasta la misma longitud. Demuestran que es S-automática (S un sistema de numeración abstracto con ε en el lenguaje) si y solo si es imagen por un codificado de una palabra shape-simétrica, punto fijo de un morfismo d-dimensional. Es la generalización 2D del teorema de Cobham de 1972 (la caracterización «automática ⇔ punto fijo de morfismo uniforme»).

## Hechos
- Definición 5: x: N^d → Γ es S-automática si existe un DFAO tal que τ(δ(q0,(rep(n_1),…,rep(n_d))^#)) = x(n_1,…,n_d).
- Caso base b-ario: las sucesiones multidimensionales k-automáticas se obtienen igualmente iterando morfismos cuyas imágenes son cubos de lado constante (cita [14] del paper = Salon).
- Teorema 24: equivalencia automática ⇔ imagen por codificado de palabra shape-simétrica (d≥1; el caso d=1 está en otro trabajo [13]).
- Shape-simetría: decidible para un morfismo prolongable (Maes, citado, no leído).

## Cifras
- Ninguna numérica.

## Opiniones o interpretaciones del autor
- Ninguna reseñable.

## Aplicación al proyecto (derivación propia, NO está en la fuente)
- Con esta definición, una matriz M[i][j] = g(S_k(i) + S_k(j) + c mod m) con n0 = 0 y w = b^e (o con i, j ∈ N sin límite) es b-automática 2D: el DFAO lee los pares de cifras (con # equivalente a cero a la izquierda, que no altera S_k para k ≥ 1) y lleva la suma mod m. Esto da H10 en 2D sin teoría nueva.
- RB⁻ exige leer la cifra más significativa primero y recordar d_0 y la suma restante S' (acotada por d_0 mientras S' ≤ d_0, y luego mod m): espacio de estados finito. Esto da H14b como construcción directa (ver ranking del informe).

## Fiabilidad
**Media.** Preprint arXiv leído solo en parte; los autores son especialistas del área (Rigo) y el enunciado coincide con la bibliografía clásica, pero no confirmé la versión publicada.

## Citas textuales
- «An infinite word is S-automatic if, for all n ≥ 0, its (n+1)st letter is the output of a deterministic automaton fed with the representation of n in the considered numeration system S.» (Resumen.)
- «Theorem 24. Let d ≥ 1. The d-dimensional infinite word x is S-automatic for some abstract numeration system S=(L,Σ,<) where ε ∈ L if and only if x is the image by a coding of a shape-symmetric d-dimensional infinite word.» (Sección 2, recorte del enunciado de la introducción.)
