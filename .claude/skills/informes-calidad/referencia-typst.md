# Chuleta de Typst para los informes formales

Plantilla: `informes/plantilla/b10.typ`. Compilación: `scripts/compilar_informe.py`.
Probado con typst-py 0.15.2; `scripts/test_informes.py` compila un ejemplo con todas las piezas.

## Esqueleto
```typst
#import "/informes/plantilla/b10.typ": *
#show: informe.with(
  titulo: [La DFT del cuadrado védico separa sus valores si $p >= 7$],
  subtitulo: [Resultados de P11 y P6],
  autores: ("Proyecto B10",),
  fecha: datetime(year: 2026, month: 12, day: 12),
  estado-doc: verificado,            // o dudoso, hipotesis…; none si mezcla estados
  resumen: [Pregunta. Método. Resultado con cifra y estado. Qué significa.],
  palabras-clave: ("DFT", "sumas de Gauss", "cuadrado védico"),
  titulo-corto: [DFT del cuadrado védico],   // cabecera de las páginas 2+
  indice: false,                     // true si pasa de unas 8 páginas
)

= Introducción
…
= Reproducibilidad
#reproducibilidad(rama: "investigacion/p11-…", commit: "001e034",
  scripts: ("scripts/p11_h20_c2prima.py",), datos: ("datos/p11_h20_c2prima.csv",),
  semillas: [20], versiones: [PARI 2.17.2, python-flint 0.9.0],
  verificacion: [`informes/2026-12-11-verificacion-h20.md`],
  grafo: ("hipotesis:h20-c2prima-valores-dft-distintos", "dato:teorema-c2-prima"))

#bibliography("/informes/referencias.bib", title: [Referencias], style: "ieee")
```
Las rutas empiezan por `/`: la raíz es el repositorio. El estilo `american-mathematical-society` no existe en Typst 0.15; usa `ieee`, que es numérico y sale en español.

## Piezas de la plantilla
| Pieza | Uso |
|---|---|
| Estados | `#verificado`, `#confirmada`, `#dudoso`, `#hipotesis`, `#conjetura-tag`, `#refutada`, `#erroneo`, o `#estado("dudoso")` |
| Enunciados | `#teorema(nombre: [C2′])[…] <teo-c2>`, y también `lema`, `corolario`, `proposicion`, `definicion`, `conjetura` y `observacion`. Se citan con `@teo-c2` |
| Demostración | `#demostracion[…]` (termina en □) |
| Resultado destacado | `#hallazgo(titulo: [..], est: "verificado")[…]`, uno o dos por informe |
| Aviso o limitación | `#nota[…]` |
| Números | `#num(0.166675, dec: 4)` da 0,1667; `#num(1420000000)` da 1 420 000 000 |

## Matemáticas (entre `$…$`; con espacios a los lados, en bloque)
- **Productos:** `i j` lleva espacio. `ij` se lee como una variable desconocida y da error.
- **Nombres de varias letras:** `"Rd"(n)` o `op("Rd")(n)`.
- **Subíndices y exponentes:** `x_(i j)`, `omega^(a i + c j)`, `sum_(u in U_n)`, `product_(p | m)`.
- **Divide:** `d divides n`; no divide: `d divides.not n`. Congruencia: `a equiv b mod m` o `(mod frak(q)^(p+3))`.
- **Conjuntos y letras:**
  - `ZZ[zeta_m]`, `FF_ell`, `QQ`, `frak(q)`;
  - `phi(n)` da φ y `phi.alt` da ϕ;
  - `overline(u)` (inverso), `floor(x)`, `abs(x)`, `gcd(a, c)`.
- **Fracciones:** `(m-1)/2`. Para una barra en línea, escapa la barra: `a\/b`.
- **Casos:** `$ F = cases(9 &"si" 9 divides n, n mod 9 &"en otro caso") $`.
- **Alinear:** `$ a &= b \ &= c $`.
- **Etiquetas:** una ecuación en bloque etiquetada (`$ … $ <eq-x>`) se cita con `@eq-x`. Todas las ecuaciones en bloque se numeran.

## Figuras y tablas
```typst
#figure(image("/informes/figuras/p11_huella.svg", width: 90%),
  caption: [Conclusión en la primera frase. Qué se muestra; n; script `scripts/…`.]) <fig-huella>

#figure(grid(columns: 2, gutter: 1em,
  image("/informes/figuras/x_1.svg"), image("/informes/figuras/x_2.svg")),
  caption: [(a) … (b) …]) <fig-par>

#figure(table(columns: 3, align: (left, right, center),
  table.header([Rueda], [Fracción], [Estado]),
  [6], [#num(1/3, dec: 4)], [#verificado],
  [30], [#num(4/15, dec: 4)], [#verificado]),
  caption: [Fracción de candidatos por rueda.]) <tab-ruedas>
```
- El pie de las tablas va encima y el de las figuras, debajo (lo pone la plantilla).
- Una tabla larga que deba partirse: escribe `#show figure: set block(breakable: true)` justo antes de esa tabla, dentro de un bloque `[...]`, y usa `table.header(…)` para que la cabecera se repita.
- Usa figuras en SVG (vectoriales). El PNG queda para el Markdown.

## Errores típicos
| Síntoma | Causa | Arreglo |
|---|---|---|
| `unknown variable: ij` | letras juntas en matemáticas | `i j` |
| Aparece un `#`, `$`, `@`, `<`, `*` o `_` donde no tocaba | carácter especial en el texto | escapa con `\#`, `\$`, `\@`, `\<`, `\*`, `\_` |
| «label does not exist» | `@x` sin `<x>`, o una etiqueta puesta en un texto suelto | pon la etiqueta justo después de la figura o la ecuación |
| `compilar_informe` dice «image() con ruta relativa, calculada…» | la ruta no es un literal `"/informes/figuras/<nombre>.<ext>"` | escribe la ruta absoluta y literal: una relativa compila, pero esquiva la comprobación de que la figura tiene script |
| `unknown font family` (un aviso, que cuenta como error) | una fuente que no está embebida | solo New Computer Modern, Libertinus Serif o DejaVu Sans Mono |
| `unknown symbol` con `angle.l` o `angle.r` | en Typst 0.15 esos símbolos se llaman de otra forma | usa `chevron.l` y `chevron.r` para ⟨ ⟩ |
| Fila suelta de una tabla en otra página | la tabla se ha partido | deja la figura sin partir, o pon `#pagebreak(weak: true)` antes |
