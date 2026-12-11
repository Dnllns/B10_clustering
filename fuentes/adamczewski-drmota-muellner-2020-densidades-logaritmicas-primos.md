# Adamczewski, Drmota y Müllner: densidades (logarítmicas) de sucesiones automáticas a lo largo de primos y cuadrados

- **Autores:** Boris Adamczewski, Michael Drmota, Clemens Müllner
- **Título:** (Logarithmic) Densities for automatic sequences along primes and squares
- **URL:** https://arxiv.org/abs/2009.14773 (v2; HTML en fuentes/arxiv/). Preprint; no verifiqué la versión publicada.
- **Fecha de consulta:** 2026-12-11

## Resumen
Para CUALQUIER sucesión automática, las densidades logarítmicas a lo largo de los primos existen y son calculables; la densidad natural existe cuando coinciden las de las componentes finales fuertemente conexas del autómata, y entonces es racional. Es el enunciado general que cubre RB⁺∘exp_k, RB⁻ y P(n) mod m (todas automáticas). Leí la introducción y los teoremas 1.1–1.4 (hasta la sección 1.1); NO leí las demostraciones ni el cálculo del ejemplo de la sección 9.

## Hechos
- Teorema 1.2: para toda sucesión automática a(n), d_log(a(p_n), α) existe y es calculable. Si las densidades a lo largo de los primos coinciden en las componentes finales, existe la densidad natural d(a(p_n), α), racional y calculable.
- Teorema 1.4: para toda sucesión automática existe un entero positivo calculable M tal que d_log(a(p_n), α) = densidad logarítmica de a(n) sobre los enteros n con mcd(n, M) = 1. Si una de las dos densidades (natural) existe, la otra también y coinciden.
- Observación 1.6: se aplica al residuo de cualquier función bloque-aditiva f mod m con (k−1, m)=1 y mcd(valores de f, m)=1.
- Primera cifra: si a(n) es la primera cifra en base k, ni la densidad natural en los enteros ni a lo largo de los primos existen para 1≤α<k (k≥3), pero sí la logarítmica, igual a log(1+1/α)/log k, tanto en primos como en polinomios P(n) enteros.
- Thue–Morse a lo largo de los primos: 1/2 y 1/2 (Mauduit–Rivat, citado). Plegado de papel a lo largo de los primos: 1/2 y 1/2.
- Conjetura 1.7 (abierta): d_log(a(⌊n^c⌋)) = d_log(a(n)) para 1<c<2.

## Cifras
- Ninguna numérica adicional. Densidad logarítmica de la primera cifra: log(1+1/α)/log k.

## Opiniones o interpretaciones del autor
- Atribuyen la diferencia entre primos y cuadrados («para los primos hay una propiedad inesperada», Teor. 1.4) a que «los primos tienen un comportamiento cuasialeatorio que no está presente en los cuadrados». Lo dejan como problema abierto.

## Aplicación a nuestros objetos (derivación PROPIA)
- El Teorema 1.4 es la herramienta para PREDECIR frecuencias: la frecuencia de cada valor de RB⁺∘exp_k, RB⁻ o P(n) mod m sobre los primos es la de los enteros coprimos con M. El valor de M no está en la introducción; hay que leer las secciones 7 y 9 (pendiente) o calcularlo con el procedimiento del paper.
- Hipótesis comprobable: tomar M = rad(b·m·(b+1)) como candidato y contrastar con primos ≤ 10^8. Si falla, la discrepancia indica qué primos entran en M.
- P(n) mod m: casi todos los enteros tienen alguna cifra 0, así que P(n) ≡ 0 con frecuencia 1 tanto en enteros como (por el Teor. 1.4) en primos. Los valores no nulos viven solo en el conjunto «sin cifra 0» (esqueleto de P12) y su frecuencia natural es 0; hay que usar el conteo de Maynard (ver maynard-2019-teoremas-1-1-1-2-aplicacion.md).

## Fiabilidad
**Media-alta.** Preprint de autores de referencia en el tema, citado por Müllner; no confirmé su publicación en revista. Aplicaciones: media (derivación propia).

## Citas textuales
- "the logarithmic densities d_log(a(p_n), α) of the subsequence along prime numbers exist and are computable." (Teorema 1.2)
- "For any automatic sequence a(n) there exists a computable positive integer m such that, for all α, d_log(a(p_n), α) is equal to the logarithmic density of a(n) along the integers n satisfying (n,m)=1." (Teorema 1.4)
