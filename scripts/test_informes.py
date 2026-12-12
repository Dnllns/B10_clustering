"""Tests del sistema de informes: estilo de figuras, plantilla Typst y compilación."""

from __future__ import annotations

import datetime as dt
import importlib.metadata
import shutil
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import numpy as np
import pytest

from scripts import compilar_informe as ci
from scripts import informes_estilo as est

RAIZ = Path(__file__).resolve().parent.parent
PLANTILLA = RAIZ / "informes" / "plantilla" / "b10.typ"

MUESTRA = r"""#import "/informes/plantilla/b10.typ": *
#show: informe.with(
  titulo: [Prueba], subtitulo: [Plantilla], estado-doc: verificado,
  fecha: datetime(year: 2026, month: 12, day: 12),
  resumen: [Fórmula $F(a,c) = sum_(i,j) V_0[i][j] omega^(a i + c j)$ y #num(1420000000).],
  palabras-clave: ("DFT", "pruebas"), titulo-corto: [Prueba], indice: true,
)
= Sección
Ver @teo-a, @fig-a, @tab-a y @eq-a. Estados: #dudoso #hipotesis #refutada #erroneo #confirmada.
#definicion(nombre: [V])[$V_0[i][j] = i j mod m$.]
#teorema(nombre: [A])[Enunciado.] <teo-a>
#lema[Lema.] #corolario[Corolario.] #proposicion[P.] #conjetura[C.] #observacion[O.]
#demostracion[Trivial.]
$ 2F(t) - p equiv 0 quad (mod frak(q)^(p+3)) $ <eq-a>
#hallazgo(titulo: [Clave], est: "verificado")[Texto.]
#nota[Nota.]
#figure(image("/informes/figuras/prueba_test.svg", width: 60%), caption: [Pie.]) <fig-a>
#figure(table(columns: 2, align: (left, right), [a], [b], [1], [#num(0.25)]),
  caption: [Tabla.]) <tab-a>
#reproducibilidad(rama: "r", commit: "c", scripts: ("scripts/x.py",), semillas: [1])
"""


