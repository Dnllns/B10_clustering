"""Verificación independiente de H10 / H14b (sin importar scripts.*).

1) Funciones literales propias (puertos del notebook a base b): rb_10_addition iterativo,
   rb_10_subtraction, exp_k por concatenación de cadenas en base b, producto de cifras.
2) Tablas de transición propias (MSD primero), minimización de Moore y estados alcanzables.
3) Núcleo b: clases de a(b^j n + r) en una ventana; autómata del núcleo (LSD primero) construido
   SOLO a partir de los valores de la sucesión; se comprueba exhaustivamente contra a(n).
4) Tamaño exacto del núcleo a partir de la tabla MSD (mapas f_w restringidos a alcanzables)
   y comparación con el recuento por ventana.
Uso: python -I automatas_indep.py
"""
import sys
import time
from multiprocessing import Pool


def digs(n, b):
    if n == 0:
        return [0]
    ds = []
    while n:
        n, d = divmod(n, b)
        ds.append(d)
    return ds[::-1]


def rb_mas(n, b):  # rb_10_addition: suma de cifras y repetir mientras > b-1
    n = sum(digs(n, b))
    while n > b - 1:
        n = sum(digs(n, b))
    return n


def rb_menos(n, b):  # rb_10_subtraction literal
    ds = digs(n, b)
    r = ds[0]
    for d in ds[1:]:
        r -= d
        while r < 0:
            r += b - 1
    return r


def exp_k(n, k, b):  # concatenación de las cadenas en base b de d^k
    cad = []
    for d in digs(n, b):
        cad += digs(d**k, b)
    z = 0
    for x in cad:
        z = z * b + x
    return z


def prod(n, b):
    p = 1
    for d in digs(n, b):
        p *= d
    return p


FUN = {
    "RB+∘exp1": lambda n, b: rb_mas(exp_k(n, 1, b), b),
    "RB+∘exp2": lambda n, b: rb_mas(exp_k(n, 2, b), b),
    "RB+∘exp3": lambda n, b: rb_mas(exp_k(n, 3, b), b),
    "RB-": lambda n, b: rb_menos(n, b),
    "RB-∘exp1": lambda n, b: rb_menos(exp_k(n, 1, b), b),
    "RB-∘exp2": lambda n, b: rb_menos(exp_k(n, 2, b), b),
    "RB-∘exp3": lambda n, b: rb_menos(exp_k(n, 3, b), b),
    "RB+∘P": lambda n, b: rb_mas(prod(n, b), b),
}


# ---------- tablas MSD propias: estados enteros 0..Q-1, delta[q][d], out[q], q0 = 0 ----------
def tabla(nombre, b):
    m = b - 1
    if nombre.startswith("RB+∘exp"):
        k = int(nombre[-1])
        # estado (s, z) codificado: 0 = (0, 0) inicial; 1 + s = (s, 1)
        delta = [[0] * b for _ in range(m + 1)]
        out = [0] * (m + 1)
        for q in range(m + 1):
            for d in range(b):
                if q == 0:
                    delta[q][d] = 0 if d == 0 else 1 + (d**k) % m
                else:
                    delta[q][d] = 1 + ((q - 1) + d**k) % m
            out[q] = 0 if q == 0 else ((q - 1) if (q - 1) != 0 else m)
        return delta, out
    if nombre.startswith("RB-"):
        k = 1 if nombre == "RB-" else int(nombre[-1])
        cad = [digs(d**k, b) for d in range(b)]

        def paso(q, x):  # q = 0 es I; q = 1 + r
            if q == 0:
                return 0 if x == 0 else 1 + x
            r = (q - 1) - x
            while r < 0:
                r += m
            return 1 + r

        delta = [[0] * b for _ in range(m + 2)]
        for q in range(m + 2):
            for d in range(b):
                e = q
                for x in cad[d]:
                    e = paso(e, x)
                delta[q][d] = e
        out = [0] + list(range(m + 1))
        return delta, out
    if nombre == "RB+∘P":
        # 0 = I, 1 = Z, 2 + r
        delta = [[0] * b for _ in range(m + 2)]
        for d in range(b):
            delta[0][d] = 0 if d == 0 else 2 + d % m
            delta[1][d] = 1
        for r in range(m):
            for d in range(b):
                delta[2 + r][d] = 1 if d == 0 else 2 + (r * d) % m
        out = [0, 0] + [(r if r else m) for r in range(m)]
        return delta, out
    raise ValueError(nombre)


def correr(delta, out, ds):
    q = 0
    for d in ds:
        q = delta[q][d]
    return out[q]


def alcanzables(delta, b):
    vis, pila = {0}, [0]
    while pila:
        q = pila.pop()
        for d in range(b):
            if delta[q][d] not in vis:
                vis.add(delta[q][d])
                pila.append(delta[q][d])
    return sorted(vis)


