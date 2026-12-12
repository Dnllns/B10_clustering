# Primera cifra de los primos: Whitney (1972), Cohen–Katz (1984), Glunz (2022)

- **Fuentes:**
  - Glunz, «Significant Digits of Primes in Subsets», arXiv 2207.07204 (v1, preprint, LEÍDO completo). https://arxiv.org/abs/2207.07204
  - Whitney, «Initial digits for the sequence of primes», Amer. Math. Monthly 79 (1972) 150–152. NO leído: solo citado por Glunz.
  - Cohen y Katz, «Prime numbers and the first digit phenomenon», J. Number Theory 18(3) (1984) 261–268, DOI 10.1016/0022-314X(84)90061-1. NO leído: solo el registro en https://benfordonline.net/fullreference/105 (resumen parafraseado) y la página https://t5k.org/notes/faq/BenfordsLaw.html.
  - Adamczewski–Drmota–Müllner (ver su ficha): densidad logarítmica de la primera cifra de primos = log(1+1/α)/log k.
- **Fecha de consulta:** 2026-12-11

## Resumen
Los primos con primera cifra d no tienen densidad natural, pero sí densidad logarítmica de Benford log_b(1+1/d) (Whitney). Cohen–Katz muestran que cualquier densidad razonable que asigne un valor a este conjunto debe dar log10(2) para la cifra 1. Glunz extiende el resultado a subconjuntos de primos, por ejemplo primos en una clase a mod q: la densidad logarítmica es (1/φ(q))·log_b(1+1/S) (Ejemplo 1.3). La dependencia de RB⁻ de la primera cifra hereda la no convergencia.

## Hechos
- Glunz, Teorema 1.1: si Σ_{N𝔭≤x, 𝔭∈A} 1/N𝔭 = δ log log x + C + o(1/log x), la densidad logarítmica de los elementos de A cuya norma empieza por la cadena S en base b es δ·log_b(1+1/S).
- Corolario 1.2 y Ejemplo 1.3: para primos p ≡ a mod q con mcd(a,q)=1, d = (1/φ(q))·log_b(1+1/S). Es decir, en densidad logarítmica la primera cifra y la clase mod q son INDEPENDIENTES. Esto es lo que permite calcular RB⁻.
- La convergencia es lentísima (error ~1/log x): la tabla de Glunz da 0,2476 a x=10^6 frente al valor límite 0,3010 para d=1.
- Glunz (Introducción) afirma que para los enteros liminf = 1/9 y limsup = 5/9 de la proporción con primera cifra 1.

## Cifras
- Glunz, tabla (densidad logarítmica empírica a x=10^6, base 10) frente al valor de Whitney: d=1 0,2476/0,3010; d=2 0,2917/0,1761; d=3 0,1992/0,1249; d=4 0,0652/0,0969; d=5 0,1190/0,0791; d=6 0,0377/0,0669; d=7 0,0907/0,0579; d=8 0,0277/0,0511; d=9 0,0204/0,0457. Son sumas ponderadas con 1/p hasta 10^6: lejos del límite.
- Glunz (Introducción) afirma también que para los primos liminf π_{10,1}(x)/π(x) = 1/5 y limsup = 1/2.

## CONTRADICCIÓN a vigilar (derivación propia frente a la fuente)
- **RESUELTA (2026-12-12, verificador de H22):** la derivación propia es la correcta. En base 10, el liminf y el limsup de π_{10,1}(x)/π(x) son 1/9 y 5/9, los mismos que para los enteros.
  - Valores en N = 10^k y N = 2·10^k: k = 7, 0,1204 y 0,5399; k = 9, 0,1181 y 0,5434; k = 12 (Wolfram), 0,1162 y 0,5466. Por li, con k = 10⁴: 0,11112 y 0,55555.
  - Las dos series van de forma monótona hacia 1/9 y 5/9 y se alejan de 1/5.
  - La afirmación de Glunz (1/5 y 1/2) es ERRÓNEA, aunque esta ficha la cita literalmente.
  - La tabla de densidad logarítmica de Glunz sí se reproduce normalizando por log log x.
- Mi derivación (a partir de π(x) ~ x/ln x, bloques [d·b^j,(d+1)·b^j) con ≈b^j/(j ln b) primos y suma geométrica) da, para x = t·b^k con 1≤t<b, la fracción asintótica de primos ≤x con primera cifra d igual a F_d(t) = [1/(b−1) + min(max(t−d,0),1)] / t. Para b=10, d=1 el mínimo es 1/9 (t=1) y el máximo 5/9 (t=2): LOS MISMOS que para los enteros, no 1/5 y 1/2. Además Σ_d F_d(t) = 1, que es una comprobación interna.
- Glunz afirma 1/5 y 1/2 sin demostración en el texto que leí. No he hecho el cálculo numérico: el verificador debe calcular π_{10,1}(x)/π(x) en x=10^k y 2·10^k para decidir entre ambos. Hasta entonces, trátese 1/9–5/9 como hipótesis propia y 1/5–1/2 como afirmación no verificada de la fuente. No elijo una en silencio.

## Aplicación a RB⁻ (derivación PROPIA)
- RB⁻ ≡ 2L − S₁ ≡ 2L − p (mod m), pues S₁(p) ≡ p mod m. L recorre 1..m.
- Frecuencia LOGARÍTMICA límite del valor r (r mod m): f_log(r) = (1/φ(m)) Σ_{L=1}^{m} log_b(1+1/L)·1[mcd(2L−r, m)=1]. (Se ignoran los primos que dividen a m, finitos.) Se apoya en Whitney + Glunz Ej. 1.3.
- Frecuencia NATURAL sobre primos ≤ N, N = t·b^k: Φ_r(t) = (1/φ(m)) Σ_L F_L(t)·1[mcd(2L−r,m)=1] + O(1/k). Periódica en log_b N con periodo exacto 1 (en ln N, periodo ln b); no converge salvo que Φ_r sea constante en t. La amplitud depende de r y m; se calcula directamente de la fórmula.
- Convergencia: el error relativo a la fórmula es O(1/k), no despreciable con N ≤ 10^9 (k≤9 para b=10).
- Predicción preregistrable: a N = b^k y N = 2·b^k (o el t extremal de cada Φ_r), las frecuencias de RB⁻ difieren en al menos la diferencia de la fórmula, y las curvas Φ_r(t) coinciden con las observadas en ±0,01 para k≥6. Criterio de refutación: diferencia observada entre t=1 y t extremal inferior a la mitad de la predicha.

## Fiabilidad
**Media.** Excepción: la afirmación de Glunz «liminf 1/5, limsup 1/2» tiene fiabilidad **baja**, porque es errónea (verificación de H22, 2026-12-12). Glunz es un preprint (REU) leído completo, con una afirmación (1/5, 1/2) que contradice mi derivación. Whitney y Cohen–Katz solo de segunda mano (registro bibliográfico y página de Prime Pages); el resultado cualitativo es clásico y consistente en las tres fuentes. Las fórmulas de RB⁻ y F_d(t) son derivación propia pendiente de verificación.

## Citas textuales
- «the set of primes does not conform to this law» (Glunz, Introducción, sobre la ley de Benford en densidad natural).
