"""Núcleo 10 más profundo (J = 5) para las sucesiones cuyo recuento no se estabilizó con J = 3."""
import sys
from multiprocessing import Pool

sys.argv = [sys.argv[0]]
src = open("automatas_indep.py").read().split('if __name__ == "__main__":')[0]
exec(src)


def caso10(nombre):
    b, Nw, J = 10, 40, 5
    f = FUN[nombre]
    delta, out = tabla(nombre, b)
    nk_exacto, _ = nucleo_exacto(delta, out, b)
    N = b**J * Nw + b**J
    vals = [f(n, b) for n in range(N)]
    por_nivel, _ = nucleo_ventana(vals, b, Nw, J)
    auto = automata_nucleo(vals, b, 12, J)
    if auto is None:
        res = "ventana insuficiente"
    else:
        trans, salida, nk = auto
        malos = 0
        for n in range(10**5):
            s = 0
            for d in reversed(digs(n, b)):
                s = trans[(s, d)]
            malos += salida[s] != vals[n]
        res = f"{nk} estados LSD, fallos {malos}/100000"
    return f"{nombre:9s} b=10: núcleo exacto {nk_exacto} | ventana (n<{Nw}) j=0..{J}: {por_nivel} | autómata del núcleo: {res}"


with Pool(6) as p:
    for linea in p.imap(caso10, ["RB+∘exp1", "RB+∘exp2", "RB+∘exp3", "RB-", "RB-∘exp1", "RB-∘exp2", "RB-∘exp3"]):
        print(linea, flush=True)
