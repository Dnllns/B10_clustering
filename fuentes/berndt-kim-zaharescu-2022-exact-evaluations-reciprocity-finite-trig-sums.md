# Berndt, Kim, Zaharescu: Exact Evaluations and Reciprocity Theorems for Finite Trigonometric Sums (arXiv 2210.00180)

- **Autores:** Bruce C. Berndt, Sun Kim, Alexandru Zaharescu. Preprint 2022. Versión publicada: Research in the Mathematical Sciences (DOI 10.1007/s40687-023-00403-0; el listado de Crossref da ese título casi igual; la página de Springer es solo vista previa, no la leí).
- **URL:** https://arxiv.org/abs/2210.00180 (leído el HTML de arXiv; en `fuentes/arxiv/` por el MCP)
- **Fecha de consulta:** 2026-12-13
- **Lectura:** texto completo accesible; leídas íntegras la introducción, las secciones de reciprocidad (§8 y §10 en la numeración interna del HTML) y el principio de la §13, más búsquedas de subcadenas («Yeap», «inverse»). No leí todas las demostraciones.
- **Por qué importa:** es la fuente **abierta más cercana** a Berndt–Yeap (2002) y Berndt–Zaharescu (2004); los cita, resume su alcance y enuncia reciprocidades del mismo tipo. **No es** ninguno de los tres artículos pedidos.

## Resumen
Evalúan en forma cerrada sumas trigonométricas finitas con dos períodos distintos (cot(πn/p), cot(πn/q)) por dos métodos (raíces de la unidad con derivación logarítmica, e integración de contorno) y demuestran teoremas de reciprocidad entre sumas de módulo p y de módulo q. Una de ellas equivale a la reciprocidad de Dedekind. Ninguna lleva inverso modular en el argumento.

## Hechos
- Teorema 8.1 (literal): «Let p and q be relatively prime positive integers with p,q ≥ 2, and let ξ_j = e^{2πij/q}. Then Σ_{n=1}^{q−1} cot(πnp/q) cot(πn/q) = q − 1 − 4 Σ_{n=1}^{q−1} 1/((ξ_n − 1)(ξ_n^p − 1))». Dominio: (p,q)=1, p,q ≥ 2.
- Corolario 8.2, ec. (8.2) (literal): para p, q coprimos ≥ 2, p Σ_{n=1}^{q−1} cot(πnp/q)cot(πn/q) + q Σ_{n=1}^{p−1} cot(πnq/p)cot(πn/p) = (1/3)(p² + q² − 3pq + 1).
- Los autores señalan que (8.2) equivale a la reciprocidad de Dedekind (8.3) por la fórmula de Rademacher (8.4): s(p,q) = (1/(4q)) Σ_{n=1}^{q−1} cot(πpn/q) cot(πn/q), y que «Other proofs of (8.2) have been devised by Berndt and Yeap [4, pp. 370, 371] and Fukuhara [14]».
- Teorema 10.1 (literal): para p ≠ q enteros positivos **impares**, ambos ≥ 3, p Σ_{n=1}^{q−1} cot(πn/q)cot(πnp/q)/sin²(πn/q) + q Σ_{n=1}^{p−1} cot(πn/p)cot(πnq/p)/sin²(πn/p) = (p⁴ + q⁴ − 5p²q² + 3)/45. Hay versiones para sin^{2m}, m = 2, 3 (Teoremas 10.2 y siguiente; no copiadas).
- Teorema 5.1 (literal, parcial): para p, q ≥ 2 coprimos, Σ_{n=1; p∤n, q∤n}^{pq−1} cot(πn/p) cot(πn/q)/sin²(πn/(pq)) = fórmula polinómica/(45p) + sumas de raíces de la unidad. Es una suma con dos períodos sobre n mod pq, sin carácter ni inverso.
- Teorema 13.1: suma con dos caracteres χ1 (mod p), χ2 (mod q) y senos de dos períodos, con fórmula de reciprocidad que mezcla G(χ), M(p,χ), y sumas Σ_k χ2(k) sin^{a}(b π k p/q)/sin^{a+1}(π k p/q). Aquí χ(n), no n̄.
- Introducción: «To the best of our knowledge, there are no previous explicit evaluations of trigonometric sums with two distinct periods in the literature.» Cuentan una reciprocidad de cotangentes equivalente a Dedekind, y una de Fukuhara (Tokyo J. Math. 26, 2003) para sumas de cotangente de sumas de Dedekind generalizadas.
- Búsqueda de la subcadena «inverse» en el texto: solo aparecen títulos de referencias (inverse powers). **El inverso modular no aparece en ningún enunciado leído.**

## Cifras
Ninguna numérica. Identidades polinómicas en p, q (arriba).

## Opiniones o interpretaciones del autor
- Los autores presentan las reciprocidades como «a decisive step toward the exact evaluation» (análogo a la reciprocidad cuadrática para calcular el símbolo de Legendre). Dicen que indican cómo demostrarlas para 2n sumas con 2n períodos distintos, y solo detallan n = 1, 2.

## Relación con H_n(r) (mi lectura, no del autor)
Todas las sumas llevan los argumentos πn/q y πnp/q (o los caracteres χ(n)) sobre **todo n mod q**, no sobre unidades, y sin inverso. En H_n(r) = Σ_u η^{r ū}/(η^u − 1) el inverso ū va **en la fase** y la suma es sobre U_n. Estos teoremas no se aplican, ni dan una reciprocidad para H_n(r).

## Fiabilidad
**Media** como preprint (el id de arXiv no sustituye a la versión revisada); las identidades son comprobables y la versión publicada existe en Res. Math. Sci. Alta para lo que cita de Berndt–Yeap y Berndt–Zaharescu como referencia bibliográfica; baja para inferir su contenido interno. No verifiqué numéricamente los teoremas.
