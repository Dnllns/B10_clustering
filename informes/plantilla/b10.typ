// Plantilla de los informes formales del proyecto B10 (Typst ≥ 0.13).
// Uso, en informes/AAAA-MM-DD-<slug>.typ:
//   #import "/informes/plantilla/b10.typ": *
//   #show: informe.with(titulo: [...], resumen: [...], ...)
// Compilar: .venv/bin/python -m scripts.compilar_informe informes/AAAA-MM-DD-<slug>.typ
// Reglas de uso: .claude/skills/informes-calidad/SKILL.md

// ---------------------------------------------------------------- colores (paleta del proyecto)
#let tinta = rgb("#191919")
#let tinta-sec = rgb("#5c5c5c")
#let acento = rgb("#1757ac") // azul 600 de la rampa secuencial
#let fondo-suave = rgb("#f4f7fb")
#let regla = rgb("#9a9a9a")

// Estado de verificación: color Y texto (nunca solo color; se lee igual en gris).
#let _estados = (
  verificado: (rgb("#006c10"), "VERIFICADO"),
  confirmada: (rgb("#006c10"), "CONFIRMADA"),
  dudoso: (rgb("#9a5b00"), "DUDOSO"),
  hipotesis: (rgb("#4b3aa8"), "HIPÓTESIS"),
  conjetura: (rgb("#4b3aa8"), "CONJETURA"),
  refutada: (rgb("#b3261e"), "REFUTADA"),
  erroneo: (rgb("#b3261e"), "ERRÓNEO"),
)
#let estado(clave) = {
  let (color, texto) = _estados.at(clave)
  box(
    inset: (x: 3pt, y: 0pt),
    outset: (y: 2pt),
    radius: 2pt,
    stroke: 0.6pt + color,
    text(size: 0.72em, weight: "bold", fill: color, tracking: 0.03em, font: "New Computer Modern", texto),
  )
}
#let verificado = estado("verificado")
#let confirmada = estado("confirmada")
#let dudoso = estado("dudoso")
#let hipotesis = estado("hipotesis")
#let conjetura-tag = estado("conjetura")
#let refutada = estado("refutada")
#let erroneo = estado("erroneo")

// ---------------------------------------------------------------- números a la española
// #num(1234567.891, dec: 2) → 1 234 567,89 ; #num(0.25) → 0,25 ; #num(-3) → −3
#let num(x, dec: none) = {
  let v = if dec == none { x } else { calc.round(x, digits: dec) }
  let s = if dec == none { str(calc.abs(v)) } else {
    let base = str(calc.abs(v))
    let partes = base.split(".")
    let frac = if partes.len() > 1 { partes.at(1) } else { "" }
    if dec > 0 { partes.at(0) + "." + frac + "0" * (dec - frac.len()) } else { partes.at(0) }
  }
  let partes = s.split(".")
  let ent = partes.at(0)
  let grupos = ()
  if ent.len() > 4 {
    let i = ent.len()
    while i > 0 {
      grupos.insert(0, ent.slice(calc.max(0, i - 3), i))
      i -= 3
    }
    ent = grupos.join(sym.space.thin)
  }
  let r = if partes.len() > 1 { ent + "," + partes.at(1) } else { ent }
  if v < 0 { sym.minus + r } else { r }
}

// ---------------------------------------------------------------- enunciados numerados
// teorema, lema, corolario, proposicion, definicion, conjetura, observacion.
// Uso: #teorema(nombre: [C2′])[Enunciado.] <teo-c2>   y luego @teo-c2.
#let _enunciado(kind, supl, color) = (nombre: none, cuerpo) => figure(
  kind: kind,
  supplement: supl,
  numbering: "1",
  outlined: false,
  caption: nombre,
  cuerpo,
)
#let teorema = _enunciado("teorema", [Teorema], acento)
#let lema = _enunciado("lema", [Lema], acento)
#let corolario = _enunciado("corolario", [Corolario], acento)
#let proposicion = _enunciado("proposicion", [Proposición], acento)
#let definicion = _enunciado("definicion", [Definición], tinta)
#let conjetura = _enunciado("conjetura", [Conjetura], rgb("#4b3aa8"))
#let observacion = _enunciado("observacion", [Observación], tinta-sec)
#let _colores-enunciado = (
  teorema: acento,
  lema: acento,
  corolario: acento,
  proposicion: acento,
  definicion: tinta,
  conjetura: rgb("#4b3aa8"),
  observacion: tinta-sec,
)