def test_paleta_y_codificaciones() -> None:
    assert len(set(est.PALETA)) == len(est.PALETA) == 8
    assert len(set(est.MARCADORES)) == 8 and len(est.LINEAS) == 8
    assert len(est.DIVERGENTE) % 2 == 1  # centro neutro
    assert est.DIVERGENTE[len(est.DIVERGENTE) // 2] == "#efefef"


@pytest.mark.parametrize(
    ("x", "esperado"),
    [
        (1234.5, "1234,5"),
        (12345.25, "12 345,25"),
        (1_420_000_000, "1 420 000 000"),
        (0.25, "0,25"),
        (-3, "−3"),
        (-0.0, "0"),
        (0.30000000000000004, "0,3"),
        (1e-5, "1·10⁻⁵"),
        (-2.5e-7, "−2,5·10⁻⁷"),
    ],
)
def test_formato_es(x: float, esperado: str) -> None:
    assert est.formato_es(x) == esperado


def test_formato_es_decimales_fijos() -> None:
    assert est.formato_es(0.166675, decimales=4) == "0,1667"
    assert est.formato_es(3, decimales=2) == "3,00"


def _figura_prueba(directorio: Path) -> list[Path]:
    fig, ax = est.figura(0.5)
    x = np.arange(10)
    ax.plot(x, x**2)
    ax.scatter(x, x, marker=est.MARCADORES[1], color=est.PALETA[1])
    est.etiqueta_final(ax, 9, 81, "x²", est.PALETA[0])
    est.ejes_es(ax)
    return est.guardar(fig, "prueba_test", directorio)


def test_guardar_es_determinista(tmp_path: Path) -> None:
    a = [p.read_bytes() for p in _figura_prueba(tmp_path / "a")]
    b = [p.read_bytes() for p in _figura_prueba(tmp_path / "b")]
    assert a == b
    assert a[0].lstrip().startswith(b"<?xml") and a[1][:8] == b"\x89PNG\r\n\x1a\n"


@pytest.fixture
def raiz_prueba(tmp_path: Path) -> Path:
    (tmp_path / "informes" / "plantilla").mkdir(parents=True)
    shutil.copy(PLANTILLA, tmp_path / "informes" / "plantilla" / "b10.typ")
    _figura_prueba(tmp_path / "informes" / "figuras")
    (tmp_path / "informes" / "2026-12-12-prueba.typ").write_text(MUESTRA, encoding="utf-8")
    return tmp_path


def test_plantilla_compila_sin_avisos_y_reproducible(raiz_prueba: Path) -> None:
    fuente = raiz_prueba / "informes" / "2026-12-12-prueba.typ"
    pdf, avisos = ci.compilar(fuente, png=raiz_prueba / "png", raiz=raiz_prueba)
    assert avisos == []
    primero = pdf.read_bytes()
    assert primero[:5] == b"%PDF-"
    assert sorted(p.name for p in (raiz_prueba / "png").iterdir())[0] == "pagina-01.png"
    ci.compilar(fuente, raiz=raiz_prueba)
    assert pdf.read_bytes() == primero  # fecha fija y solo fuentes embebidas


def test_aviso_cuenta_como_error(raiz_prueba: Path) -> None:
    fuente = raiz_prueba / "informes" / "2026-12-12-aviso.typ"
    fuente.write_text('#set text(font: "FuenteQueNoExiste")\nHola.\n', encoding="utf-8")
    with pytest.raises(RuntimeError, match="avisos"):
        ci.compilar(fuente, raiz=raiz_prueba)


def test_fecha_de_nombre() -> None:
    assert ci.fecha_de_nombre(Path("2026-12-12-x.typ")) == dt.datetime(2026, 12, 12, tzinfo=dt.UTC)
    with pytest.raises(ValueError):
        ci.fecha_de_nombre(Path("x.typ"))


def test_figuras_sin_script_y_borrador(tmp_path: Path) -> None:
    scripts = tmp_path / "scripts"
    scripts.mkdir()
    (scripts / "fig.py").write_text(
        'guardar(fig, "p11_huella")\nRUTA = FIG / "p12_red.png"\n'
        '# huerfana en un comentario\nguardar(fig, "anexo_corta")\n',
        encoding="utf-8",
    )
    # Un nombre que solo aparece en un test no cuenta como script.
    (scripts / "test_fig.py").write_text('guardar(fig, "solo_en_test")\n', encoding="utf-8")
    fuente = tmp_path / "2026-12-12-x.typ"
    fuente.write_text(
        '#image("/informes/figuras/p11_huella.svg")\n'
        '#image("/informes/figuras/p12_red.png", width: 50%)\n'
        '#image("/informes/figuras/huerfana.png")\n'
        '#image("/informes/figuras/solo_en_test.svg")\n'
        '#image("/informes/figuras/corta.svg")\n'
        "Texto TODO.\n",
        encoding="utf-8",
    )
    assert ci.figuras_sin_script(fuente, scripts) == ["corta", "huerfana", "solo_en_test"]
    assert ci.marcas_borrador(fuente) == [6]


def test_imagenes_rechaza_rutas_relativas_y_calculadas(tmp_path: Path) -> None:
    fuente = tmp_path / "2026-12-12-x.typ"
    fuente.write_text(
        '#image("/informes/figuras/buena.svg")\n'
        '#image("figuras/relativa.svg")\n'
        '#image("/informes/figuras/" + "x.svg")\n'
        "#image(ruta, width: 3cm)\n",
        encoding="utf-8",
    )
    validos, malos = ci.imagenes(fuente)
    assert validos == ["buena"]
    assert malos == ['"figuras/relativa.svg"', '"/informes/figuras/" + "x.svg"', "ruta"]


def test_fecha_incoherente(tmp_path: Path) -> None:
    fuente = tmp_path / "2026-12-20-x.typ"
    fuente.write_text("fecha: datetime(year: 2026, month: 12, day: 1),\n", encoding="utf-8")
    assert ci.fecha_incoherente(fuente) is not None
    fuente.write_text("fecha: datetime(year: 2026, month: 12, day: 20),\n", encoding="utf-8")
    assert ci.fecha_incoherente(fuente) is None
    fuente.write_text("sin fecha\n", encoding="utf-8")
    assert ci.fecha_incoherente(fuente) is None


def test_sin_fecha_usa_la_del_nombre_en_pdf_y_png(raiz_prueba: Path) -> None:
    fuente = raiz_prueba / "informes" / "2026-12-20-sinfecha.typ"
    fuente.write_text(
        '#import "/informes/plantilla/b10.typ": *\n#show: informe.with(titulo: [T])\nHola.\n',
        encoding="utf-8",
    )
    pdf, _ = ci.compilar(fuente, png=raiz_prueba / "png_sf", raiz=raiz_prueba)
    assert b"D:20261220000000" in pdf.read_bytes()  # CreationDate del nombre, no de hoy
    # La página PNG debe ser la misma que la de una compilación con la fecha explícita.
    otra = raiz_prueba / "informes" / "2026-12-20-confecha.typ"
    otra.write_text(
        fuente.read_text(encoding="utf-8").replace(
            "titulo: [T]", "titulo: [T], fecha: datetime(year: 2026, month: 12, day: 20)"
        ),
        encoding="utf-8",
    )
    ci.compilar(otra, png=raiz_prueba / "png_cf", raiz=raiz_prueba)
    a = (raiz_prueba / "png_sf" / "pagina-01.png").read_bytes()
    b = (raiz_prueba / "png_cf" / "pagina-01.png").read_bytes()
    assert a == b


def test_solo_fuentes_embebidas(raiz_prueba: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    usados: list[dict[str, object]] = []
    original = ci.typst.Compiler

    def espia(*args: object, **kw: object) -> object:
        usados.append(kw)
        return original(*args, **kw)  # type: ignore[arg-type]

    monkeypatch.setattr(ci.typst, "Compiler", espia)
    ci.compilar(raiz_prueba / "informes" / "2026-12-12-prueba.typ", raiz=raiz_prueba)
    assert usados and all(kw.get("ignore_system_fonts") is True for kw in usados)


def test_version_de_typst_fijada() -> None:
    # La reproducibilidad byte a byte del PDF depende de la versión del compilador.
    assert importlib.metadata.version("typst") == "0.15.2"


def test_svg_sin_texto_como_fuente(tmp_path: Path) -> None:
    svg = _figura_prueba(tmp_path)[0].read_text(encoding="utf-8")
    assert "<text" not in svg  # svg.fonttype = "path": el SVG no depende de las fuentes instaladas


@pytest.mark.parametrize(
    ("simulacion", "minimo"),
    [(None, 20.0), ("Protanomaly", 11.5), ("Deuteranomaly", 12.0)],
)
def test_paleta_distinguible(simulacion: str | None, minimo: float) -> None:
    assert est.delta_e_vecinos(simulacion) >= minimo


def test_paleta_tritanopia_documentada() -> None:
    # La tritanopía no se separa por color: la cifra del docstring (5,6) debe seguir siendo cierta.
    assert 5.5 <= est.delta_e_vecinos("Tritanomaly") < 5.7
