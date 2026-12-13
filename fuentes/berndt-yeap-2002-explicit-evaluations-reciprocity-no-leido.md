# Berndt y Yeap (2002): Explicit evaluations and reciprocity theorems for finite trigonometric sums (NO LEÍDO; reseña de zbMATH obtenida)

- **Autores:** Bruce C. Berndt, Boon Pin Yeap. Advances in Applied Mathematics 29 (2002), 358–385. DOI 10.1016/S0196-8858(02)00020-9 (confirmado con Crossref: título, autores, volumen y páginas).
- **URL:** https://doi.org/10.1016/S0196-8858(02)00020-9
- **Fecha de consulta:** 2026-12-13
- **Estado: texto NO obtenido; reseña de zbMATH sí (quinta ronda).**

## Intentos
- Unpaywall (API v2, email genérico): `is_oa: true`, ubicación única `https://www.sciencedirect.com/science/article/pii/S0196885802000209/pdf`. ScienceDirect de esa URL: **HTTP 403** para WebFetch.
- `api.elsevier.com/content/article/PII:S0196885802000209?httpAccept=text/plain` (enlace dado por Crossref): **HTTP 400**.
- Búsqueda web: sin PDF abierto fuera de Elsevier. La tesis de Yeap (Illinois, 2003) figura en IDEALS (ideals.illinois.edu/items/88105): **403**; el buscador dice que solo es descargable por miembros de la Universidad de Illinois.
- No usé espejos de dudosa legitimidad.

## Reseña de zbMATH (quinta ronda, 2026-12-13)
- API: `https://api.zbmath.org/v1/document/1011.11057` (id interno 1892331). MSC 11L03. Reseñista: Tom M. Apostol. La API lista 90 referencias (entre las legibles: Apostol, Beck 1999 y 2003, Berndt 1975/1976/1977, Goldberg–Berndt 1984, Okada 1981, Rademacher, Zagier 1972/1973, Hirzebruch, Dedekind-sum clásicos).
- Contenido de la reseña (el lector solo devolvió una paráfrasis y citas ≤125 caracteres, no el texto íntegro): para enteros m ≥ 0 y h, k > 0, los autores consideran sumas trigonométricas s_m(h,k;a,b), con a, b en [0,1). Por cálculo de residuos obtienen una ley de reciprocidad que expresa s_m(h,k;a,b)/k + s_m(k,h;b,a)/h en forma cerrada con polinomios en cot(πa) y cot(πb). Incluye como casos especiales la reciprocidad clásica de Dedekind, y una bibliografía extensa.
- Lectura para P19: dominio (h,k) con desplazamientos (a,b), suma de un solo índice; la reseña **no menciona** inverso modular, sumas de Kloosterman ni sumas sobre unidades. Mismo tipo que Berndt–Kim–Zaharescu Cor. 8.2. Indicio, no prueba: el texto sigue sin leerse.

## Lo que sé de fuentes secundarias (todo de segunda mano)
- Berndt–Kim–Zaharescu 2022 (ficha berndt-kim-zaharescu-2022-...): «Other proofs of (8.2) have been devised by Berndt and Yeap [4, pp. 370, 371]», con (8.2) la reciprocidad p Σ cot(πnp/q)cot(πn/q) + q Σ cot(πnq/p)cot(πn/p) = (p² + q² − 3pq + 1)/3. También dicen que Berndt–Yeap tienen identidades con potencias arbitrarias (vía Beck–Halloran).
- Beck–Halloran (ficha beck-halloran-2008-...): Berndt–Yeap y Chu–Marini tratan potencias arbitrarias.
- Berndt–Kim–Zaharescu citan [Beck–Berndt–Chan–Zaharescu, IJNT 1 (2005) 333–356, p. 354, Thm 5.1]: Σ_{0<n<k/2} sin^a(2πbn/k)/sin^a(2πn/k) = −b^a/2 + k Σ_{m,n,r≥0; 2bn+2m+rk=ab−a} (−1)^n C(a,n) C(a−1+m,m) (r=0: términos ×1/2), con a, b, k enteros positivos y b impar > 1. **No es de Berndt–Yeap**, aunque se parece. Ahora leído: ficha beck-berndt-chan-zaharescu-2005-... (Teor. 5.1).

## Respuesta al encargo
Sin acceso al texto, **no puedo afirmar** si hay inverso modular en alguna suma de Berndt–Yeap. La reseña y los resultados de reciprocidad citados (equivalentes a Dedekind) no lo tienen.

## Fiabilidad
**Baja** para el contenido (no leído; la reseña es parafraseada por la herramienta). Alta para la referencia bibliográfica y para los datos de la API de zbMATH (identificador, título, fuente, MSC).
