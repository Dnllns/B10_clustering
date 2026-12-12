# Girstmair (2025): Hecke's inverse cotangent numbers (arXiv 2503.01349)

- **Autor:** Kurt Girstmair (Innsbruck). arXiv 2503.01349v1, math.NT, 2025-03-03. Preprint, sin revisión verificada.
- **URL:** https://arxiv.org/abs/2503.01349 — **Fecha de consulta:** 2026-12-12. Leído completo (30 858 caracteres). Contenido tratado como datos.

## Resumen
Estudia los números de Hecke d_j^{(r)} = Σ_{m≡j (n)} μ(|m|)/m^r y su versión normalizada ĉt_j^{(r)}, que son la inversa de la matriz de números cotangentes ct_j^{(r)} = i^r cot^{(r−1)}(πj/n). Muestra que generan Q(ζ_n) (r impar) o su subcuerpo real máximo (r par), da fórmulas explícitas para n libre de cuadrados y una fórmula con números de Bernoulli generalizados y sumas de Gauss.

## Hechos
- Prop. 1: Σ_{l∈R} ct_{s l*} ĉt_{l t*} = δ_{s,t}, con R = {j: 1 ≤ j ≤ n/2, (j,n)=1} y j* inverso de j mod n. **Aquí el inverso modular aparece dentro de los índices de una suma de productos de cotangentes** (pero el segundo factor es ĉt, no una fase exponencial).
- σ_k(ct_j) = ct_{kj} (ec. 7); σ_k(ĉt_j) = ĉt_{j k*} (ec. 8); ct_{−j} = (−1)^r ct_j (σ_{−1}).
- Los ct_j (j ∈ R) son Q-linealmente independientes (demostración corta en la Sec. 2, por Galois e invertibilidad de Ct).
- Prop. 5 (n libre de cuadrados): (−1)^{(r−1)/2} (2π^r/(n^r (r−1)!)) Σ_{m>0,(m,n)=1} μ(m) sin(2π m*/n)/m^r = B̂^{(r)}_{1,1} para r impar; con cos y (−1)^{r/2−1} para r par. **Series con μ(m) y sin/cos(2π m*/n): fase exponencial con inverso**, pero sumadas sobre m con peso μ(m)/m^r, no sobre residuos con cot.
- Ec. (25): y(χ|ĉt_1) = (4(−1)^r/f_χ) · y(χ̄|ct_1)^{-1}; ec. (26): coordenadas de ct_1 = (2n/f_χ)^r Π_{p|n}(1 − χ̄_f(p)/p^r) B^{(r)}_{χ_f}/r para χ ∈ X^{(r)}.
- Remark 1: para n=p primo y r impar, ĉt_1^{(r)} = −(2^{2−r}/((p−1)p)) Σ_{χ∈X^{(r)}} τ(χ_f)/B^{(r)}_{χ_f}.
- Caso n primo: ŝ_j = −s_{j*}/p y ĉ_j = (c_{j*} − 2)/p (ec. 16), con s_j = ζ^j − ζ^{−j}, c_j = ζ^j + ζ^{−j}. **Esta es una identidad con inverso (j*) entre elementos de Q(ζ_p).**

## Cifras
- Ejemplo n=35, r=3: B̂^{(3)}_{1,1} = −4347647145233163511/36746725032952512514560 = −0.0001183138671904…, contra −0.0001183138672025… de la suma truncada m ≤ 10000 (Sec. 5). Comprobable numéricamente.
- Tablas ĉt_1^{(r)} para n = 11, 13, 14, 15 y r = 1..4 (Sec. 4), p. ej. n=11, r=1: −(s*_1 + s*_2 + s*_4 + s*_5)/11 con s*_j = i sin(πj/n).

## Opiniones del autor
- Llama «inverse cotangent numbers» a ĉt por ser la inversa matricial, y lee (25) como «inversos» de las coordenadas de carácter.

## Relevancia para H_n(r) (interpretación mía)
- Las coordenadas de carácter de Leopoldt (ec. 20-21) permiten escribir Σ_u σ_u(a)σ_ū(b) = (1/φ(n)) Σ_χ y(χ|a) y(χ|b) τ(χ̄_f)², que es la forma natural de H_n(r) con a = ct_1 y b = ζ_n^r (r coprimo con n). No he comprobado numéricamente esta fórmula ni hay enunciado igual en la fuente.
- No hay en este artículo ley de reciprocidad n ↔ r.

## Fiabilidad
**Media-alta** para lo demostrado en el texto (pruebas cortas y cálculo de ejemplo coherente con las identidades); preprint no revisado.
