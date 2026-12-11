# Registro de cambios de skills y agentes

| Fecha | Archivo | Motivo (evidencia) | Cambio |
|---|---|---|---|
| 2026-12-10 | todas las skills y agentes | Configuración inicial del entorno | Creación |
| 2026-12-10 | analisis-matrices-color | La verificación del entorno dio a* = 7.7e-3 para el blanco con la matriz IEC de colour-science | Documentar el uso de la matriz derivada para validar con D65 |
| 2026-12-10 | CLAUDE.md, verificador | El usuario pide rigor en el método científico desde el inicio | Sección «Método científico» (preregistro, exploración/confirmación, modelo nulo, verificación con PARI/FLINT/gmpy2) |
| 2026-12-10 | CLAUDE.md | El usuario pide un proceso git profesional y autónomo | Sección «Control de versiones», hook .githooks/pre-commit |
| 2026-12-10 | CLAUDE.md, matematico, verificador, curador-grafo, investigador, validar_skills | El usuario instala los MCP Wolfram, memory y arXiv | Herramientas MCP en los agentes, reglas de uso y aviso de contenido no fiable; el validador acepta mcp__* |
| 2026-12-10 | CLAUDE.md (método) | El verificador detectó que las lecturas literales de H11/H12 se fijaron después de la etiqueta y que H11 c4/d2 contradecían a) | El script con todas las variables fijadas va dentro del commit prereg; comprobar la coherencia interna de las predicciones |
| 2026-12-10 | CLAUDE.md (regla 9 y dominio en el preregistro) | El usuario recordó que se busca utilidad además de novedad. El verificador de H14 encontró que el dominio k ≥ 1 no estaba declarado | Regla 9, novedad y utilidad frente a un método de referencia; el preregistro declara el dominio |
| 2026-12-10 | grafo-conocimiento-decisiones | Falso duplicado entre las etiquetas de las fuentes de verificación de H13 y H14 (similitud 0,98). Error de pyright con `**attrs` y `forzar` | Etiquetas distintivas, cambiar la etiqueta en lugar de forzar, patrón idempotente, `forzar` en posición |
| 2026-12-10 | curador-grafo | La descripción del espejo memory decía «desde cualquier proyecto» y name = etiqueta; la sincronización real usó name = id y el alcance es local | Corregido: alcance local, en git; name = id; incluye las hipótesis y los datos verificados principales |
| 2026-12-10 | verificador | Refutaciones literales de H11 y H12 por redacción; H14 sin dominio declarado | Comprobar el script en el commit prereg, la coherencia, el dominio y los bordes; clasificar la causa de las refutaciones literales |
| 2026-12-10 | matematico, investigador, analista-decisiones | Se busca novedad y utilidad (usuario) | Fórmulas exactas con dominio; buscar el método de referencia; criterios de novedad y utilidad |
| 2026-12-11 | verificador | H19: dominio sin W (la cláusula de q falla con W < b). H20: la vía (b) compartía F(t). H19: orden etiqueta/ejecución indecidible con git | Dominio en todos los parámetros libres; segunda vía con otra fórmula y regla de discrepancia; hora de inicio y hash del prereg en el CSV |
| 2026-12-11 | grafo-conocimiento-decisiones | Los merges p11 → p12 → p17 chocaban en grafo_conocimiento.json; un dato de H17 apoyaba y contradecía a la vez | Regla 6: `scripts/fusionar_grafo.py --git` (fusión a tres bandas, con tests). Regla 7: datos separados para apoyar y para contradecir |
