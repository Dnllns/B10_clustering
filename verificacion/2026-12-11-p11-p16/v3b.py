"""V3: bloques por caracteres (vía proyectores isotípicos, no bases por órbitas) y energía D4
(vía <X, g·X> con rot90/transpuestas de numpy y exacta con Fraction). Solo m = 9, 11."""
import csv
from fractions import Fraction
from math import gcd
import numpy as np
import sympy as sp

PROY = "/home/dnllns/proyectos/B10_clustering"

def objetos(m):
    i = np.arange(m)[:, None]; j = np.arange(m)[None, :]
    V0 = (i * j) % m
    Vm = np.where(V0 == 0, m, V0)
    out = {"V0": V0, "Vm": Vm}
    for k in (1, 2, 3):
        f = (i**k + j**k) % m
        out[f"E{k}"] = np.where(f == 0, m, f)
    return out

def caracteres(m):
    U = [u for u in range(1, m) if gcd(u, m) == 1]
    ph = len(U)
    g = int(sp.primitive_root(m))
    log = {pow(g, e, m): e for e in range(ph)}
    chis = []
    for k in range(ph):
        chis.append({u: np.exp(2j * np.pi * k * log[u] / ph) for u in U})
    return U, ph, chis

def T(u, m):
    M = np.zeros((m, m))
    for i in range(m):
        M[i, (u * i) % m] = 1  # (T_u f)(i) = f(u i)
    return M

print("=== Bloques por caracteres (proyectores) ===")
for m in (9, 11):
    U, ph, chis = caracteres(m)
    Ts = {u: T(u, m) for u in U}
    for nom in ("V0", "Vm"):
        V = objetos(m)[nom].astype(float)
        ev = np.sort(np.linalg.eigvalsh(V))
        # V T_u = T_{u^-1} V
        conm = max(np.abs(V @ Ts[u] - Ts[pow(u, -1, m)] @ V).max() for u in U)
        todos = []
        info = []
        hechos = set()
        for k, chi in enumerate(chis):
            P = sum(np.conj(chi[u]) * Ts[u] for u in U) / ph
            kc = (-k) % ph
            Pc = sum(np.conj(chis[kc][u]) * Ts[u] for u in U) / ph
            dimk = int(round(np.trace(P).real))
            # V W_chi ⊂ W_chibar  <=>  V P = Pc V P
            lleva = np.abs(V @ P - Pc @ V @ P).max()
            par = abs(chi[m - 1] - 1) < 1e-12
            nulo = np.abs(V @ P).max()
            if k in hechos:
                continue
            hechos |= {k, kc}
            Q = P if kc == k else P + Pc
            B = Q @ V @ Q
            evb = np.linalg.eigvals(B)
            d = int(round(np.trace(Q).real))
            # autovalores del bloque: los d de mayor módulo no tienen por qué serlo; usar
            # la restricción: base ortonormal del rango de Q
            Uq, s, _ = np.linalg.svd(Q)
            Bq = Uq[:, :d].conj().T @ V @ Uq[:, :d]
            evq = np.sort(np.linalg.eigvalsh((Bq + Bq.conj().T) / 2))
            todos += list(evq)
            info.append((k, kc, "par" if par else "impar", d, np.round(evq, 6), f"{lleva:.1e}", f"{nulo:.1e}"))
        ok = np.allclose(np.sort(todos), ev, atol=1e-9)
        print(f"m={m} {nom}: max|V T_u − T_u⁻¹ V| = {conm:.1e}; unión de bloques = espectro: {ok}")
        for fila in info:
            print("   χ_%d(+χ_%d) %s dim %d: %s  [V W_χ⊂W_χ̄ resid %s; |V P_χ| %s]" % fila)

