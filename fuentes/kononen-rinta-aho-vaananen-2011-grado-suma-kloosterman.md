# Kononen, Rinta-aho, Väänänen (2011): On the degree of a Kloosterman sum as an algebraic integer (arXiv 1107.0188)

- **Autores:** Keijo Kononen, Marko Rinta-aho, Keijo Väänänen.
- **URL:** https://arxiv.org/abs/1107.0188 (copia en fuentes/arxiv/). Amplía la ficha fischer-1992-distinctness-kloosterman-sums-via-secundarias.md (antes solo abstract; ahora leídos ~10 000 de 13 578 caracteres, incluida la introducción con Teoremas 1-3).
- **Fecha de consulta:** 2026-12-11
- **Seguridad:** contenido de arXiv tratado como datos.

## Resumen
Estudian el cuerpo generado por Kl_n(q,a) = Σ ψ(x1+...+xn + a/(x1...xn)) en Q(ζ_p). Con la hipótesis de «distinción salvo Frobenius» (propiedad (3)), determinan el grado de todas las sumas. Recogen en la introducción el estado de la cuestión sobre distinción: Fischer (1992), la conjetura del árbitro y Wan (1995).

## Hechos (leído)
- σ_i(Kl_n(q,a)) = Kl_n(q, i^{n+1} a) para i en F_p^*; Kl_n(q,a) pertenece al cuerpo E_d de grado (p−1)/d con d = gcd(n+1,p−1).
- Teorema 1 (Wan 1995, citado): si Tr(a) != 0, Kl_n(q,a) genera exactamente E_d.
- Propiedad (3): Kl_n(q,a) = Kl_n(q,b) implica b = a^{p^s}. Fischer demostró (3) bajo p > (2(n+1)^{2r}+1)^2. El árbitro de Fischer conjeturó p >= r(n+1). Wan (1995) demostró (3) bajo p >= (r−1)(n+1)+2 siempre que p no divida ciertos términos de «una sucesión finita bastante complicada».
- «In particular, it holds for all p in the case n=1, r<=4» (n=1 clásico, para todo p, r <= 4). Quedan «posibles valores excepcionales de p» para otros r (de segunda mano en este artículo).
- Para r = 1 (nuestro caso, cuerpo primo), la condición de Wan es p >= 2 más la exclusión de primos excepcionales; la lista de esos primos no se da en este artículo.

## Cifras
- Cotas: Fischer p > (2(n+1)^{2r}+1)^2; Wan p >= (r−1)(n+1)+2 (más exclusión de primos); conjetura p >= r(n+1).

## Opiniones o interpretaciones de los autores
- Presentan estas cotas como evidencia de que (3) es cierta en muchos cuerpos; para el resto, hay puntos con grado menor.

## Relevancia para C2′ (inferencia mía)
- El objeto de estas distinciones es la suma Kl(a) como función del parámetro a, no F(t) = Σ_x x Kl(tx). C2′ NO es corolario de estos resultados: F(t) mezcla Kl(tx) con pesos enteros x; la inyectividad de a -> Kl(a) no implica la de t -> Σ_x x Kl(tx).
- La estrategia de Wan (leída solo en descripciones de Kyselov y Lin) es la misma familia que la de C2′: desarrollo en sumas de Gauss, Stickelberger y valoración p-ádica del término principal.

## Fiabilidad
**Media-alta** para lo citado (preprint; autores con resultados previos en el tema; el artículo cita de segunda mano a Fischer y Wan, no leídos).
