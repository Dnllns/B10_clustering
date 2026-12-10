"""Grafo de conocimiento y decisiones del proyecto.

Formato canónico: node-link JSON de networkx (MultiDiGraph) en
./grafo/grafo_conocimiento.json, con exportación paralela a .graphml.
Ver .claude/skills/grafo-conocimiento-decisiones/SKILL.md.
"""

from __future__ import annotations

import json
import unicodedata
from dataclasses import dataclass
from datetime import date
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any

import networkx as nx
import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
RUTA_JSON = RAIZ / "grafo" / "grafo_conocimiento.json"

TIPOS_NODO = {
    "concepto", "dato", "fuente", "proyecto", "pregunta",
    "decision", "opcion", "criterio", "hipotesis",
}  # fmt: skip
TIPOS_ARISTA = {
    "define", "depende_de", "apoya", "contradice", "deriva_de",
    "cita", "evalua", "elige", "descarta",
}  # fmt: skip
UMBRAL_DUPLICADO = 0.9


def _normalizar(texto: str) -> str:
    sin_acentos = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return " ".join(sin_acentos.lower().split())


def _similitud(a: str, b: str) -> float:
    return SequenceMatcher(None, _normalizar(a), _normalizar(b)).ratio()


def _hoy() -> str:
    return date.today().isoformat()


class DuplicadoError(ValueError):
    pass


