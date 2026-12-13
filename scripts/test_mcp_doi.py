"""Tests del servidor MCP «doi»: solo la lógica pura, sin red."""

import pytest

from scripts import mcp_doi as m


@pytest.mark.parametrize(
    "texto",
    [
        "10.1016/S0001-8708(77)80031-5",
        "https://doi.org/10.1016/S0001-8708(77)80031-5",
        "http://dx.doi.org/10.1016/S0001-8708(77)80031-5",
        "doi: 10.1016/S0001-8708(77)80031-5",
        "  DOI:10.1016/S0001-8708(77)80031-5 ",
    ],
)
def test_normalizar_doi(texto: str) -> None:
    assert m.normalizar_doi(texto) == "10.1016/S0001-8708(77)80031-5"


@pytest.mark.parametrize("malo", ["", "hola", "11.1000/x", "10.12/x", "10.1000/"])
def test_normalizar_doi_rechaza(malo: str) -> None:
    with pytest.raises(ValueError):
        m.normalizar_doi(malo)


def test_nombre_archivo_seguro() -> None:
    n = m.nombre_archivo("10.1016/S0001-8708(77)80031-5")
    assert n == "10.1016_S0001-8708_77_80031-5.pdf"
    assert "/" not in m.nombre_archivo("10.1000/../../etc/passwd")


def test_resumir_crossref() -> None:
    msg = {
        "DOI": "10.1/x",
        "title": ["Título"],
        "author": [{"given": "Bruce C.", "family": "Berndt"}, {"name": "Consorcio"}],
        "container-title": ["Adv. Math."],
        "issued": {"date-parts": [[1977, 3]]},
        "volume": "23",
        "page": "285-316",
        "license": [{"URL": "https://x/lic"}],
    }
    r = m.resumir_crossref(msg)
    assert r["titulo"] == "Título" and r["anio"] == 1977 and r["paginas"] == "285-316"
    assert r["autores"] == ["Bruce C. Berndt", "Consorcio"]
    assert m.resumir_crossref({})["titulo"] == ""


def test_ubicaciones_abiertas_une_sin_duplicar_e_ignora_cerradas() -> None:
    up = {
        "oa_locations": [
            {"url_for_pdf": "https://a/p.pdf", "url": "https://a/p", "version": "publishedVersion"}
        ]
    }
    oa = {
        "locations": [
            {"is_oa": True, "pdf_url": "https://a/p.pdf", "landing_page_url": "https://b"},
            {"is_oa": False, "pdf_url": "https://cerrado/p.pdf"},
        ]
    }
    urls = [u["url"] for u in m.ubicaciones_abiertas(up, oa)]
    assert urls == ["https://a/p.pdf", "https://a/p", "https://b"]
    assert "https://cerrado/p.pdf" not in urls
    assert m.ubicaciones_abiertas(None, None) == []


def test_es_pdf() -> None:
    assert m.es_pdf(b"%PDF-1.7\n...")
    assert not m.es_pdf(b"<!DOCTYPE html>")


def test_correo_generico_y_destino_fuera_de_git() -> None:
    assert m.CORREO.endswith("@example.org")
    assert m.DESTINO.parts[-2:] == ("fuentes", "doi")


def test_servidor_registra_herramientas() -> None:
    import asyncio

    srv = m.crear_servidor()
    nombres = {t.name for t in asyncio.run(srv.list_tools())}
    assert nombres == {
        "metadatos_doi",
        "acceso_abierto",
        "descargar_abierto",
        "buscar_trabajos",
        "citado_por",
    }
