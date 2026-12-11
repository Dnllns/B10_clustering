"""Extrae el nodo hipotesis:h20 del grafo en varias versiones de git y compara claves."""
import json, subprocess, sys
REPO = "/home/dnllns/proyectos/B10_clustering"
HID = "hipotesis:h20-c2prima-valores-dft-distintos"
revs = sys.argv[1:]
nodos = {}
for r in revs:
    try:
        txt = subprocess.run(["git", "-C", REPO, "show", f"{r}:grafo/grafo_conocimiento.json"],
                             capture_output=True, text=True, check=True).stdout
    except subprocess.CalledProcessError:
        print(r, "sin grafo"); continue
    g = json.loads(txt)
    n = [x for x in g["nodes"] if x.get("id") == HID]
    nodos[r] = n[0] if n else None
    aristas = [(e.get("source"), e.get("target"), e.get("key") or e.get("tipo") or e.get("relacion"))
               for e in g.get("links", g.get("edges", [])) if HID in (e.get("source"), e.get("target"))]
    print(f"== {r}: nodo {'presente' if n else 'AUSENTE'}; aristas: {aristas}")
base = nodos.get(revs[0])
if base:
    print(json.dumps(base, ensure_ascii=False, indent=1))
for r in revs[1:]:
    n = nodos.get(r)
    if n is None or base is None:
        continue
    dif = {k: (base.get(k), n.get(k)) for k in set(base) | set(n) if base.get(k) != n.get(k)}
    print(f"-- cambios {revs[0]} -> {r}: {json.dumps(dif, ensure_ascii=False) if dif else 'ninguno'}")
