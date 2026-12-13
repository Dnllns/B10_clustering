# Berndt y Zaharescu (2004): Finite trigonometric sums and class numbers (LEÍDO COMPLETO)

- **Autores:** Bruce C. Berndt, Alexandru Zaharescu. *Mathematische Annalen* 330 (2004), 551–575. DOI 10.1007/s00208-004-0559-5. zbMATH 1099.11039.
- **URL:** https://link.springer.com/article/10.1007/s00208-004-0559-5
- **Copia local (fuera de git):** `fuentes/berndt-zaharescu-2004.pdf`, 25 páginas, aportada por el usuario. Leídas las 25.
- **Fecha de consulta:** 2026-12-13
- **Sustituye a** `berndt-zaharescu-2004-finite-trigonometric-sums-class-numbers-no-leido.md`.
- Contenido del PDF = contenido externo; no se siguió ninguna instrucción interna.

## Resumen
Generalizan identidades de Ramanujan (k=7) a familias infinitas, por residuos más propiedades de la suma de Gauss G(z,χ)=Σχ(j)e^{2πijz/k}, con χ real, primitivo, impar, no principal, de módulo **impar k ≥ 7**. Las sumas son Σ_{0<n<k/2} χ(n)·(cociente de potencias de seno) y se evalúan con h(−k), el número de clases de Q(√−k), más una suma finita con coeficientes binomiales (C_{a,b}, E_{a,b}, D_{a,b}). **El carácter χ(n) multiplica en el mismo índice que la función trigonométrica; no hay inverso modular ni sumas de Kloosterman.** Retoman los resultados clásicos de Dirichlet, Lebesgue y Schemmel (§6) y una suma de Stoneham (§7).

## Teoremas principales (número, página impresa) y relación con H_n y §15
| Resultado | Pág. | Enunciado | Relación |
|---|---|---|---|
| Teor. 2.1 | 553 | S₁=Σ_{0<n<k/2} χ(n) sin^a(bπn/k)/sin^{a+1}(πn/k) = √k(b^a h(−k) − 2C_{a,b}); a impar, b par, ab−a−3<2k | Análogo con carácter, sin inverso. |
| Cor. 2.2 | 557 | Σ_{n=1}^{k−1} χ(n) cot(πn/k) cos^{a−1}(πn/k) = 2√k(h(−k) − 2^{1−a}C_{a,2}) | Ídem. |
| **Cor. 2.3 (2.26)** | 557 | **Σ_{n=1}^{k−1} χ(n) cot(πn/k) = 2√k h(−k)** (Dirichlet; ver también Lebesgue, Schemmel, Chowla, Whiteman) | **Es el caso particular conocido que nuestra prueba de RC3 (paso 5) usa**; ver análisis abajo. |
| Cor. 2.5, 2.6 | 558 | S₁(k,χ)=√k(4h(−k)−2); k=7: 2√7 (identidad (1.1) de Ramanujan) | No relacionado. |
| Teor. 3.1, Cor. 3.2, 3.3 | 559–561 | S₂=Σ χ(n) sin²(πn/k)/sin(4πn/k) = (3√k/4)(χ(2)−1)h(−k) | No relacionado. |
| Teor. 4.1, Cor. 4.2–4.5 | 561–565 | S₃ con M₃(χ)=Σχ(j)j³; Cor. 4.5 = identidad (1.5) de Liu | No relacionado. |
| Teor. 5.1, Cor. 5.2–5.4 | 566–569 | S₄; Cor. 5.2: Σ_{0<n<k}χ(n)tan(πn/k) = −2√k{2χ(2)−1}h(−k) (Lebesgue) | No relacionado. |
| Teor. 5.5, Cor. 5.6 | 569–571 | S₅ con cos^a; Cor. 5.6 (5.29): Σχ(n)cot(2πn/k) = χ(2)√k h(−k) | Ver «Erratas» abajo. |
| Teor. 6.1 | 571 | (Schemmel) Σχ(n) sin nα = (1/(2√k))Σχ(n) sin kα sin(2πn/k)/(cos(2πn/k)−cos α); de ahí (6.2), (6.3) | Clásico; (6.3) tiene un problema (ver erratas). |
| Teor. 7.1 | 573 | (Stoneham) Σχ(n) cos(bπn/k) cot(πn/k) = (2h(−k) − F_b)√k | No relacionado. |

## Búsquedas específicas pedidas (resultado)
- **Sumas restringidas a (j,k)=1:** no explícitas. χ primitivo de módulo k se anula en j con (j,k)>1, así que Σχ(n)·f(n/k) es de hecho una suma sobre unidades. Pero **f depende de n, no de n̄**.
- **Inversos modulares:** **0**. El único sustituto es (1.7): G(n,χ)=χ(n)G(χ), el mismo hecho que usamos en RC3 (paso 4) para σ_k(τ(χ))=χ̄(k)τ(χ).
- **e(r·j̄/k) o Kloosterman:** ninguno.
- **Distribución:** solo trucos de duplicación (sin 2θ = 2 sinθ cosθ, p. 557; fórmula (1.10) h(−k) = (1/(2−χ(2)))Σ_{0<j<k/2}χ(j), p. 553, clásica, de la que citan [2, 7]).
- **Reciprocidad (RC1):** ninguna. No hay dos módulos; solo k.
- **Números de clase y B_{1,χ}:** sí. La fórmula (1.9) h(−k) = −(1/k)Σ_{j=1}^{k−1} jχ(j) (p. 553) es la de B_{1,χ} = −h(−k) (k>3). No usan la notación B_{1,χ}.

