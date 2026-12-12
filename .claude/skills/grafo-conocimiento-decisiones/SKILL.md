---
name: grafo-conocimiento-decisiones
description: Mantener y consultar el grafo de conocimiento del proyecto (./grafo/grafo_conocimiento.json) y apoyar decisiones con matrices ponderadas y análisis de sensibilidad. Úsala al empezar una tarea (consultar lo que ya se sabe), al terminar una sesión de investigación (guardar lo aprendido), al elegir entre opciones y al redactar informes.
---

# Grafo de conocimiento y decisiones

Archivo canónico: `./grafo/grafo_conocimiento.json`, en formato node-link de networkx (`MultiDiGraph`, clave `edges`). Al guardarlo se exporta también `./grafo/grafo_conocimiento.graphml`.
Usa siempre el módulo `scripts/grafo.py` (con `./.venv/bin/python`), que valida tipos, detecta duplicados y fecha los cambios. No edites el JSON a mano.

## Esquema
**Tipos de nodo:** `concepto`, `dato`, `fuente`, `proyecto`, `pregunta`, `decision`, `opcion`, `criterio`, `hipotesis`.
**Tipos de arista** (dirección origen → destino):
| tipo | uso típico |
|---|---|
| `define` | concepto → concepto (o fuente → concepto) |
| `depende_de` | X → aquello de lo que depende |
| `apoya` / `contradice` | dato/hipotesis → hipotesis/opcion/pregunta |
| `deriva_de` | dato → dato o script del que se calcula |
| `cita` | dato/concepto → fuente |
| `evalua` | opcion → criterio (con atributos `puntuacion` y `evidencia`) |
| `elige` / `descarta` | decision → opcion |

Atributos de nodo: `tipo`, `etiqueta`, `descripcion`, `creado`, `modificado` (fechas ISO) y otros específicos. Una `fuente` lleva `url` y `fiabilidad` (alto/medio/bajo). Un `dato` lleva `valor` y `unidad`.

## Reglas
1. **Todo `dato` cita al menos una `fuente`.** `grafo.validar()` lo comprueba. Un resultado calculado cita su script como fuente, con `url: scripts/x.py`.
2. **Busca duplicados antes de añadir.** `g.buscar(texto)` hace coincidencia aproximada de etiquetas. `g.nodo(...)` rechaza un id existente o una etiqueta casi idéntica (similitud ≥ 0.9) del mismo tipo, salvo con `forzar=True`.
   - Usa **etiquetas distintivas** que nombren el paso o la hipótesis al principio. Por ejemplo, «Verificación P14 (RB⁻): informe y scripts», no «Informe y scripts de la verificación de H14», que choca con la de H13 (similitud 0,98).
   - Ante un falso duplicado, **cambia la etiqueta**. No uses `forzar`.
   - Los scripts de sesión son idempotentes: si el id existe, `g.actualizar(...)`; si no, `g.nodo(...)`. Con `**attrs` tipado, pasa `forzar` en posición (`g.nodo(id_, tipo, etiqueta, False, **attrs)`) para que pyright no lo confunda con un atributo.
3. Lo que no está confirmado es una `hipotesis`, no un `dato`. Cuando el verificador lo confirme, se crea el `dato` y una arista `apoya`.
4. Las contradicciones se modelan con aristas `contradice`, nunca borrando información.
5. Cada cambio se fecha automáticamente.
6. **Merges entre ramas:** si `grafo_conocimiento.json` entra en conflicto, ejecuta `.venv/bin/python -m scripts.fusionar_grafo --git`, que fusiona a tres bandas por nodo y por arista y regenera el `.graphml`. Después, `git add grafo/`. No resuelvas el JSON a mano. Si informa de CONFLICTOS (un mismo atributo cambiado distinto en las dos ramas), decide el valor y vuelve a ejecutar el script de sesión correspondiente.
7. Un mismo `dato` no debe `apoyar` y `contradecir` a la misma hipótesis: usa dos datos, por ejemplo uno para C1 confirmada y otro para C2 refutada.

## Uso
```python
from scripts.grafo import Grafo

g = Grafo.cargar()
g.buscar("delta E")  # antes de añadir
g.nodo("fuente:cie-15-2018", "fuente", "CIE 15:2018 Colorimetry", url="...", fiabilidad="alto")
g.nodo("dato:umbral-de00", "dato", "Umbral ΔE00 perceptible ≈ 1", valor=1.0, unidad="ΔE00")
g.arista("dato:umbral-de00", "fuente:cie-15-2018", "cita")
g.guardar()  # valida + JSON + GraphML
```

## Consultas
- `g.vecindad(nodo, radio=2)`: `nx.ego_graph` sin dirección (subgrafo relevante).
- `g.camino(a, b)`: `nx.shortest_path` sin dirección (cómo se conectan dos ideas).
- `g.centrales(k)`: centralidad de intermediación y de grado (conceptos clave).
- `g.comunidades()`: Louvain (`python-louvain`) sobre la proyección no dirigida (temas).
- `g.contradicciones()`: todas las aristas `contradice`.
- `g.resumen()`: recuento por tipo.

## Decisiones
1. Crea `decision`, sus `opcion` y sus `criterio`. Cada `opcion` y cada `criterio` lleva el atributo `decision="<id de la decisión>"`. Los criterios llevan un **peso explícito** (`peso`), que se normaliza para sumar 1.
   ```python
   g.nodo("criterio:coste", "criterio", "Coste", peso=3, decision="decision:x")
   g.arista("opcion:a", "criterio:coste", "evalua", puntuacion=8, evidencia=["dato:..."])
   ```
2. Puntúa cada opción frente a cada criterio (escala 0–10) con una arista `evalua` cuyo atributo `evidencia` apunte a nodos `dato` o `fuente`.
3. `g.matriz_decision(decision)` devuelve un DataFrame con las puntuaciones, el total ponderado y el ranking.
4. `g.sensibilidad(decision, delta=0.2)` mueve cada peso un ±20 % (y renormaliza) e indica si cambia la opción ganadora.
5. Busca argumentos en contra de la opción favorita (abogado del diablo).
6. **La decisión final la toma el usuario.** Solo cuando la confirme se registran `elige`/`descarta` con la fecha y el motivo.

## Informes (`./informes/AAAA-MM-DD-<slug>.md`)
Estructura obligatoria:
1. **Contexto**: proyecto, preguntas y alcance.
2. **Hallazgos con fuentes**: cada afirmación con su fuente (`[n]`) y estado (VERIFICADO / DUDOSO).
3. **Análisis**: cálculos (con enlace al script), figuras y matriz de decisión.
4. **Recomendación**: con el grado de confianza.
5. **Riesgos**: supuestos, sensibilidad, lagunas y preguntas abiertas.
Termina con la lista de fuentes y los ids de nodo del grafo usados.

## Al cerrar cada sesión de investigación
`g.guardar()` y comprobar que `g.validar()` no devuelve problemas. Añade al informe o al resumen de la sesión qué nodos se han creado.
