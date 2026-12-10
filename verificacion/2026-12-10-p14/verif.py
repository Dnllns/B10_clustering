"""Verificación independiente de H14 (no importa nada del proyecto)."""
import csv, json, sys, time
D = sys.argv[1]
SYM = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def cifras(n, b):  # lista MSB primero, divmod propio
    if n == 0:
        return [0]
    out = []
    while n:
        n, r = divmod(n, b)
        out.append(r)
    return out[::-1]

def to_str(n, b):
    return "".join(SYM[d] for d in cifras(n, b))

def exp_k_str(n, k, b):  # concatena las cadenas de d^k en base b
    return "".join(to_str(d**k, b) for d in cifras(n, b))

def rb_resta_literal(s, b):  # bucle literal del notebook sobre la cadena
    rb = 0
    first = True
    for ch in s:
        if first:
            rb = int(ch, 36); first = False; continue
        rb -= int(ch, 36)
        while rb < 0:
            rb += b - 1
    return rb

def lider(x, b):
    return cifras(x, b)[0]

def pred(b, e, k):
    m, w = b - 1, b**e
    c, r = divmod(w - 1, m); assert r == 0
    f = [lider(L**k, b) for L in range(1, b)]
    return 2*w - 1 + c*c*sum(1 for x in f for y in f if (2*(x-y)) % m == 0)

def obs(b, w, k, n0=0):
    # cache por n: n en [n0, n0+w*w)
    v = [rb_resta_literal(exp_k_str(n0 + n, k, b), b) for n in range(w*w)]
    return sum(1 for i in range(w) for j in range(w) if v[i*w+j] == v[j*w+i])

if __name__ == "__main__":
    P = json.load(open(f"{D}/pred.json"))
    rows = {(int(r["b"]), int(r["e"]), int(r["k"])): r for r in csv.DictReader(open(sys.argv[2]))}
    bad = 0; t = time.time()
    for (b, e, k), r in sorted(rows.items()):
        o = obs(b, b**e, k); p = pred(b, e, k)
        ok = (o == int(r["observado"]) == int(r["predicho"]) == p == P[f"{b},{e},{k}"])
        if not ok:
            bad += 1; print("DISCREPANCIA", b, e, k, o, p, r)
    print("casos", len(rows), "discrepancias", bad, "claves grafo", len(P), f"{time.time()-t:.0f}s")
    # consistencia: CASOS del CSV = los del preregistro
    esperado = {(b, e, k) for b in [5,6,7,8,9,11,12,13,16] for e in (1,2,3) if b**e <= 729 for k in [1,2,3,5,6]}
    print("conjunto de casos idéntico:", set(rows) == esperado, "base 10 ausente:", all(b != 10 for b,_,_ in rows))
