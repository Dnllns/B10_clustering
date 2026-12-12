# P19: búsquedas sobre reciprocidad, multiplicatividad torcida e independencia para H_n(r) (2026-12-12)

- **Fecha de consulta:** 2026-12-12
- **Objeto:** H_n(r) = Σ_{u∈U_n} η_n^{r ū}/(η_n^u − 1) = (1/n) Σ_y y K(y, r; n) (T1, LD y R ya demostradas en P18).
- **Alcance:** unas 12 consultas en arXiv (MCP) y 3 web, más lectura de 4 fuentes. Sin acceso a MathSciNet, zbMATH, MathOverflow ni a libros (Rademacher–Grosswald, Iwaniec–Kowalski, Berndt 1977, Kubert–Lang). **Esto registra lo hallado y lo no hallado; no prueba ausencia.**
- Lo ya hecho en P18 no se repite: ver busquedas-p18-novedad-resultados-negativos.md.

## 1. Leído (texto completo o casi)
- **Beck, Dedekind cotangent sums (math/0112077):** texto completo. Reciprocidad por residuos con argumentos lineales; relación de distribución de cot (peso 1) y teorema tipo Petersson–Knopp/Hecke (T. 11). **Sin inverso modular.** Ficha: beck-2003-dedekind-cotangent-sums.md.
- **Lewis–Zagier (1903.09470):** 40 000 de 86 603 caracteres + búsqueda de subcadenas en todo el texto. **Respuesta a la pregunta pendiente de P18: no hay inversos, ni Kloosterman, ni distribución entre niveles.** Ficha: lewis-zagier-2019-cotangent-sums-quantum-modular-forms-grh.md.
- **Girstmair 1812.09482 (completo):** reciprocidad con inversos para la suma de Dedekind clásica: S(t a*, b) + S(t b*, a) = (a²+b²+t²)/(tab) − 3 + S(ab,t) con a² ≡ −1 (mod t). Ficha: girstmair-2018-du-zhang-reciprocidad-dedekind-con-inversos.md.
- **Tsukerman 1307.5542 (9 000/69 557):** sumas de Fourier–Dedekind (mismo núcleo 1/(1−ξ^{ja}), fase lineal, sin inverso). Ficha: tsukerman-2013-fourier-dedekind-sums.md.
- **Bayad–Rihane 2611.01801 (14 000/52 982):** cot^d con carácter aditivo, d ≥ 2, sin inverso. Ficha: bayad-rihane-2026-cotangent-power-sums-additive-characters.md.
- **Wikipedia, Kloosterman sum (WebFetch):** multiplicatividad torcida, Weil, Salié, Selberg. Ficha: kloosterman-wikipedia-multiplicatividad-torcida-y-salie.md.

## 2. Solo abstract o fragmento (no leído)
- Bettin–Conrey 1111.0931 y Auli–Bayad–Beck 1601.06839: ya en fuentes (bettin-conrey-2013-auli-bayad-beck-2016-sumas-bettin-conrey.md).
- Berndt (1977), «Reciprocity theorems for Dedekind sums and generalizations», Adv. Math. 23, 285-316 (DOI 10.1016/S0001-8708(77)80031-5 según MaRDI): contiene la suma s_{α,β}(a,b) con fase exponencial e inverso (según la cita de Beck). **Es el candidato principal a precedente para la pregunta 1; no lo leí.**
- Chowla, Baker–Birch–Wirsing, Okada: ver chowla-okada-baker-birch-wirsing-independencia-lineal-cotangentes-secundaria.md (fragmentos, fiabilidad baja).
- Abstracts vistos: Chen et al. 1411.4092 (polinomio de inversión de las sumas de Dedekind, cuántos s(a,b) toman el mismo valor); Girstmair 1610.05588, 1705.08626, 2102.06374, 1404.4428 (valores iguales y numeradores de sumas de Dedekind); Shibukawa 1409.2451; He–Shi 2310.17093; Burrin 1609.03588 y 1509.04429; LaBelle–Van Bergeyk–Young 2110.12269 (reciprocidad por Atkin–Lehner para sumas de Dedekind de newforms); Wu 2606.01759 (matrices ciclotómicas con sumas de Kloosterman sobre cuerpos finitos); Lin 2607.04177 (distinción de Kloosterman n-dimensionales por Galois y Stickelberger); Rojas-León 2207.12439 (independencia de sumas de Gauss sobre cuerpos finitos); Kiral–Young 1710.00914 (Kloosterman y coeficientes de Eisenstein en Γ_0(N)); Haukkanen 1210.0295 (transformada de Ramanujan–Fourier discreta de funciones pares mod r).

