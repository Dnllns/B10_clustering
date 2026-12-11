# Abram y Lagarias: p-adic path set fractals; fórmula de la dimensión de Hausdorff por radio espectral

- **Autores:** William Abram, Jeffrey C. Lagarias
- **Título:** p-adic path set fractals and arithmetic
- **Año:** arXiv 2012 (v4 leída); revista no verificada en lo leído
- **arXiv:** 1210.2478 (copia local en fuentes/arxiv/)
- **URL:** https://arxiv.org/abs/1210.2478
- **Fecha de consulta:** 2026-12-11
- **Leído:** resumen, introducción y el Teorema 1.1 (primeros 9 000 de ~94 000 caracteres). No leí la prueba (Sección 3).

## Resumen
Estudian conjuntos cerrados de Z_p cuyos desarrollos p-ádicos son los caminos infinitos de un autómata finito desde un estado inicial («path sets»), análogos a las construcciones dirigidas por grafos de Mauldin y Williams. Dan una fórmula computable de la dimensión de Hausdorff en función del radio espectral de la matriz de adyacencia del autómata, y prueban cierre bajo suma y multiplicación por racionales p-enteros. La fórmula es la versión en base p (cifras) de la de Mauldin-Williams.

## Hechos
- Teorema 1.1: para Y en la clase y cualquier presentación estándar (inyectiva, resolutiva a la derecha y alcanzable) (G, v0), d_H(Y) = log_p σ(A(G)) = log σ(A(G)) / log p, con σ el radio espectral de la matriz de adyacencia A = [a_ij] (a_ij = número de aristas de i a j).
- La fórmula se deduce de la de Mauldin-Williams en R, usando que la dimensión de Hausdorff se conserva al pasar de la expansión p-ádica al desarrollo en base p de un real.
- La clase es cerrada por unión e intersección de path sets, no por complementación.

## Cifras
- Ninguna numérica.

## Opiniones o interpretaciones del autor
- Ninguna reseñable.

## Aplicación al proyecto (derivación propia, NO está en la fuente)
- Los conjuntos de nivel de P(n) mod m con n restringido a cifras fijas son path sets de un autómata de m estados (producto acumulado mod m). El teorema da su dimensión como log σ / log b. Para el esqueleto {P ≠ 0} (cifras 1..m, sin cero) el autómata tiene un estado y m aristas: dimensión log m / log b en 1D y 2 log m / log b en 2D, que es el valor de H18(c).
- Para m primo y un nivel r no nulo, el subautómata de unidades tiene filas con suma m − 1 (la cifra d = m ≡ 0 lleva al estado absorbente 0), así que σ = m − 1 y la dimensión 1D es log(m − 1) / log b; en 2D, 2 log(m − 1) / log b (el producto P(i)P(j) y pares de cifras independientes). Es una PREDICCIÓN no verificada. Para m compuesto hay que calcular σ de la matriz mod m numéricamente.
- Limitación: el teorema es de dimensión de Hausdorff de un conjunto límite (infinito); sobre rejillas finitas b^L × b^L solo se mide la pendiente de log N(L) frente a L, que coincide con log σ / log b cuando N(L) ~ C σ^L.

## Fiabilidad
**Media-alta para el enunciado** (leído literalmente en el preprint; Lagarias es especialista), **media** como etiqueta por ser preprint sin versión publicada confirmada.

## Citas textuales
- «Theorem 1.1. (Hausdorff dimension) Let Y belong to C(Z_p) and let Y := (f̄_p, G, v_0) be any standard presentation. Then its Hausdorff dimension d_H(Y) is given by d_H(Y) = log_p σ(A(G)) = log σ(A(G)) / log p» (Sección 1.1, recorte; la notación se ha simplificado al pasarla a texto plano).
