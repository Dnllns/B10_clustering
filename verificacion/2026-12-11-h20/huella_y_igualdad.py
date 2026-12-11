import sys
sys.path.insert(0, "/tmp/claude-1000/s/558474956139/scratchpad/verificador_h20/copia")
import cypari2
from scripts.p11_h20_c2prima import vector_y_b
pari = cypari2.Pari(); pari.allocatemem(2 * 10**9)
pari("FK(p,t,T)=my(v=vector(p),inv=vector(p-1,u,lift(Mod(u,p)^-1)),k);"
     "for(r=1,p-1,for(u=1,p-1,k=(u+t*r*inv[u])%p;v[k+1]+=r));Mod(Polrev(v),T)")
FK = pari("FK")
T = pari.polcyclo(53)
for t in (1, 4, 2, 3):
    P = pari.minpoly(FK(53, t, T))
    print("p=53 t=%d grado %s coef X^25 %s huella %s" % (t, pari.poldegree(P), pari.polcoef(P, 25),
          int(pari.subst(P, "x", 1000003)) % (2**61 - 1)))
for p in (53, 59, 107, 113):
    T = pari.polcyclo(p)
    ok = True
    for t in range(1, p):
        R, _ = vector_y_b(p, t)               # F(t) del proyecto, base ζ^k (k ≤ p−2)
        Fk = [int(c) for c in pari.Vecrev(pari.lift(FK(p, t, T)))]
        Fk += [0] * (p - 1 - len(Fk))
        ok &= Fk == R
    print(f"p={p}: F(t) del proyecto == F(t) por Kloosterman (PARI) para todo t: {ok}")
