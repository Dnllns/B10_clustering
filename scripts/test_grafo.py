import json

import networkx as nx
import pytest

from scripts.grafo import DuplicadoError, Grafo


@pytest.fixture
def g(tmp_path):
    return Grafo.cargar(tmp_path / "g.json")


def test_dato_exige_fuente_y_roundtrip(g):
    g.nodo("dato:x", "dato", "Valor X", valor=1.0, unidad="m")
    assert any("sin fuente" in p for p in g.validar())
    g.nodo("fuente:f", "fuente", "Fuente F", url="https://ejemplo.org", fiabilidad="alto")
    g.arista("dato:x", "fuente:f", "cita")
    assert g.guardar() == []
    h = Grafo.cargar(g.ruta)
    assert nx.utils.graphs_equal(g.G, h.G)
    assert json.loads(g.ruta.read_text())["multigraph"] is True
    assert nx.read_graphml(g.ruta.with_suffix(".graphml")).number_of_nodes() == 2


def test_duplicados(g):
    g.nodo("concepto:de2000", "concepto", "Diferencia de color ΔE2000")
    with pytest.raises(DuplicadoError):
        g.nodo("concepto:otro", "concepto", "diferencia de color  ΔE2000")
    with pytest.raises(DuplicadoError):
        g.nodo("concepto:de2000", "concepto", "Otra cosa")
    assert g.buscar("de2000")[0][1] == "concepto:de2000"


def test_tipos_invalidos(g):
    with pytest.raises(ValueError):
        g.nodo("x", "teoria", "X")
    g.nodo("a", "concepto", "A")
    g.nodo("b", "concepto", "B")
    with pytest.raises(ValueError):
        g.arista("a", "b", "relaciona")


def _decision(g):
    g.nodo("decision:d", "decision", "Elegir")
    for c, w in [("coste", 3), ("precision", 5), ("velocidad", 2)]:
        g.nodo(f"criterio:{c}", "criterio", c, peso=w, decision="decision:d")
    punt = {"A": (8, 6, 7), "B": (5, 9, 6), "C": (9, 4, 9)}
    for o, ps in punt.items():
        g.nodo(f"opcion:{o}", "opcion", o, decision="decision:d")
        for c, p in zip(("coste", "precision", "velocidad"), ps, strict=True):
            g.arista(f"opcion:{o}", f"criterio:{c}", "evalua", puntuacion=p)


def test_matriz_decision_a_mano(g):
    _decision(g)
    M = g.matriz_decision("decision:d")
    # pesos 0.3/0.5/0.2 -> A=2.4+3.0+1.4=6.8, B=1.5+4.5+1.2=7.2, C=2.7+2.0+1.8=6.5
    assert M.loc["opcion:A", "total"] == pytest.approx(6.8)
    assert M.loc["opcion:B", "total"] == pytest.approx(7.2)
    assert M.loc["opcion:C", "total"] == pytest.approx(6.5)
    assert M.loc["opcion:B", "ranking"] == 1
    S = g.sensibilidad("decision:d", 0.2)
    # coste +20 %: A=7.28/1.06=6.868, B=7.5/1.06=7.075 -> B sigue ganando
    assert len(S) == 6 and not S["cambia"].any() and (S["ganador"] == "opcion:B").all()


def test_consultas(g):
    for n in "abcd":
        g.nodo(n, "concepto", n.upper())
    g.arista("a", "b", "define")
    g.arista("b", "c", "depende_de")
    g.arista("c", "d", "contradice")
    assert g.camino("a", "d") == ["a", "b", "c", "d"]
    assert set(g.vecindad("a", 1)) == {"a", "b"}
    assert g.centrales(1).index[0] in {"b", "c"}
    assert g.contradicciones() == [("c", "d")]
    assert sum(len(v) for v in g.comunidades().values()) == 4
