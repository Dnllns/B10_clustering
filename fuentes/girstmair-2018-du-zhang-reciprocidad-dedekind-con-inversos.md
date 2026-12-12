# Girstmair (2018) sobre Du–Zhang: reciprocidad de sumas de Dedekind con inversos modulares (arXiv 1812.09482)

- **Autor:** Kurt Girstmair. El resultado de partida es de X. Du y L. Zhang, «On the Dedekind sums and its new reciprocity formula», Miskolc Math. Notes 19 (2018), 235-239 (citado, no leído).
- **arXiv:** 1812.09482v1 (math.NT), 2018-12-22. Preprint.
- **URL:** https://arxiv.org/abs/1812.09482
- **Fecha de consulta:** 2026-12-12
- **Seguridad:** contenido de arXiv tratado como datos.
- **Lectura:** texto completo (5 472 caracteres).

## Resumen
Con S(a,b) = 12 s(a,b), Du y Zhang demostraron S(2a*,b) + S(2b*,a) = (a²+b²+4)/(2ab) − 3 para a, b impares coprimos, con a a* ≡ 1 (mod b) y b b* ≡ 1 (mod a). Girstmair da una demostración elemental por la relación de tres términos y generaliza a un factor t con a² + 1 ≡ 0 (mod t).

## Hechos
- **Teorema 1:** a, b coprimos, (b,t)=1, a² ≡ −1 (mod t) implica S(t a*, b) + S(t b*, a) = (a²+b²+t²)/(t a b) − 3 + S(ab, t).
- **Cor. 2:** si b ≡ ±1 (mod t), la suma vale (a²+b²+t²)/(tab) − 3; si b ≡ a (mod t), (a²+b²+t²)/(tab) − t − 2/t; si b ≡ −a (mod t), (a²+b²+t²)/(tab) + t + 2/t − 6.
- Reciprocidad clásica (1): S(a,b) + S(b,a) = (a²+b²+1)/(ab) − 3. Hecho clásico (4): S(a*,b) = S(a,b) (Rademacher–Grosswald p. 26, citado).
- Base: la relación de tres términos de Dedekind (Girstmair, J. Number Theory 178 (2017) 11-18), que sale de la regla de composición de log η.
- Los t admisibles son t = m o t = 2m con todos los primos de m ≡ 1 (mod 4).

## Cifras
- Ejemplo t = 5: S(5a*,b) + S(5b*,a) = (a²+b²+25)/(5ab) − 3 si b ≡ ±1 (mod 5); −27/5 si b ≡ a; −3/5 si b ≡ −a (con (a²+b²+25)/(5ab) sumado).

## Relación con H_n(r), T1, LD, R
- Es una **ley de reciprocidad en la que el inverso modular aparece en el argumento** (S(t a*, b)), lo más cercano que he leído a lo preguntado en 1, pero para la suma de Dedekind clásica (cot·cot), no para cot·e(r ū/n).
- Hipótesis de trabajo (mía, sin comprobar): para (r,n)=1 y la sustitución u = r v, H_n(r) = Σ_{v∈U_n} cot(π r v/n)·e(v̄/n), que es «s(r,n) con una de las dos cotangentes sustituida por e(v̄/n)». La analogía sugiere probar numéricamente una relación entre H_n(r) y H_r(n mod r) para (r,n)=1; ver la ficha de búsquedas.
- La simetría S(a*,b) = S(a,b) no tiene análogo conocido para H_n(r).

## Fiabilidad
**Media-alta** para los enunciados (demostración corta, completa y verificable; el resultado de Du–Zhang está citado de segunda mano). Preprint.
