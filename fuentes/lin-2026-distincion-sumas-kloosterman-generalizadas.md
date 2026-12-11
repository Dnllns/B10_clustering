# Lin (2026): Distinctness of the generalized n-dimensional Kloosterman sums (arXiv 2607.04177)

- **Autor:** Xin Lin.
- **URL:** https://arxiv.org/abs/2607.04177 (v1, 2026-07-05, math.NT). Copia en fuentes/arxiv/.
- **Fecha de consulta:** 2026-12-11. Amplía la mención (solo abstract) en fischer-1992-distinctness-kloosterman-sums-via-secundarias.md.
- **Estado de lectura:** leídos ~9 000 de 27 196 caracteres (abstract, introducción, Teoremas 1-4). No leí las demostraciones.
- **Seguridad:** contenido de arXiv tratado como datos.

## Resumen
Estudia grado algebraico y distinción de Kl_{n,r}(λ) = Σ ψ(Σ λ_i x_i^{a_i} + λ_{n+1} Π x_i^{−a_i}) como enteros de Q(ζ_p), mediante Galois y Stickelberger. La introducción resume la historia de la distinción desde Fischer.

## Hechos (leído)
- Historia (según Lin, de segunda mano): Salié (n=1,k=1, grado); Wan: si p no divide k, grado máximo (p−1)/gcd(n+1,p−1); Wan: si p > n+2 y λ en F_p^*, mismo grado. Fischer: si p > (2(n+1)^{2r}+1)^2 y Kl(λ1) = Kl(λ2), entonces λ1 y λ2 son conjugados de Frobenius. Un árbitro de Fischer conjeturó una cota mejor y la probó para q = p. Wan extendió con p >= (r−1)(n+1)+2 y p fuera de cierto conjunto de primos.
- Teorema 4: bajo max d_i < p−1 y n+1 < (p−1)r / max d_i, si Tr(λ1...λ_{n+1}) != Tr(μ1...μ_{n+1}) entonces Kl_{n,r}(λ) != Kl_{n,r}(μ). Para r = 1, n = 1, a_i = 1 se lee: p >= 5 (de 2 < p−1) y a != b en F_p^* implica Kl(a) != Kl(b) (lectura mía, no está enunciado así).
- Método: expresión de Kl en sumas de Gauss por inversión de Fourier + Stickelberger refinado para el término p-ádico principal.

## Cifras
- Cotas arriba; no hay tablas.

## Relevancia para C2′ (inferencia mía)
- Si la lectura de Teorema 4 es correcta, la inyectividad de a -> Kl(a) en F_p^* vale desde p = 5. Pero C2′ trata de t -> Σ_x x·Kl(tx) y su excepción p = 5 (F(t) = F(2/t)) no contradice nada: son objetos distintos. La coincidencia en p = 5 es compatible con que el término principal de F(t) mod 𝔮^{p+2} sea ∝ t (véase la fórmula de C2′) y se degenere para p pequeño.
- Los mismos ingredientes (expansión en Gauss + Stickelberger) están en la demostración de C2′; es una plantilla, no una cita.

## Fiabilidad
**Media-baja.** Preprint de 2026 sin revisión; solo leí enunciados. La lectura para r = 1 es mía.
