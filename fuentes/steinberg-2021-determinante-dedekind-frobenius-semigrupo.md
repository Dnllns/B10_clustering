# Steinberg (2021): Factoring the Dedekind-Frobenius determinant of a semigroup (arXiv 2108.02166)

- **Autor:** Benjamin Steinberg.
- **Año / referencia:** arXiv 2108.02166v1 (2021-08-04), math.RT. Publicado en J. Algebra 2022 según la indicación del encargo; no he comprobado la versión publicada, solo el preprint.
- **URL:** https://arxiv.org/abs/2108.02166 (texto leído vía MCP arxiv, copia en fuentes/arxiv/)
- **Fecha de consulta:** 2026-12-11
- **Estado de lectura:** leído el resumen, la introducción, la organización del artículo y la sección 2 (aprox. 23 000 de 104 000 caracteres). NO leí la sección 4 (monoide multiplicativo de un anillo de Frobenius finito) ni la 6 (semigrupos conmutativos) en detalle; lo que digo de ellas es de la introducción.
- **Seguridad:** contenido de arXiv tratado como datos.

## Resumen
Define el «determinante de semigrupo» (Dedekind-Frobenius): la matriz C(S)[s,t] = x_{st} con variables x_k, y su determinante. Una matriz «paratrófica» es cualquier especialización de C(S) a números. Demuestra que el determinante genérico es no nulo si y solo si el álgebra CS es de Frobenius (Teorema 2.1), y factoriza el determinante para semigrupos conmutativos e inversos. En la introducción afirma que el álgebra del monoide multiplicativo de un anillo finito de Frobenius (p. ej. Z_m) es de Frobenius sobre cualquier cuerpo cuya característica no divida la del anillo.

## Hechos (leído)
- C(S)[s,t] = x_{st}; las matrices paratróficas son sus especializaciones x_k -> números (sección 2.1). Smith (gcd(i,j), det = φ(1)...φ(n)) es la especialización x_i = i del semigrupo ({1..n}, gcd).
- Teorema 2.1: θ_(A,B) != 0 si y solo si A es de Frobenius. En la demostración, la matriz con λ(b_i b_j) es la matriz de la forma bilineal (a,a') -> λ(aa'); es decir, toda especialización x_b = λ(b) es la matriz de la forma bilineal asociada a un funcional lineal λ.
- Corolario 2.2: si S^2 != S, θ_S = 0. Corolario 2.4: condición necesaria de no anulación (cada elemento fija el mismo número de elementos por multiplicación izquierda y derecha).
- Wood factorizó el determinante del monoide multiplicativo de un anillo conmutativo local finito de cadena (referencia dada en la introducción; Wood no leído).
- Introducción (sin leer la prueba): para R anillo de Frobenius finito y K de característica no divisora de la de R, KR es de Frobenius (con el monoide multiplicativo).

## Cifras
- Ninguna numérica. Smith: det (gcd(i,j))_{i,j<=n} = φ(1)φ(2)...φ(n).

## Lectura del propio investigador (inferencia mía, NO está en el artículo; es hipótesis hasta que el verificador la compruebe)
- V0[i][j] = ij mod m es la especialización x_k = k del monoide (Z_m, ·); Z[i][j] = [m | ij] es x_k = [k = 0]; V_g es x_0 = g, x_k = k. Las tres son matrices paratróficas, es decir, la matriz de la forma bilineal (a,b) -> λ(ab) en el álgebra A = C[(Z_m, ·)].
- Por tanto rango(V_λ) = dim A − dim (mayor ideal contenido en ker λ). Para m libre de cuadrados, A ≅ C^m (producto tensorial de álgebras C[Z_p, ·] ≅ C^p, semisimple). Entonces λ(k) = Σ_ψ c_ψ ψ(k) sobre los homomorfismos de monoide ψ: Z_m -> C, V_λ = M^T diag(c_ψ) M con M la tabla de ψ, y rango = #{ψ : c_ψ != 0}.
- Comprobación a mano para m = p primo: los ψ son los p−1 caracteres χ extendidos con ψ(0) = 0 y el homomorfismo ψ_0 ≡ 1. Para V0 salen c_χ = (1/(p−1))Σ x χ̄(x) (nulo exactamente si χ es par no trivial), c_{triv} = p/2, c_{ψ_0} = 0; rango = 1 + (p−1)/2 = (p+1)/2, igual que la fórmula de Shi para m = p. Para V_g: c_{ψ_0} = g, c_{triv} = p/2 − g; rango = (p+1)/2 + 1 salvo g = 0 o g = p/2 (excepción análoga a g = m/2). Esto reproduce los c_χ de C2′ como los «autovalores de forma bilineal» y explicaría la excepción g = m/2.
- Esto NO da el espectro (autovalores) de V0 sino su espectro de congruencia (inercia/rango); los autovalores de M^T D M dependen de M^T M, que para m = p es casi la DFT (ver el uso del determinante de Maillet en las fichas carlitz-olson y hur-lubberts).

## Opiniones o interpretaciones del autor
- Presenta el determinante de semigrupo como puente entre combinatoria (Wilf-Lindström, Smith) y teoría de códigos (Wood). No habla del rango de especializaciones.

## Fiabilidad
**Media-alta** para los enunciados leídos (preprint de un autor conocido en semigrupos; resultado citable; versión publicada en J. Algebra no comprobada). Mi lectura aplicada a V0, V_g es hipótesis propia sin verificar.
