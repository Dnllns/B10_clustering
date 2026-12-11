"""Caso 2D (H10 y la extensión a RB⁻): esquina M_e de M_{e+1}, autómatas de pares propios y
dependencia de e del producto. Sin importar scripts.*."""
import sys

sys.argv = [sys.argv[0]]
exec(open("automatas_indep.py").read().split('if __name__ == "__main__":')[0])


def M(fun, b, e):
    w = b**e
    return [[fun(i * w + j, b) for j in range(w)] for i in range(w)]


def esquina(Me, Me1, w):
    return all(Me[i][j] == Me1[i][j] for i in range(w) for j in range(w))


def pares(i, j, b):
    di, dj = digs(i, b), digs(j, b)
    L = max(len(di), len(dj))
    return list(zip([0] * (L - len(di)) + di, [0] * (L - len(dj)) + dj))


def auto2d_h10(i, j, b, k):
    m = b - 1
    s, z = 0, 0
    for x, y in [(0, 0)] * 2 + pares(i, j, b):  # dos pares (0,0) de relleno extra
        s = (s + x**k + y**k) % m
        z = z or (x != 0 or y != 0)
    return 0 if not z else (s if s else m)


def auto2d_rbm(i, j, b):
    """Estado (q_i, sj, nzj, q_j); q_* es el autómata RB⁻ (0 = I, 1 + r)."""
    m = b - 1
    delta, out = tabla("RB-", b)
    qi, sj, nzj, qj = 0, 0, 0, 0
    for x, y in [(0, 0)] * 2 + pares(i, j, b):
        qi = delta[qi][x]
        qj = delta[qj][y]
        sj = (sj + y) % m
        nzj = nzj or y != 0
    if qi == 0:
        return out[qj]
    if not nzj:
        return out[qi]
    return (out[qi] - sj) % m


for b in (3, 7, 10):
    for nombre in ("RB+∘exp1", "RB+∘exp2", "RB-", "RB-∘exp2", "RB+∘P"):
        f = FUN[nombre]
        res = []
        for e in (1, 2):
            if b**(e + 1) > 1000:
                res.append(f"e={e}: (omitido)")
                continue
            ok = esquina(M(f, b, e), M(f, b, e + 1), b**e)
            res.append(f"M_{e} esquina de M_{e+1}: {ok}")
        print(f"{nombre:9s} b={b:2d}: " + "; ".join(res), flush=True)
    # autómatas 2D propios frente a las celdas literales, e = 1, 2 (y e = 3 en b = 3, 7)
    fallos_h10 = {1: 0, 2: 0}
    fallos_rbm = 0
    casos = 0
    for e in (1, 2, 3):
        w = b**e
        if w > 400:
            continue
        for i in range(w):
            for j in range(w):
                n = i * w + j
                casos += 1
                for k in (1, 2):
                    fallos_h10[k] += auto2d_h10(i, j, b, k) != FUN[f"RB+∘exp{k}"](n, b)
                fallos_rbm += auto2d_rbm(i, j, b) != rb_menos(n, b)
    print(f"   b={b}: autómata 2D H10 (k=1,2) fallos {fallos_h10}; autómata 2D RB⁻ fallos {fallos_rbm}; {casos} celdas", flush=True)
