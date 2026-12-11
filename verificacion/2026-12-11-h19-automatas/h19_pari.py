"""Vía PARI/GP (cypari2): Σ(c), R(c), ley (i)-(iii) y mejor ajuste afín, todo en GP."""
import cypari2

pari = cypari2.Pari()
pari.allocatemem(2 * 10**9)
pari("""
rbm(n, b) = {
  my(d, r);
  if (n == 0, return(0));
  d = digits(n, b); r = d[1];
  for (i = 2, #d, r -= d[i]; while (r < 0, r += b - 1));
  r;
}
""")
pari("""
caso(b, W) = {
  my(m = b - 1, A = (m + 2) * m * (m - 1) / 2, vi = 0, vl = 0, H = matrix(m, m), best = -1, nb = 0, arg = List());
  for (c = 0, W^2 - 1,
    my(S = sum(l = 0, b^2 - 1, rbm(c * b^2 + l, b)), R = rbm(S, b), T = rbm(c, b),
       ta = if (c == 0, 2 * m, T), pr);
    if (S != A + ta, vi++);
    if (b % 2, pr = (m - 2 - T) % m,
       pr = if (ta >= (m - 1) / 2, (m - 1 - T) % m, (m - 3 - T) % m));
    if (R != pr, vl++);
    H[T % m + 1, R % m + 1]++);
  for (a = 0, m - 1, for (be = 0, m - 1,
    my(f = sum(t = 0, m - 1, H[t + 1, (a * t + be) % m + 1]));
    if (f > best, best = f; arg = List([[a, be]]), if (f == best, listput(arg, [a, be])))));
  [vi, vl, best / W^2, Vec(arg)];
}
""")
print("PARI", pari.version())
for b, W in [(14, 14), (15, 15), (16, 16), (17, 17), (14, 28), (15, 30)]:
    print(b, W, pari(f"caso({b}, {W})"), flush=True)
