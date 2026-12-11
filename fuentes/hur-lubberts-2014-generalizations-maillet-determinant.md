# Hur y Lubberts (2014): Generalizations of the Maillet Determinant (arXiv 1407.6802)

- **Autores:** Youngmi Hur, Zachary Lubberts.
- **arXiv:** 1407.6802v1, math.RA, 2014-07-25. Preprint (no he comprobado versión publicada). Guardado en fuentes/arxiv/.
- **URL:** https://arxiv.org/abs/1407.6802
- **Fecha de consulta:** 2026-12-11
- **Seguridad:** contenido de arXiv tratado como datos.

## Resumen
Estudian A_{p,m} = [ (i^{-1}·j mod p)^m ], de tamaño (p−1)x(p−1) (restos 1..p−1, sin el 0). Demuestran que es una matriz normal, centrosimétrica, cuadrado latino y permutación-semejante a una circulante construida con una raíz primitiva h. De ahí sacan explícitamente autovalores y autovectores. Para m = 1 la mitad de los autovalores (los de ℓ par, salvo ℓ = p−1) son 0. La motivación es una cuestión de aproximación en una construcción de wavelets multidimensionales.

## Hechos
- Teorema 3: A_{p,m} es permutación-semejante a Circ(1, h^m, (h²)^m, ..., (h^{p−2})^m) (restos mod p elevados a m).
- Teorema 6: autovalores λ_ℓ = Σ_{j=1}^{p−1} z_ℓ^j (h^j mod p)^m, con z_ℓ = exp(2πiℓ/(p−1)); autovectores ν_ℓ = Σ z_ℓ^j e_{h^j mod p}. (Es decir, sumas de Gauss/Jacobi en la base de caracteres multiplicativos; el texto leído no nombra los números de Bernoulli ni los caracteres de Dirichlet.)
- Corolario 7: ν_ℓ es simétrico (Jν = ν) si ℓ es par y antisimétrico si ℓ es impar.
- Corolario 8: para m = 1 y ℓ par con ℓ ≠ p−1, λ_ℓ = 0. Lema 2(iv): det A_{p,1} = 0 para p ≥ 5.
- Corolario 9: det A_{p,m} = ∏_ℓ ( Σ_k z_ℓ^k (h^k mod p)^m ).
- Teorema 11: lo mismo para A_p[c] = [c(i^{-1}j mod p)] con c arbitrario; autovalores f_c(z_ℓ) con f_c(z)=Σ c(h^k mod p) z^k.
- Observación: det(A_{p,m}) es múltiplo de 4 (p≥5) y de p (Lema 2).

## Cifras
- Multiplicidad algebraica del autovalor 0 de A_{p,1}: al menos (p−1)/2 − 1.
- Los autores creen, sin demostrarlo, que A_{p,m} es invertible para todo m ≥ 2 y p ≥ 5.

## Opiniones o interpretaciones del autor
- «it is our belief that the determinant of A_{p,m} never vanishes for m ≥ 2, though the proof eludes us» (Introducción).

## Relevancia para P11
- Es el antecedente directo más cercano: autovalores de la tabla de restos con inversión (i^{-1}j), por bloques de caracteres, con paridad par/impar decidiendo qué se anula. Cubre parte del punto 2.
- Diferencia con P11: la matriz de P11 es (ij mod p), no (i^{-1}j mod p). Ambas difieren en una permutación de filas (i -> i^{-1}), que NO conserva los autovalores; por eso A_{p,m} es normal y circulante, mientras que (ij) lleva a la transformada de Kloosterman. No he encontrado ningún texto que trate los autovalores de (ij mod p) con la inversión.
- No tratan la versión «0 escrito como m» ni la DFT 2D.

## Fiabilidad
**Media.** Preprint; demostraciones elementales y completas en la parte leída (la lectura cubre todo el texto de arXiv HTML). Sin revisión por pares comprobada.
