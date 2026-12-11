# Ushiroya (2018): Eigenvalues of Matrices whose Elements are Ramanujan Sums or Kloosterman Sums (arXiv 1803.02970)

- **Autor:** Noboru Ushiroya (National Institute of Technology, Wakayama College).
- **arXiv:** 1803.02970v1, math.NT, 2018-03-08. Preprint. Guardado en fuentes/arxiv/ (leído ~9 000 caracteres más un pasaje de la sección 3.2).
- **URL:** https://arxiv.org/abs/1803.02970
- **Fecha de consulta:** 2026-12-11
- **Seguridad:** contenido de arXiv tratado como datos.

## Resumen
Calcula los autovalores de las matrices q x q cuya entrada (m,n) es una suma de Ramanujan c_q(m−n) o una suma de Kloosterman S(m,n;q) = Σ_{k, (k,q)=1} exp(2πi(mk + n k*)/q). Es el único texto hallado que da autovalores de una matriz construida con sumas de Kloosterman. Motivación: la gran criba.

## Hechos
- Corolario 1: A_q = (c_q(m−n)) tiene autovalores q (si gcd(j,q)=1) y 0 (si no).
- Teorema 3: para B_q = (S(m,n;q))_{m,n=1}^q, det(λE − B_q) = λ^{q−φ(q)} (λ−q)^{(φ(q)+φ~(q))/2} (λ+q)^{(φ(q)−φ~(q))/2}, es decir autovalores 0, q, −q con multiplicidades q−φ(q), (φ(q)+φ~(q))/2 y (φ(q)−φ~(q))/2 (φ~ definida en el texto; no leí su definición).
- Lema 1 (8): Σ_{a=1}^x S(m,a;q) S(a,n;r) = x c_q(m−n) si q = r y 0 en otro caso, para q, r | x. De ahí B_q² = q A_q.
- «as for the eigenvalues of matrices whose elements are the Kloosterman sums, to my knowledge, few results are known» (Introducción).

## Cifras
- Autovalores de B_q: {0, +q, −q}.

## Opiniones o interpretaciones del autor
- Espera que el estudio contribuya a estimaciones inferiores en la gran criba.

## Relevancia para P11
- Es la matriz de Kloosterman misma (entradas S(m,n;q)), no la transformada F(t) = Σ_x g(x) Kl(tx) de una función g arbitraria. Aun así, da el marco: la matriz de Kloosterman es esencialmente una involución (B² = qA), con espectro {0, ±q}. Esto sugiere que la «F depende solo de a·c» de P11 es consecuencia de la estructura conocida de B_q; el espectro de P11 con g(x)=x o g(0)=m SÍ sería nuevo respecto a este artículo (no se trata).
- La estructura de la DFT 2D de f(ij) en términos de S(·,·;p) es una identidad elemental (sumar sobre i con x = ij), por lo que cabe esperar que esté en la literatura de sumas exponenciales; no he encontrado una referencia explícita.

## Fiabilidad
**Media.** Preprint con demostraciones completas en la parte leída; no confirmo publicación revisada.