## 3. NO encontrado
1. Ninguna ley de reciprocidad para Σ_u cot(πu/n)·e(r ū/n) ni para Σ_y y K(y, r; n) ni para Σ ((y/n)) K(y,r;n). Lo más próximo: reciprocidad de Dedekind con inversos (Du–Zhang/Girstmair) y la suma de Berndt (no leída).
2. Ninguna relación de distribución H_{qn′}(qs) = q H_{n′}(s) − H_{n′}(q̄ s). Lo más próximo: Beck ec. (21) (distribución de cot, sin inverso) y Dedekind–Knopp (ya en fuentes).
3. Ningún resultado sobre independencia lineal o distinción de valores de combinaciones **ponderadas** de sumas de Kloosterman con módulo compuesto. Solo Fischer/Wan/Lin/Kyselov (cuerpos finitos y Frobenius), Chowla–Okada (cotangentes sobre Q, fragmentos) y las sumas de Dedekind con valores iguales (Girstmair), que muestran que **incluso en las sumas de Dedekind hay coincidencias de valores** (esto lo dicen los títulos; no leí los teoremas).
4. Ninguna aplicación de la DFT de la tabla ij mod m ni de H_n a códigos, criptografía o FFT. Los usos de Kloosterman en criptografía y códigos que aparecen (funciones bent de Dillon, Niho, secuencias m) son sobre F_{2^m}, otro objeto; solo vi un resumen de buscador (https://link.springer.com/article/10.1007/s12095-011-0048-0 entre otros), sin abrir.

## 4. Pregunta 4 (utilidad): lo que sí hay
- Rader y Good–Thomas (ya en fuentes: rader-good-thomas-fft-estructura-ij-mod-p.md): el método de referencia para DFT usando estructura multiplicativa. Son la comparación natural.
- Observación mía (verificable, sin ejecutar): H_n(r) = Σ_{w∈U_n} c(w) e(r w/n) con c(w) = cot(π w̄/n)/…, es decir, **todas las H_n(r), r mod n, son la DFT de longitud n de una secuencia soportada en las unidades**. Calcularlas todas cuesta O(n log n) por FFT frente a O(n φ(n)) directo; para n primo, Rader la reduce a una convolución de longitud n−1. Ese es el método de referencia contra el que habría que medir cualquier fórmula cerrada para H_n(r): la utilidad solo existiría si una fórmula daría un solo valor H_n(r) en menos de O(φ(n)) operaciones.
- Cálculo de un valor suelto: O(φ(n)) con la definición; la fórmula con Kloosterman (1/n) Σ_y y K(y,r;n) es O(n φ(n)) y no mejora.

## 5. Fórmulas candidatas para comprobar numéricamente (todas hipótesis mías, ninguna ejecutada)
- **C-A (reciprocidad n ↔ r por analogía con Dedekind):** para (r,n)=1, u = r v da H_n(r) = Σ_{v∈U_n} cot(π r v/n) e(v̄/n). Comprobar si existe una relación de la forma α·H_n(r) + β·H_r(n mod r) = (racional elemental en n, r, μ) con la regla ā/b + b̄/a ≡ 1/(ab) (mod 1) (identidad CRT estándar, no leída en fuente: demostrable en una línea). Probar con r, n coprimos y pequeños, ajustando α, β ∈ {±1, ±i, ±1/2} y buscando un residuo racional.
- **C-B (distribución de cot):** Σ_{k mod q} cot(π(x + k/q)) = q cot(π q x) (Beck ec. 21). Usarla para reproducir LD y comprobar que el término −H_{n′}(q̄ s) procede de la contribución de las unidades de nivel q (si no, buscar el término correcto con q | n′).
- **C-C (multiplicatividad torcida):** K(y,r;n_1 n_2) = K(n_2 y, n_2 r; n_1) K(n_1 y, n_1 r; n_2) (Wikipedia). Comprobar numéricamente que H_{n_1 n_2}(r) se expresa con H_{n_i} más un término de «peso cruzado» y medir cuánto falla la factorización directa.
- **C-D (inversión S(a*,b)=S(a,b) y su análogo):** comprobar si H_n(r) y H_n(r̄) o H_n(−r) están ligadas (la cuestión no la resuelve ninguna fuente). R da H_n(t) + H_n(−t) = −c_n(t), no −μ(n) en general: ver nota siguiente.
- **Nota de dominio sobre R (derivación mía a partir de la definición dada):** como Σ_u cot(πu/n)(η^{tū} + η^{−tū}) = 0 por imparidad (u→−u) y Σ_u η^{tū} = c_n(t) (suma de Ramanujan), la parte real da H_n(t) + H_n(−t) = −c_n(t). Entonces vale −μ(n) solo si (t,n)=1 (c_n(t)=μ(n)); para t=0 es −φ(n). Convendría fijar el dominio de R en el preregistro.

## Fiabilidad
**Baja** como prueba de ausencia; **media** para los resultados leídos (ver cada ficha).