def moore(delta, out, estados, b):
    clase = {q: out[q] for q in estados}
    while True:
        firma = {q: (clase[q], tuple(clase[delta[q][d]] for d in range(b))) for q in estados}
        ids = {}
        nueva = {q: ids.setdefault(firma[q], len(ids)) for q in estados}
        if len(set(nueva.values())) == len(set(clase.values())):
            return len(ids)
        clase = nueva


def nucleo_exacto(delta, out, b):
    """#{τ∘f_w restringido a alcanzables}: tamaño exacto del núcleo b (lectura LSD)."""
    R = alcanzables(delta, b)
    ident = tuple(R)  # f_ε como tupla de imágenes de cada estado de R
    vistos_f = {ident}
    pila = [ident]
    salidas = {tuple(out[q] for q in ident)}
    while pila:
        f = pila.pop()
        for d in range(b):
            # f_{d w} = f_w ∘ f_d : q -> f_w(δ(q, d)); f está indexada por la posición en R
            pos = {q: i for i, q in enumerate(R)}
            g = tuple(f[pos[delta[q][d]]] if delta[q][d] in pos else None for q in R)
            if g not in vistos_f:
                vistos_f.add(g)
                pila.append(g)
                salidas.add(tuple(out[q] for q in g))
    return len(salidas), len(vistos_f)


def nucleo_ventana(vals, b, Nw, J):
    """Clases de a(b^j n + r), n < Nw, para j ≤ J. Devuelve recuentos acumulados por nivel."""
    clases = {}
    por_nivel = []
    for j in range(J + 1):
        bj = b**j
        for r in range(bj):
            sub = tuple(vals[bj * n + r] for n in range(Nw))
            clases.setdefault(sub, (j, r))
        por_nivel.append(len(clases))
    return por_nivel, clases


def automata_nucleo(vals, b, Nw, J):
    """Autómata LSD construido solo con valores: estado = clase de ventana; s -> s(b n + d)."""
    def ventana(j, r):
        bj = b**j
        return tuple(vals[bj * n + r] for n in range(Nw))

    ids = {}
    trans = {}
    cola = [(0, 0)]
    ids[ventana(0, 0)] = 0
    rep = {0: (0, 0)}
    while cola:
        j, r = cola.pop(0)
        s = ids[ventana(j, r)]
        for d in range(b):
            j2, r2 = j + 1, r + d * b**j
            if b**j2 * (Nw - 1) + r2 >= len(vals):
                return None  # ventana insuficiente
            w = ventana(j2, r2)
            if w not in ids:
                ids[w] = len(ids)
                rep[ids[w]] = (j2, r2)
                cola.append((j2, r2))
            trans[(s, d)] = ids[w]
    salida = {s: vals[rep[s][1]] for s in rep}  # s(0) = a(r)
    return trans, salida, len(ids)


def caso(args):
    nombre, b, k_lim = args
    f = FUN[nombre]
    m = b - 1
    t0 = time.time()
    delta, out = tabla(nombre, b)
    # (2) exhaustivo frente a la función literal, con y sin ceros a la izquierda
    L = 1
    while b ** (L + 1) <= 200_000:
        L += 1
    fallos = cz = 0
    for n in range(b**L):
        ds = digs(n, b)
        v = correr(delta, out, ds)
        fallos += v != f(n, b)
        cz += v != correr(delta, out, [0, 0, 0] + ds)
    R = alcanzables(delta, b)
    nmin = moore(delta, out, R, b)
    nk_exacto, nf = nucleo_exacto(delta, out, b)
    # (3) núcleo por ventana a partir de valores literales
    Nw = 150
    J = {3: 8, 7: 4, 10: 3}.get(b, 3)
    N = b**J * Nw + b**J
    vals = [f(n, b) for n in range(N)]
    por_nivel, _ = nucleo_ventana(vals, b, Nw, J)
    auto = automata_nucleo(vals, b, Nw // b, J)  # ventana más corta para poder transitar
    if auto is None:
        res_auto = "ventana insuficiente"
    else:
        trans, salida, nk = auto
        malos = 0
        for n in range(b**L):
            s = 0
            for d in reversed(digs(n, b)):
                s = trans[(s, d)]
            malos += salida[s] != vals[n] if n < len(vals) else salida[s] != f(n, b)
        res_auto = f"{nk} estados LSD, fallos {malos}/{b**L}"
    return (f"{nombre:9s} b={b:2d}: tabla MSD {len(delta)} estados, alcanzables {len(R)}, mínimo {nmin} | "
            f"exhaustivo n<{b}^{L}: fallos {fallos}, ceros izq {cz} | núcleo exacto (tabla) {nk_exacto} | "
            f"núcleo ventana por nivel j=0..{J}: {por_nivel} | autómata del núcleo: {res_auto} "
            f"({time.time() - t0:.0f} s)")


if __name__ == "__main__":
    tareas = [(nom, b, None) for b in (3, 7, 10) for nom in FUN]
    with Pool(8) as p:
        for linea in p.imap(caso, tareas):
            print(linea, flush=True)
