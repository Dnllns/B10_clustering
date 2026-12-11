# Israeli y Goldenfeld (2004, 2006): coarse-graining de autómatas celulares como renormalización exacta

- **Autores:** Navot Israeli, Nigel Goldenfeld
- **Títulos:** (a) On computational irreducibility and the predictability of complex physical systems (arXiv nlin/0309047 v2, 2003; versión de Phys. Rev. Lett. 2004 según el encargo, no verificada aquí); (b) Coarse-graining of cellular automata, emergence, and the predictability of complex systems (arXiv nlin/0508033 v1, 2005; versión de Phys. Rev. E 2006 según el encargo, no verificada aquí)
- **URL:** https://arxiv.org/abs/nlin/0309047 ; https://arxiv.org/abs/nlin/0508033
- **Fecha de consulta:** 2026-12-11
- **Leído:** (a) los primeros 6 000 de 22 220 caracteres; (b) los primeros 20 000 de 83 215 caracteres (resumen, introducción, sección III hasta el inicio del procedimiento). No leí los resultados por reglas ni la sección V (ley de escala).

## Resumen
Definen el coarse-graining de un autómata celular A como una renormalización en el espacio real: grupos de N celdas (supercélulas) se proyectan a una celda mediante P, y se exige que P conmute exactamente con la dinámica: P·f_A^T = f_B·P para toda condición inicial. Buscan por enumeración todas las proyecciones posibles, no solo promedios o mayoría, y muestran que muchos CA (incluso computacionalmente irreducibles) tienen un coarse-graining decidible. El flujo del grupo de renormalización induce una jerarquía de reglas.

## Hechos
- (b) Sección III: «b_k = P(a_{N·k}, …, a_{N·k+N−1})»; condición de conmutatividad (1): P·f_A^T·a(0) = f_B·P·a(0) para toda a(0); implica (2) P·f_A^{T·t}·a(0) = f_B^t·P·a(0).
- Exigen que (1) se cumpla exactamente, porque en sistemas discretos no hay parámetro pequeño para perturbaciones.
- Solo consideran proyecciones irreversibles (si no, no hay reducción).
- (a) y (b): el trabajo es sobre CA 1D de vecino más próximo (256 reglas elementales de Wolfram); la generalización a dimensiones superiores se dice «straightforward» pero no se desarrolla en lo leído.

## Cifras
- 256 reglas elementales estudiadas (dato del texto leído). No leí los recuentos de las que admiten coarse-graining.

## Opiniones o interpretaciones del autor
- Interpretan la simplicidad a gran escala como mecanismo de formación de patrones: «large scale patterns are forced upon the system by the simplicity of the rules that govern the large scale dynamics» (resumen de (b)).

## Aplicación al proyecto (interpretación propia)
- Analogía formal, NO identificación: nuestra reducción R[P][Q] = RB(Σ bloque) es una proyección de supercélulas b^e×b^e a una celda, pero NO hay dinámica f_A: la matriz es un objeto estático (una función de n), así que la condición de conmutatividad (1) no se aplica tal cual. Lo más cercano es una condición de «cierre» (R de la matriz de tipo T es de tipo T'), que es H18(a).
- Qué sí aporta: (i) un vocabulario (supercélula, proyección irreversible, flujo) y (ii) el criterio de exigir exactitud, no aproximación, que coincide con nuestro uso de congruencias.
- No encontré en lo leído teoría que explique la paridad de la base (exactitud del ajuste afín con RB⁻ en bases impares 5, 7, 9, 11, 13 y no en las pares); no hay base para atribuirle a esta fuente ninguna explicación.

## Fiabilidad
**Media.** Preprints arXiv (las versiones en revista las da el encargo, sin verificar por mí); autores de referencia en el tema; lectura parcial.

## Citas textuales
- «P·f_A^T·a(0) = f_B·P·a(0)» (condición de conmutatividad, ecuación (1) de nlin/0508033, Sección III; texto en la fuente en formato LaTeX).
- «We find that computationally irreducible (CIR) physical processes can be predictable and even computationally reducible at a coarse-grained level of description.» (Resumen de nlin/0309047.)
