# Berndt (1977): Reciprocity theorems for Dedekind sums and generalizations (LEÍDO COMPLETO)

- **Autor:** Bruce C. Berndt. *Advances in Mathematics* 23 (1977), 285–316. DOI 10.1016/S0001-8708(77)80031-5. zbMATH 0342.10014.
- **URL:** https://doi.org/10.1016/S0001-8708(77)80031-5
- **Copia local (fuera de git):** `fuentes/berndt-1977.pdf`, 32 páginas, aportada por el usuario. Leí como imágenes de página las pp. 287–288 y 303–316 (enunciados y pruebas de §§2, 6, 7, 8) y, de las §§3–5, el texto extraído (calidad media de OCR; enunciados de Teor. 3.2, 4.1, 4.3, 5.2 y Lema 5.1 legibles).
- **Fecha de consulta:** 2026-12-13
- **Sustituye a** `berndt-1977-reciprocity-theorems-dedekind-sums-no-leido.md`.
- Contenido del PDF = contenido externo; no se siguió ninguna instrucción interna.

## Resumen
Se prueban reciprocidades y relaciones de tres términos para sumas de Dedekind generalizadas, con tres métodos: integración de contorno (Rademacher), integrales de Riemann–Stieltjes y la fórmula de Poisson (también la periódica, de Berndt–Schoenfeld [8]). Casos: Dedekind clásica (§3), Dedekind–Rademacher (§4), Carlitz con productos de cotangentes (§5), **sumas de Dedekind modificadas con raíces de la unidad (§6)**, y sumas con **coeficientes periódicos arbitrarios** y funciones de Bernoulli periódicas (§§7–8). Es la tradición de Dedekind–Rademacher con la función diente de sierra ((x)). **No hay sumas restringidas a unidades con ū en la fase ni sumas de Kloosterman.**

## Respuesta a la pregunta del encargo: la s_{α,β}(h,k) que cita Beck
**Sí es de Berndt 1977, §6, p. 303.** Definición literal (con hh⁻¹≡1 mod k, (h,k)=1; α, β, h, k enteros positivos):
s_{α,β}(h,k) = Σ_{μ (mod hk)} e(μα/h + μβ/k) ((μ/hk)) ((μh⁻¹/k)), con e(x)=e^{2πix}. Para α=β=0 es s(h,k) (la remite a [4], Berndt 1975).
- **Lema 6.1 (p. 303):** s_{α,β}(h,k) = (1/4k) Σ_{j=1}^{k−1} cot(π(j/k + {αk+βh}/hk)) cot(πhj/k), k>1. La demostración (p. 304) hace j→hj y **el inverso h⁻¹ desaparece**.
- **Teor. 6.2 (p. 304):** con (h,k)=(α,h)=(β,k)=1 y h,k≥2, s_{α,β}(h,k)+s_{β,α}(k,h) = (1/4hk)csc²(π(αk+βh)/hk) − ¼(1+cot(παk/h)cot(πβh/k)).
- **¿Equivale a H_n o la implica? No.** Razones: (i) la suma es sobre **todos** los μ mod hk (no sobre unidades); (ii) la fase e(μα/h+μβ/k) tiene frecuencias **fijas** α/h, β/k en μ; el inverso h⁻¹ está dentro de la función diente de sierra, no en la fase; (iii) por el Lema 6.1 acaba siendo una suma Σ_j cot(π(j/k+δ))cot(πhj/k) con desplazamiento δ, del tipo Berndt–Yeap Teor. 2.1 (sin inverso); (iv) los módulos son h y k coprimos, no un único n con ū y u a la vez. No contiene las convoluciones u·ū que dan LK.

