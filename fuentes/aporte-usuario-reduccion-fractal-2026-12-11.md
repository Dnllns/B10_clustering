# Aporte del usuario: reducción por bloques de la supermatriz y propiedades fractales (2026-12-11)

- **Autor:** el usuario (intuición propia).
- **Fecha:** 2026-12-11
- **Ubicación:** conversación de la sesión.
- **Fiabilidad:** baja como evidencia; alta como origen de hipótesis.

## Afirmación
«Aplicando RB a cada matriz de la supermatriz aparecen propiedades fractales en la nueva matriz generada, resultado de la reducción.»

## Operacionalización (propuesta del proyecto)
- **Reducción por bloques.** R[P][Q] = red(B_{P,Q}) = RB(Σ_{i,j} RB(B_{P,Q}[i][j])), que es `reduce_matrix` del notebook y `reducir` del motor.
- **«Fractal», en dos sentidos medibles:**
  1. **Autosemejanza:** R coincide, quizá salvo un cambio afín de valores x ↦ αx + β (mod m), con la matriz del mismo tipo una escala más arriba. Al iterar la reducción se repite.
  2. **Dimensión fraccionaria:** la dimensión de conteo de cajas de los conjuntos de nivel (por ejemplo, las celdas con valor m) es menor que 2.
