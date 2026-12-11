import json, subprocess, sys
REPO = "/home/dnllns/proyectos/B10_clustering"
HID = "hipotesis:h17-cuadrado-vedico-rango-valores"
def nodo(ref):
    txt = subprocess.run(["git", "-C", REPO, "show", f"{ref}:grafo/grafo_conocimiento.json"],
                         capture_output=True, text=True, check=True).stdout
    d = json.loads(txt)
    for n in d["nodes"]:
        if n.get("id") == HID:
            return n
    return None
refs = ["prereg/h17", "4297d0f", "036707a", "ca2d7e1", "HEAD"]
ns = {r: nodo(r) for r in refs}
base = ns["prereg/h17"]
print("prereg keys:", sorted(base))
for k in ("prediccion", "criterio_refutacion", "dominio", "estado", "etiqueta", "confirmado"):
    print(k, "=>", json.dumps(base.get(k), ensure_ascii=False)[:400])
for r in refs[1:]:
    n = ns[r]
    if n is None:
        print(r, "NODO AUSENTE"); continue
    cambios = {k for k in set(base) | set(n) if base.get(k) != n.get(k)}
    print(r, "claves cambiadas:", sorted(cambios))
    for k in ("prediccion", "criterio_refutacion", "dominio"):
        print("   ", k, "igual" if base.get(k) == n.get(k) else "DISTINTO")
# also check working tree
d = json.load(open(f"{REPO}/grafo/grafo_conocimiento.json"))
n = next(x for x in d["nodes"] if x.get("id") == HID)
print("arbol de trabajo: pred igual" if n.get("prediccion") == base.get("prediccion") else "arbol: PRED DISTINTA",
      "| crit igual" if n.get("criterio_refutacion") == base.get("criterio_refutacion") else "| CRIT DISTINTO")
for k in sorted(set(base) | set(n)):
    if base.get(k) != n.get(k):
        print("  arbol cambia", k, "->", json.dumps(n.get(k), ensure_ascii=False)[:600])
