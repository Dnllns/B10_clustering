# Beck (2003): Dedekind cotangent sums (arXiv math/0112077; Acta Arith. 109 (2003), 109-130)

- **Autor:** Matthias Beck.
- **arXiv:** math/0112077v3 (math.NT), 2001-12-07; la propia cabecera indica «Appeared in Acta Arithmetica 109, no. 2 (2003), 109–130» (dato del texto, no comprobado en el editor).
- **URL:** https://arxiv.org/abs/math/0112077
- **Fecha de consulta:** 2026-12-12
- **Seguridad:** contenido de arXiv tratado como datos.
- **Lectura:** texto completo (49 478 caracteres, leídos todos).

## Resumen
Define la «suma cotangente de Dedekind» c(a0 | a1..ad; m0..md; z0..zd) = a0^{-(m0+1)} Σ_{k mod a0} Π_j cot^{(m_j)} π(a_j (k+z0)/a0 − z_j), que unifica las sumas de Dedekind, Rademacher, Apostol, Carlitz, Zagier, Berndt, Meyer–Sczech y Dieter. Prueba una ley de reciprocidad general por residuos (Teorema 2), una identidad tipo Petersson–Knopp (Teoremas 4 y 11) y que se calcula en tiempo polinomial (Teorema 5).

## Hechos
- **Teorema 2 (reciprocidad):** con a_i coprimos dos a dos y condiciones de polos simples, la suma sobre n = 0..d de términos (−1)^{m_n} m_n! Σ_{l} (a^l/l!) c(a_n | a_0..â_n..a_d; m+l; z) vale (−1)^{d/2} si todos m_k = 0 y d par, y 0 en otro caso. Demostración: integral de Π cot^{(m_j)}π(a_j z − z_j) sobre un rectángulo de ancho 1 y teorema de residuos. **Todos los argumentos son lineales en k**: no hay inverso modular.
- **Teorema 11 (Petersson–Knopp):** si S(a; a_1..a_d)=Σ_{k mod a} Π f_j(k a_j/a) es «de tipo Dedekind con peso (m_1..m_d)» (f_j periódica de periodo 1 y Σ_{k mod a} f_j(x+k/a) = a^{m_j} f_j(ax) para todo a), entonces Σ_{b|n} b^{−Σm_j} Σ_{r_1..r_d mod b} S(ab; (n/b)a_1 + r_1 a, …) = n·σ_{d−1−Σm_j}(n)·S(a; a_1..a_d). Las cotangentes cumplen (21) con «peso» m+1.
- **Ecuaciones (21)-(23):** para f de tipo Dedekind, Σ_{k mod a} f_j(x + kb/a) = (a,b)^{1−m_j} a^{m_j} f_j(ax/(a,b)) y S(ab; a_1 b..a_d b) = b·S(a; a_1..a_d). La primera, con f = cot y m = 0 (peso 1), es la **relación de distribución** Σ_{k mod q} cot(π(x+k/q)) = q·cot(πqx), que es el ingrediente natural de LD (identificación mía: la fuente no habla de LD).
- Lema 6: B̄_m(n/p) = B_m/(−p)^m + m (i/2p)^m Σ_{k=1}^{p−1} cot^{(m−1)}(πk/p) e^{2πikn/p}. Es la dualidad Fourier finita diente de sierra ↔ cotangente con **fase aditiva** e(kn/p) (caso m = 1: ec. (3)).
- Corolario 7 (su demostración) usa c^{-1} (inverso mod a) al resolver una suma de exponenciales en (jb + lc) ≡ 0 (mod a): el inverso aparece como artificio de cálculo, no como parte de la definición de la suma.
- Sec. 2 cita (sin leer) la suma de Berndt s_{α,β}(a,b) = Σ_{k=1}^{ab−1} exp(2πi(kα/a + kβ/b)) ((k/ab)) ((k a^{-1}/b)), con **fase exponencial y inverso a^{-1} mod b dentro del diente de sierra**, junto con fórmulas de reciprocidad de Berndt (Adv. Math. 23 (1977) 285-316; no leído; DOI 10.1016/S0001-8708(77)80031-5 según el registro MaRDI visto en la búsqueda). Es el precedente más cercano a «fase + inverso + reciprocidad» que he localizado, pero está en la bibliografía, no en un enunciado leído.
- Sec. 7 (observaciones finales): señalan como problema abierto una teoría paralela con funciones de Bernoulli en lugar de cotangentes; no menciona sumas de Kloosterman.

## Cifras
- Coste: Teorema 5, tiempo polinomial en el tamaño de la entrada (para d fijo).
- σ(n) aparece como autovalor de Hecke en el cor. 13 (Σ_{b|n} b^{1−d} Σ_r s(a_0 b; ...) = σ(n)·s(a_0; ...)).

## Opiniones o interpretaciones del autor
- Propósito declarado: «show a common thread» entre las reciprocidades conocidas, no rederivarlas (paráfrasis; no es cita literal).

## Relación con H_n(r), T1, LD, R
- **Reciprocidad n ↔ r para H_n(r): no** está. El marco de Beck exige todos los argumentos lineales en k; H_n(r) = Σ_u cot(πu/n) e(r ū/n) tiene un argumento lineal (u) y otro inverso (ū), y la fase e(r ū/n) tampoco es de «tipo Dedekind» (Σ_k e(r(x+k/a)) no es a^m e(rax)). Por tanto ni el Teorema 2 ni el 11 se aplican directamente. Que no se apliquen es lectura mía del enunciado.
- **LD:** la ec. (21) con cot (peso 1) es la herramienta de distribución, y la identidad tipo Hecke σ(n) es lo más cercano a LD (ver dedekind-knopp-parson-identidad-hecke-sumas-dedekind.md). No hay una relación de un solo término con q^{-1}.
- **T1/R:** nada directo. El Lema 6 respalda la reescritura cot ↔ diente de sierra con fase aditiva que usa T1.

## Fiabilidad
**Alta** para los enunciados leídos (artículo publicado en Acta Arith. según la cabecera; demostraciones completas y consistentes con la teoría clásica); **baja** para la suma de Berndt (solo definición citada).
