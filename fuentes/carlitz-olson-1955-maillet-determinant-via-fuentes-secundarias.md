# Carlitz y Olson (1955), «Maillet's determinant» (Proc. AMS 6(2), 265-269), leído solo a través de fuentes secundarias

- **Autores:** L. Carlitz, F. R. Olson.
- **Referencia:** Proc. Amer. Math. Soc. 6 (1955), no. 2, 265-269. Dato verificado en Wikipedia y en las bibliografías de Hur-Lubberts (arXiv 1407.6802) y Gao-Guo (arXiv 2512.18581).
- **URL probable (no leída, WebFetch devolvió 403):** https://www.ams.org/journals/proc/1955-006-02/S0002-9939-1955-0068566-6/
- **Fuentes secundarias leídas:** https://en.wikipedia.org/wiki/Maillet%27s_determinant ; arXiv 1407.6802 ; arXiv 2512.18581.
- **Fecha de consulta:** 2026-12-11
- **No se pudo leer el artículo original.** Todo lo de abajo viene de las fuentes secundarias.

## Resumen
Maillet (1913) introdujo el determinante D_p de la matriz de restos R(s·r^{-1}) para s, r = 1..(p−1)/2 (con r^{-1} el inverso mod p). Malo (1914) conjeturó D_p = (−p)^((p−3)/2) tras comprobar p = 3, 5, 7, 11, 13. Carlitz y Olson demostraron que la conjetura es falsa y que D_p = ±p^((p−3)/2)·h⁻_p, con h⁻_p el número de clases relativo (primer factor) de Q(ζ_p); por tanto D_p nunca es cero. Chowla y Weil habrían obtenido antes la misma fórmula sin publicarla (según Wikipedia).

## Hechos
- La matriz de Maillet usa i^{-1}·j (inverso), NO i·j. Es la matriz (ij mod p) con las filas permutadas por inversión y restringida a medio rango (p−1)/2 (Hur-Lubberts, Introducción; Gao-Guo, Intro: M_p = (R_p(r s'))_{1≤r,s≤(p−1)/2}).
- Fórmula de Carlitz-Olson: D_p = ±p^((p−3)/2)·h⁻_p (Gao-Guo, Intro).
- Wang (1984, J. Number Theory 18(3), 306-312, «On Maillet determinant») la extiende a n impar no primo; Gao-Guo (1.1) cita: D_n = 2^{1−m} ∏_{χ impar} ( Σ_{a∈U_n} a·χ(a) ), con m = φ(n)/2. Es decir, el determinante es el producto de las sumas Σ aχ(a) sobre caracteres impares, que son p·B_{1,χ} (identificación mía: B_{1,χ} = (1/p) Σ aχ(a) para χ primitivo mod p).
- Carlitz (1961, Proc. AMS 12(2), 256-261) generaliza el determinante y acota el primer factor del número de clases (cita de Hur-Lubberts, ref. [6]).

## Cifras
- h⁻_p = 1 para p < 23 (Wikipedia). Malo comprobó p = 3, 5, 7, 11, 13.

## Opiniones o interpretaciones del autor
- Ninguna relevante.

## Relevancia para P11
- Responde afirmativamente a la parte 1 de la pregunta: la relación determinante de la matriz de restos <-> h⁻ <-> Bernoulli generalizados (vía Σ aχ(a)) está publicada desde 1955 (y, según Wikipedia, de forma inédita antes por Chowla y Weil). El producto de los autovalores «p|B_{1,χ}|» de P11 con h⁻ es esencialmente esta identidad.
- No he podido confirmar si el artículo de 1955 usa los términos «autovalores» ni «Bernoulli»; las fuentes secundarias de 2014/2025 sí expresan el resultado con caracteres y B_{1,χ}.

## Fiabilidad
**Media.** Los datos bibliográficos coinciden en tres fuentes independientes (Wikipedia, dos arXiv). El contenido matemático no se verificó en el original.
