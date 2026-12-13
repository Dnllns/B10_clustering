# Beck y Robins (2007): Computing the Continuous Discretely, cap. 8 (Dedekind Sums) — PDF local `fuentes/beckrobins2.pdf`

- **Autores:** Matthias Beck y Sinai Robins. Undergraduate Texts in Mathematics, Springer, 2007 (ISBN 978-0-387-29139-0; copyright 2007, prefacio de mayo de 2007).
- **Archivo:** `/home/dnllns/proyectos/B10_clustering/fuentes/beckrobins2.pdf` (libro completo, unas 240 páginas de PDF; **PDF = página del libro + 14** en el cap. 8). Entregado por el usuario.
- **Fecha de consulta:** 2026-12-13
- **Qué es:** el libro de texto, **no** el artículo de Berndt de 1977 ni lo contiene. Solo cita a Berndt: ref. [34] (p. 219), dentro de la lista de generalizaciones de la suma de Dedekind (Nota 4, p. 151).
- **Leído:** portada, prefacio, índice, cap. 8 completo (pp. 139–153), y la lista de referencias [31]–[73]. No leído: cap. 7 (Fourier finito, solo se usa su ec. (1.8) citada en el cap. 8) ni el resto.

## Resumen
El cap. 8 define la suma de Fourier–Dedekind s_n(a_1..a_d; b) = (1/b) Σ_{k=1}^{b−1} ξ_b^{kn}/((1−ξ_b^{k a_1})…(1−ξ_b^{k a_d})) (ξ_b = e^{2πi/b}), prueba las leyes de reciprocidad de Zagier (n = 0) y de Rademacher (n general) por la vía de Ehrhart–Macdonald, y deduce la reciprocidad de Dedekind clásica y la de Dedekind–Rademacher con a⁻¹ **dentro del diente de sierra**. Aplica todo al tetraedro de Mordell–Pommersheim. Es un texto didáctico: todo lo que da es clásico (Rademacher, Gessel, Zagier).

## Hechos (enunciados literales relevantes; página del libro, PDF = +14)
- **Def. (p. 139, ref. a (1.13)):** s_n(a_1,…,a_d; b) = (1/b) Σ_{k=1}^{b−1} ξ_b^{kn} / ((1−ξ_b^{k a_1})(1−ξ_b^{k a_2})⋯(1−ξ_b^{k a_d})). La suma corre sobre **todo** k = 1..b−1 (no sobre unidades); la fase es ξ^{kn} (lineal en k); los a_i entran como **multiplicadores** de k. **No hay inverso modular de la variable de suma.**
- **Ej. 8.1 (p. 140), ec. (8.1):** s_0(a,1;b) = −(1/4b) Σ_k cot(πka/b)·cot(πk/b) + (b−1)/(4b) = −s(a,b) + (b−1)/(4b). Dominio: a, b enteros positivos coprimos.
- **Ej. 8.2 (p. 140), ec. (8.2):** s_0(a_1,a_2;b) = −s(a_1 a_2⁻¹, b) + (b−1)/(4b), con a_2⁻¹a_2 ≡ 1 mod b; a_1, a_2 coprimos con b. (Aquí el inverso aparece como **cambio de multiplicador** en s(·,b), no en una fase.)
- **Teorema 8.4 (Zagier, p. 142):** para enteros positivos a_1..a_d coprimos dos a dos, s_0(a_2,…,a_d;a_1) + s_0(a_1,a_3,…,a_d;a_2) + … + s_0(a_1,…,a_{d−1};a_d) = 1 − poly_{a_1..a_d}(0).
- **Corolario 8.5 (Dedekind, p. 143):** a, b enteros positivos coprimos: s(a,b) + s(b,a) = (1/12)(a/b + b/a + 1/(ab)) − 1/4. Ec. (8.5): s(a,b) = s(a mod b, b).
- **Corolario 8.7 (p. 144):** a, b, c positivos coprimos dos a dos: s_0(a,b;c) + s_0(c,a;b) + s_0(b,c;a) = 1 − (1/12)(3/a + 3/b + 3/c + a/(bc) + b/(ca) + c/(ab)).
- **Teorema 8.8 (Rademacher, pp. 144–145):** a_1..a_d coprimos dos a dos, n = 1,…,(a_1+…+a_d − 1): s_n(a_2,…,a_d;a_1) + s_n(a_1,a_3,…,a_d;a_2) + … + s_n(a_1,…,a_{d−1};a_d) = −poly_{a_1..a_d}(−n).
- **Def. Dedekind–Rademacher (p. 145):** r_n(a,b) := Σ_{k=0}^{b−1} (( (ka+n)/b )) (( k/b )) (con ((x)) el diente de sierra).
- **Corolario 8.9 (p. 145–146):** a, b positivos coprimos, n = 1,…,a+b:
  r_n(a,b) + r_n(b,a) = n²/(2ab) − (n/2)(1/(ab)+1/a+1/b) + (1/12)(a/b + b/a + 1/(ab)) + (1/2)( (( a⁻¹n/b )) + (( b⁻¹n/a )) + (( n/a )) + (( n/b )) ) + (1/4)(1 + χ_a(n) + χ_b(n)), con a⁻¹a ≡ 1 mod b, b⁻¹b ≡ 1 mod a, χ_a(n) = 1 si a | n y 0 si no.
