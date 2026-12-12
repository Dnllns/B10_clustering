"""Recuento independiente de primos por (intervalo entre cortes, p mod m) para las 10 bases de H22.
Vía A: PARI/GP forprime (bucle GP). Vía B: criba segmentada propia solo-impares (numpy).
Los cortes son las fronteras de bloque L·b^j (j >= 1) y los N_i + 1 de la rejilla, de modo que
cada intervalo tiene una sola primera cifra L y queda entre dos puntos de la rejilla.
Sin aleatoriedad. Salida: recuentos_v2.npz y log."""
import sys, time, json
from fractions import Fraction
from math import isqrt
import numpy as np
import cypari2

BASES = [5, 9, 17, 33, 6, 7, 11, 13, 14, 19]

def k_b(b):
    k = 0
    while b**k < 10**7:
        k += 1
    return k

def rejilla(b):
    B = b ** k_b(b)
    ts = [Fraction(2 + i, 2) for i in range(2 * b - 2)]   # 1, 1.5, ..., b - 0.5
    assert ts[-1] == Fraction(2 * b - 1, 2)
    return [int(t * B) for t in ts]   # floor (t*B >= 0)

def cortes(b):
    rej = rejilla(b)
    nmax = rej[-1]
    cs = set()
    j = 1
    while b**j <= nmax + 1:
        for L in range(1, b + 1):
            x = L * b**j
            if x <= nmax + 1:
                cs.add(x)
        j += 1
    cs.add(b)              # inicio: p > m  <=>  p >= b
    for N in rej:
        cs.add(N + 1)
    cs = sorted(c for c in cs if b <= c <= nmax + 1)
    # primera cifra de cada intervalo [cs[s], cs[s+1])
    def primera(n):
        while n >= b:
            n //= b
        return n
    Ls = [primera(cs[s]) for s in range(len(cs) - 1)]
    # comprobación: la primera cifra es constante en el intervalo
    for s in range(len(cs) - 1):
        assert primera(cs[s + 1] - 1) == Ls[s]
    return rej, cs, Ls

def via_pari(bases):
    pari = cypari2.Pari()
    pari.allocatemem(2 * 10**9, silent=True)
    pari('cnt(lo,hi,m)=my(v=vector(m));forprime(p=lo,hi,v[p%m+1]++);v')
    out = {}
    for b in bases:
        m = b - 1
        rej, cs, Ls = cortes(b)
        M = np.zeros((len(cs) - 1, m), dtype=np.int64)
        for s in range(len(cs) - 1):
            v = pari(f'cnt({cs[s]},{cs[s+1]-1},{m})')
            M[s] = [int(x) for x in v]
        out[b] = M
        print(f'PARI b={b}: {M.sum()} primos, {len(cs)-1} intervalos', flush=True)
    return out

def criba_impares(nmax, seg_odd=1 << 25):
    r = isqrt(nmax) + 1
    peq = np.ones(r + 1, dtype=bool); peq[:2] = False
    for i in range(2, isqrt(r) + 1):
        if peq[i]:
            peq[i * i::i] = False
    bp = [int(p) for p in np.flatnonzero(peq) if p > 2]
    lo = 0
    while lo <= nmax:
        hi = min(lo + 2 * seg_odd, nmax + 1 + ((nmax + 1) % 2))   # hi par
        if hi % 2: hi += 1
        n_odd = (hi - lo) // 2            # impares lo+1, lo+3, ..., hi-1
        mk = np.ones(n_odd, dtype=bool)
        for p in bp:
            if p * p > hi:
                break
            s = -(-(lo + 1) // p) * p
            if s % 2 == 0:
                s += p
            s = max(s, p * p)
            mk[(s - lo - 1) // 2::p] = False
        if lo == 0:
            mk[0] = False                 # 1 no es primo
        ps = lo + 1 + 2 * np.flatnonzero(mk).astype(np.int64)
        if lo == 0:
            ps = np.concatenate(([2], ps)).astype(np.int64)
        yield ps[ps <= nmax]
        lo = hi

def via_criba(bases):
    info = {b: cortes(b) for b in bases}
    nmax = max(info[b][0][-1] for b in bases)
    out = {b: np.zeros((len(info[b][1]) - 1) * (b - 1), dtype=np.int64) for b in bases}
    tot = 0
    for ps in criba_impares(nmax):
        tot += ps.size
        for b in bases:
            m = b - 1
            rej, cs, Ls = info[b]
            q = ps[(ps >= cs[0]) & (ps < cs[-1])]
            s = np.searchsorted(np.array(cs, dtype=np.int64), q, side='right') - 1
            out[b] += np.bincount(s * m + q % m, minlength=out[b].size)
    return {b: out[b].reshape(-1, b - 1) for b in bases}, nmax, tot

if __name__ == '__main__':
    t0 = time.time()
    B_, nmax, tot = via_criba(BASES)
    t1 = time.time()
    print(f'criba propia: {t1-t0:.1f} s, pi({nmax}) = {tot}', flush=True)
    A_ = via_pari(BASES)
    t2 = time.time()
    print(f'PARI forprime: {t2-t1:.1f} s', flush=True)
    pari = cypari2.Pari()
    print('primepi PARI(nmax) =', pari.primepi(nmax), ' criba:', tot)
    iguales = {b: bool(np.array_equal(A_[b], B_[b])) for b in BASES}
    print('PARI == criba propia por intervalo y resto:', iguales)
    np.savez_compressed(sys.argv[1], **{f'b{b}': A_[b] for b in BASES})
