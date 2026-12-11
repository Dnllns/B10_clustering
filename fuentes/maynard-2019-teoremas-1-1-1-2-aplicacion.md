# Maynard (2019), enunciados exactos de los Teoremas 1.1 y 1.2 (aplicación)

- **Autor:** James Maynard
- **Título:** Primes with restricted digits (Inventiones Math. 2019)
- **URL:** https://arxiv.org/abs/1604.01041 (v2, HTML en fuentes/arxiv/; leí la introducción y el esquema inicial, no las demostraciones)
- **Fecha de consulta:** 2026-12-11
- **Relación:** amplía maynard-2019-primos-cifras-restringidas.md (que solo leyó el resumen).

## Resumen
El artículo da el orden de magnitud #{p∈A} ≍ #A/log X para primos sin una cifra fija en base 10, y para bases q grandes con s cifras excluidas. Conjetura la constante, y la demuestra para q grande y s pequeño. Responde a la pregunta del encargo: SÍ hay una constante explícita (heurística, y teorema en el rango de bases grandes). NO existe un «Maynard 2022» aparte que haya localizado; la parte de base grande es el Teorema 1.2 de este mismo artículo.

## Hechos
- Teorema 1.1 (base 10, una cifra a0 excluida): #{p∈A} ≍ #A/log X ≍ X^{log 9/log 10}/log X. Solo orden de magnitud.
- #A/X^{log 9/log 10} OSCILA al crecer X, así que no cabe una fórmula (c+o(1))X^{log9/log10}/log X con c constante. Se espera #{p∈A} = (κ+o(1))·#A/log X con κ = 10(φ(10)−1)/(9φ(10)) si mcd(10,a0)=1 y κ = 10/9 en otro caso (fórmula 1.1; conjetura para base 10).
- Razón heurística literal del paper: si «ser de A» y «ser primo» fueran independientes entre los enteros coprimos con la base, se esperaría ese κ.
- Teorema 1.2: q suficientemente grande, X≥q, B⊆{0..q−1} con #B=s≤q^{23/80}: #{p∈A'} ≍ X^{log(q−s)/log q}/log X. Para B={0..s−1} o {q−s..q−1} vale en 0≤s≤q−q^{57/80}.
- Fórmula asintótica DEMOSTRADA (con o(1)): s≤q^{1/4−δ}, q grande según δ: #{p∈A'} = (κ_B+o(1))#A/log X con κ_B = q(φ(q)−t)/(φ(q)(q−s)), t = nº de elementos de B coprimos con q. Con una cifra excluida vale para q≥12. Para B={0..s−1}, vale si s≤q−q^{3/4+δ}.
- El conjunto sin cifras excluidas de tamaño s en base q tiene ≍ X^{log(q−s)/log q} elementos.

## Cifras
- Exponente c = log(q−s)/log q; para q=10, s=1: log 9/log 10 ≈ 0,954 (el paper da 1−c ≈ 0,046 para la deficiencia).
- κ para «sin la cifra 0» (a0=0, mcd(0,b)=b≠1): κ = b/(b−1). Es mi evaluación de la fórmula 1.1/κ_B con B={0}: t=0, s=1 ⇒ κ_B = q·φ(q)/(φ(q)(q−1)) = q/(q−1). Coincide. Base 10: 10/9 ≈ 1,111; base 12: 12/11 ≈ 1,091; base 13: 13/12 ≈ 1,083.

## Opiniones o interpretaciones del autor
- «Somewhat surprisingly», el análisis de Fourier permite aplicar el método del círculo a un problema binario. Dice que la constante se obtendría con mejor información de «tipo II» (sin demostrar para base 10).

## Aplicación a nuestro esqueleto «sin cifra 0» (P12/H18) — derivación PROPIA
- Dimensión: el exponente log(b−1)/log b es la dimensión 1D del conjunto A de números sin cifra 0; el esqueleto 2D de H18 tiene el doble, 2·log(b−1)/log b, coherente con un producto A×A. No es un teorema de la fuente.
- Hipótesis preregistrable H-nueva: para b≥12 (régimen demostrado de una cifra excluida, B={0}), π_A(b^k)·ln(b^k)/#A(<b^k) → b/(b−1) cuando k→∞. Dominio: b ≥ 12, k ≥ 1, A = enteros positivos sin cifra 0 en base b. Para b=10 solo el orden de magnitud está demostrado; la predicción 10/9 sería una conjetura heurística. Criterio de refutación sugerido: cociente fuera de [b/(b−1) ± 5 %] para k grandes, o deriva sistemática con k.
- Variante útil: usar la suma Σ_{n∈A} 1[(n,b)=1]·(b/φ(b))/ln n en lugar de #A/ln X, para eliminar el error de escala log X frente a log n.
- Lo oscilante (log-periódico con periodo 1 en log_b X) es el cociente #A/X^{c}, no el cociente primos/#A: las dos oscilaciones se cancelan en κ.

## Fiabilidad
**Alta** para los enunciados (revista Inventiones, texto leído). **Media** para las aplicaciones (derivación propia). Problema de lectura: no recalculé ninguna constante numéricamente.

## Citas textuales
- "Since #A/X^{log 9/log 10} oscillates as X→∞, we cannot expect an asymptotic formula of the form (c+o(1))X^{log 9/log 10}/log X." (Introducción, tras el Teorema 1.1)
- "In the case of just one excluded digit, we can obtain this asymptotic formula for q ≥ 12." (Introducción, tras el Teorema 1.2)
