# Heuberger y Krenn: análisis asintótico de sucesiones regulares (sumas parciales y fluctuaciones periódicas)

- **Autores:** Clemens Heuberger, Daniel Krenn
- **Título:** Asymptotic Analysis of Regular Sequences
- **Año:** arXiv 2018 (v5 leída); revista no verificada en lo leído
- **arXiv:** 1810.13178 (copia local en fuentes/arxiv/)
- **URL:** https://arxiv.org/abs/1810.13178
- **Fecha de consulta:** 2026-12-11
- **Leído:** resumen, introducción, sección 1-3 hasta el Teorema A y su enunciado condensado (14 000 de ~193 000 caracteres). No leí las demostraciones ni los ejemplos.

## Resumen
Para una sucesión q-regular x(n) (Allouche-Shallit) con representación lineal v(qn+r) = A_r v(n), la suma parcial X(N) = Σ_{n<N} x(n) se descompone en una suma finita de términos N^{log_q λ} (log N)^k Φ(log_q N) con Φ continua y 1-periódica, donde λ son autovalores de C = ΣA_r mayores en módulo que una cota R del radio espectral conjunto de las A_r. Da los coeficientes de Fourier de las fluctuaciones como residuos de la serie de Dirichlet. Es la teoría general detrás del «Delange» para sumas de cifras.

## Hechos
- Definición: x es q-regular si el espacio vectorial generado por su q-núcleo tiene dimensión finita; toda sucesión q-automática es q-regular.
- Ejemplo 3.1 (literal): x(n) = s(n) (suma de cifras binarias) cumple x(2n) = x(n), x(2n+1) = x(n) + 1; A_0 = identidad 2×2, A_1 = [[1,1],[0,1]].
- Teorema A (versión condensada): X(N) = Σ_{|λ|>R} N^{log_q λ} Σ_{k<m(λ)} (log N)^k/k! · Φ_{λk}({log_q N}) + O(N^{log_q R} (log N)^{...}); cada Φ_{λk} es Hölder con cualquier exponente menor que log_q(|λ|/R).
- Los coeficientes de Fourier de las fluctuaciones son calculables (el código está en el repositorio del autor, SageMath).
- El trabajo incluye como ejemplo «sucesiones definidas como la suma de las salidas de un transductor que lee la expansión q-aria», que contiene las funciones q-aditivas.

## Cifras
- Ninguna numérica fuera de las fórmulas.

## Opiniones o interpretaciones del autor
- Ninguna reseñable.

## Aplicación al proyecto (derivación propia, NO está en la fuente)
- S_k(n) (suma de d^k) es q-regular con S_k(qn+r) = S_k(n) + r^k. Por tanto, las sumas parciales de S_k (enteros, sin reducir mod m) cumplen la identidad exacta F_k(qN) = q F_k(N) + N Σ_{r<q} r^k, y F_k(N) = (Σ_{r<q} r^k / q) N log_q N + N Φ_k(log_q N) con Φ_k continua y 1-periódica. Es la forma Trollope-Delange; el teorema da la regularidad Hölder.
- Para H18(a) (suma de un bloque alineado b^e × b^e de S_k): con la identidad anterior, Σ_{i<b^e} S_k(i) = e·b^{e-1}·Σ_{d<b} d^k, por lo que K_k tiene forma cerrada. Es un cálculo elemental, no un teorema encontrado en la literatura.
- Utilidad: un observable que SÍ ve el fractal Trollope-Delange en nuestras matrices es la suma parcial de los valores enteros S_k antes de reducir mod m, NO el color mod m.

## Fiabilidad
**Media** (preprint con enunciado leído literalmente; autores del área; versión publicada no confirmada en lo leído).

## Citas textuales
- «The summatory function of a regular sequence can asymptotically be decomposed as a finite sum of periodic fluctuations multiplied by a scaling factor.» (Resumen, paráfrasis literal parcial del abstract.)
- «Indeed, we have x(2^j n + r) = x(n) + x(r)·1 for integers j ≥ 0, 0 ≤ r < 2^j and n ≥ 0» (Ejemplo 3.1, para la suma de cifras binarias.)
