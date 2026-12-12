"""Verificador P6 · vía 4 (control negativo): la forma de L3 importa.

Con F(t) exacto, comprueba mod p^N que
  (ok)  2F(t) − p = 2 Σ_{a impar} c_{ω^{-a}} G(ω^{-a})²       ω(t)^a
y que fallan las variantes
  (v1)  G(ω^{-a})·G(ω^{a}) en lugar de G(ω^{-a})²   [= ω^{-a}(−1)·p]
  (v2)  ω(t)^{-a} en lugar de ω(t)^a                 [χ(t) en vez de χ̄(t)]
  (v3)  c sin el factor 1/(p−1)
y que el término a = 1 es el de G(ω⁻¹)² (no G(ω)²). Teichmüller de PARI. Sin aleatoriedad.
"""

import cypari2

pari = cypari2.Pari()
pari.allocatemem(10**9)
defs = [
    r"""Fexact(p, t) = {my(v = vector(p)); for (i = 0, p-1, for (j = 0, p-1, v[(i + t*j) % p + 1] += (i*j) % p)); sum(k = 0, p-1, v[k+1] * 'z^k)}""",
    r"""ctl(p, N) = {
  my(P = subst(polcyclo(p, 'x), 'x, 1 + 'y), q = p^N, one = Mod(Mod(1, q), P), Z = one * (1 + 'y));
  my(T = vector(p-1, x, lift(teichmuller(x + O(p^N)))));
  my(G = vector(p-1, a1, my(a = a1 - 1); sum(x = 1, p-1, Mod(T[x], q)^((p-1-a) % (p-1)) * Z^x)));
  my(c = vector(p-1, a1, my(a = a1 - 1); Mod(1, q) / (p-1) * sum(x = 1, p-1, x * T[x]^a)));
  my(cr = vector(p-1, a1, my(a = a1 - 1); Mod(1, q) * sum(x = 1, p-1, x * T[x]^a)));
  my(okv = vector(4, k, 1));
  for (t = 1, p-1,
    my(lhs = 2 * subst(Fexact(p, t), 'z, 1 + 'y) * one - p * one, r = vector(4, k, 0 * one), w);
    for (a = 1, p-2, if (a % 2,
      w = Mod(T[t], q);
      r[1] += 2 * c[a+1] * G[a+1]^2 * w^a;
      r[2] += 2 * c[a+1] * G[a+1] * G[(p-1-a) % (p-1) + 1] * w^a;
      r[3] += 2 * c[a+1] * G[a+1]^2 * w^(-a);
      r[4] += 2 * cr[a+1] * G[a+1]^2 * w^a));
    for (k = 1, 4, if (lhs != r[k], okv[k] = 0)));
  okv
}""",
]
for d in defs:
    pari(d)
for p in [7, 11, 13, 17]:
    print(p, "[forma L3, G·Ḡ, χ(t), sin 1/(p−1)] =", pari(f"ctl({p}, 6)"))
