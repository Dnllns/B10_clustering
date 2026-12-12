"""Compara los recuentos independientes (recuentos_v2.npz) con los CSV del experimento de H22
y recalcula P1–P4, amplitudes y fracciones de L = 1. Sin aleatoriedad."""
import csv, sys, math
from math import gcd
import numpy as np
sys.path.insert(0, sys.argv[3])
from v2_recuentos import cortes, rejilla, k_b, BASES

D = np.load(sys.argv[1]); ORIG = sys.argv[2]

def c(L, r, m): return 1 if gcd((2 * L - r) % m, m) == 1 else 0
def phi(m): return sum(1 for a in range(1, m + 1) if gcd(a, m) == 1)

cond = {}
for f in csv.DictReader(open(f'{ORIG}/p17_h22_condicional.csv')):
    cond[(int(f['base']), int(f['L']), int(f['r']))] = f
marg = {}
for f in csv.DictReader(open(f'{ORIG}/p17_h22_marginal.csv')):
    marg[(int(f['base']), int(f['N']), int(f['r']))] = f
res = {int(f['base']): f for f in csv.DictReader(open(f'{ORIG}/p17_h22_resumen.csv'))}

peor = dict(cond_f=0.0, marg_f=0.0)
for b in BASES:
    m, ph = b - 1, phi(b - 1)
    rej, cs, Ls = cortes(b)
    M = D[f'b{b}']                                   # intervalos x restos a = p mod m
    # tabla (L, r) en N_max: r = (2L - a) mod m
    T = np.zeros((b, m), dtype=np.int64)
    for s, L in enumerate(Ls):
        for a in range(m):
            T[L, (2 * L - a) % m] += M[s, a]
    # marginales acumuladas en cada N de la rejilla
    hi = np.array(cs[1:])                              # extremos superiores (exclusivos)
    fr_rows, tot_rows = [], []
    for N in rej:
        sel = hi <= N + 1
        v = np.zeros(m, dtype=np.int64)
        for s in np.flatnonzero(sel):
            L = Ls[s]
            for a in range(m):
                v[(2 * L - a) % m] += M[s, a]
        fr_rows.append(v / v.sum()); tot_rows.append(int(v.sum()))
    # comparaciones con CSV
    err_nL = err_pi = 0
    for L in range(1, b):
        nL = int(T[L].sum())
        for r in range(m):
            f = cond[(b, L, r)]
            err_nL += int(f['n_L']) != nL
            peor['cond_f'] = max(peor['cond_f'], abs(float(f['f_obs']) - T[L, r] / nL))
    for i, N in enumerate(rej):
        for r in range(m):
            f = marg[(b, N, r)]
            err_pi += int(f['pi_estrella']) != tot_rows[i]
            peor['marg_f'] = max(peor['marg_f'], abs(float(f['f_obs']) - fr_rows[i][r]))
    # P1, P4
    p1_fallos, p4 = 0, True
    max_ratio_p1 = 0.0
    for L in range(1, b):
        nL = int(T[L].sum()); eps = max(0.002, 5 / math.sqrt(ph * nL))
        for r in range(m):
            d = abs(T[L, r] / nL - c(L, r, m) / ph)
            p1_fallos += d > eps; max_ratio_p1 = max(max_ratio_p1, d / eps)
            p4 &= (T[L, r] > 0) == (c(L, r, m) == 1)
    # P2 con la predicción del CSV de prereg (se compara con mis f)
    pred = {}
    for f in csv.DictReader(open(f'{ORIG}/p17_h22_prediccion.csv')):
        if int(f['base']) == b:
            pred[(int(f['N']), int(f['r']))] = float(f['f_pred_li'])
    p2_fallos, max_ratio_p2, eps_max = 0, 0.0, 0.0
    for i, N in enumerate(rej):
        eps = max(0.002, 2.5 / math.sqrt(tot_rows[i])); eps_max = max(eps_max, eps)
        for r in range(m):
            d = abs(fr_rows[i][r] - pred[(N, r)])
            p2_fallos += d > eps; max_ratio_p2 = max(max_ratio_p2, d / eps)
    A_obs = max(max(fr[r] for fr in fr_rows) - min(fr[r] for fr in fr_rows) for r in range(m))
    A_pred = max(max(pred[(N, r)] for N in rej) - min(pred[(N, r)] for N in rej) for r in range(m))
    B = b ** k_b(b); i1, i2 = rej.index(B), rej.index(2 * B)
    def fracL1(i):
        N = rej[i]; tot = 0
        for s in np.flatnonzero(hi <= N + 1):
            if Ls[s] == 1: tot += M[s].sum()
        return tot / tot_rows[i]
    R = res[b]
    print(f"b={b:2d} pi*(Nmax)={tot_rows[-1]} csv={R['pi_estrella_Nmax']} | err n_L={err_nL} err pi*={err_pi} "
          f"| P1 fallos={p1_fallos} (máx d/eps={max_ratio_p1:.3f}) P2 fallos={p2_fallos} (máx d/eps={max_ratio_p2:.3f}) P4={p4} "
          f"| A_obs={A_obs:.6f} (csv {R['Amax_obs']}) A_pred={A_pred:.6f} (csv {R['Amax_pred']}) eps_max={eps_max:.5f} "
          f"| fracL1 t=1 {fracL1(i1):.5f} (csv {R['frac_L1_t1']}) t=2 {fracL1(i2):.5f} (csv {R['frac_L1_t2']})")
print('máx |f_obs CSV − f mía|: condicional', peor['cond_f'], ' marginal', peor['marg_f'])
