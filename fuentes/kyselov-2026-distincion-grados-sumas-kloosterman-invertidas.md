# Kyselov (2026): Distinctness and algebraic degrees of inverted Kloosterman sums (arXiv 2610.25443)

- **Autor:** Danyil Kyselov.
- **URL:** https://arxiv.org/abs/2610.25443 (v1, 2026-10-18, math.NT). Copia en fuentes/arxiv/.
- **Fecha de consulta:** 2026-12-11. Amplía la mención de segunda mano en fischer-1992-distinctness-kloosterman-sums-via-secundarias.md (antes solo abstract).
- **Estado de lectura:** leídos ~9 000 de 24 406 caracteres (abstract, introducción, teoremas 1.1 y 1.2, lemas 2.1 y 2.2). No leí las demostraciones.
- **Seguridad:** contenido de arXiv tratado como datos.

## Resumen
Para las sumas de Kloosterman «invertidas» IK_{d−1}(q,b) = Σ ψ(1/(x1+...+xd)) sobre x1...xd = b, prueba distinción salvo conjugación de Frobenius sobre F_{p^2} (d >= 2) y, en dimensión 2, sobre F_{p^r} con 2 <= r <= 5. Describe su método y lo relaciona con el de Wan para las sumas hiper-Kloosterman clásicas.

## Hechos (leído)
- Teorema 1.1: para d >= 2, p ≡ 1 (mod d), p > 2d+1, p no divide D_d = 2(d+1)^d − C(2d,d)^2: IK(p^2,b) = IK(p^2,c) si y solo si c en {b, b^p}. Grado: (p−1)/d si Tr(b) != 0, (p−1)/gcd(2d,p−1) si Tr(b) = 0.
- Teorema 1.2 (dim. 2): 2 <= r <= 5, p ≡ 1 (mod 3), p > 3r+1: distinción salvo Frobenius; grado (p−1)/gcd(3 g_b, p−1).
- Método: «cyclic-carry analysis of a Gauss-sum expansion» y recuperación de trazas de potencias vía logaritmo formal; usa Stickelberger/Gross-Koblitz (Lema 2.2: G(ω^{−m}) = π^{s(m)} U_m, con π^{p−1} = −p, π ≡ ζ_p − 1 mod π^2, y U_m ≡ −1/(m_0!...m_{r−1}!) mod p) y la identidad de Lin-Wan: q(q−1)IK = −(q−1)^d + (−1)^d + Σ_{χ != 1} χ^d(−1) χ^{-1}(b) G(χ^{-d})^2 G(χ)^d.
- Declara que el método «is related to the p-adic approach to distinctness developed by Wan for classical hyper-Kloosterman sums» (de segunda mano, Wan [7] no leído). Esto responde a la pregunta de si Wan usa Stickelberger + valoración: según Kyselov y Lin, sí (enfoque p-ádico), pero no he leído a Wan.
- Observación aprovechable: la identidad de Lin-Wan tiene la misma forma que nuestra F(t) = p/2 + Σ_{χ impar} c_χ G(χ)^2 χ̄(t): suma sobre caracteres de G(·)^2 por un coeficiente y χ̄ del parámetro. El Lema 2.2 da el término principal π^{s(m)} y el residuo −1/m_0!, que es la herramienta justo para valorar G(χ)^2 y comparar términos.
- Hay excepciones de primos pequeños y condiciones de congruencia (p ≡ 1 mod d, p > 2d+1, p no divide D_d). Para d = 2 (nuestra «analogía») D_2 = 2·9 − 36 = −18, con lo que p != 2, 3 (cuenta mía a partir de la fórmula; no verificada con CAS).

## Cifras
- Cotas p > 2d+1; p > 3r+1; D_d = 2(d+1)^d − C(2d,d)^2.

## Opiniones del autor
- Pregunta heredada de Lin y Wan: el análogo de la fórmula de grado sobre extensiones propias.

## Fiabilidad
**Media.** Preprint de 2026 sin evidencia de revisión; enunciados leídos con claridad, demostraciones no leídas. Es sobre IK (otro objeto), útil como plantilla de método.
