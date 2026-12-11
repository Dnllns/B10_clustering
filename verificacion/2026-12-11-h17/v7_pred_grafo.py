import json, subprocess
import cypari2
pari = cypari2.Pari()
REPO = "/home/dnllns/proyectos/B10_clustering"
d = json.loads(subprocess.run(["git", "-C", REPO, "show", "prereg/h17:grafo/grafo_conocimiento.json"],
                              capture_output=True, text=True, check=True).stdout)
n = next(x for x in d["nodes"] if x["id"] == "hipotesis:h17-cuadrado-vedico-rango-valores")
pr = n["prediccion"]
c1, c0 = pr["C1_rango_vm"], pr["C0_rango_v0_control"]
dom = [m for m in range(4, 61) if m not in (9, 11)]
assert sorted(map(int, c1)) == dom and sorted(map(int, c0)) == dom, "dominio distinto"
mal = []
for m in dom:
    Vm = pari.matrix(m, m, [(m if (i*j) % m == 0 else (i*j) % m) for i in range(m) for j in range(m)])
    V0 = pari.matrix(m, m, [(i*j) % m for i in range(m) for j in range(m)])
    if int(pari.matrank(Vm)) != c1[str(m)] or int(pari.matrank(V0)) != c0[str(m)]:
        mal.append(m)
print("C1/C0 del grafo (55 m) frente a matrank de PARI: discrepancias", mal or "ninguna")
print("C2 del grafo:", pr["C2_valores_distintos"], "| umbral", pr["umbral_igualdad"], "| dps", pr["dps"])
# resultados del CSV de H17
csv = subprocess.run(["git", "-C", REPO, "show", "4297d0f:datos/p11_h17_rango_valores.csv"], capture_output=True, text=True).stdout.splitlines()
filas = [l.split(",") for l in csv[1:]]
print("C1 ok en CSV:", sum(1 for f in filas if f[0] == "C1" and f[4] == "True"), "de", sum(1 for f in filas if f[0] == "C1"))
print("C2 ok en CSV:", [(f[1], f[4]) for f in filas if f[0] == "C2" and f[4] != "True"])
