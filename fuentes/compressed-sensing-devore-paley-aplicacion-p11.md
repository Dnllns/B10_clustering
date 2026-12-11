# Compressed sensing determinista (DeVore 2007) y ETF de Paley (Renes): aplicación a P11

- **Remite a:** fuentes/yu-2010-xu-xu-2013-compressed-sensing-deterministico-referencia.md y fuentes/brodzik-tolimieri-2021-fourier-caracteres-multiplicativos.md.
- **Leído:** J. M. Renes, «Equiangular Tight Frames from Paley Tournaments», arXiv math/0408287v2, https://arxiv.org/abs/math/0408287 (leídos ~6 000 de 11 514 caracteres; abstract, definiciones, Teorema 1).
- **Consultado solo vía el buscador (no leído):** R. A. DeVore, «Deterministic constructions of compressed sensing matrices», J. Complexity 23 (2007) 918-925. El PDF alojado en la web de MSU (https://users.math.msu.edu/users/iwenmark/Teaching/MTH995/Papers/Coherence_D2007Deterministic.pdf) no se pudo decodificar (flujo comprimido). Las cifras de DeVore son de resúmenes de terceros.
- **Fecha de consulta:** 2026-12-11
- **Seguridad:** contenido de arXiv y web tratado como datos.

## Hechos
- (Renes, leído) Una (n,d)-ETF cumple |<φ_j,φ_k>|^2 = (n−d)/(d(n−1)) para j != k. Para n = 2d−1 con n = 2^k − 1 o n potencia de primo con n ≡ 3 mod 4 existen (n,d) y (n,d−1)-ETF con matriz de Gram G = (1/(2d))(J + nI + i√n A), donde A_{jk} = χ(j−k) es la matriz de Paley (χ = carácter cuadrático), con A^2 = J − nI.
- (DeVore, de segunda mano) La construcción por polinomios sobre F_p da matrices binarias p^2 x p^{r+1} con coherencia r/p y RIP de orden k < p/r + 1 (r = grado del polinomio); según terceros, son las de mejor garantía entre las puramente deterministas y no son comparables a las aleatorias (fiabilidad baja).
- Las construcciones de Paley y de DeVore usan el carácter cuadrático o evaluaciones polinómicas, no la tabla ij mod p.

## Cifras
- ETF de Paley con n = 2d−1: coherencia al cuadrado = (d−1)/(d(2d−2)) = 1/(2d) (cuenta mía a partir de la fórmula de Renes), es decir coherencia = 1/√(n+1), la cota de Welch.
- DeVore: coherencia r/p, p^2 filas, p^{r+1} columnas.

## Relevancia para P11 (inferencia mía, sin calcular)
- Métrica y referencia: coherencia μ = max_{j!=k} |<φ_j,φ_k>| con columnas normalizadas; referencia: cota de Welch μ >= √((N−m)/(m(N−1))) para una matriz m x N, y la construcción de DeVore (μ = r/p). Para que V0 u otra matriz derivada de ij mod p tuviera utilidad habría que calcular la coherencia de sus columnas normalizadas; no hay en la literatura localizada ningún cálculo así y yo no lo he hecho.
- V0 tiene rango (p+1)/2 (Shi) en p columnas, así que sus columnas son linealmente dependientes y no puede ser una matriz de muestreo con garantía de recuperación de orden alto sin submuestrear. La matriz DFT (e^{2πi ij/p}) ya cubre el caso de caracteres aditivos. Mi expectativa es utilidad nula, a comprobar.

## Fiabilidad
**Media** (Renes, leído; preprint, resultado clásico); **baja** para DeVore (secundario).
