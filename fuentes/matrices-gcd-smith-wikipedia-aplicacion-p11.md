# Matrices GCD/LCM de Smith y f(gcd(i,j)) (Wikipedia «GCD matrix»; remite a Haukkanen-Wang-Sillanpää 1997)

- **Fuente leída:** https://en.wikipedia.org/wiki/GCD_matrix (WebFetch; enciclopedia, nivel secundario).
- **Fuentes citadas no leídas:** P. Haukkanen, J. Wang, J. Sillanpää, «On Smith's determinant», Linear Algebra Appl. 258 (1997) 251-269, DOI 10.1016/S0024-3795(96)00192-9; Hong (1999); Bourque-Ligh (1992); Haukkanen-Tóth (2018, inercia y definida positiva). Relaciona con ushiroya-2018-autovalores-matrices-sumas-ramanujan-kloosterman.md.
- **Fecha de consulta:** 2026-12-11

## Resumen
Resume el determinante de Smith y las factorizaciones E Δ E^T de las matrices f(gcd(x_i,x_j)), que dan determinante e inversa con la convolución de Dirichlet y la función de Möbius. La página no da resultados de rango ni de espectro, ni sumas de Ramanujan.

## Hechos (según la página)
- det (gcd(i,j))_{i,j<=n} = φ(1)...φ(n) (Smith 1875).
- Para S cerrado por gcd, (S)_f = E Δ E^T con e_ij = 1 si x_j divide x_i, y δ_i = Σ_{d | x_i, d no divide ningún x_t < x_i} (f*μ)(d); si S es cerrado por divisores, δ_i = (f*μ)(x_i).
- La conjetura de Bourque-Ligh (la matriz LCM sobre un conjunto cerrado por gcd es no singular) es falsa: contraejemplos de Haukkanen-Wang-Sillanpää y Hong, p. ej. S = {1,2,3,4,5,6,10,45,180}.
- Una publicación de 2013 dice que hay pocos trabajos sobre autovalores de estas matrices (según el buscador; no leído).

## Relevancia para nuestros objetos (inferencia mía)
- Z[i][j] = [m | ij] NO es de la forma f(gcd(i,j,m)) con índices en Z_m: depende de ij, no de gcd(i,j). Sí es especialización del semigrupo (Z_m,·), no del semirretículo gcd. La conexión útil con Smith es de método: la factorización E Δ E^T por Möbius es el análogo, para el semirretículo, de la descomposición M^T diag(c_ψ) M del semigrupo multiplicativo (véase steinberg-2021-determinante-dedekind-frobenius-semigrupo.md).
- Para f(gcd(i,m)) con i en Z_m (matriz de Ramanujan/Smith módulo m) sí aplica E Δ E^T: rango = #{divisores d de m con (f*μ)(d) != 0}. Eso es enunciado de la teoría, no calculado aquí.
- No encontré resultado publicado sobre el rango de [m | ij] ni sobre ij mod m más allá de Shi 2026 y el núcleo de Bueno et al. (fichas ya existentes).

## Fiabilidad
**Media-baja**: Wikipedia, sin la prueba; las referencias primarias no se abrieron.