@dataclass
class Grafo:
    G: nx.MultiDiGraph
    ruta: Path = RUTA_JSON

    # ---------- E/S ----------
    @classmethod
    def cargar(cls, ruta: Path | str = RUTA_JSON) -> Grafo:
        ruta = Path(ruta)
        if not ruta.exists() or ruta.stat().st_size == 0:
            return cls(nx.MultiDiGraph(nombre="grafo_conocimiento", version=1), ruta)
        datos = json.loads(ruta.read_text(encoding="utf-8"))
        G = nx.node_link_graph(datos, directed=True, multigraph=True, edges="edges")
        return cls(nx.MultiDiGraph(G), ruta)

    def guardar(self, validar: bool = True) -> list[str]:
        problemas = self.validar() if validar else []
        datos = nx.node_link_data(self.G, edges="edges")
        self.ruta.parent.mkdir(parents=True, exist_ok=True)
        self.ruta.write_text(json.dumps(datos, ensure_ascii=False, indent=2), encoding="utf-8")
        nx.write_graphml(self._para_graphml(), self.ruta.with_suffix(".graphml"))
        return problemas

    def _para_graphml(self) -> nx.MultiDiGraph:
        """GraphML solo admite escalares: listas/dicts -> JSON, None -> ''."""

        def plano(attrs: dict[str, Any]) -> dict[str, Any]:
            out = {}
            for k, v in attrs.items():
                if v is None:
                    out[k] = ""
                elif isinstance(v, (str, int, float, bool)):
                    out[k] = v
                else:
                    out[k] = json.dumps(v, ensure_ascii=False)
            return out

        H = nx.MultiDiGraph(**plano(dict(self.G.graph)))
        for n, a in self.G.nodes(data=True):
            H.add_node(n, **plano(a))
        for u, v, k, a in self.G.edges(keys=True, data=True):
            H.add_edge(u, v, key=k, **plano(a))
        return H

    # ---------- Edición ----------
    def buscar(self, texto: str, tipo: str | None = None, umbral: float = 0.5):
        """Nodos cuya etiqueta/id se parece a `texto`, ordenados por similitud."""
        q = _normalizar(texto)
        res = []
        for n, a in self.G.nodes(data=True):
            if tipo and a.get("tipo") != tipo:
                continue
            etiqueta = a.get("etiqueta", n)
            s = max(_similitud(texto, etiqueta), _similitud(texto, n))
            if len(q) >= 3 and (q in _normalizar(etiqueta) or q in _normalizar(n)):
                s = max(s, 0.95)
            if s >= umbral:
                res.append((round(s, 3), n, a.get("tipo"), etiqueta))
        return sorted(res, reverse=True)

    def nodo(self, id_: str, tipo: str, etiqueta: str, forzar: bool = False, **attrs) -> str:
        if tipo not in TIPOS_NODO:
            raise ValueError(f"tipo de nodo inválido: {tipo!r}; válidos: {sorted(TIPOS_NODO)}")
        if id_ in self.G and not forzar:
            raise DuplicadoError(f"ya existe el nodo {id_!r}; usa actualizar() o forzar=True")
        if not forzar:
            for n, a in self.G.nodes(data=True):
                s = _similitud(etiqueta, a.get("etiqueta", ""))
                if a.get("tipo") == tipo and s >= UMBRAL_DUPLICADO:
                    raise DuplicadoError(
                        f"posible duplicado de {n!r} ({a.get('etiqueta')!r}, similitud {s:.2f})"
                    )
        hoy = _hoy()
        previo = dict(self.G.nodes[id_]) if id_ in self.G else {}
        self.G.add_node(
            id_,
            **{**previo, **attrs},
            tipo=tipo,
            etiqueta=etiqueta,
            creado=previo.get("creado", hoy),
            modificado=hoy,
        )
        return id_

    def actualizar(self, id_: str, **attrs) -> None:
        if id_ not in self.G:
            raise KeyError(id_)
        self.G.nodes[id_].update(attrs, modificado=_hoy())

    def arista(self, origen: str, destino: str, tipo: str, **attrs) -> None:
        if tipo not in TIPOS_ARISTA:
            raise ValueError(f"tipo de arista inválido: {tipo!r}; válidos: {sorted(TIPOS_ARISTA)}")
        for n in (origen, destino):
            if n not in self.G:
                raise KeyError(f"no existe el nodo {n!r}")
        for _, d in self.G.get_edge_data(origen, destino, default={}).items():
            if d.get("tipo") == tipo:
                d.update(attrs, modificado=_hoy())
                return
        self.G.add_edge(origen, destino, key=tipo, tipo=tipo, creado=_hoy(), **attrs)

    # ---------- Validación ----------
    def validar(self) -> list[str]:
        problemas = []
        for n, a in self.G.nodes(data=True):
            t = a.get("tipo")
            if t not in TIPOS_NODO:
                problemas.append(f"{n}: tipo de nodo inválido {t!r}")
            if t == "dato":
                cita = any(
                    d.get("tipo") == "cita" and self.G.nodes[v].get("tipo") == "fuente"
                    for _, v, d in self.G.out_edges(n, data=True)
                )
                if not cita:
                    problemas.append(f"{n}: dato sin fuente (falta arista 'cita' → fuente)")
            if t == "fuente" and not a.get("url"):
                problemas.append(f"{n}: fuente sin url")
        for u, v, d in self.G.edges(data=True):
            if d.get("tipo") not in TIPOS_ARISTA:
                problemas.append(f"{u}->{v}: tipo de arista inválido {d.get('tipo')!r}")
        return problemas

    # ---------- Consultas ----------
    def _no_dirigido(self) -> nx.Graph:
        return nx.Graph(self.G.to_undirected())

    def vecindad(self, n: str, radio: int = 2) -> nx.MultiDiGraph:
        return nx.ego_graph(self.G, n, radius=radio, undirected=True)

    def camino(self, a: str, b: str) -> list[str]:
        return nx.shortest_path(self._no_dirigido(), a, b)

    def centrales(self, k: int = 10) -> pd.DataFrame:
        U = self._no_dirigido()
        if U.number_of_nodes() == 0:
            return pd.DataFrame(columns=["intermediacion", "grado"])
        df = pd.DataFrame(
            {
                "intermediacion": nx.betweenness_centrality(U),
                "grado": nx.degree_centrality(U),
            }
        )
        df["etiqueta"] = [self.G.nodes[n].get("etiqueta", n) for n in df.index]
        return df.sort_values(["intermediacion", "grado"], ascending=False).head(k)

    def comunidades(self, semilla: int = 0) -> dict[int, list[str]]:
        import community as louvain  # python-louvain

        U = self._no_dirigido()
        if U.number_of_edges() == 0:
            return {i: [n] for i, n in enumerate(U.nodes)}
        part = louvain.best_partition(U, random_state=semilla)
        out: dict[int, list[str]] = {}
        for n, c in part.items():
            out.setdefault(c, []).append(n)
        return out

    def contradicciones(self) -> list[tuple[str, str]]:
        return [(u, v) for u, v, d in self.G.edges(data=True) if d.get("tipo") == "contradice"]

    def resumen(self) -> dict[str, int]:
        cuenta: dict[str, int] = {}
        for _, a in self.G.nodes(data=True):
            cuenta[a.get("tipo", "?")] = cuenta.get(a.get("tipo", "?"), 0) + 1
        cuenta["_aristas"] = self.G.number_of_edges()
        return cuenta

    # ---------- Decisiones ----------
    def _de_decision(self, decision: str, tipo: str) -> list[str]:
        return [
            n
            for n, a in self.G.nodes(data=True)
            if a.get("tipo") == tipo and a.get("decision") == decision
        ]

    def _pesos(self, decision: str) -> pd.Series:
        crit = self._de_decision(decision, "criterio")
        w = pd.Series({c: float(self.G.nodes[c]["peso"]) for c in crit}, dtype=float)
        if w.empty or w.sum() <= 0:
            raise ValueError(f"la decisión {decision!r} no tiene criterios con peso > 0")
        return w / w.sum()

    def _puntuaciones(self, decision: str) -> pd.DataFrame:
        opciones = self._de_decision(decision, "opcion")
        crit = list(self._pesos(decision).index)
        P = pd.DataFrame(index=opciones, columns=crit, dtype=float)
        for o in opciones:
            for _, c, d in self.G.out_edges(o, data=True):
                if d.get("tipo") == "evalua" and c in crit:
                    P.loc[o, c] = float(d["puntuacion"])
        faltan = P.isna()
        if faltan.to_numpy().any():
            pares = [(o, c) for o in P.index for c in P.columns if faltan.loc[o, c]]
            raise ValueError(f"faltan puntuaciones 'evalua' para: {pares}")
        return P

    def matriz_decision(self, decision: str) -> pd.DataFrame:
        w = self._pesos(decision)
        P = self._puntuaciones(decision)
        M = P.copy()
        M["total"] = P[w.index].mul(w, axis=1).sum(axis=1)
        M["ranking"] = M["total"].rank(ascending=False, method="min").astype("Int64")
        M.loc["peso"] = [*w.values, float("nan"), pd.NA]
        return M

    def sensibilidad(self, decision: str, delta: float = 0.2) -> pd.DataFrame:
        """Mueve cada peso ×(1±delta), renormaliza y comprueba si cambia el ganador."""
        w0 = self._pesos(decision)
        P = self._puntuaciones(decision)
        ganador0 = P[w0.index].mul(w0, axis=1).sum(axis=1).idxmax()
        filas = []
        for c in w0.index:
            for signo in (-1, +1):
                w = w0.copy()
                w[c] *= 1 + signo * delta
                w /= w.sum()
                tot = P[w.index].mul(w, axis=1).sum(axis=1)
                g = tot.idxmax()
                margen = float(tot.max() - tot.drop(g).max()) if len(tot) > 1 else float("nan")
                filas.append(
                    {
                        "criterio": c,
                        "cambio": f"{signo * delta:+.0%}",
                        "ganador": g,
                        "cambia": g != ganador0,
                        "margen": margen,
                    }
                )
        return pd.DataFrame(filas)


if __name__ == "__main__":
    g = Grafo.cargar()
    print("Resumen:", g.resumen())
    print("Problemas:", g.validar() or "ninguno")
