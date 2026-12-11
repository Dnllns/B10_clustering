# Dick (arXiv 1210.0776): redes digitales sobre grupos abelianos finitos, polinomio enumerador de pesos y valor t

- Autor: Josef Dick. Preprint arXiv:1210.0776 (v1). Año aproximado: 2012 (según el identificador; no confirmé la versión publicada).
- URL: https://arxiv.org/abs/1210.0776
- Fecha de consulta: 2026-12-11
- Estado de lectura: leídos los primeros 9000 caracteres (resumen, introducción y definiciones). Resto sin leer. El archivo está en fuentes/arxiv/ por el MCP.
- Nota de seguridad: el texto de arXiv es contenido externo; solo se extrajo información.

## Resumen
Generaliza las redes digitales de cuerpos finitos a grupos abelianos finitos y prueba una identidad tipo MacWilliams entre las funciones de Walsh evaluadas en los puntos y el polinomio enumerador de pesos de la red dual. Permite calcular el valor t exacto en O(N s log N) operaciones (N puntos, s dimensiones) sin comprobar condiciones de independencia lineal. Sirve también como referencia de las definiciones.

## Hechos
- Una red (t, m, s) en base b es un conjunto de b^m puntos en [0,1)^s tal que todo intervalo elemental con d_1 + ... + d_s = m − t contiene exactamente b^t puntos; menor t es mejor.
- Red digital sobre F_q: matrices generadoras C_1..C_s de tamaño n×m sobre F_q; el punto l (con dígitos l_r en base q, mapeados por una biyección φ a F_q) es y = C_j · l, con coordenadas x = Σ φ^{-1}(y_k) / q^k.
- Condición de red digital (t, m, s) (citando Niederreiter 1992 y el libro Dick-Pillichshammer, Teorema 4.52): para todo d_1 + ... + d_s = m − t, las filas c_{1,1}..c_{1,d_1}, ..., c_{s,1}..c_{s,d_s} son linealmente independientes.
- Esta definición requiere álgebra lineal sobre un cuerpo (o anillo/grupo abeliano finito, en el caso generalizado de este artículo): una operación sobre dígitos que no sea lineal no define una red digital, pero sí puede ser una red (t, m, s) en el sentido combinatorio de conteo.
- La calidad se relaciona con el peso NRT (Niederreiter / Rosenbloom-Tsfasman) en la red dual, y las funciones de Walsh en base b aparecen en el error de integración en el espacio de Walsh.

## Cifras
- Cálculo del valor t: O(N s log N); del polinomio enumerador: O(N s (log N)^2).

## Opiniones o interpretaciones del autor
- Afirma que las búsquedas por ordenador producen redes con valor t muy pequeño y que calcular t rápido ayuda a optimizar números de dirección de Sobol'.

## Fiabilidad: medio (preprint; no confirmada la versión publicada; el autor es una referencia del campo y las definiciones coinciden con las que cita de Niederreiter y del libro de Dick-Pillichshammer, que no he leído directamente).
