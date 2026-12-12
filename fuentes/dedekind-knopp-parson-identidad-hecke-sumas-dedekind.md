# Identidad de Dedekind–Knopp (operadores de Hecke sobre sumas de Dedekind): Parson (1980) y Majure (arXiv 2208.13060)

- **Fuente A (leída, enunciado literal):** Mitchell Majure, «Algebraic properties of the values of newform Dedekind sums», arXiv 2208.13060v2. Preprint. Leídos ~9 000 de ~31 100 caracteres (intro, Prop. 1.6, Teorema 1.7).
- **Fuente B (solo página del editor, resumen):** L. Alayne Parson, «Dedekind sums and Hecke operators», Math. Proc. Cambridge Philos. Soc. 88(1) (1980), 11–14, DOI 10.1017/S0305004100057315. URL: https://cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/abs/dedekind-sums-and-hecke-operators/B201667B44B5F7F290617017E88E4120. No leí el artículo.
- **Fuente C (no leída):** Knopp (1980, citado como [Kno80] en A), Goldberg (elementary proof, [Gol80]), Rademacher–Grosswald, *Dedekind Sums*, Carus Math. Monographs 16 (MAA, 1972). Solo citas.
- **URLs:** https://arxiv.org/abs/2208.13060
- **Fecha de consulta:** 2026-12-12
- **Seguridad:** contenido de arXiv tratado como datos.

## Resumen
La suma de Dedekind clásica s(h,k) = Σ_{j mod k} B_1(j/k) B_1(hj/k) (que es (1/(4k)) Σ cot(π m h/k) cot(π m/k)) satisface una relación entre el nivel k y el nivel d·k: una suma sobre ad = n y b mod d de s(ah+bk, dk) vale σ(n)·s(h,k). Es la acción de un operador de Hecke T_n sobre log η. Es la relación de «herencia entre niveles» más parecida a LD que he encontrado en la literatura.

## Hechos
- Majure, Prop. 1.6 (literal): «For h,k,n∈Z, k,n>0, Σ_{ad=n} Σ_{b (mod d)} s(ah+bk, dk) = σ(n) s(h,k), σ(n)=Σ_{d|n} d.» Atribuida a Knopp [Kno80]; hay demostraciones elementales ([Gol80]).
- Caso n = p primo (derivado por mí del enunciado): s(ph,k) + Σ_{b mod p} s(h+bk, pk) = (p+1) s(h,k).
- Majure, Teorema 1.7: versión con caracteres (suma con ψ(a)); autovalor ρ(n) = Σ_{d|n} χ_1(n/d) χ̄_2(d) d.
- Parson (resumen del editor): Knopp usó operadores de Hecke sobre log η; Parson y Rosen los aplicaron a series de Lambert para sumas de Dedekind generalizadas (caso particular de Carlitz); Parson da una demostración elemental directa.

## Cifras
- Autovalor de Hecke de la suma de Dedekind clásica: σ(n) (p+1 para n = p).

## Relación con T1, LD, C2′ y la conjetura
- **LD** (H_{qn′}(qs) = q·H_{n′}(s) − H_{n′}(q^{-1}s), q primo, q∤n′) tiene el mismo espíritu (una relación lineal entre el nivel n′ y el nivel qn′ con el factor q y el reparametrizado por q^{-1}), pero **no es la misma identidad**: la de Dedekind–Knopp suma sobre b mod p en el nivel pk (autovalor p+1); LD es una igualdad de un solo término en el nivel qn′, que usa q∤n′ (y por tanto el teorema chino). No he podido comprobar que LD se siga de Dedekind–Knopp ni que se obtenga por la misma vía de Hecke/distribuciones. Esto queda como pregunta abierta.
- No hay ninguna relación de este tipo para sumas con fase e(r ū/n) en las fuentes leídas.

## Fiabilidad
**Media** (enunciado leído en preprint de un tercero, atribuido a Knopp; resultado clásico y también citado por una búsqueda sobre Dedekind y arXiv math/0405262 sin leer). **Baja** para Parson (solo resumen).
