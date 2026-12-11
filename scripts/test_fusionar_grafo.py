"""Tests de la fusión a tres bandas del grafo (scripts/fusionar_grafo.py)."""

from __future__ import annotations

import copy

import pytest

from scripts.fusionar_grafo import ConflictoGrafo, fusionar


def _g(nodos: list[dict], aristas: list[dict]) -> dict:
    return {"directed": True, "multigraph": True, "graph": {"v": 1}, "nodes": nodos,
            "edges": aristas}  # fmt: skip


def _n(i: str, **kw) -> dict:
    return {"id": i, "tipo": "concepto", "etiqueta": i, "creado": "2026-01-01", **kw}


def _e(s: str, t: str, k: str = "cita") -> dict:
    return {"source": s, "target": t, "key": k, "tipo": k}


BASE = _g([_n("a"), _n("b")], [_e("a", "b")])


def test_anadidos_en_los_dos_lados() -> None:
    ours = copy.deepcopy(BASE)
    ours["nodes"].append(_n("c"))
    ours["edges"].append(_e("c", "a"))
    theirs = copy.deepcopy(BASE)
    theirs["nodes"].append(_n("d"))
    theirs["edges"].append(_e("d", "b", "apoya"))
    r = fusionar(BASE, ours, theirs)
    assert [n["id"] for n in r["nodes"]] == ["a", "b", "c", "d"]
    assert len(r["edges"]) == 3


def test_cambio_en_un_lado_y_fechas() -> None:
    ours = copy.deepcopy(BASE)
    ours["nodes"][0].update(estado="confirmada", modificado="2026-02-02")
    theirs = copy.deepcopy(BASE)
    theirs["nodes"][0].update(modificado="2026-03-03")
    r = fusionar(BASE, ours, theirs)
    a = r["nodes"][0]
    assert a["estado"] == "confirmada" and a["modificado"] == "2026-03-03"


def test_conflicto_de_atributo() -> None:
    ours = copy.deepcopy(BASE)
    ours["nodes"][0]["estado"] = "x"
    theirs = copy.deepcopy(BASE)
    theirs["nodes"][0]["estado"] = "y"
    with pytest.raises(ConflictoGrafo):
        fusionar(BASE, ours, theirs)


def test_borrado_sin_cambios_y_arista_huerfana() -> None:
    ours = copy.deepcopy(BASE)
    ours["edges"] = []
    r = fusionar(BASE, ours, copy.deepcopy(BASE))
    assert r["edges"] == []
    theirs = copy.deepcopy(BASE)
    theirs["edges"].append(_e("b", "z"))
    with pytest.raises(ConflictoGrafo):
        fusionar(BASE, copy.deepcopy(BASE), theirs)
