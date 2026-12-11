# FFT de Rader y de Good-Thomas (algoritmo de factores primos): usos establecidos de la estructura multiplicativa

- **Fuentes leídas (WebFetch, enciclopedia, nivel secundario):** https://en.wikipedia.org/wiki/Rader%27s_FFT_algorithm y https://en.wikipedia.org/wiki/Prime-factor_FFT_algorithm
- **Fuentes primarias citadas, no leídas:** C. M. Rader (1968); I. J. Good (1958) y L. H. Thomas (1963); S. Winograd (extensión a potencias de primo).
- **Fecha de consulta:** 2026-12-11

## Resumen
Ambos algoritmos explotan la estructura multiplicativa de los índices: Rader reordena los índices no nulos mod p por una raíz primitiva g para convertir la DFT de longitud prima p en una convolución cíclica de longitud p−1; Good-Thomas reordena por el teorema chino del resto para convertir una DFT de tamaño N1·N2 (coprimos) en una DFT 2D sin factores de giro.

## Hechos (según las páginas)
- Rader: con la permutación x = g^a, k = g^{-b}, la DFT de los índices no nulos es una convolución cíclica de longitud p−1; X_0 es la suma de las entradas. «requires O(N) additions plus O(N log N) time for the convolution».
- Se calcula con FFT de longitud p−1 o rellenando con ceros hasta longitud >= 2(p−1)−1 (p. ej. potencia de 2).
- «this algorithm still requires intrinsically more operations than FFTs of nearby composite sizes, and typically takes 3–10 times as long in practice» (página de Rader).
- Good-Thomas: exige factores coprimos; no hay factores de giro; solo cuesta los tamaños pequeños más la reindexación. La página no da conteo de operaciones.

## Cifras
- Rader: O(N log N); 3-10 veces más lento que tamaños compuestos vecinos (según la página, sin cita de medición).

## Relevancia para P11 (inferencia mía, sin comprobar)
- La matriz V0 restringida a Z_p^* tras la permutación por g es V0[g^a][g^b] = g^{a+b} mod p: una matriz de Hankel circulante sobre Z_{p−1}, diagonalizada por la DFT de longitud p−1 con «autovalores» Σ_k (g^k mod p) ω^{−jk} = Σ_x x χ̄_j(x): son exactamente los c_χ de C2′ (salvo constante). Es decir, la descomposición por caracteres de V0 es la propia estructura de Rader aplicada a la tabla de multiplicar. Eso hace que los c_χ no sean un hallazgo nuevo en sí mismo (son una DFT de la permutación por raíz primitiva); lo nuevo, si lo es, es F(t) y la distinción.
- Utilidad medible: ninguna encontrada. Los algoritmos de referencia calculan DFT, no valores F(t); calcular los p−1 valores F(t) con la fórmula de caracteres cuesta O(p log p) por convolución tipo Rader (cálculo de la convolución de longitud p−1) más los G(χ)² (O(p) cada uno por Gauss si se precalculan; no he medido).

## Fiabilidad
**Media** para los enunciados de operaciones (enciclopedia); **baja** para la lectura aplicada (mía).
