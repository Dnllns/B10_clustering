"""Extrae el nodo H19 del grafo en varios commits y compara."""
import json
import subprocess
import sys

REPO = "/home/dnllns/proyectos/B10_clustering"
HID = "hipotesis:h19-rb-resta-paridad-base"
commits = sys.argv[1:]
vals = {}
for c in commits:
    try:
        raw = subprocess.check_output(["git", "-C", REPO, "show", f"{c}:grafo/grafo_conocimiento.json"])
    except subprocess.CalledProcessError:
        print(c, "sin grafo")
        continue
    g = json.loads(raw)
    nodes = [n for n in g["nodes"] if n.get("id") == HID]
    edges = [e for e in g.get("links", g.get("edges", [])) if HID in (e.get("source"), e.get("target"))]
    vals[c] = (json.dumps(nodes, sort_keys=True, ensure_ascii=False), json.dumps(edges, sort_keys=True, ensure_ascii=False))
    print(c, "nodo presente:", bool(nodes), "aristas:", len(edges))
ref = None
for c, v in vals.items():
    if ref is None and v[0] != "[]":
        ref = (c, v)
for c, v in vals.items():
    if ref:
        print(c, "nodo igual al de", ref[0], ":", v[0] == ref[1][0], "| aristas iguales:", v[1] == ref[1][1])
if ref:
    print(json.dumps(json.loads(ref[1][0]), indent=1, ensure_ascii=False))
    print(json.dumps(json.loads(ref[1][1]), indent=1, ensure_ascii=False))
