"""H13 · Duplicar y reducir a una cifra en base b (origen: aporte del usuario, «el sueño»).

Sucesión observada: x_0 = 1, x_{t+1} = RB⁺_b(2·x_t), con RB⁺_b la raíz digital del motor
(valores en 1..m, m = b−1; los múltiplos de m se representan como m).

Teoría (sin ejecutar el experimento): x_t ≡ 2^t (mod m). Con m = 2^a·m′ (m′ impar):
  - preperiodo = a (número de pasos antes de entrar en el ciclo);
  - periodo = ord_{m′}(2) (1 si m′ = 1);
  - conjunto visitado = {2^t mod m : 0 ≤ t < a + periodo}, representando 0 como m;
  - excluidos = {1..m} − visitados (en base 10: {3, 6, 9});
  - para b ≥ 4: «visita todos los restos 1..m−1» ⇔ m primo impar y 2 raíz primitiva mod m.

LECTURA LITERAL Y VARIABLES FIJADAS (antes de ejecutar nada):
  - Bases de confirmación: 3..36 excepto 10 y 12 (usadas en el texto que originó H13).
  - Pasos observados por base: T = 3·m + 10 (holgura sobre preperiodo + periodo ≤ m).
  - Preperiodo y periodo observados: primera repetición de un valor en x_0..x_T.
  - Comparación EXACTA de: preperiodo, periodo, conjunto visitado y conjunto excluido.
  - (c) se evalúa solo para b ≥ 4; lista predicha derivada de la teoría.
  - Refutación: cualquier base de confirmación con alguna de las 4 magnitudes distinta de la
    predicha, o (c) distinto de la lista predicha.

Uso:
  --preregistrar  calcula SOLO la predicción teórica y la guarda en el grafo (commit prereg).
  --ejecutar      calcula la sucesión con el motor y compara (commit exp, posterior).
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

from sympy import isprime, n_order

SESION = "2026-12-10"
HID = "hipotesis:h13-duplicar-base"
BASES_EXPLORADAS = [10, 12]
BASES_CONFIRMACION = [b for b in range(3, 37) if b not in BASES_EXPLORADAS]
RAIZ = Path(__file__).resolve().parent.parent


# ---------------------------------------------------------------- teoría
def _descomponer(m: int) -> tuple[int, int]:
    a = 0
    while m % 2 == 0:
        m //= 2
        a += 1
    return a, m


def prediccion(b: int) -> dict[str, object]:
    m = b - 1
    a, mi = _descomponer(m)
    periodo = 1 if mi == 1 else int(n_order(2, mi))
    visitados = sorted({(pow(2, t, m) or m) for t in range(a + periodo)})
    excluidos = sorted(set(range(1, m + 1)) - set(visitados))
    todos = (b >= 4) and m % 2 == 1 and isprime(m) and periodo == m - 1
    return {
        "preperiodo": a,
        "periodo": periodo,
        "visitados": visitados,
        "excluidos": excluidos,
        "recorre_todos": todos,
    }


# ---------------------------------------------------------- experimento
def observacion(b: int) -> dict[str, object]:
    from scripts.simetrias.cifras import rb_suma

    m = b - 1
    xs = [1]
    for _ in range(3 * m + 10):
        xs.append(rb_suma(2 * xs[-1], b))
    vistos: dict[int, int] = {}
    for t, x in enumerate(xs):
        if x in vistos:
            pre, per = vistos[x], t - vistos[x]
            break
        vistos[x] = t
    else:  # pragma: no cover
        raise RuntimeError(f"sin repetición en b={b}")
    visitados = sorted(set(xs))
    return {
        "preperiodo": pre,
        "periodo": per,
        "visitados": visitados,
        "excluidos": sorted(set(range(1, m + 1)) - set(visitados)),
        "recorre_todos": (b >= 4) and set(range(1, m)) <= set(visitados),
    }


# ------------------------------------------------------------- acciones
def preregistrar() -> None:
    from scripts.grafo import Grafo

    g = Grafo.cargar()
    if HID in g.G:
        raise SystemExit(f"{HID} ya existe: un preregistro no se sobrescribe")
    pred = {str(b): prediccion(b) for b in BASES_CONFIRMACION}
    lista_c = [b for b in BASES_CONFIRMACION if b >= 4 and pred[str(b)]["recorre_todos"]]
    fuente = "fuente:aporte-usuario-sueno-369"
    if fuente not in g.G:
        g.nodo(
            fuente,
            "fuente",
            "Aporte del usuario (sueño): 3-6-9, ángulos, cimática (2026-12-10)",
            url="fuentes/aporte-usuario-sueno-369-chladni-2026-12-10.md",
            fiabilidad="bajo",
            nota="baja como evidencia; alta como origen de hipótesis",
            sesion=SESION,
        )
    g.nodo(
        HID,
        "hipotesis",
        "H13. Duplicar y reducir en base b: x_t ≡ 2^t (mod b−1); preperiodo v₂(b−1), "
        "periodo ord_{m′}(2), visitados/excluidos exactos; recorre todos los restos ⇔ "
        "b−1 primo impar con 2 raíz primitiva",
        origen="sueño del usuario + teoría (orden multiplicativo); script p13_duplicar_base.py",
        estado="preregistrada",
        prediccion={"por_base": pred, "c_lista_recorre_todos": lista_c},
        criterio_refutacion="cualquier base de confirmación con preperiodo, periodo, "
        "visitados o excluidos distintos de lo predicho, o lista (c) distinta",
        bases_exploradas=BASES_EXPLORADAS,
        bases_confirmacion=BASES_CONFIRMACION,
        sesion=SESION,
    )
    g.arista(HID, fuente, "cita")
    g.arista(HID, "hipotesis:h8-periodo-carmichael", "deriva_de")
    g.arista("pregunta:p7-estructura-general", HID, "depende_de")
    print("Lista (c) predicha:", lista_c)
    print("Problemas:", g.guardar() or "ninguno")


def ejecutar() -> None:
    from scripts.grafo import Grafo

    g = Grafo.cargar()
    pred = g.G.nodes[HID]["prediccion"]
    filas, fallos = [], []
    for b in BASES_CONFIRMACION:
        p, o = pred["por_base"][str(b)], observacion(b)
        ok = {k: p[k] == o[k] for k in ("preperiodo", "periodo", "visitados", "excluidos")}
        if not all(ok.values()):
            fallos.append((b, ok))
        filas.append(
            {"b": b, **{f"obs_{k}": o[k] for k in o}, **{f"ok_{k}": v for k, v in ok.items()}}
        )
    lista_obs = [b for b in BASES_CONFIRMACION if b >= 4 and observacion(b)["recorre_todos"]]
    ok_c = lista_obs == pred["c_lista_recorre_todos"]
    salida = RAIZ / "datos" / "p13_duplicar_base.csv"
    with salida.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)
    print(f"Bases que cumplen: {len(BASES_CONFIRMACION) - len(fallos)}/{len(BASES_CONFIRMACION)}")
    print("Fallos:", fallos or "ninguno")
    print(f"(c) observada {lista_obs} | predicha {pred['c_lista_recorre_todos']} | ok={ok_c}")
    print("Resultado:", "CONFIRMADA" if not fallos and ok_c else "REFUTADA")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    grupo = ap.add_mutually_exclusive_group(required=True)
    grupo.add_argument("--preregistrar", action="store_true")
    grupo.add_argument("--ejecutar", action="store_true")
    args = ap.parse_args()
    preregistrar() if args.preregistrar else ejecutar()