#let demostracion(cuerpo) = block(width: 100%, above: 0.6em, below: 1em)[
  #emph[Demostración.] #cuerpo #h(1fr) $square$
]

// Resultado clave destacado (uno o dos por informe, no más).
#let hallazgo(titulo: none, est: none, cuerpo) = block(
  width: 100%,
  fill: fondo-suave,
  inset: 9pt,
  radius: 3pt,
  stroke: (left: 2.5pt + acento),
  breakable: false,
)[
  #if titulo != none or est != none [
    #text(weight: "bold", fill: acento, titulo) #if est != none { h(0.4em); estado(est) }
    #v(-0.2em)
  ]
  #cuerpo
]

// Nota al margen del argumento (limitaciones, avisos).
#let nota(cuerpo) = block(width: 100%, inset: (x: 9pt, y: 6pt), stroke: 0.5pt + regla, radius: 3pt)[
  #set text(size: 0.92em)
  #cuerpo
]

// ---------------------------------------------------------------- reproducibilidad
#let reproducibilidad(rama: none, commit: none, scripts: (), datos: (), semillas: none, versiones: none, verificacion: none, grafo: ()) = {
  let filas = ()
  if rama != none { filas += ([Rama], raw(rama)) }
  if commit != none { filas += ([Commit], raw(commit)) }
  if scripts.len() > 0 { filas += ([Scripts], scripts.map(raw).join(linebreak())) }
  if datos.len() > 0 { filas += ([Datos], datos.map(raw).join(linebreak())) }
  if semillas != none { filas += ([Semillas], semillas) }
  if versiones != none { filas += ([Versiones], versiones) }
  if verificacion != none { filas += ([Verificación], verificacion) }
  if grafo.len() > 0 { filas += ([Nodos del grafo], grafo.map(raw).join(linebreak())) }
  block(width: 100%, breakable: false, table(
    columns: (auto, 1fr),
    stroke: none,
    inset: (x: 4pt, y: 3pt),
    fill: none,
    table.hline(stroke: 0.8pt + tinta),
    ..filas.map(c => text(size: 0.88em, c)),
    table.hline(stroke: 0.8pt + tinta),
  ))
}

