---
name: mantenimiento-skills
description: Revisar, actualizar y optimizar las skills (.claude/skills/) y los subagentes (.claude/agents/) del proyecto según lo aprendido y las nuevas necesidades de la investigación. Úsala al cerrar una sesión o un tema, cuando el verificador detecte un error que se repite, cuando el usuario corrija la forma de trabajar, al adoptar una librería o un método nuevo, o cuando aparezca una tarea recurrente que no cubre ninguna skill.
---

# Mantenimiento y optimización de skills y agentes

Las skills y los agentes son la "memoria procedimental" del proyecto, del mismo modo que el grafo es la memoria declarativa. Deben evolucionar con la investigación, pero de forma trazable y sin crecer sin control.

## 1. Cuándo revisar (disparadores)
- **Un error recurrente**: el verificador marca como ERRÓNEO o DUDOSO algo por una causa que una regla habría evitado.
- **Una corrección del usuario** sobre cómo trabajar: es la señal más fuerte.
- **Un método, librería o versión nuevos**: un cambio de API, una función obsoleta o una alternativa mejor medida.
- **Una tarea recurrente sin cobertura**: si se hace lo mismo en 2 o más sesiones, es candidata a skill nueva o a una sección nueva.
- **Una regla que no se cumple o que molesta**: si una regla se salta de forma sistemática, o está mal o sobra.
- **Un cierre de tema o de sesión**: una revisión breve de qué ha funcionado y qué no.

## 2. Reunir evidencia antes de cambiar nada
- Revisa la conversación o sesión, los informes del verificador, los informes de `./informes/` y las decisiones y contradicciones del grafo (`g.contradicciones()`).
- Para cada cambio propuesto, anota: el problema observado (con un ejemplo concreto), el archivo afectado y el cambio mínimo que lo evitaría.
- Comprueba con Grep si la regla ya existe en otra skill, en un agente o en `CLAUDE.md`. Si existe, se mueve o se aclara, no se duplica.

## 3. Principios de edición
1. **Cambio mínimo y concreto**: mejor una regla accionable con un ejemplo que un párrafo genérico.
2. **Una fuente de verdad**: el procedimiento detallado vive en la skill. Los agentes la referencian y no la copian. `CLAUDE.md` contiene solo reglas globales y el flujo.
3. **La description manda**: es lo que decide cuándo se activa la skill o el agente. Debe decir *qué hace* y *cuándo usarlo*, con palabras que el usuario usaría. Si una skill no se activa cuando debería, corrige primero la description.
4. **Concisión**: una skill debería caber en unas 150 líneas. Si crece más, divídela o mueve el material de referencia a archivos anexos dentro de su carpeta (`referencia.md`) y enlázalos.
5. **Ejemplos que se ejecutan**: el código de las skills debe funcionar con las versiones instaladas. Si referencia funciones de `scripts/`, esas funciones deben existir y tener tests.
6. **Borrar también es optimizar**: elimina las reglas obsoletas, redundantes o que nunca se aplican.
7. **Agentes**: mantén `tools` en el mínimo necesario (el verificador no escribe) y `model` acorde con la dificultad (opus para razonamiento y verificación, sonnet para tareas mecánicas o de búsqueda).

## 4. Proceso
1. Prepara la propuesta: una lista de cambios con el formato *archivo → problema → cambio*, y el diff resumido.
2. **Pide la aprobación del usuario** antes de crear una skill o un agente nuevos, de cambiar el flujo de investigación o de eliminar reglas. Las correcciones menores (erratas, rutas, ejemplos rotos, descriptions más precisas) pueden aplicarse directamente, siempre que se informe de ellas.
3. Aplica los cambios.
4. **Valida**: `.venv/bin/python scripts/validar_skills.py`. Comprueba el frontmatter, los campos obligatorios, las herramientas y modelos válidos, la longitud mínima de los prompts y que existan las rutas citadas. Después `.venv/bin/ruff format --check .`, porque ruff también formatea los bloques de código de los Markdown, y `.venv/bin/pytest -q` si se ha tocado `scripts/`.
5. **Registra** el cambio en `.claude/skills/REGISTRO.md`: fecha, archivo, motivo (con la evidencia) y cambio.
6. Si el cambio refleja una decisión de método relevante, pide a `curador-grafo` que la añada al grafo como `decision` (y el usuario la confirma).
7. Recuerda al usuario que los agentes nuevos o renombrados pueden necesitar reiniciar la sesión o ejecutar `/agents` para cargarse.

## 5. Revisión periódica (cada tema cerrado o unas 5 sesiones)
- ¿Qué skills y agentes se han usado realmente? Los que no, ¿sobran o tienen mal la description?
- ¿Hay solapamiento entre skills o agentes?
- ¿Siguen siendo válidas las versiones citadas? Ejecuta `scripts/verificar_entorno.py` y `cargo test`.
- Entrega un resumen corto al usuario: qué se ha cambiado, qué se propone y qué se ha descartado.
