---
name: informes-calidad
description: Redactar y revisar informes de investigación de calidad para difundirlos. Cubre la estructura, una redacción clara, figuras con el estilo común (paleta distinguible con protanopía y deuteranopía; tritanopía e impresión en gris, con doble codificación), tablas, fórmulas, referencias y el PDF formal con la plantilla Typst del proyecto. Úsala al escribir o revisar cualquier informe de ./informes/, al hacer una figura para un informe o al preparar un documento para difundir o publicar.
---

# Informes de calidad

Un informe es bueno si un matemático que no conoce el proyecto entiende en 2 minutos qué se ha encontrado, cuánta confianza merece y cómo reproducirlo.

## 1. Dos formatos, un mismo estándar
| | Informe de trabajo | Informe formal |
|---|---|---|
| Para | el equipo: cierre de un paso o una verificación | difusión: colegas, revisores, una publicación |
| Formato | Markdown `informes/AAAA-MM-DD-<slug>.md`, figuras PNG | Typst `informes/AAAA-MM-DD-<slug>.typ` → PDF con el mismo nombre, figuras SVG |
| Cuándo | al cerrar cada paso | cuando una línea tiene resultados VERIFICADOS y el usuario quiere difundirlos |

Los dos siguen las secciones 2 a 7. Las verificaciones (`*-verificacion-*.md`) siguen en Markdown.

## 2. Antes de escribir: lector, mensaje y material
1. **Lector.** Por defecto, un matemático que no es especialista en el proyecto. Pregúntate qué sabe ya.
2. **Mensaje.** Escribe en 3 frases lo que el lector debe recordar. Si no cabe en 3 frases, el mensaje aún no está claro.
3. **Material.** Reúne:
   - los nodos del grafo y su estado;
   - los informes de verificación;
   - `informes/definiciones-formales.md`, para la notación;
   - los CSV de `datos/`;
   - las fichas de `fuentes/`.

   Cada cifra sale de un archivo que se puede citar.
4. **Estado de cada afirmación.**
   - VERIFICADO: va como hallazgo.
   - DUDOSO: aparece señalado y con su motivo.
   - ERRÓNEO: solo en Limitaciones, como error detectado y corregido.
   - Sin estado conocido: se trata como DUDOSO.

## 3. Estructura de un informe de resultados
1. **Título informativo:** dice el resultado, no el tema. «La DFT del cuadrado védico separa sus valores si p ≥ 7», no «Estudio de la DFT».
2. **Resumen** de 150 palabras como máximo, con palabras clave. Contiene la pregunta, el método, el resultado principal con su cifra y su estado, y lo que significa.
3. **Introducción:**
   - la pregunta y por qué importa;
   - lo que ya se sabía, en la literatura y en el proyecto;
   - lo que aporta el informe y lo que queda fuera.
4. **Definiciones y notación:** solo las que se usan, y las mismas que en `definiciones-formales.md`.
5. **Resultados.** Cada resultado tiene:
   - un enunciado (teorema, proposición o conjetura) con su estado;
   - su evidencia: una demostración, o un experimento con su modelo nulo, su intervalo y la corrección por comparaciones múltiples;
   - una figura o una tabla, si ayuda.
6. **Discusión:**
   - la novedad frente a la literatura;
   - la utilidad frente al método de referencia (regla 9), con la cifra de la comparación;
   - los resultados negativos, con el mismo peso que los positivos.
7. **Limitaciones:** supuestos, dominio, fuentes débiles y preguntas abiertas.
8. **Conclusiones:** una respuesta directa a cada pregunta, con su nivel de confianza. Las decisiones pendientes las toma el usuario.
9. **Reproducibilidad** (`#reproducibilidad`): rama, commit, scripts, datos, semillas, versiones, informe de verificación y los ids de los nodos del grafo usados (`grafo:`). En Markdown, una lista final con esos ids y la fiabilidad de cada fuente.
10. **Referencias** numeradas, desde `informes/referencias.bib`. La fiabilidad de cada una está en su ficha de `fuentes/`.

## 4. Redacción
- Una idea por párrafo, y la primera frase dice cuál es. Frases cortas y en voz activa.
- Primero el resultado y después el detalle: en el resumen, en cada sección y en cada párrafo.
- Cada símbolo se define la primera vez que aparece, y la notación no cambia a mitad del texto.
- Cifras:
  - coma decimal y espacio fino para los miles a partir de 5 cifras (12 345);
  - unidades siempre;
  - una precisión acorde con la incertidumbre: no escribas 0,166 675 si el IC es ± 0,000 4;
  - en Typst, `#num(x, dec: 4)`.
- Distingue a simple vista lo **demostrado**, lo **confirmado con datos nuevos**, lo **observado** y lo **conjeturado**. Una comprobación numérica nunca «demuestra».
- Sin adjetivos vacíos («notable», «sorprendente»), sin relleno y sin repetir el resumen en las conclusiones.
- Explica en una frase el porqué de cada paso que no sea evidente: «la excepción p = 5 se debe a…».