// ---------------------------------------------------------------- documento
#let informe(
  titulo: [Título],
  subtitulo: none,
  autores: ("Proyecto B10",),
  fecha: datetime.today(),
  estado-doc: none,
  resumen: none,
  palabras-clave: (),
  titulo-corto: none,
  indice: false,
  cuerpo,
) = {
  set document(title: titulo, author: autores, date: fecha)
  set text(lang: "es", region: "es", font: "New Computer Modern", size: 10.5pt, fill: tinta)
  set par(justify: true, leading: 0.62em, spacing: 0.95em)
  set page(
    paper: "a4",
    margin: (x: 2.5cm, top: 2.6cm, bottom: 2.4cm),
    header: context {
      if here().page() > 1 {
        set text(size: 8.5pt, fill: tinta-sec)
        [Proyecto B10 #h(1fr) #if titulo-corto != none { titulo-corto } else { titulo }]
        v(-0.45em)
        line(length: 100%, stroke: 0.4pt + regla)
      }
    },
    footer: context {
      set text(size: 8.5pt, fill: tinta-sec)
      h(1fr)
      [#counter(page).display() / #counter(page).final().first()]
      h(1fr)
    },
  )
  set heading(numbering: "1.1")
  show heading: set text(fill: tinta)
  show heading.where(level: 1): it => {
    set text(size: 13pt, weight: "bold")
    v(0.9em)
    it
    v(0.35em)
  }
  show heading.where(level: 2): set text(size: 11pt, weight: "bold")
  show heading.where(level: 3): set text(size: 10.5pt, weight: "bold", style: "italic")

  set math.equation(numbering: "(1)")
  show link: set text(fill: acento)
  show ref: set text(fill: acento)
  show raw: set text(font: "DejaVu Sans Mono", size: 0.9em)
  set list(indent: 0.6em, marker: ([•], [–]))
  set enum(indent: 0.6em)

  // Figuras: pie debajo; tablas: pie encima. Pie en tamaño menor, etiqueta en negrita.
  set figure(gap: 0.7em)
  show figure.where(kind: image): set block(spacing: 1.5em)
  show figure.where(kind: table): set block(spacing: 1.5em)
  show figure.where(kind: table): set figure.caption(position: top)
  show figure.caption: it => {
    set text(size: 9pt)
    set par(justify: true)
    block(width: 100%, inset: (x: 0.6cm))[
      #text(weight: "bold")[#it.supplement #context it.counter.display(it.numbering).]
      #it.body
    ]
  }

  // Tablas de estilo editorial: tres reglas horizontales, cabecera en negrita, sin rejilla.
  set table(
    stroke: (x, y) => if y == 0 { (top: 0.8pt + tinta, bottom: 0.5pt + tinta) },
    inset: (x: 5pt, y: 3.6pt),
    fill: (x, y) => if y > 0 and calc.even(y) { rgb("#f6f6f6") },
  )
  show table: it => block(stroke: (bottom: 0.8pt + tinta), it)
  show table.cell.where(y: 0): set text(weight: "bold")
  show table: set text(size: 9.5pt)
  show table: set par(justify: false)

  // Enunciados (teorema, lema…): bloque con filete a la izquierda, divisible entre páginas.
  // Las figuras y tablas no se parten entre páginas; los enunciados sí (su bloque, abajo).
  show figure: it => {
    if it.kind in _colores-enunciado.keys() {
      let color = _colores-enunciado.at(it.kind)
      block(width: 100%, breakable: true, inset: (left: 8pt, y: 2pt), stroke: (left: 1.2pt + color), above: 1em, below: 1em)[
        #set align(left)
        #set par(justify: true)
        #text(weight: "bold", fill: color)[#it.supplement #context it.counter.display(it.numbering)]#if it.caption != none [ #text(fill: color)[(#it.caption.body)]]#text(weight: "bold", fill: color)[.]
        #h(0.2em)
        #if it.kind in ("teorema", "lema", "corolario", "proposicion", "conjetura") { emph(it.body) } else { it.body }
      ]
    } else { it }
  }

  // ---- portada
  block(width: 100%, below: 1.2em)[
    #set par(justify: false)
    #text(size: 8.5pt, fill: tinta-sec, tracking: 0.08em)[PROYECTO B10 · INFORME DE INVESTIGACIÓN]
    #v(0.2em)
    #text(size: 19pt, weight: "bold", titulo)
    #if subtitulo != none { v(-0.3em); text(size: 12.5pt, fill: tinta-sec, subtitulo) }
    #v(0.5em)
    #text(size: 10pt)[#autores.join(", ") · #fecha.display("[day]/[month]/[year]")]
    #if estado-doc != none { h(0.6em); estado-doc }
    #v(-0.3em)
    #line(length: 100%, stroke: 0.8pt + tinta)
  ]
  if resumen != none {
    block(width: 100%, fill: fondo-suave, inset: 10pt, radius: 3pt, below: 1.2em)[
      #text(weight: "bold", size: 9.5pt, tracking: 0.05em)[RESUMEN]
      #v(-0.3em)
      #set text(size: 9.8pt)
      #resumen
      #if palabras-clave.len() > 0 [
        #v(0.1em)
        #text(size: 9pt)[*Palabras clave:* #palabras-clave.join(" · ")]
      ]
    ]
  }
  if indice {
    outline(title: [Índice], indent: auto, depth: 2)
    v(0.6em)
  }
  cuerpo
}
