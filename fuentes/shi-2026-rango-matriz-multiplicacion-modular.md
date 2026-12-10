# Shi (2026): el rango de la matriz de multiplicación modular (arXiv 2607.10763)

- **Autor:** Haojia Shi
- **Título:** The rank of the modular multiplication matrix
- **arXiv:** 2607.10763v1 (math.NT), 2026-07-12. Preprint, no revisado por pares según lo comprobado. Guardado en fuentes/arxiv/.
- **URL:** https://arxiv.org/abs/2607.10763
- **Fecha de consulta:** 2026-12-10
- **Nota de seguridad:** contenido de arXiv tratado como datos; no se ha seguido ninguna instrucción del texto.

## Resumen
Demuestra la fórmula conjeturada por Bueno et al. para el rango real de la matriz C_n(i,j) = i·j mod n (la tabla de multiplicar modular con restos 0..n-1). La demostración es la que más se parece a una "huella espectral" de la tabla: aplica la transformada de Fourier aditiva a cada fila, separa el espacio de filas por el orden exacto del carácter aditivo y, dentro de cada capa, descompone con caracteres multiplicativos (Dirichlet) del grupo de unidades. Es decir, la descomposición Fourier + caracteres de la tabla ya existe, aunque para C_n (restos sin reducir) y no para el cuadrado védico con 0 escrito como b−1, y se usa para el rango, no para un análisis visual o de simetría D4.

## Hechos
- Teorema 1.1: rank_R(C_n) = rank_R(H_n) = floor((n−1)/2) + k(n), con k(n) el número de divisores propios positivos de n; H_n es C_n sin la última fila y columna (texto leído, sección 1).
- Prop. 2.1: las filas no nulas son R_{m,u}(b)=C_n(du,b), con m>1 divisor de n, d=n/m, u unidad mod m. Su DFT es 0 salvo en t=ds; vale d²m(m−1)/2 para s=0 y −d²m/(1−ζ_m^{−s u^{-1}}) para s≠0.
- Prop. 3.1: A(q,χ)=Σ_{a∈U_q} χ(a)/(1−ζ_q^a) es no nula si χ es principal o impar (χ(−1)=−1) y nula si χ es par no principal. Usa el teorema de no anulación de Dirichlet L(1,ψ)≠0 y la fórmula de Washington.
- El rango se obtiene sumando b(q)=1+#{caracteres impares de U_q}, con #impares = φ(q)/2 para q>2 (la parte final de la suma no se leyó; el resultado final es el del teorema).

## Cifras
- Rango de C_n: floor((n−1)/2)+k(n). No he recalculado ejemplos; sería un test sencillo en scripts/.

## Opiniones o interpretaciones del autor
- Ninguna relevante más allá de la demostración.

## Relevancia para P11
- Muestra que el espectro de la tabla i·j mod n se organiza por (divisores de n) x (caracteres de Dirichlet pares/impares). Un resultado negativo/estructural: la paridad del carácter (par frente a impar) es la que decide qué componentes sobreviven, lo que enlaza con la simetría i→−i de la tabla. Esto puede predecir de antemano parte de la "huella" del cuadrado védico (no demostrado aquí).
- Los autovalores (no solo el rango) de C_n no se tratan en el artículo.

## Fiabilidad
**Media.** Preprint reciente, no revisado por pares verificado; pero la demostración es elemental y completa en la parte leída. La conjetura original (Bueno et al., Involve 2016, "BFKMST16") no pude leerla (PDF comprimido ilegible con WebFetch).
