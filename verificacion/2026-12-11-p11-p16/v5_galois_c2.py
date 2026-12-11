"""V5: Galois, traza por cosets y Maillet/número de clases, SOLO p = 11."""
import cypari2
import flint
pari = cypari2.Pari()
p = 11
z = pari(f"Mod(x, polcyclo({p}, x))"); w = z ** (p - 1); wp = [w ** k for k in range(p)]
def F(t, g):
    s = pari(0)
    for i in range(p):
        for j in range(p):
            s += g(i * j) * wp[(i + t * j) % p]
    return s
g0 = lambda x: x % p
Ft = {t: F(t, g0) for t in range(1, p)}
# Galois: sigma_u(F(t)) = F(u^2 t), sigma_u: x -> x^u
ok = all(pari.subst(pari.lift(Ft[t]), "x", z ** u) == Ft[(u * u * t) % p] for t in range(1, p) for u in range(1, p))
print("Galois σ_u F(t) = F(u² t) exacto (p=11):", ok)
QR = sorted({(x * x) % p for x in range(1, p)}); NQR = [t for t in range(1, p) if t not in QR]
trQR = pari.lift(sum(Ft[t] for t in QR)); trN = pari.lift(sum(Ft[t] for t in NQR))
leg = lambda y: int(pari.kronecker(y, p))
D1 = pari.lift(sum(leg(t) * Ft[t] for t in range(1, p)))
gauss2 = pari.lift(sum(leg(t) * wp[t] for t in range(1, p)) ** 2)
sx = sum(x * leg(x) for x in range(1, p))
print(f"traza QR = {trQR}, traza NQR = {trN}; Σ(t/p)F(t) = {D1}; G² = {gauss2}; Σ x(x/p) = {sx}; G²·Σ = {gauss2 * sx}")
print("h(-11) =", pari.qfbclassno(-11), "; h⁻ de Q(ζ_11) (bnfinit del cuerpo ciclotómico):", end=" ")
K = pari.bnfinit(pari.polcyclo(p), 1); Kp = pari.bnfinit(pari.polsubcyclo(p, (p - 1) // 2)[0] if pari.type(pari.polsubcyclo(p, (p-1)//2)) == "t_VEC" else pari.polsubcyclo(p, (p - 1) // 2), 1)
print(int(K.bnf_get_no()) // int(Kp.bnf_get_no()))
# Maillet: D_p = det[R(s r^{-1})]_{1<=s,r<=(p-1)/2}, R = menor resto positivo
h = (p - 1) // 2
M = [[(s * pow(r, -1, p)) % p for r in range(1, h + 1)] for s in range(1, h + 1)]
print("Maillet D_11 =", flint.fmpz_mat(M).det(), "; ±11^4 =", 11 ** 4)
# producto de |autovalores impares| de V0 (de los factores x+11 y x^4−352x²+21296): 11·21296
print("Π|autovalores impares| = 11·21296 =", 11 * 21296, "; (2p)^((p−3)/2)·h⁻ =", (2 * p) ** ((p - 3) // 2))