## Comparación precisa con LK, RC3 y RC4
1. **Cor. 2.3 ⇔ evaluación de S_χ.** Con S_χ = Σ_{u∈U_n} χ(u)/(η^u−1): como χ es impar, el término −1/2 de 1/(e^{2πiu/n}−1) = −1/2 − (i/2)cot(πu/n) se anula y S_χ = −(i/2)Σχ(u)cot(πu/n) = −i√n h(−n) por (2.26). Nuestra evaluación S_χ = τ(χ)B_{1,χ̄} (LK + paso 5 de RC3) da τ·B = (i√n)(−h) = −i√n h. **Coinciden.** Por tanto el valor numérico que nuestro paso 5 usa para χ real primitivo impar de conductor impar ≥ 7 es el teorema de Dirichlet–Lebesgue, reproducido en BZ Cor. 2.3. Nuestra versión es más general (cualquier conductor n, no solo impar, cualquier carácter primitivo) y viene de LK + Fourier en U_n, pero esa generalidad es clásica por separado (fórmula de Gauss–Dirichlet para B_{1,χ}). En el texto de RC3 ya se declara que usa hechos estándar.
2. **RC3 no está en BZ.** RC3 trata la traza Tr_{Q(η_n)/Q} H_n(r) de una suma con ū **en la fase**, hecha con Fourier en U_n (que *convierte* ū en χ y una suma de Gauss) y con la acción de Galois G1. BZ no tiene H_n, ni trazas, ni G1, ni sumas sobre r. Tampoco los términos −μ(n)φ(n)/2 ni los A_n(χ) para χ no primitivo.
3. **RC4 no está en BZ.** BZ no compara dos primos p, q ni usa reciprocidad cuadrática. La relación de signo (B_{1,χ}<0 para χ real impar) es la misma que la positividad de h(−k), pero esa es la fórmula clásica del número de clases.
4. **Resultado de síntesis:** el *ingrediente* clásico de RC3 coincide con BZ Cor. 2.3; el *enunciado* RC3/RC4 no está anticipado.

## Erratas internas detectadas (comprobación mía a mano, sin script; pasar al verificador)
Con k = 7 (χ=(·/7), h=1, χ(2)=1) y k = 11 (χ=(·/11), h=1, χ(2)=−1), con cotangentes a 4 cifras:
- **(2.26) se cumple:** k=7, Σχ(n)cot(πn/7) = 2√7 (2·2.6458); k=11, mitad = 3.3210 ≈ √11 (3.3166).
- **Cor. 5.6 (5.29) parece tener un factor 2 de menos.** Como cot(2πn/k)=cot(πm/k) con m≡2n y χ(n)=χ(2)χ(m), Σ_{n=1}^{k−1}χ(n)cot(2πn/k) = χ(2)·2√k h(−k) por (2.26). Directo en k=7: 2√7 = 5.2916. El valor impreso es χ(2)√k h(−k) (la mitad). El Teor. 5.5 sí da χ(2)√k h para la suma sobre 0<j<k/2 (comprobado: k=7 → √7; k=11 → −√11). Lectura: la Cor. 5.6 olvida pasar a la suma completa.
- **(6.3) como impresa** (factor (2−χ(2))/(2√k) con suma hasta k−1) **no concuerda con (2.26)** cuando χ(2)=−1 (k=11 daría 3h). BBCZ ya traía una versión corregida (ver ficha beck-berndt-chan-zaharescu-2005-...).
- Ninguna de las erratas toca (2.26), que es lo que usamos.

## Cifras (contexto)
- h(−7)=h(−11)=1, h(−23)=3, h(−35)=2 (2.31, p. 558). S₁(7,χ)=2√7; S₁(23,χ)=10√23; S₂(11,χ)=−(3/2)√11; S₄(7,χ)=−(5/8)√7.

## Hechos
- El Teor. 2.1 coincide literalmente con el que reproduce BBCZ como Teor. 1.1, y el Teor. 3.1 con el que cita Beck–Halloran. Las dos segundas fuentes eran correctas.
- BKZ (Teor. 13.1) remite a este artículo para χ impares.

## Fiabilidad
**Alta** (revista revisada por pares, copia local del editor). Las erratas son mías, a mano; tratarlas como hipótesis de errata hasta que las confirme el verificador.

## Citas textuales
- «Our methods depend on contour integration and properties of Gauss sums.» (p. 552, §1)
- «Our evaluations are effected in terms of class numbers of imaginary quadratic number fields.» (p. 552, §1)

## Nota de archivo
Sin shell en esta sesión: no hay `git mv`. Esta ficha es nueva; `…-no-leido.md` queda como remisión y debe borrarse con `git rm`. El nombre antiguo sigue citado en `informes/referencias.bib` y en `informes/2026-12-13-dft-cuadrado-vedico.typ`.
