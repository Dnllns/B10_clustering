# P18: búsquedas de novedad sobre la DFT 2D de la tabla de multiplicar mod m y las sumas H_n(r) (2026-12-12)

- **Fecha de consulta:** 2026-12-12
- **Alcance:** unas 18 consultas en arXiv (MCP) y web. Sin acceso a MathSciNet, zbMATH, MathOverflow ni a libros (Rademacher–Grosswald, Kubert–Lang, Iwaniec–Kowalski). Esto registra lo hallado y lo no hallado; **no prueba ausencia**.

## No encontrado
1. DFT 2D (o 1D por filas) de la tabla V0[i][j] = ij mod m con una fórmula cerrada en términos de (g = mcd(a,c,m), t = (a/g)(c/g) mod m/g). Solo hay: Shi 2026 (DFT aditiva por filas para el rango; fila no nula con −d² m/(1−ζ_m^{−s u⁻¹}), es decir, el mismo núcleo 1/(η−1) con inverso que usa T1), Bueno et al. 2016 (no leído), Brodzik–Tolimieri 2021 (caracteres multiplicativos, no ij mod n).
2. La suma H_n(r) = Σ_{u∈U_n} η^{r u⁻¹}/(η^u − 1) o su forma Σ cot(πu/n) sin(2π r ū/n) con nombre propio. Los precedentes son: (i) Vasyunin V(r/b) = −c_0(r̄/b), con el inverso en el argumento de la cotangente; (ii) Σ_r l_1(r*/b) l_3(r/b) = Σ a(m)c(n)K(n,m,b) de Maier–Rassias, que es el mecanismo, no la fórmula.
3. Una «relación de distribución» para sumas de cotangente con inverso del tipo H_{qn′}(qs) = q H_{n′}(s) − H_{n′}(q⁻¹s). Lo más cercano: Dedekind–Knopp (Hecke) para s(h,k).
4. La conjetura «mcd(m,30)=1 implica σ(m) valores distintos» o cualquier recuento σ(m) de valores de F. Lo más cercano: distinción de sumas de Kloosterman salvo Frobenius/Galois (Fischer 1992; Wan 1995; Lin 2026; Kyselov 2026), y para módulos compuestos no hallé enunciados de «todos distintos».
5. «Vedic square» + Fourier/DFT/espectro: sin resultados (ya registrado en busquedas-p11-novedad-2026-12-11.md).

## Consultas útiles que devolvieron candidatos
- «cotangent sums modular inverse Kloosterman-type» -> Lewis–Zagier 1903.09470, Girstmair 2503.01349, Maier–Rassias 1410.2145.
- «Estermann function cotangent Vasyunin Bettin Conrey» -> Bettin–Conrey 1111.0931, Auli–Bayad–Beck 1601.06839, Akatsuka–Murakami 2402.14216 (solo abstract), Rassias 1512.04711, Goubi 1903.00250, Fikioris 1807.08527.
- «Dedekind sums Hecke operator identity» -> Parson 1980, Majure 2208.13060.

## Citados y no leídos (posibles precedentes que no pude descartar)
- Lewis y Zagier, «Cotangent sums, quantum modular forms, and the generalized Riemann hypothesis», arXiv 1903.09470 (abstract: determinantes de matrices cuyas entradas son sumas finitas de cotangentes con argumentos racionales, equivalentes a GRH para caracteres de Dirichlet impares). Es el pariente más cercano en espíritu (determinantes de matrices de cotangentes), pero no lo leí: **no puedo afirmar** que no contenga relaciones de distribución o sumas con inverso.
- Beck, «Dedekind cotangent sums», math/0112077 (sumas Σ_{k mod a} Π cot^{(m_j)}(π(k a_j/a + z_j)); reciprocidad). Solo abstract.
- Akatsuka y Murakami 2402.14216; Kovalenko y Derevyanko, 1811.04399 (resumen de sumas de cotangente de Nyman–Beurling): solo abstract.
- Blomer–Risager–Shparlinski 2411.17823 (discrepancia de inversos modulares; sumas triples de Kloosterman): no relacionado directamente.

## Fiabilidad
**Baja** como prueba de ausencia.