- **Lema 8.10 (p. 146):** a, b coprimos, n ∈ Z: r_n(a,b) = −s_n(a,1;b) + (1/2)((n/b)) + (1/2)(( n a⁻¹/b )) − 1/(4b) + (1/4)χ_b(n). Su prueba usa la serie finita de Fourier del diente de sierra (ec. (1.8)) y el **teorema de convolución** (Teorema 7.10) con f(n) = (1/b)Σ ξ^{kn}/(1−ξ^k) y g(n) = (1/b)Σ ξ^{kn}/(1−ξ^{ka}); el a⁻¹ nace de reindexar k→a⁻¹k, es decir, de usar a⁻¹ como multiplicador de la frecuencia, no como inverso de la variable de suma.
- **Teorema 8.11 (Mordell–Pommersheim, p. 149):** P tetraedro (8.6) con a, b, c coprimos dos a dos: L_P(t) = (abc/6)t³ + ((ab+ac+bc+1)/4)t² + (3/4 + (a+b+c)/4 + (1/12)(bc/a+ca/b+ab/c+1/(abc)) − s(bc,a) − s(ca,b) − s(ab,c)) t + 1.
- **Nota 3 (p. 151):** Teoremas 8.4 y 8.8 se prueban en [25] (Beck–Diaz–Robins); 8.4 equivale a la reciprocidad de Zagier para sumas de Dedekind de dimensión superior [190]; Cor. 8.7 es de Rademacher [149]; Teorema 8.8 generaliza Rademacher [150] y Gessel [87].
- **Nota 4 (p. 151):** lista de generalizaciones de la suma de Dedekind: [5, 6, 21, 34, 35, 36, 56, 77, 78, 87, 92, 93, 113, 129, 130, 131, 150, 179, 190]. [34] = Berndt, Adv. Math. 23 (1977); [35] = Berndt–Dieter (1982); [36] = Berndt–Yeap, Adv. Appl. Math. 29 (2002), 358–385 (ver abajo).
- **Problemas abiertos (p. 153):** 8.14 «Find new relations between various Dedekind sums»; 8.16 caracterizar {a : s(a,b) = k}.

## Cifras
- Ejemplo 8.6 (p. 144): s(100,147) = 577/882 calculada en 9 pasos por reciprocidad frente a 147 por la definición. Es el único dato numérico.

## Opiniones o interpretaciones de los autores
- La reciprocidad de Dedekind «allows us to compute s(a,b) as quickly as the gcd algorithm» (cap. 8, p. 143); es el argumento de utilidad (log b pasos frente a b).

## Comparación con P19 (ver detalle en la ficha de búsquedas)
- **Ninguna fórmula del cap. 8 tiene el inverso modular en la fase ni en la variable de suma sobre unidades.** El a⁻¹ de Cor. 8.9 y Lema 8.10 está (i) dentro del diente de sierra, (ii) como multiplicador del argumento, (iii) con suma sobre todo k mod b. H_n(r) = Σ_{u∈U_n} η^{r ū}/(η^u −1) no es un caso particular: no hay reciprocidad ni distribución para él.
- Lo más cercano: la ec. (1.8)/(8.1), identidad Fourier diente de sierra ↔ cot (que ya estaba en Beck math/0112077), y el Ej. 8.1 (cot·cot con multiplicador a).
- Ninguno de LK, G1–G4, RC1, RC3, RC4, M2, E𝔓, lema J, SA, SA-v aparece en el cap. 8.

## Fiabilidad
**Alta** para lo que enuncia (libro de texto de Springer, con revisión editorial y fe de erratas pública; lectura directa de las páginas). Alcance: capítulo 8 y referencias parciales; no sustituye al artículo de Berndt.

## Citas textuales
- «Dedekind's reciprocity law allows us to compute the Dedekind sum s(a,b) as quickly as the gcd algorithm for a and b.» (cap. 8, p. 143)
- «Theorem 8.8 generalizes reciprocity laws by Rademacher [150] (essentially Corollary 8.9) and Ira Gessel [87].» (Nota 3, p. 151)
