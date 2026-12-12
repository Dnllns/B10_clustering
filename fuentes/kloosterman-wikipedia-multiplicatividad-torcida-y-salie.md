# Suma de Kloosterman (Wikipedia): multiplicatividad torcida, cota de Weil, Salié, Selberg

- **URL:** https://en.wikipedia.org/wiki/Kloosterman_sum
- **Fecha de consulta:** 2026-12-12
- **Tipo de fuente:** enciclopedia (secundaria). Leída con WebFetch; el extractor reconoce que el renderizado perdió los símbolos de raíz cuadrada, así que las raíces de las cotas están restauradas por él.
- **Fuentes primarias citadas por la página, no leídas:** Kloosterman (1926); Weil (1948); Salié (1931); Kuznetsov / Selberg; Iwaniec–Kowalski, *Analytic Number Theory*, cap. 11.

## Resumen
Recoge las propiedades básicas de K(a,b;m) = Σ_{x mod m, (x,m)=1} e((a x + b x̄)/m): simetría, reducción por el teorema chino del resto a potencias de primo, cota de Weil, evaluación explícita de Salié para m = p^k con k>1 y la identidad de Selberg–Kuznetsov.

## Hechos
- **Multiplicatividad torcida:** si m = m_1 m_2 con (m_1,m_2)=1 y n_1 m_1 ≡ 1 (mod m_2), n_2 m_2 ≡ 1 (mod m_1), entonces K(a,b;m) = K(n_2 a, n_2 b; m_1)·K(n_1 a, n_1 b; m_2).
- **Cota de Weil:** |K(a,b;m)| ≤ τ(m)·mcd(a,b,m)^{1/2}·m^{1/2} (la página la escribe con τ(m) y mcd; el exponente 1/2 de mcd se lee así en la versión usual, no pude ver el símbolo en el texto extraído); para m primo y ab ≢ 0, ≤ 2√p.
- **Simetrías:** K(a,b;m) = K(b,a;m); K(ac,b;m) = K(a,bc;m) si (c,m)=1.
- **Salié (m = p^k, k>1, (p,2ab)=1):** K(a,b;m) = 2 (ℓ/m) √m Re(ε_m e^{4πiℓ/m}) si (a/p) = (b/p), y 0 en otro caso, con ℓ² ≡ ab (mod m) y ε_m = 1 (m ≡ 1 mod 4) o i (m ≡ 3 mod 4).
- **Selberg–Kuznetsov:** K(a,b;m) = Σ_{d | mcd(a,b,m)} d·K(ab/d², 1; m/d).
- La página no menciona codificación, criptografía ni funciones bent (esos usos son sobre cuerpos finitos F_{2^m}, otra familia).

## Cifras
- Cota: 2√p para primo p (ab ≠ 0).

## Efecto sobre H_n(r) (deducción mía, sin comprobar numéricamente)
- La suma ponderada H_n(r) = (1/n) Σ_y y K(y, r; n) hereda la torsión por el teorema chino: para n = n_1 n_2 coprimos, K(y,r;n) = K(n_2 y, n_2 r; n_1)·K(n_1 y, n_1 r; n_2) y el peso y mod n **no se factoriza** (y es una función de y mod n_1 n_2, no del par). Por eso H_n(r) no es multiplicativa. El factor torcido (n_2 r mod n_1) muestra que H_n(r) depende de r mediante las clases r mod n_1 y r mod n_2 multiplicadas por n_2, n_1.
- Si el peso fuese y mod n_1 + y mod n_2 (o similar), la torsión daría una expresión producto. La relación de distribución (Kubert–Lang, ver distribucion-bernoulli-kubert-wikipedia.md) para el diente de sierra es lo que relaciona el peso y mod n con los pesos en n_1 y n_2; LD es la versión para un primo q.

## Fiabilidad
**Media** para los enunciados (clásicos y consistentes con Iwaniec–Kowalski, pero la página es secundaria y el renderizado perdió símbolos).
