"""Fusión a tres bandas del grafo de conocimiento (node-link JSON) para merges entre ramas.

Dos ramas que añaden nodos al grafo chocan en grafo/grafo_conocimiento.json, porque es un único
JSON con sangría. Esta herramienta fusiona por nodo (clave: id) y por arista (clave: source, target,
key) a partir de la versión común (base), la nuestra (ours) y la de la otra rama (theirs).

Reglas, por elemento y por atributo:
  - añadido en un solo lado: se añade;
  - borrado en un lado y sin cambios en el otro: se borra;
  - si un lado coincide con la base, se toma el otro; si los dos coinciden, ese valor;
  - si los dos cambiaron de forma distinta: «modificado» toma el máximo y «creado» el mínimo;
    cualquier otro atributo es un CONFLICTO, que se informa sin escribir nada.
Al final se valida con Grafo.validar() y se regenera el .graphml.

Uso:
  durante un merge con conflicto en el grafo:
    .venv/bin/python -m scripts.fusionar_grafo --git
    (lee las etapas :1:, :2: y :3: del índice de git y escribe el resultado)
  o con ficheros:
    .venv/bin/python -m scripts.fusionar_grafo BASE OURS THEIRS [--salida RUTA]
"""

from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path
from typing import Any

from scripts.grafo import RUTA_JSON, Grafo

Elemento = dict[str, Any]
FECHAS_MAX = {"modificado"}
FECHAS_MIN = {"creado"}


class ConflictoGrafo(ValueError):
    pass


def _clave_arista(e: Elemento) -> tuple[str, str, str]:
    return (str(e["source"]), str(e["target"]), str(e.get("key", e.get("tipo", ""))))


def _fusionar_attrs(
    base: Elemento | None, ours: Elemento, theirs: Elemento, quien: str
) -> tuple[Elemento, list[str]]:
    b = base or {}
    out: Elemento = {}
    conflictos: list[str] = []
    for k in list(dict.fromkeys([*ours, *theirs])):
        vo, vt, vb = ours.get(k), theirs.get(k), b.get(k)
        if vo == vt:
            v = vo
        elif vo == vb:
            v = vt
        elif vt == vb:
            v = vo
        elif k in FECHAS_MAX and vo is not None and vt is not None:
            v = max(vo, vt)
        elif k in FECHAS_MIN and vo is not None and vt is not None:
            v = min(vo, vt)
        else:
            conflictos.append(f"{quien}: atributo {k!r}: ours={vo!r} theirs={vt!r} base={vb!r}")
            v = vo
        if v is not None or (k in ours and k in theirs):
            out[k] = v
    return out, conflictos


def _fusionar_lista(
    base: list[Elemento], ours: list[Elemento], theirs: list[Elemento], clave, nombre: str
) -> tuple[list[Elemento], list[str]]:
    ib = {clave(x): x for x in base}
    io = {clave(x): x for x in ours}
    it = {clave(x): x for x in theirs}
    orden = list(dict.fromkeys([*io, *it]))
    out: list[Elemento] = []
    conflictos: list[str] = []
    for k in orden:
        o, t, b = io.get(k), it.get(k), ib.get(k)
        if o is not None and t is not None:
            v, c = _fusionar_attrs(b, o, t, f"{nombre} {k}")
            conflictos += c
            out.append(v)
        elif o is not None:  # solo en ours: añadido en ours, o borrado en theirs
            if b is None:
                out.append(o)
            elif o != b:
                conflictos.append(f"{nombre} {k}: borrado en theirs y modificado en ours")
        elif t is not None:
            if b is None:
                out.append(t)
            elif t != b:
                conflictos.append(f"{nombre} {k}: borrado en ours y modificado en theirs")
    return out, conflictos


def fusionar(base: Elemento, ours: Elemento, theirs: Elemento) -> Elemento:
    """Devuelve el grafo fusionado o lanza ConflictoGrafo con la lista de conflictos."""
    nodos, c1 = _fusionar_lista(
        base.get("nodes", []), ours["nodes"], theirs["nodes"], lambda x: str(x["id"]), "nodo"
    )
    aristas, c2 = _fusionar_lista(
        base.get("edges", []), ours["edges"], theirs["edges"], _clave_arista, "arista"
    )
    graf, c3 = _fusionar_attrs(base.get("graph"), ours["graph"], theirs["graph"], "grafo")
    conflictos = c1 + c2 + c3
    ids = {str(n["id"]) for n in nodos}
    for e in aristas:
        for extremo in ("source", "target"):
            if str(e[extremo]) not in ids:
                conflictos.append(f"arista {_clave_arista(e)}: falta el nodo {e[extremo]!r}")
    if conflictos:
        raise ConflictoGrafo("\n".join(conflictos))
    return {**ours, "graph": graf, "nodes": nodos, "edges": aristas}


def _git_show(etapa: int, ruta: str) -> Elemento:
    r = subprocess.run(["git", "show", f":{etapa}:{ruta}"], capture_output=True, text=True)
    if r.returncode != 0:
        return {"nodes": [], "edges": [], "graph": {}} if etapa == 1 else _error(r.stderr)
    return json.loads(r.stdout)


def _error(msg: str) -> Elemento:
    raise SystemExit(f"git show falló: {msg}")


def escribir(datos: Elemento, salida: Path) -> list[str]:
    salida.write_text(json.dumps(datos, ensure_ascii=False, indent=2), encoding="utf-8")
    g = Grafo.cargar(salida)
    return g.guardar()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("ficheros", nargs="*", help="BASE OURS THEIRS")
    ap.add_argument("--git", action="store_true", help="usar las etapas del índice de git")
    ap.add_argument("--salida", default=str(RUTA_JSON))
    a = ap.parse_args()
    if a.git:
        ruta = str(Path(RUTA_JSON).relative_to(Path(RUTA_JSON).parent.parent))
        base, ours, theirs = (_git_show(i, ruta) for i in (1, 2, 3))
    elif len(a.ficheros) == 3:
        base, ours, theirs = (json.loads(Path(f).read_text(encoding="utf-8")) for f in a.ficheros)
    else:
        raise SystemExit("usa --git o BASE OURS THEIRS")
    try:
        datos = fusionar(base, ours, theirs)
    except ConflictoGrafo as e:
        raise SystemExit(f"CONFLICTOS (no se escribe nada):\n{e}") from None
    problemas = escribir(datos, Path(a.salida))
    print(f"Fusionado: {len(datos['nodes'])} nodos, {len(datos['edges'])} aristas")
    print("Problemas:", problemas or "ninguno")


if __name__ == "__main__":
    main()
