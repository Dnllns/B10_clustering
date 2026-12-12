"""Verificador P6 · vía 1: Z_p[π] en PARI con Teichmüller de PARI (`teichmuller`).

Independiente del proyecto: no importa nada de scripts/; la aritmética se hace en PARI con
POLMOD(INTMOD) módulo P(y) = Φ_p(1+y) (y = π), y el Teichmüller es el de PARI (no x^{p^{N−1}}).
ζ = 1 + y es una raíz abstracta de Φ_p (sin encaje complejo). Sin aleatoriedad.

Comprueba, para cada p:
  S1  v(G(ω⁻¹) − (−π + π²/2)) ≥ 3  (y el valor exacto)
  S1b coeficiente de π^j en G(ω⁻¹) ≡ (−1)^j / j (mod p), j = 1..p−1 (forma cerrada propia)
  S2  v(G(ω⁻¹)² − (π² − π³)) ≥ 4  (y el valor exacto)
  S3  c_{ω⁻¹} = p·u, u ≡ −1/12 (mod p)
  S4  L3 p-ádica: 2F(t) − p = 2 Σ_{a impar} c_a G_a² ω(t)^a (mod p^N), con F(t) exacto
  S5  valoraciones de cada término a (a = 1, p−2, resto) y v_p(c_a); c_a = 0 en a par ≠ 0
  S6  v(2 c_1 G_1² ω(t) + (p/6) t (π² − π³)) ≥ p + 3
  S7  v(R(t)) con R(t) = 2F(t) − p + (p/6) t (π² − π³): ≥ p+3 y valor exacto (siguiente orden)
"""

import sys

import cypari2

pari = cypari2.Pari()
pari.allocatemem(2 * 10**9)

GP = r"""
vpi(z, p, N) = {
  my(L = liftall(z), best = (p-1)*N, c, e);
  for (k = 0, p-2,
    c = polcoef(L, k, 'y) % p^N;
    if (c != 0, e = k + (p-1)*valuation(c, p); if (e < best, best = e)));
  best
};
Fexact(p, t) = {
  \\ F(t) = sum_{i,j} (ij mod p) zeta^{(i+tj) mod p}, como polinomio entero en z de grado < p
  my(v = vector(p));
  for (i = 0, p-1, for (j = 0, p-1, v[(i + t*j) % p + 1] += (i*j) % p));
  sum(k = 0, p-1, v[k+1] * 'z^k)
};
check(p, N) = {
  my(P = subst(polcyclo(p, 'x), 'x, 1 + 'y), q = p^N);
  my(one = Mod(Mod(1, q), P), Y = one * 'y, Z = one * (1 + 'y));
  my(T = vector(p-1, x, lift(teichmuller(x + O(p^N)))));
  my(Zp = vector(p-1, x, Z^x));
  my(G = vector(p-1, a1, my(a = a1 - 1);
           sum(x = 1, p-1, Mod(T[x], q)^((p-1-a) % (p-1)) * Zp[x])));
  my(c = vector(p-1, a1, my(a = a1 - 1); Mod(1, q) / (p-1) * sum(x = 1, p-1, x * T[x]^a)));
  my(G1 = G[2], c1 = c[2], p6 = Mod(p/6, q));
  my(S1 = vpi(G1 - (-Y + Y^2/2), p, N));
  my(S1b = vector(p-1, j, polcoef(liftall(G1), j, 'y) % p == lift(Mod((-1)^j / j, p))));
  \\ Ojo: S1b solo vale como forma cerrada para j < p-1; el coeficiente de y^{p-2} es el último
  my(S2 = vpi(G1^2 - (Y^2 - Y^3), p, N));
  my(cl = lift(c1), u = if (p > 3, Mod(cl / p, p), "no-entero"));
  my(S3 = if (p > 3, [cl % p == 0, lift(u), lift(Mod(-1/12, p))], [valuation(cl, p), lift(c1)]));
  my(okL3 = 1, S5 = List(), S6 = List(), S7 = List());
  for (t = 1, p-1,
    my(Ft = subst(Fexact(p, t), 'z, 1 + 'y), lhs = 2 * Ft * one - p * one, rhs = 0 * one);
    for (a = 1, p-2, if (a % 2 == 1,
      my(term = 2 * c[a+1] * G[a+1]^2 * Mod(T[t], q)^a);
      rhs += term;
      if (t == 1, listput(S5, [a, vpi(term, p, N), valuation(lift(c[a+1]), p)]))));
    if (lhs != rhs, okL3 = 0);
    listput(S6, vpi(2 * c1 * G1^2 * Mod(T[t], q) + p6 * t * (Y^2 - Y^3), p, N));
    listput(S7, vpi(lhs + p6 * t * (Y^2 - Y^3), p, N)));
  my(evenzero = vector((p-3)\2, k, lift(c[2*k + 1])));  \\ a = 2k par, 2 <= a <= p-3
  [S1, S1b, S2, S3, okL3, Vec(S5), Vec(S6), Vec(S7), evenzero, T]
};
"""
for _blk in GP.split("};"):
    if _blk.strip():
        pari(_blk.strip() + "}")

PS = [int(a) for a in sys.argv[1:]] or [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
N = 6
for p in PS:
    r = pari(f"check({p}, {N})")
    S1, S1b, S2, S3, okL3, S5, S6, S7, evenzero, T = r
    s1b = [int(b) for b in S1b]
    print(f"=== p = {p} (N = {N}, tope de valoración = {(p - 1) * N})")
    print(f"  S1  v(G(ω⁻¹) − (−π + π²/2)) = {S1}  (≥ 3: {int(S1) >= 3})")
    print(f"  S1b coef_j ≡ (−1)^j/j mod p, j = 1..p−1: {s1b}")
    print(f"  S2  v(G(ω⁻¹)² − (π² − π³)) = {S2}  (≥ 4: {int(S2) >= 4})")
    print(f"  S3  c_(ω⁻¹): {S3}")
    print(f"  S4  L3 p-ádica, todo t: {bool(okL3)}")
    print(f"  S5  [a, v(término a, t=1), v_p(c_a)]: {S5}")
    print(f"      c_a en a par (2..p−3), debe ser 0 mod p^N: {evenzero}")
    print(f"  S6  v(término a=1 − principal) por t: {S6}  min = {min(int(x) for x in S6)}")
    print(f"  S7  v(R(t)) por t: {S7}  min = {min(int(x) for x in S7)}  objetivo ≥ {p + 3}")
