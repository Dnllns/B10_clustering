# Maynard: «Digits of primes» (divulgación técnica de Mauduit–Rivat, Bourgain y Maynard)

- **Autor:** James Maynard
- **URL:** https://arxiv.org/abs/1910.13402 (v1, HTML en fuentes/arxiv/; leí unos 30.000 de 53.000 caracteres: secciones 1 a 8, no las demostraciones finales)
- **Fecha de consulta:** 2026-12-11
- **Relación:** complementa mauduit-rivat-2010-suma-cifras-primos.md y maynard-2019-primos-cifras-restringidas.md.

## Resumen
Versión simplificada, para base b grande, de tres resultados: suma de cifras de primos (Mauduit–Rivat), cifras binarias prescritas (Bourgain) y cifras excluidas (Maynard). Explica la heurística y la razón analítica: los transformados de Fourier de las funciones digitales tienen estructura de producto y mucha mejor cancelación que la raíz cuadrada, lo que permite el método del círculo.

## Hechos
- Teorema 2.1 (Mauduit–Rivat): para (m,b−1)=1, #{p<x : s_b(p)≡a mod m} = (1+o(1))x/(m log x). Con b=10, el 50 % de los primos tienen suma de cifras par.
- Heurística explícita: s_b(n) ≡ n (mod b−1), así que la suma de cifras de un primo p>b−1 es necesariamente coprima con b−1. Aparte de eso, «ser primo» y «tener suma de cifras a» se esperan independientes.
- Heurística general sobre cifras: la última cifra en base b de un primo p>b debe ser coprima con b; «más allá de esa condición no está claro que haya ninguna propiedad simple de las cifras individuales de los primos que esté restringida». Para un conjunto A definido por cifras con última cifra coprima con b, se conjetura #{p∈A} ≈ b/(φ(b) log X)·#A.
- Teorema 2.3 (Maynard): existen 0<c<C con c·x^{log(b−1)/log b}/log x ≤ #{p<x sin cifra a0} ≤ C·(igual), para x>b≥10.
- Teorema 2.5 (versión débil, b suficientemente grande): #{p<b^k sin cifra a0} = (κ_b(a0)+o(1))(b−1)^k/(k log b), con κ_b = b/(b−1) si mcd(a0,b)≠1, y b(φ(b)−1)/((b−1)φ(b)) si mcd(a0,b)=1.
- Fourier: transformada de 1_B (sin cifra a0) = producto de i=0..k−1 de ((e(b^{i+1}θ)−1)/(e(b^iθ)−1) − e(a0 b^i θ)); la cota L¹ es (C b log b)^k.
- Los primos con k cifras que empiezan por una cadena dada equivalen a primos en intervalos cortos; los que acaban en una cadena, a primos en progresiones aritméticas; Mersenne ⇔ primos sin cifra 0 en base 2.

## Cifras
- Pendiente de nota: la normalización (b−1)^k del Teorema 2.5 cuenta números de k cifras; el artículo de 2019 usa #A/log X con #A el cardinal exacto (que incluye todas las longitudes, ≈(b−1)^{k+1}/(b−2)). Es una diferencia de factor (b−1)/(b−2) que hay que fijar al preregistrar.

## Opiniones o interpretaciones del autor
- Las demostraciones «contienen la mayoría de los aspectos cualitativamente importantes», pero los teoremas completos requieren ideas extra.

## Aplicación a H7/H7b
- Apoya H7 y H7b por el lado heurístico: Maynard enuncia que la única restricción de cifras sobre primos es la de coprimalidad (última cifra con b; suma de cifras con b−1). No es una demostración de H7b: los teoremas valen para familias concretas (suma de cifras mod m; una cifra excluida; cifras binarias prescritas).

## Fiabilidad
**Alta** para los enunciados citados (autor del resultado, texto leído). Las demostraciones no se leyeron.

## Citas textuales
- "the sum of digits s_b(p) in base b of a prime number p>b−1 must necessarily be coprime to b−1" (Sección 3).
