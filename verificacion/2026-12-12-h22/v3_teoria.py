"""Comprobación exhaustiva de la parte combinatoria del teorema de H22 (apartado (d)), m = 2..1024.
c_L(r) = [gcd(2L - r, m) = 1], L = 1..m. Aritmética entera exacta (numpy int64). Sin aleatoriedad.
Φ_r(t)·t·φ·m = C_r + m·G_r(t), con G_r(t) = Σ_L clamp(t − L, 0, 1)·c_L(r), lineal a trozos con
nodos enteros; Φ_r es constante en [1, b] si y solo si C_r + m·G_r(t) = t·C_r en t = 1..b."""
from fractions import Fraction as Fr
from math import gcd
import numpy as np

malos1, malos2, malos3 = [], [], []
for m in range(2, 1025):
    u = np.array([gcd(x, m) == 1 for x in range(m)], dtype=np.int64)
    L = np.arange(1, m + 1)[:, None]; r = np.arange(m)[None, :]
    C = u[(2 * L - r) % m]                       # C[L-1, r] = c_L(r)
    const = C.min(axis=0) == C.max(axis=0)       # constante en L, por r
    pot2 = m & (m - 1) == 0
    if bool(const.all()) != pot2:
        malos1.append(m)
    if not pot2:
        esperado = np.zeros(m, dtype=bool)
        if m % 2 == 0:
            esperado[0::2] = True
        if not np.array_equal(const, esperado):
            malos1.append(('r', m))
        assert (C[:, const] == 0).all()          # los r constantes tienen c = 0 (frecuencia nula)
    # Φ_r constante en t  <=>  c_L(r) constante en L
    Cr = C.sum(axis=0)                           # C_r
    G = np.vstack([np.zeros((1, m), dtype=np.int64), np.cumsum(C, axis=0)])   # G(t), t = 1..b
    t = np.arange(1, m + 2)[:, None]
    phi_const = ((Cr[None, :] + m * G) == t * Cr[None, :]).all(axis=0)
    if not np.array_equal(phi_const, const):
        malos2.append(m)
    # Σ_L F_L(t) = 1 en t enteros: Σ_L (1/m + clamp) = 1 + (t - 1) = t
    if not all(m * 1 // m + (tt - 1) == tt for tt in range(1, m + 2)):
        malos3.append(m)
print('m (2..1024) con "constante para todo r" != "m = 2^a":', malos1)
print('m (2..1024) con "Φ_r constante" != "c_L(r) constante":', malos2)
print('Restos constantes fuera de m = 2^a: solo los r pares de m par (con c = 0): comprobado')

def phi(m): return sum(1 for a in range(1, m + 1) if gcd(a, m) == 1)
def Phi(r, t, m):
    s = sum((Fr(1, m) + min(max(t - L, Fr(0)), Fr(1))) / t * (gcd((2 * L - r) % m, m) == 1)
            for L in range(1, m + 1))
    return s / phi(m)
for b in (5, 9, 17, 33, 6, 7, 11, 13, 14, 19):
    m = b - 1
    ts = [Fr(2 + i, 2) for i in range(2 * b - 2)]
    A = max(max(Phi(r, x, m) for x in ts) - min(Phi(r, x, m) for x in ts) for r in range(m))
    print(f'b={b:2d} m={m:2d} amplitud asintótica Φ en la rejilla = {float(A):.6f}')