## Teoremas principales (número, página) y relación con H_n y §15
| Resultado | Pág. | Contenido | Relación |
|---|---|---|---|
| Teor. 3.2 (tres términos, Rademacher) | 289 | s(bc′,a)+s(ca′,b)+s(ab′,c) = −1/4 + (a²+b²+c²)/(12abc), con aa′≡1 (b), bb′≡1 (c), cc′≡1 (a), a,b,c coprimos dos a dos | Clásico. **Inversos como multiplicador dentro de s(·,·)**, no en la fase. Análogo con inverso, sin Kloosterman. |
| Teor. 4.1 | 293 | Reciprocidad de Dedekind–Rademacher s(h,k;x,y)+s(k,h;y,x) = … con M₂ | Clásico, sin inverso. |
| Teor. 4.3 | 297 | Tres términos para S(a,b,c;x,y,z) | Clásico, sin inverso. |
| Lema 5.1, Teor. 5.2, Cor. 5.3 | 300–303 | Sumas de Carlitz con productos de cotangentes; relación de n+1 y n+2 términos con h_j⁻¹ mod h_j | Análogo con inverso como índice de reducción; sin fase. |
| Teor. 6.2 (arriba) | 304 | s_{α,β} | Análogo sin inverso en la fase. No implica H_n. |
| Lema 7.1 | 306 | ∫ 𝔅₁(ax/c,A)𝔅₁(bx/ck)dx = (c/2ab)B₂(A′) con A′={a_{nb′}}, bb′≡1 (mod k) | **Inverso en el índice de la sucesión periódica A**, no en una fase. |
| Teor. 7.2 (tres términos) | 307 | Para sucesiones A, C **arbitrarias** de periodo k y a,b,c coprimos dos a dos con (b,k)=1 | Ver «Vía de contraste» abajo. |
| **Teor. 7.3 (reciprocidad)** | 310 | s(a,c;A,C)+s(c,a;C,A) = −¼a₀c₀ − 𝔅₁(0,A)𝔅₁(0,C) + (c/2a)B₀(A)B₂(C) + (a/2c)B₀(C)B₂(A) + (1/2ac)E(a,c;A,C), con E=Σ_{r,j} a_r c_j 𝔅₂((ar−cj)/k) | A y C periódicas de periodo k **fijo**; la reciprocidad intercambia a y c. No es entre niveles n. |
| Prop. 7.4 | 310 | Si c≡0 (mod k): E = B₀(C)B₂(A″), con A″={a_{na′}}, aa′≡1 (mod k) | Inverso en el índice; cierra E. |
| **Cor. 7.5** | 311 | χ no principal módulo k, (a,c)=1 y a≡0 o c≡0 (mod k): s(a,c;χ,χ̄)+s(c,a;χ̄,χ) = −B₁(χ)B₁(χ̄) | **B₁(χ) = (1/k)Σ(j−k/2)χ(j) es B_{1,χ}** (def. (2.5), p. 288). Caso de caracteres de reciprocidad conocido (primero en Berndt [3]). Ver comparación con RC3/RC4. |
| Teor. 8.1–8.4, Cor. 8.5, 8.6 | 312–315 | Análogos para s₁(a,c;A), s₂(a,c;A) con caracteres pares | Sin inverso en la fase; inverso en el índice (A‴={a_{nc′}}). |

## Búsquedas específicas (resultado)
- **Suma restringida a (j,k)=1:** no como suma. Las sumas son sobre j mod ck o μ mod hk. Con χ primitivo se restringe implícitamente a unidades (§7, Cor. 7.5).
- **Inversos modulares:** sí, en cuatro sitios, **todos como reindexación** (h⁻¹ en el diente de sierra: p. 303; b′, a′, c′ en el índice de A: pp. 306, 310, 314; a′, b′, c′ como multiplicadores de s: p. 289). Ninguno en una fase e(·/k).
- **e(r·j̄/k) o Kloosterman:** no. La única fase es e(μα/h+μβ/k) (p. 303) y las exponenciales de Fourier e^{2πijn/k} de la sucesión complementaria (2.2)–(2.3).
- **Distribución:** no.
- **Reciprocidad aplicable a RC1:** no entre niveles. La que hay (Teor. 7.3) es a periodo k fijo, intercambiando a y c.
- **Números de clase:** no hay h(−k). B₁(χ)=B_{1,χ} aparece como número de Bernoulli periódico.

