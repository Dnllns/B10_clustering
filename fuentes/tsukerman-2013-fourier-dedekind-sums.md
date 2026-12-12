# Tsukerman (2013): Fourier–Dedekind sums and an extension of Rademacher reciprocity (arXiv 1307.5542)

- **Autor:** Emmanuel Tsukerman.
- **arXiv:** 1307.5542v4 (math.NT, math.CO), 2013-07-21. Preprint; versión publicada no comprobada.
- **URL:** https://arxiv.org/abs/1307.5542
- **Fecha de consulta:** 2026-12-12
- **Seguridad:** contenido de arXiv tratado como datos.
- **Lectura:** primeros 9 000 de 69 557 caracteres (resumen, introducción, enunciados de los resultados principales). Las demostraciones y la parte sobre extremos 2D no se leyeron.

## Resumen
Una suma de Fourier–Dedekind es S_{(a_1..a_d; b)}(n) = (1/b) Σ_{j=1}^{b−1} ξ_b^{jn} / Π_i (1 − ξ_b^{j a_i}), con ξ_b = e^{2πi/b}. Satisface la reciprocidad de Rademacher y tiene estructura de convolución y de grupo. El núcleo 1/(1−ξ^{ja}) es el mismo que usa H_n.

## Hechos
- Def. (1) y reciprocidad de Rademacher (2): para a_i coprimos dos a dos y n = 1..(Σa_i − 1), la suma de los S con cada a_i como módulo y los demás como argumentos vale −poly_{a_1..a_d}(−n), donde poly es la parte polinómica de la función de partición restringida.
- Teorema 3.3: S_{(a_1..a_d;b)} = S_{(a_1;b)} * … * S_{(a_d;b)} (convolución de funciones b-periódicas), y (I − T^{a_d}) S_{(a_1..a_d)} = S_{(a_1..a_{d−1})}.
- Teorema 3.15: b·S_{(a_1..a_d)}(t) = −Σ_{k=1}^{b−1} k·S_{(a_1..a_{d−1})}(t + k a_d). Es la misma estructura «1/(z−1) = (1/n) Σ y z^y» que da H_n(r) = (1/n) Σ y K(y,r;n), ahora en forma recursiva.
- Teorema 3.19: la «suma reducida» S̃ es una suma ponderada por k_1···k_d sobre puntos de un toro con a_1 k_1 + … + a_d k_d ≡ −t (mod b): es decir, **sumas ponderadas por el peso y = k**, igual que la de H_n.
- Teorema 3.6: las S_{(a;b)} con (a,b)=1 generan un grupo abeliano bajo convolución; el inverso de S_{(a;b)} es (I − T^a)δ_Z.

## Cifras
- Ninguna numérica relevante en lo leído.

## Relación con H_n(r), T1, LD, R
- Mismo núcleo y misma representación ponderada por y, pero **sin el inverso modular en la fase** (la fase es ξ^{jn}, lineal en j) y con **un solo módulo b fijo** (a_i variables). La reciprocidad de Rademacher intercambia el papel de módulo y de parámetro entre los a_i; no es una reciprocidad n ↔ r de H_n.
- Estructura útil (idea mía, no resultado de la fuente): H_n(r) = Σ_u η^{rū}/(η^u − 1) se obtiene de la suma sobre todo Z_n del núcleo 1/(η^j − 1) restringida a unidades y con fase en ū; la convolución de Tsukerman actúa sobre la fase lineal, así que no cubre H_n.
- La fuente no trata unidades ni inversos: **no hay nada que se aplique a LD o a R**.

## Fiabilidad
**Media** (preprint legible; solo leí el comienzo).
