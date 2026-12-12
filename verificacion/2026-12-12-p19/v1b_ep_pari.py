"""Segunda vía para E𝔓: PARI exacto en Q[x]/Φ_n desde la definición (sin Kloosterman ni nfeltval).
R ∈ rad(p)^3 ⇔ R/π_p^3 ∈ Z[η_n]_(p) ⇔ los coeficientes de R/π_p^3 en la base 1, x, … (que es
base entera de Z[η_n]) tienen denominador primo con p. Solo n ≤ 60."""
from math import gcd
import cypari2

P = cypari2.Pari()
P.allocatemem(800_000_000, silent=True)
P("H(n,r)=my(T=polcyclo(n));sum(u=1,n-1,if(gcd(u,n)==1,Mod(x^((r*lift(Mod(u,n)^-1))%n),T)/Mod(x^(u%n)-1,T),0))")
P("J(n,s)=my(T=polcyclo(n));sum(w=1,n-1,if(gcd(w,n)==1,Mod(x^((s*lift(Mod(w,n)^-1))%n),T)*Mod(x^(w%n),T)/Mod(x^(w%n)-1,T)^2,0))")
# η_n ↦ x ; η_{n'} = η_n^p ↦ x^p : sustituir x -> x^p en el elemento de Q[x]/Φ_{n'}
P("up(e,n,k)=Mod(subst(lift(e),x,x^k),polcyclo(n))")


def pint(n, z, p):
    """¿z ∈ Z[η_n]_(p)? (denominador de los coeficientes primo con p)."""
    d = int(P.denominator(P.content(P.lift(z)))) if z != 0 else 1
    return d % p != 0


def check(n, p, con_pi2=True, k=3):
    npr = n // p
    al, be = pow(npr, -1, p), pow(p, -1, npr)
    T = P(f"polcyclo({n})")
    pi = P(f"Mod(x^{npr}-1,{T})")
    malos = []
    for r in range(n):
        s = be * be * r % npr
        R = P(f"H({n},{r})") + P(f"up(H({npr},{s}),{n},{p})")
        if con_pi2:
            R = R - al * al * (r % p) * P(f"up(J({npr},{s}),{n},{p})") * pi**2
        if not pint(n, R / pi**k, p):
            malos.append(r)
    return malos


for n, p in [(35, 7), (55, 11), (42, 7), (60, 5), (45, 5), (56, 7), (40, 5), (20, 5), (35, 5), (55, 5), (30, 5), (58, 29)]:
    m = check(n, p)
    c = check(n, p, con_pi2=False)
    cu = [r for r in c if gcd(r, n) == 1]
    cp = [r for r in c if gcd(r, p) == 1]
    print(f"n={n} p={p} n'={n//p}: fallos E𝔓={len(m)} | control sin π²: fallan {len(cu)} unidades de n, {len(cp)} r con p∤r", flush=True)
print("--- p = 3 (fuera de dominio, info), mod 𝔓^3 ---")
for n in (6, 12, 15, 21, 33, 39, 51, 57):
    print(n, "fallos:", len(check(n, 3)))
