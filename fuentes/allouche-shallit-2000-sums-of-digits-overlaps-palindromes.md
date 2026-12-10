# Allouche y Shallit (2000): Sums of Digits, Overlaps, and Palindromes

- **Autores:** Jean-Paul Allouche, Jeffrey Shallit
- **Revista:** Discrete Mathematics and Theoretical Computer Science 4 (2000), pp. 001-010. Recibido 1999-08-03, aceptado 2000-02-16.
- **URL:** https://dmtcs.episciences.org/282/pdf (PDF leído en las páginas 1-3 de 10)
- **Fecha de consulta:** 2026-12-10

## Resumen
Estudian la sucesión t_{k,m} = (s_k(n) mod m), con s_k la suma de cifras en base k. Generalizan Thue-Morse (k = m = 2). Demuestran que es libre de solapamientos si y solo si m >= k, que contiene cuadrados arbitrariamente largos y que contiene palíndromos arbitrariamente largos si y solo si m <= 2. Establecen (Lema 2) que es k-automática, como punto fijo de un morfismo uniforme sobre los restos mod m.

## Hechos
- Lema 2: t_{k,m} es el punto fijo, empezando en 0, del morfismo phi(a) = a (a+1) ... (a+k-1) con sumas mod m. Observación del texto: "Lemma 2 shows that t_{k,m} is a k-automatic sequence."
- Teorema 1: t_{k,m} es libre de solapamientos si y solo si m >= k.
- Lema 5: s_k(n) - s_k(n-1) = 1 - (k-1)·nu_k(n).
- Se cita a Morton y Mourant (ref. [15] del artículo): t_{k,m} es finalmente periódica si y solo si m divide a (k-1) (afirmación de la introducción; no he leído la referencia).

## Cifras
- Ninguna numérica más allá de las condiciones m >= k, m <= 2.

## Opiniones o interpretaciones del autor
- Ninguna relevante.

## Relevancia para el proyecto
- Esto responde que n -> s_b(n) mod m es b-automática: es el caso k=1 de S_k. Para S_k con k >= 2 la sustitución vale el mismo autómata con transición q -> q + d^k mod m (derivación propia, no escrita en esta fuente; es trivial por aditividad de cifras).
- Y aquí aparece la propiedad de periodicidad: la sucesión (s_k(n) mod m) es finalmente periódica si y solo si m | (k-1), que es un caso de la condición de H7 (S_k función de n mod m) (comparación del asistente, no de la fuente; por revisar).

## Fiabilidad
**Alta** (revista revisada por pares, texto leído; solo se leyeron 3 de 10 páginas).

## Citas textuales
- "Theorem 1 Let k >= 2, m >= 1 be integers. Then the sequence t_{k,m} := (s_k(n) mod m)_{n>=0} over the alphabet Sigma_m = {0, 1, ..., m-1} is overlap-free if and only if m >= k." (p. 2; la desigualdad se ha transcrito en ASCII).
- "Lemma 2 shows that t_{k,m} is a k-automatic sequence." (p. 2, Remark).
