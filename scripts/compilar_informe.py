"""Compila un informe formal Typst a PDF y hace las comprobaciones de calidad automáticas.

Uso:
    .venv/bin/python -m scripts.compilar_informe informes/AAAA-MM-DD-<slug>.typ
    .venv/bin/python -m scripts.compilar_informe informes/X.typ --png <dir>   # páginas en PNG

- El PDF queda junto al .typ, con el mismo nombre.
- La raíz de Typst es la del repositorio. Por eso el informe importa la plantilla y las figuras
  con rutas absolutas: "/informes/plantilla/b10.typ" y "/informes/figuras/x.svg".
- PDF reproducible: solo usa las fuentes embebidas en Typst (no las del sistema) y fija la
  marca de tiempo con la fecha del nombre del archivo (AAAA-MM-DD, 00:00 UTC). Esa fecha es la
  que sale en el informe si el .typ no fija `fecha:`; si la fija y no coincide con el nombre, es
  un problema (código de salida 1).
- Por defecto, un aviso de Typst cuenta como error (código de salida 1).
- Comprobaciones:
  (1) cada `image(…)` del informe usa una ruta literal absoluta "/informes/figuras/<nombre>.<ext>"
      (no relativas ni calculadas, que esquivarían la comprobación siguiente);
  (2) cada una de esas figuras tiene un script en scripts/ (sin contar los test_*.py) que escribe
      su nombre literal entre comillas o tras una barra: guardar(fig, "<nombre>") o
      ".../<nombre>.svg" (regla «todo cálculo en scripts/»);
  (3) no quedan marcas de borrador (TODO, XXX, «??») en el .typ principal;
  (4) la `fecha:` del .typ, si la hay, coincide con la del nombre.
- Con --png <dir>, escribe pagina-01.png, pagina-02.png… para la revisión visual (la hace el
  agente experto-informes con Read sobre cada página).
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

import typst

RAIZ = Path(__file__).resolve().parent.parent
DIR_SCRIPTS = RAIZ / "scripts"
PATRON_IMAGEN = re.compile(r"\bimage\(\s*([^,)]*)")
PATRON_FIGURA = re.compile(r'^"/informes/figuras/([^"/]+?)\.(?:svg|png|jpg|pdf)"$')
PATRON_FECHA = re.compile(
    r"fecha\s*:\s*datetime\(\s*year\s*:\s*(\d+)\s*,\s*month\s*:\s*(\d+)\s*,\s*day\s*:\s*(\d+)"
)
PATRON_BORRADOR = re.compile(r"\bTODO\b|\bXXX\b|\?\?")


def fecha_de_nombre(ruta: Path) -> dt.datetime:
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", ruta.name)
    if not m:
        raise ValueError(f"{ruta.name}: el nombre debe empezar por AAAA-MM-DD")
    a, mes, d = map(int, m.groups())
    return dt.datetime(a, mes, d, tzinfo=dt.UTC)


def imagenes(fuente: Path) -> tuple[list[str], list[str]]:
    """Separa los `image(…)` del .typ en (nombres de figura válidos, argumentos no admitidos)."""
    validos: set[str] = set()
    malos: list[str] = []
    for arg in PATRON_IMAGEN.findall(fuente.read_text(encoding="utf-8")):
        m = PATRON_FIGURA.match(arg.strip())
        if m:
            validos.add(m.group(1))
        else:
            malos.append(arg.strip())
    return sorted(validos), malos


def figuras_sin_script(fuente: Path, dir_scripts: Path = DIR_SCRIPTS) -> list[str]:
    """Figuras citadas en el .typ cuyo nombre no escribe literalmente ningún script (sin tests)."""
    nombres, _ = imagenes(fuente)
    codigo = "\n".join(
        p.read_text(encoding="utf-8")
        for p in sorted(dir_scripts.glob("*.py"))
        if not p.name.startswith("test_")
    )

    def nombrada(n: str) -> bool:
        return (
            re.search(rf"[\"'/]{re.escape(n)}(?:\.(?:svg|png|jpg|pdf))?[\"']", codigo) is not None
        )

    return [n for n in nombres if not nombrada(n)]


def fecha_incoherente(fuente: Path) -> str | None:
    """Si el .typ fija `fecha:` y no coincide con la del nombre, devuelve el aviso."""
    m = PATRON_FECHA.search(fuente.read_text(encoding="utf-8"))
    if not m:
        return None
    fijada = dt.date(*map(int, m.groups()))
    nombre = fecha_de_nombre(fuente).date()
    if fijada != nombre:
        return f"la fecha del .typ ({fijada}) no coincide con la del nombre ({nombre})"
    return None


def marcas_borrador(fuente: Path) -> list[int]:
    lineas = fuente.read_text(encoding="utf-8").splitlines()
    return [i for i, linea in enumerate(lineas, 1) if PATRON_BORRADOR.search(linea)]


def compilar(
    fuente: Path,
    png: Path | None = None,
    ppi: float = 110,
    permitir_avisos: bool = False,
    fecha: dt.datetime | None = None,
    raiz: Path = RAIZ,
) -> tuple[Path, list[str]]:
    """Compila `fuente` a PDF. Devuelve (ruta del PDF, avisos). Lanza RuntimeError si falla."""
    fuente = fuente.resolve()
    fecha = fecha or fecha_de_nombre(fuente)
    salida = fuente.with_suffix(".pdf")
    comp = typst.Compiler(fuente, root=raiz, ignore_system_fonts=True)
    pdf, avisos = comp.compile_with_warnings(format="pdf", timestamp=fecha)  # type: ignore[attr-defined]
    textos = [f"{a.message} {a.diagnostic}".strip() for a in avisos]
    if textos and not permitir_avisos:
        raise RuntimeError("avisos de Typst (se tratan como errores):\n" + "\n".join(textos))
    assert isinstance(pdf, bytes)
    salida.write_bytes(pdf)
    if png is not None:
        png.mkdir(parents=True, exist_ok=True)
        paginas = comp.compile(format="png", ppi=ppi, timestamp=fecha)  # type: ignore[call-arg]
        lista = paginas if isinstance(paginas, list) else [paginas]
        for i, b in enumerate(lista, 1):
            assert isinstance(b, bytes)
            (png / f"pagina-{i:02d}.png").write_bytes(b)
    return salida, textos


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    ap.add_argument("fuente", type=Path)
    ap.add_argument("--png", type=Path, default=None, help="directorio para las páginas en PNG")
    ap.add_argument("--ppi", type=float, default=110)
    ap.add_argument("--permitir-avisos", action="store_true")
    a = ap.parse_args(argv)
    problemas = []
    if malos := imagenes(a.fuente)[1]:
        problemas.append(
            f"image() con ruta relativa, calculada o fuera de /informes/figuras/: {malos}"
        )
    if faltan := figuras_sin_script(a.fuente):
        problemas.append(f"figuras sin script en scripts/: {faltan}")
    if lineas := marcas_borrador(a.fuente):
        problemas.append(f"marcas de borrador (TODO, XXX, ??) en las líneas {lineas}")
    try:
        if aviso := fecha_incoherente(a.fuente):
            problemas.append(aviso)
        pdf, avisos = compilar(a.fuente, a.png, a.ppi, a.permitir_avisos)
    except (RuntimeError, ValueError, typst.TypstError) as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 1
    for x in avisos:
        print(f"aviso: {x}", file=sys.stderr)
    for x in problemas:
        print(f"PROBLEMA: {x}", file=sys.stderr)
    print(f"PDF: {pdf.relative_to(RAIZ) if pdf.is_relative_to(RAIZ) else pdf}")
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.exit(main())