print("\n=== Bloques nulos de caracteres pares no principales: exacto con PARI ===")
import cypari2
pari = cypari2.Pari()
for m in (9, 11):
    U = [u for u in range(1, m) if gcd(u, m) == 1]; ph = len(U)
    g = int(sp.primitive_root(m)); log = {pow(g, e, m): e for e in range(ph)}
    z = pari(f"Mod(y, polcyclo({ph}, y))")
    for nom, V in objetos(m).items():
        if nom not in ("V0", "Vm"):
            continue
        res = []
        for k in range(1, ph):
            if (k * log[m - 1]) % ph != 0:
                continue  # impar
            # (V P_chi) = (1/ph) sum_u conj(chi(u)) V T_u ; comprobar = 0 entrada a entrada
            nul = True
            for i in range(m):
                for jj in range(m):
                    s = pari(0)
                    for u in U:
                        # (V T_u)[i, jj] = sum_l V[i,l] T_u[l,jj] = sum_{l: u l = jj} V[i,l]
                        l = (pow(u, -1, m) * jj) % m
                        s += int(V[i, l]) * z ** ((-k * log[u]) % ph)
                    if pari.lift(s) != 0:
                        nul = False
            res.append((k, nul))
        print(f"m={m} {nom}: caracteres pares no principales (k, V·P_χ = 0 exacto): {res}")

print("\n=== Energía D4: <X, gX> (exacto) ===")
def d4_toro(m):
    # matrices 2x2 actuando sobre (i, j) mod m; clase de cada elemento
    r = np.array([[0, 1], [-1, 0]]); s = np.array([[0, 1], [1, 0]]); I = np.eye(2, dtype=int)
    els = []
    Rk = I
    for e in range(4):
        els.append(("e" if e == 0 else ("r2" if e == 2 else "r"), Rk.copy()))
        RS = Rk @ s
        # diagonal si fija la diagonal o la antidiagonal (traza 0 y RS = ±s)
        cls = "diag" if (np.array_equal(RS, s) or np.array_equal(RS, -s)) else "eje"
        els.append((cls, RS))
        Rk = Rk @ r
    return els

def accion_toro(X, M):
    m = X.shape[0]
    Y = np.zeros_like(X, dtype=object)
    for i in range(m):
        for j in range(m):
            ii, jj = (M @ np.array([i, j])) % m
            Y[ii, jj] = int(X[i, j])
    return Y

def d4_visual_imgs(X):
    m = X.shape[0]
    idx = (np.arange(m) + 1) % m  # posición visual p <-> índice i = p+1 mod m
    A = X[np.ix_(idx, idx)].astype(object)
    return [("e", A), ("r", np.rot90(A, 1)), ("r2", np.rot90(A, 2)), ("r", np.rot90(A, 3)),
            ("diag", A.T), ("diag", np.rot90(A, 2).T), ("eje", np.flipud(A)), ("eje", np.fliplr(A))], A

TABLA = {"A1": (1, 1, 1, 1, 1), "A2": (1, 1, 1, -1, -1), "B_diag": (1, 1, -1, 1, -1),
         "B_eje": (1, 1, -1, -1, 1), "E": (2, -2, 0, 0, 0)}
CL = ("e", "r2", "r", "diag", "eje")

def energias_toro(X):
    m = X.shape[0]
    Xo = X.astype(object)
    tot = int((Xo * Xo).sum())
    prods = [(c, int((Xo * accion_toro(X, M)).sum())) for c, M in d4_toro(m)]
    return {rho: Fraction(ch[0] * sum(ch[CL.index(c)] * p for c, p in prods), 8 * tot) for rho, ch in TABLA.items()}

def energias_vis(X):
    imgs, A = d4_visual_imgs(X)
    tot = int((A * A).sum())
    prods = [(c, int((A * Y).sum())) for c, Y in imgs]
    return {rho: Fraction(ch[0] * sum(ch[CL.index(c)] * p for c, p in prods), 8 * tot) for rho, ch in TABLA.items()}

csvE = {}
with open(f"{PROY}/datos/p11_exploracion_espectral_energia.csv") as fh:
    for row in csv.DictReader(fh):
        csvE[(int(row["b"]), row["d4"], row["objeto"])] = row