## 5. Figuras
Cada figura responde a una pregunta, y su pie da la respuesta.
1. **La forma según la tarea** (método de la skill dataviz):

   | Tarea | Forma |
   |---|---|
   | Comparar magnitudes | barras o puntos |
   | Evolución | líneas |
   | Distribución | histograma o ECDF |
   | Relación entre dos variables | dispersión |
   | Matriz | mapa de calor con barra de color |
   | Una sola cifra | no es una figura: va en el texto |
2. **Siempre con un script.** Va en `scripts/figuras_<slug>.py`, lee de `datos/*.csv` y guarda con `guardar(fig, "<slug>_<n>")`, que genera `informes/figuras/<slug>_<n>.svg` y `.png`. No hay figuras hechas a mano, y la semilla se fija si hay aleatoriedad.
3. **Estilo común.** `from scripts.informes_estilo import figura, guardar, ejes_es, etiqueta_final, PALETA, MARCADORES, LINEAS, CMAP_SECUENCIAL, CMAP_DIVERGENTE`. Usa `figura(1.0)` para una figura a toda página y `figura(0.5)` para dos lado a lado. Guarda con `guardar(fig, "<nombre>")`, con el nombre literal, y cítala en el informe con la ruta literal `"/informes/figuras/<nombre>.svg"`: `compilar_informe` rechaza las rutas relativas o calculadas y las figuras sin script.
4. **El color según su función:**
   - categórico: `PALETA` en su orden fijo, sin reordenarla ni repetir colores;
   - secuencial (magnitud): la rampa azul;
   - divergente (azul, gris, rojo): solo si el cero tiene sentido;
   - nunca un arcoíris (jet, hsv);
   - como máximo, 3 series en una dispersión y 8 en un gráfico de líneas. Si hay más, usa paneles.
5. **Doble codificación:** color y tipo de línea (el ciclo por defecto), o color y `marker=MARCADORES[i]` en los gráficos de puntos. Con 4 series o menos, rotúlalas directamente con `etiqueta_final`. La figura tiene que leerse en gris.
6. **Ejes** con nombre y unidad, en formato español (`ejes_es`) y con un solo eje y: nunca dos escalas. Usa escala logarítmica si el rango supera 2 órdenes de magnitud, y dilo en el pie.
7. **Sin título dentro de la figura:** el mensaje va en el pie. Los paneles se rotulan «(a)», «(b)».
8. **Una referencia visible** (el modelo nulo, una banda de confianza o una línea de referencia como 1/6) si la afirmación es «más de lo esperado».
9. **Un pie que se entienda solo.** La primera frase es la conclusión; después vienen lo que se muestra, n, el modelo nulo y el script. Por ejemplo: «La raíz digital de los primos se reparte por igual entre sus 6 valores posibles. Primos de 5 a 10⁷ (n = 664 577); barras: IC del 95 %; línea: 1/6. Script: `scripts/…`.»
10. **Lo simulado se marca como simulado** en la propia figura.

## 6. Tablas y fórmulas
- **Tablas,** solo si el lector necesita los valores exactos. Para mostrar una tendencia, haz una figura.
  - Números alineados a la derecha (`align: (left, right, …)`) y con los mismos decimales en cada columna.
  - Las unidades van en la cabecera.
  - El estado, con `#verificado`, `#dudoso`, etc.
- **Fórmulas** en matemáticas de Typst, numeradas solo si se citan.
  - Para los enunciados: `#teorema`, `#lema`, `#definicion`, `#conjetura`… y `#demostracion`.
  - La chuleta de sintaxis y los errores típicos están en `referencia-typst.md`, en esta misma carpeta.

## 7. Compilar y revisar (obligatorio antes de entregar)
```bash
.venv/bin/python -m scripts.compilar_informe informes/AAAA-MM-DD-<slug>.typ --png <scratchpad>/revision
```
El script falla si hay avisos de Typst, figuras sin script o marcas TODO, XXX o «??». Después, **mira cada página** (Read sobre los PNG) y repasa la lista:
- [ ] El título y el resumen dicen el resultado, y el resumen no pasa de 150 palabras.
- [ ] Las cifras del texto coinciden con su CSV o su script: comprueba al menos 3 al azar.
- [ ] Cada afirmación tiene su estado. Nada ERRÓNEO aparece como hallazgo, y lo DUDOSO está señalado y con su motivo.
- [ ] Cada figura y cada tabla se citan en el texto, caben en la página y su pie da la conclusión.
- [ ] No hay texto solapado, cortado ni desbordado, ni tablas partidas que dejen una fila suelta, ni páginas casi vacías antes de una figura.
- [ ] Las referencias cruzadas están resueltas y la bibliografía está completa.
- [ ] La novedad y la utilidad tienen respuesta, con la cifra frente al método de referencia.
- [ ] El bloque de reproducibilidad está completo.
- [ ] Ortografía y tildes revisadas, y notación igual que en `definiciones-formales.md`.

## 8. Entrega
- Commit `docs(informes): …` con el .typ, el PDF, las figuras (.svg y .png) y su script. El PDF se versiona porque es lo que se difunde.
- Nada se publica fuera del repositorio sin que lo decida el usuario.