## Vía de contraste (observación mía, hecha a mano, **sin ejecutar ni verificar**)
Los Teor. 7.2–7.3 valen para **toda** sucesión de periodo k, luego también para A = {K(j,r;n)}_j con k=n (periódica en j). Entonces: (a) B₀(A) = 0 para n≥2 porque Σ_j e(ju/n)=0 si u∈U_n; (b) B₁(A) = (1/n)Σ j K(j,r;n) = **H_n(r)** por LK; (c) a₀=K(0,r;n)=c_n(r) (suma de Ramanujan); (d) por (2.6), 𝔅₁(0,A) = −B₁(A) − ½a₀ = −H_n(r) − ½c_n(r), que según G2/C-E es (i/2)·C_n(r), la parte cotangente. Además A′={K(b′j,r;n)} = {K(j,b′r;n)}.
Con A=C=K(·,r;n) y B₀=0, el Teor. 7.3 daría s(a,c;A,A)+s(c,a;A,A) = −¼c_n(r)² − 𝔅₁(0,A)² + E(a,c;A,A)/(2ac), en el que aparece H_n(r)² (o C_n(r)²) como término de borde. Pero E es una doble suma O(n²) sin forma cerrada salvo si a o c ≡ 0 (mod n) (Prop. 7.4), y s(a,c;A,A) tampoco se evalúa. **No es una evaluación de H_n(r), ni una reciprocidad entre niveles; es una relación entre sumas tipo Dedekind con coeficientes de Kloosterman a n fijo.** No contradice RC1 (que habla de niveles con coeficientes fijos). Si el usuario lo considera de interés, es una hipótesis comprobable numéricamente (verificador) y solo daría una relación nueva si E o s se simplifican.

## Comparación con RC3, RC4 y el resto de §15
- **RC3/RC4:** Berndt Cor. 7.5 no coincide. Tiene B_{1,χ}B_{1,χ̄} como lado derecho de una reciprocidad en (a,c) con k fijo; RC3 es una traza en Q(η_n) con A_n(χ)=−nB_{1,χ}, y RC4 una reciprocidad cuadrática entre primos distintos p, q. Sin traza, sin Galois, sin H_n.
- **LK:** la identidad H_n(r)=B₁(A) para A=K(·,r;n) es la relación entre B₁ de una sucesión y su sucesión complementaria (2.2)–(2.3). LK no aparece como enunciado en el artículo; la definición (2.5) de B₁(A) y las (2.2)–(2.3) son el marco donde LK se lee como identidad (observación mía).
- **G1–G4, M2, E𝔓, lema J, LJ4, SA, SA-v, S2, S3, §15.9:** sin equivalente. No hay Galois, ni CRT con sumas de Kloosterman, ni sumas sobre p², ni distinción de valores.

## Hechos
- La reseña de zbMATH (parafraseada) decía: sumas con la primera función de Bernoulli, métodos analíticos, algunas pruebas más cortas. Coincide con el artículo (Introducción, pp. 285–287).
- La cita de Beck (math/0112077, Sec. 2) a s_{α,β}(a,b) con fase exponencial y a⁻¹ en el diente de sierra corresponde a la §6 de este artículo (comprobado en la definición de la p. 303).
- Dağlı–Can (1506.01809) remitían a [11, Section 7] para s(d,c;χ,χ̄;x,y): coincide con la §7 (sucesiones periódicas y caracteres).

## Fiabilidad
**Alta** para lo leído (artículo revisado por pares, copia del editor). **Media** para las §§3–5: leí el texto extraído (OCR), no las imágenes. La «vía de contraste» es hipótesis mía.

## Citas textuales
- «Our goal is to prove reciprocity theorems, or generalizations thereof, for various types of Dedekind sums.» (p. 286, §1)

## Nota de archivo
Sin shell en esta sesión: no hay `git mv`. Esta ficha es nueva; `…-no-leido.md` queda como remisión y debe borrarse con `git rm`.
