# Göloğlu, McGuire, Moloney (2010): Some congruences of Kloosterman sums and their minimal polynomials (arXiv 1012.0964)

- **Autores:** Faruk Göloğlu, Gary McGuire, Richard Moloney.
- **URL:** https://arxiv.org/abs/1012.0964 (v1, 2010-12-05, math.NT). Copia en fuentes/arxiv/.
- **Fecha de consulta:** 2026-12-11
- **Estado de lectura:** leídos ~7 000 de 20 595 caracteres (introducción, Teoremas 1-2, preliminares sobre Stickelberger).
- **Seguridad:** contenido de arXiv tratado como datos.

## Resumen
Con Stickelberger y Gross-Koblitz, estudian el polinomio mínimo de K_q(a) = Σ ζ^{Tr(x^{-1}+ax)} sobre Q y caracterizan las sumas ternarias módulo 27. Sirve como referencia de cómo se usan en la práctica Stickelberger y la valoración π-ádica sobre estas sumas.

## Hechos (leído)
- La acción de Galois es σ_i: K_q(a) -> K_q(i^2 a); el polinomio característico c_a(x) = Π_{i=1}^{(p−1)/2}(x − K_q(i^2 a)) tiene grado (p−1)/2 y c_a = m_a^{e_a} con e_a dividiendo (p−1)/2.
- Wan demostró e_a = 1 si Tr(a) != 0 (citado). Moisio probó que todos los coeficientes de m_a salvo el líder son divisibles por p (citado).
- Teorema 1: Π_{i=1}^{(p−1)/2} K_q(i^2 a) ≡ p·(Tr(a)/p) (mod p^2), con (·/p) el símbolo de Legendre.
- Teorema 7 (Wan, forma mejorada de Stickelberger, consecuencia de Gross-Koblitz): g(j) ≡ π^{wt_p(j)}/(j_0!...j_{n−1}!) con π^{p−1} = −p, π ≡ ζ−1 mod π^2.
- Para p = 3: K_{3^n}(a) ≡ 0, 3, 6 (mod 9) según Tr(a) = 0, 1, 2.

## Cifras
- Congruencia módulo p^2 del producto anterior; módulos 9 y 27 para p = 3.

## Relevancia para C2′ (inferencia mía)
- Confirma que la técnica «Stickelberger + valoración π-ádica» (la de C2′) es estándar y la que se usa para estas sumas; no contiene nuestro F(t).
- Fija la normalización (π^{p−1} = −p, residuo 1/(j_0!...)) que habría que reproducir al comprobar 2F(t) − p ≡ −(p/6)·t·π² (mod 𝔮^{p+2}). Nuestra π = ζ−1 difiere de la π de Wan solo por un factor 1 mod π.
- Una excepción tipo «p pequeño» aparece de forma natural: para p = 3 la fórmula degenera (módulos 9, 27), análoga a nuestra excepción p = 5 (si se confirma la causa). Es analogía, no resultado.

## Fiabilidad
**Media-alta** (preprint con resultados luego publicados según mi conocimiento, no comprobado; enunciados leídos).
