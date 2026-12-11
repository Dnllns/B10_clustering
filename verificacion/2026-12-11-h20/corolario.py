"""Corolario de P11 (iii): soporte completo de la DFT de V0 y Vm para p >= 5. Solo p <= 47.
DFT: F_X(a,c) = Σ X[i][j] ω^{a i + c j}, ω = e^{-2πi/p} (numpy.fft.fft2 y exploración de P11).
F(t) = Σ (ij mod p) ζ^{i + t j}, ζ = e^{-2πi/p} (H20).  Exacto: vectores en la base ζ^k (k ≤ p-2)."""
import numpy as np
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2 * 10**9)

def red(v, p):                    # longitud p -> base 1..ζ^{p-2}
    return tuple(v[k] - v[p - 1] for k in range(p - 1))

def dft_exacta(X, p, a, c):
    v = [0] * p
    for i in range(p):
        for j in range(p):
            v[(a * i + c * j) % p] += int(X[i][j])
    return red(v, p)

def F_exacta(p, t):
    v = [0] * p
    for i in range(p):
        for j in range(p):
            v[(i + t * j) % p] += (i * j) % p
    return red(v, p)

def cte(n, p):
    return tuple([n] + [0] * (p - 2))

for p in (3, 5, 7, 11, 13, 47):
    V0 = np.array([[(i * j) % p for j in range(p)] for i in range(p)])
    Vm = np.where(V0 == 0, p, V0)
    Z = (V0 == 0).astype(int)
    Ft = {t: F_exacta(p, t) for t in range(1, p)}
    ok_F0 = ok_Fm = ok_Z = ok_ejes = True
    for a in range(p):
        for c in range(p):
            d0, dm, dz = dft_exacta(V0, p, a, c), dft_exacta(Vm, p, a, c), dft_exacta(Z, p, a, c)
            t = a * c % p
            if t:
                ok_F0 &= d0 == Ft[t]
                ok_Fm &= dm == tuple(x - y for x, y in zip(Ft[t], cte(p, p)))
                ok_Z &= dz == cte(-1, p)
            elif (a, c) == (0, 0):
                ok_ejes &= d0 == cte(p * (p - 1) ** 2 // 2, p) and dm == cte(p * p + p * (p - 1) * (p + 1) // 2, p)
            else:
                ok_ejes &= d0 == cte(-p * (p - 1) // 2, p) and dm == cte(p * (p - 1) // 2, p)
    # Numérico (numpy fft2, convención e^{-2πi/p}) frente a F(ac) evaluado con ζ = e^{-2πi/p}
    zeta = np.exp(-2j * np.pi / p)
    Fnum = {t: sum(c * zeta**k for k, c in enumerate(Ft[t])) for t in Ft}
    D0, Dm = np.fft.fft2(V0), np.fft.fft2(Vm)
    err0 = max(abs(D0[a, c] - Fnum[a * c % p]) for a in range(1, p) for c in range(1, p))
    errm = max(abs(Dm[a, c] - (Fnum[a * c % p] - p)) for a in range(1, p) for c in range(1, p))
    imag = max(abs(Fnum[t].imag) for t in Fnum)
    # Soporte: exacto (F(t) != 0 y F(t) != p) y numérico
    sop0 = all(Ft[t] != cte(0, p) for t in Ft); sopm = all(Ft[t] != cte(p, p) for t in Ft)
    print(f"p={p:2d}: F0(a,c)=F(ac) exacto {ok_F0} | Fm=F0-p {ok_Fm} (DFT(Z)=-1 {ok_Z}) | origen/ejes cerrados {ok_ejes}"
          f" | |fft2-F| max {err0:.1e}/{errm:.1e} | max|Im F| {imag:.1e} | soporte V0 {sop0} Vm {sopm}"
          f" | min|DFT V0| {np.abs(D0).min():.3f} min|DFT Vm| {np.abs(Dm).min():.3f}")
    if p == 11:
        print("   p=11: V0(0,0) =", round(D0[0, 0].real), " V0(a,0) =", round(D0[1, 0].real), " Vm(0,0) =", round(Dm[0, 0].real), " Vm(a,0) =", round(Dm[1, 0].real))

# Valoraciones: P2 en p = 3, 5 (exacto, PARI) y la congruencia de p = 5
for p in (3, 5):
    T = pari.polcyclo(p); nf = pari.nfinit(pari([T, [p]])); pr = pari.idealprimedec(nf, p)[0]
    z = pari.Mod(pari("x"), T); pz = z - 1
    val = lambda e: (lambda r: 'inf' if r.type() == 't_INFINITY' else int(r))(pari.nfeltval(nf, e, pr))
    Fp = {t: pari.Mod(pari.Polrev(list(F_exacta(p, t))), T) for t in range(1, p)}
    print(f"p={p}: F(t) = {[str(pari.lift(Fp[t])) for t in Fp]}; v_q(±p) = {val(pari.Mod(p, T))}, {val(pari.Mod(-p, T))};"
          f" v_q(2F(t)-p) = {[val(2 * Fp[t] - p) for t in Fp]} (p+1 = {p + 1})")
    if p == 5:
        inv = lambda t: pow(t, -1, 5)
        c1 = [val(2 * Fp[t] - 5 + 5 * pz**2 * (pari(f"{t}/6") + pari(f"2/{t}"))) for t in Fp]
        c2 = [val(2 * Fp[t] - 5 + 5 * pz**2 * (t + 2 * inv(t))) for t in Fp]
        u = [(t + 2 * inv(t)) % 5 for t in Fp]
        print(f"   p=5: v(2F-5+5π²(t/6+2/t)) = {c1}; v(2F-5+5π²(t+2·t⁻¹ mod 5)) = {c2} (umbral 7); unidad t+2/t mod 5 = {u}")
