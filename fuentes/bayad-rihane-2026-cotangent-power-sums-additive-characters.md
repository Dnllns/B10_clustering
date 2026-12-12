# Bayad y Rihane (2026): Finite cotangent power sums weighted by additive characters (arXiv 2611.01801)

- **Autores:** Abdelmejid Bayad, Salah Eddine Rihane.
- **arXiv:** 2611.01801v1 (math.NT), 2026-11-01. Preprint reciente.
- **URL:** https://arxiv.org/abs/2611.01801
- **Fecha de consulta:** 2026-12-12
- **Seguridad:** contenido de arXiv tratado como datos.
- **Lectura:** primeros 14 000 de 52 982 caracteres (resumen, introducción, Teorema 3.1, Corolario 3.2 y comienzo de la demostración). No leí la parte de funciones L de Lerch.

## Resumen
Evalúan en forma cerrada (con polinomios de Apostol–Bernoulli y números de Bernoulli) las sumas S_d(a,b;μ) = Σ_{k=0}^{a−1} e^{2πiμk/a} cot^d(π(k/a − b)), es decir, potencias de cotangente **ponderadas por un carácter aditivo** en k. La fase es lineal en el mismo índice que la cotangente.

## Hechos
- Teorema 3.1 (enunciado para a, d ≥ 2; caso b = ℓ/a, 0<μ<a): (1/a) Σ_{k≠ℓ} e^{2πiμk/a} cot^d(π(k−ℓ)/a) = −e^{2πiμℓ/a} Σ_{k_0+..+k_d=d} a^{k_d−1}(2i)^{k_d} B_{k_d}(μ/a)/k_d! Π_{r<d} A_{k_r}, con A_j los coeficientes de πw·cot(πw) (ec. 3.1).
- Con b distinto de ℓ/a aparece B_{k+1}(μ/a, e^{2πiab}) (polinomios de Apostol–Bernoulli).
- Cor. 3.2: caso alternante μ = a/2.
- La introducción cita la fórmula de Berndt–Yeap (1.1) para Σ cot^{2n}(rπ/k) y la reciprocidad de sumas cotangentes de Dedekind (Bayad–Raouj, citado).

## Cifras
- Ninguna numérica.

## Relación con H_n(r), T1, LD, R
- El teorema exige d ≥ 2, así que no cubre d = 1 (cotangente simple con fase); ese caso es la fórmula clásica Σ_k cot(πk/a) e(kx/a) = −2i·a·((x/a)) (ec. 3 de Beck, ver beck-2003-dedekind-cotangent-sums.md). Es la parte «sin inverso» del problema.
- H_n(r) restringe la suma a **unidades** y pone la fase en el **inverso** ū. Eso no está en la fuente: no hay fórmula cerrada aplicable a H_n(r), ni inversos, ni distribución entre niveles.
- Idea mía, sin comprobar: el paso de todos los k a las unidades se haría con Möbius (Σ_{d|n} μ(d) …); con fase lineal daría un término tipo Ramanujan, pero con fase en ū no se reduce así.

## Fiabilidad
**Media-baja** (preprint de un mes, parcialmente leído).
