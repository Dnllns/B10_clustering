import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'
import sys, time, csv
sys.path.insert(0, '.')
import numpy as np, scipy.fft
from multiprocessing import Pool
from sympy import divisor_sigma
from nucleo_v import *

def uno(m):
    t0 = time.time()
    g, t = clase_ids(m)
    # id único de clase: (g, t)
    key = g.astype(np.int64) * 4096 + t
    ukeys, inv = np.unique(key.ravel(), return_inverse=True)
    inv = inv.reshape(m, m)
    sig = int(divisor_sigma(m))
    assert len(ukeys) == sig, (m, len(ukeys), sig)
    # representante: primera aparición
    first = np.full(len(ukeys), -1); flat = inv.ravel()
    order = np.argsort(flat, kind='stable'); fpos = order[np.searchsorted(flat[order], np.arange(len(ukeys)))]
    ra, rc = np.divmod(fpos, m)
    ls = primos_l(m, 3)
    hu = np.zeros((sig, 3), dtype=np.int64); fallos_const = 0
    for k, l in enumerate(ls):
        r = raiz_orden(m, l)
        Fm = F_mod(m, l, r)
        rep = Fm[ra, rc]
        fallos_const += int(np.count_nonzero(Fm != rep[inv]))
        hu[:, k] = rep
    _, hinv, cnt = np.unique(hu, axis=0, return_inverse=True, return_counts=True)
    hinv = hinv.ravel()
    nval_huella = len(cnt)
    nulas = int(np.count_nonzero(~hu.any(axis=1)))
    grupos = [[(int(ukeys[i] // 4096), int(ukeys[i] % 4096)) for i in np.flatnonzero(hinv == h)] for h in np.flatnonzero(cnt > 1)]
    # vía numérica propia: scipy.fft
    Ff = scipy.fft.fft2(((np.arange(m)[:, None] * np.arange(m)[None, :]) % m).astype(np.float64))
    vb = Ff.real[ra, rc]
    const_b = float(np.abs(Ff.real - vb[inv]).max())
    # separación mínima entre clases de huellas distintas, y dispersión dentro de grupos
    reps_h = np.array([vb[hinv == h].mean() for h in range(len(cnt))])
    sep = float(np.diff(np.sort(reps_h)).min())
    disp = max([float(np.ptp(vb[hinv == h])) for h in np.flatnonzero(cnt > 1)] or [0.0])
    return dict(m=m, sigma=sig, valores=nval_huella, nulas=nulas, fallos_const=fallos_const,
                grupos=' | '.join(' '.join(f'[{a},{b}]' for a, b in gr) for gr in grupos),
                sep_min=sep, disp_grupos=disp, cero_min=float(np.abs(vb).min()), const_b=const_b,
                imag_max=float(np.abs(Ff.imag).max()), ls=' '.join(map(str, ls)), seg=round(time.time() - t0, 2))

if __name__ == '__main__':
    D1, D2 = dominio()
    print(len(D1), len(D2), flush=True)
    ms = sorted(D1 + D2, reverse=True)
    out = []
    with Pool(10) as p:
        for f in p.imap_unordered(uno, ms):
            out.append(f)
            if f['valores'] != f['sigma'] or f['nulas'] or f['fallos_const']:
                print('ATENCION', f, flush=True)
    out.sort(key=lambda f: f['m'])
    with open('todos.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
    print('hecho', len(out), sum(f['valores'] == f['sigma'] for f in out), flush=True)
