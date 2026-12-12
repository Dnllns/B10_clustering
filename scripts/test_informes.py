"""Tests del sistema de informes: estilo de figuras, plantilla Typst y compilación."""

from __future__ import annotations

import datetime as dt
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
    (scripts / "fig.py").write_text('guardar(fig, "p11_huella")\n', encoding="utf-8")
    fuente = tmp_path / "2026-12-12-x.typ"
    fuente.write_text(
        '#image("/informes/figuras/p11_huella.svg")\n#image("/informes/figuras/huerfana.png")\n'
        "Texto TODO.\n",
        encoding="utf-8",
    )
    assert ci.figuras_sin_script(fuente, scripts) == ["huerfana"]
    assert ci.marcas_borrador(fuente) == [3]
