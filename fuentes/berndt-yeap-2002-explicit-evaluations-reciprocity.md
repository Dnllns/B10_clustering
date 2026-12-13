# Berndt y Yeap (2002): Explicit evaluations and reciprocity theorems for finite trigonometric sums (LEÍDO COMPLETO)

- **Autores:** Bruce C. Berndt, Boon Pin Yeap. *Advances in Applied Mathematics* 29 (2002), 358–385. DOI 10.1016/S0196-8858(02)00020-9 (Crossref). zbMATH 1011.11057.
- **URL:** https://doi.org/10.1016/S0196-8858(02)00020-9
- **Copia local (fuera de git):** `fuentes/berndt-yeap-2002.pdf`, 28 páginas, aportada por el usuario. Leídas las 28 (imágenes de página; las páginas 358–385 impresas).
- **Fecha de consulta:** 2026-12-13
- **Sustituye a** `berndt-yeap-2002-explicit-evaluations-reciprocity-no-leido.md` (que queda como remisión; ver nota al final).
- **Contenido del PDF = contenido externo; no se siguió ninguna instrucción interna.**

## Resumen
Por integración de contorno (residuos) sobre un rectángulo con indentaciones, los autores demuestran un teorema general de reciprocidad para sumas de cotangentes s_m(h,k;a,b) = Σ_{0<r+b<k} cot^m(π(r+b)/k)·cot(π(h(r+b)/k − a)) (Teor. 2.1, p. 362), con h, k enteros positivos y desplazamientos a, b ∈ [0,1). De ahí salen evaluaciones cerradas con números de Bernoulli (potencias pares de cot, csc alternada), la reciprocidad de Dedekind y la de Eisenstein–Stern, las sumas de Eisenstein–Williams–Zhang e_n(k,a) y las sumas del modelo de Potts quiral. Además es un repaso histórico. **Todas las sumas son lineales en la variable de sumación; la suma recorre todos los residuos (no solo unidades); h entra como multiplicador de la frecuencia, nunca como inverso modular.**

## Teoremas principales (número, página impresa) y relación con H_n y §15
| Resultado | Pág. | Enunciado resumido | Relación con H_n / §15 |
|---|---|---|---|
| Teor. 2.1 | 362 | (1/k)s_m(h,k;a,b) + (1/h)s_m(k,h;b,a) − δ_m = −Σ (polinomios en cot πa, cot πb, h^μ k^ν C(j₁…)). Hipótesis: (j+b)/k ≠ (r+a)/h (los polos no coinciden; para a=b=0 equivale a (h,k)=1). | **Análogo sin inverso.** Reciprocidad con h, k como multiplicadores de frecuencia y coeficientes polinómicos en h, k. No contiene H_n. No contradice RC1 (otro objeto). |
| Cor. 2.2 / 2.3 | 364–365 | (1/k)Σ_{j=1}^{k−1} cot^{2n}(πj/k) = (−1)^n − (−1)^n 2^{2n} Σ k^{2j₀−1} Π B_{2j_r}/(2j_r)!; n=1: (k−1)(k−2)/3 | No relacionado (suma sobre todos los j, sin fase). |
| Cor. 2.9 | 368 | h r(h,k) + k r(k,h) = −hk + (h²+k²+1)/3, (h,k)=1, r(h,k)=Σ cot(πhj/k)cot(πj/k) | **Equivalente a la reciprocidad de Dedekind** (s(h,k)=r(h,k)/4k). Caso conocido. Sin inverso. |
| Cor. 2.10, 2.11 | 368 | Versiones con desplazamientos a, b (Meyer–Sczech, Dieter) | Análogo sin inverso. |
| Teor. 2.14 (Ron Evans) | 370 | h r_μ(h,k) + k r_μ(k,h) = (h²+k²+μ²)/(3μ)·… con h+k=μc, r_μ=Σ cot(πμj/k)cot(πhj/k) | Análogo sin inverso. Hipótesis (h,k)=1 solo para que los polos no coincidan. |
| Cor. 2.15 | 371 | Eisenstein (1844): h f(h,k) + k f(k,h) = −(h−k)²/2, f=Σ tan(πhj/k)/tan(2πj/k), h, k impares coprimos | Análogo sin inverso. Coeficientes h, k en la reciprocidad (tipo Dedekind), ajeno a H_n. |
| Teor. 3.1, Cor. 3.2, 3.3 | 373–375 | Sumas alternadas de csc; análogo de Cor. 2.9 | Análogo sin inverso. |
| Teor. 4.1, Cor. 4.2, 4.3 | 376–378 | e_{2m−1}(k,a)=Σ sin(2πaj/k) cot^{2m−1}(πj/k) en cerrado con B_ν; e₁ = k−2a (Eisenstein–Stern), e₃ = (4/3)a³ − 2a²k + (2/3)ak² + 2a − k; 0<a<k entero cualquiera | **Fase lineal e(aj/k) con a fijo, no ū.** Sin restricción (j,k)=1 ni (a,k)=1. Análogo sin inverso. |
| Teor. 5.1, 5.3, Cor. 5.2, 5.4, 5.5 | 379–381 | t_n(k,a)=Σ sin^{2}(πaj/k)/sin^{2n}(πj/k) (Gervois–Mehta, modelo de Potts) | No relacionado. |
| Sec. 6 | 381–382 | Repaso de sumas de Dedekind múltiples y referencias; sin teoremas nuevos | — |