discrep = 0
for m in (9, 11):
    b = m + 1
    objs = objetos(m)
    for etq, fn in (("toroidal", energias_toro), ("visual", energias_vis)):
        for nom in ("Vm", "V0", "E1", "E2", "E3"):
            en = fn(objs[nom])
            row = csvE[(b, etq, nom)]
            ok = all(Fraction(row[r]) == en[r] for r in TABLA)
            discrep += (not ok)
            print(f"m={m} {etq:8s} {nom}: " + " ".join(f"{r}={en[r]}" for r in TABLA) + f"  CSV igual: {ok}")
    # fórmula cerrada A1 y Pillai
    i = np.arange(m)[:, None]; j = np.arange(m)[None, :]
    n0 = int(((i * j) % m == 0).sum())
    pillai = sum(gcd(k, m) for k in range(1, m + 1))
    N = m * m
    nVm = int((objs["Vm"].astype(object) ** 2).sum()); nV0 = int((objs["V0"].astype(object) ** 2).sum())
    A1m = Fraction(m * m * (N + 3 * n0), 4 * nVm); A10 = Fraction(m * m * (N - n0), 4 * nV0)
    et = energias_toro(objs["Vm"]); e0 = energias_toro(objs["V0"])
    print(f"m={m}: n0={n0}, Pillai Σgcd(k,m)={pillai}, ‖Vm‖²={nVm}, ‖V0‖²={nV0}; A1(Vm) fórmula {A1m} vs calc {et['A1']}: {A1m == et['A1']}; A1(V0) fórmula {A10} vs {e0['A1']}: {A10 == e0['A1']}; A1+B_diag=1: {et['A1'] + et['B_diag'] == 1}")
    # nulo exacto: E<Xπ, P Xπ> = tr(P)·a + (1ᵀP1 − tr P)·c
    vals = [int(v) for v in objs["Vm"].ravel()]
    S1 = sum(vals); S2 = sum(v * v for v in vals)
    a = Fraction(S2, N); c = Fraction(S1 * S1 - S2, N * (N - 1))
    for etq, grupo in (("toroidal", [(cl, M) for cl, M in d4_toro(m)]),):
        pass
    # proyector P_rho como matriz N×N (toroidal) y E
    for etq in ("toroidal", "visual"):
        if etq == "toroidal":
            perms = []
            for cl, M in d4_toro(m):
                pm = np.zeros(N, dtype=int)
                for ii in range(m):
                    for jj in range(m):
                        i2, j2 = (M @ np.array([ii, jj])) % m
                        pm[ii * m + jj] = i2 * m + j2
                perms.append((cl, pm))
        else:
            A = np.arange(N).reshape(m, m).astype(object)
            imgs = [("e", A), ("r", np.rot90(A, 1)), ("r2", np.rot90(A, 2)), ("r", np.rot90(A, 3)),
                    ("diag", A.T), ("diag", np.rot90(A, 2).T), ("eje", np.flipud(A)), ("eje", np.fliplr(A))]
            perms = [(cl, Y.astype(int).ravel()) for cl, Y in imgs]
        ref = {}
        for rho, ch in TABLA.items():
            P = np.zeros((N, N), dtype=object)
            for cl, pm in perms:
                coef = ch[CL.index(cl)]
                if coef:
                    for q in range(N):
                        P[q, pm[q]] += coef
            P = P * Fraction(ch[0], 8)
            trP = sum(P[q, q] for q in range(N)); sP = sum(P.ravel())
            E = (trP * a + (sP - trP) * c) / S2
            ref[rho] = E
            row = csvE[(b, etq, f"E_nulo_{rho}")]
            okn = Fraction(row[rho]) == E
            discrep += (not okn)
        print(f"m={m} nulo {etq}: " + " ".join(f"{r}={ref[r]}" for r in TABLA) + "  (CSV coincide: %s)" % all(Fraction(csvE[(b, etq, f'E_nulo_{r}')][r]) == ref[r] for r in TABLA))
print("discrepancias con el CSV:", discrep)