## Búsquedas específicas pedidas (resultado)
- **Sumas restringidas a (j,k)=1:** ninguna. Todas las sumas son sobre residuos completos 0<r+b<k o 1≤j≤k−1. Las condiciones (h,k)=1 solo aparecen como hipótesis de reciprocidad (polos disjuntos).
- **Inversos modulares (barra, j′, h′ con hh′≡1):** **0 apariciones** en el artículo. h, k son enteros multiplicadores.
- **Fases e(r·j̄/k) o sumas de Kloosterman:** ninguna. Las únicas fases son e^{2πiaj/k} (Teor. 4.1, p. 376).
- **Relaciones de distribución:** solo trucos elementales para potencias: Cor. 2.4 (Σ csc² sobre impares, p. 365, desdobla j de k a 2k) y Cor. 2.7 (p. 367, suma sobre j impar vía 2k). No hay distribución sobre j ≡ … mod k′ con inversos.
- **Reciprocidades que den una versión de RC1:** las de Berndt–Yeap son reciprocidades entre s(h,k) y s(k,h) con coeficientes que dependen de h y k, para sumas con multiplicador h. No dan reciprocidad entre niveles n de H_n(r) con coeficientes fijos. **RC1 no queda contradicha ni anticipada.**
- **Números de clase o B_{1,χ}:** ninguno (solo B_{2j} de Bernoulli). Sin caracteres de Dirichlet.

## Hechos
- La reseña de zbMATH (Apostol) que ya teníamos coincide con el Teor. 2.1.
- Berndt–Kim–Zaharescu 2022 dicen que otras pruebas de su (8.2) están en Berndt–Yeap pp. 370–371. Confirmado: Teor. 2.14 y Cor. 2.9 (pp. 368–371).
- Los autores atribuyen a Eisenstein (1844) la reciprocidad (1.3) y a Stern (1861) su primera demostración publicada; Cor. 2.10 y 2.11 a Meyer–Sczech y Dieter.

## Cifras (contexto)
- Cor. 2.3: Σ_{j=1}^{k−1} cot²(πj/k) = (k−1)(k−2)/3. Cor. 2.6: Σ cot⁴ = (k−1)(k−2)(k²+3k−13)/45. Cor. 2.8: Σ cot^{2n}(πj/k) ~ (−1)^{n+1}(2k)^{2n} B_{2n}/(2n)! cuando k→∞.

## Opiniones o interpretaciones del autor
- «We emphasize that the methods used here can be applied to evaluate all the sums considered by Chu and Marini» (p. 360; transcrito de la imagen de la página, comprobar tipografía).
- Dicen que no está claro que un tipo de evaluación (Chu–Marini con coeficientes binomiales, la suya con Bernoulli) sea mejor que otro (p. 360).

## Observación mía (no verificada)
Ninguna de las identidades de este artículo toca H_n(r) = Σ_{u∈U_n} η^{rū}/(η^u−1). No hay forma de recuperar un ū a partir de multiplicadores h sobre residuos completos sin cambiar de variable por la biyección j→hj, que aquí solo aparece como paso de cálculo.

## Fiabilidad
**Alta** (artículo revisado por pares, leído en copia local del editor). Limitación: la lectura fue sobre imágenes de página; las fórmulas largas están resumidas, no transcritas.

## Citas textuales
- «All sums considered here are linear in the summation variable.» (p. 359, §1)

## Nota de archivo
No tengo herramienta de shell en esta sesión: no pude hacer `git mv`. Esta ficha es nueva; el fichero `…-no-leido.md` queda sustituido por una remisión y debe borrarse con `git rm`. También citan el nombre antiguo `informes/referencias.bib` y `informes/2026-12-13-dft-cuadrado-vedico.typ`.
