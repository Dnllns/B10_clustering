"""LJ4 (§15.5): desarrollo formal rehecho con PARI (sin sympy).
Serie en x (= t = π) con coeficientes en Q[X, Y, s]. T = ((1+x)^X − 1)(1+x)^Y/((1+x)^Y − 1)².
Se calcula con exp(X·log(1+x)) (otra construcción que la binomial del matemático) y, como
segunda vía, con los binomiales C(X, j) explícitos. L_e(Y) = coef. de x^e con X = s/Y."""
import cypari2

P = cypari2.Pari()
P.allocatemem(500_000_000, silent=True)
O = 8
P(f"L=log(1+x+O(x^{O+3}))")
P(f"Tser=(exp(X*L)-1)*exp(Y*L)/(exp(Y*L)-1)^2")
# vía binomial: N = Σ C(X,j) x^(j-1), E = Σ C(Y,j) x^j, q = Σ C(Y,j)/Y x^(j-1)
P(f"bin(Z,j)=prod(i=0,j-1,Z-i)/j!")
P(f"N=sum(j=1,{O+2},bin(X,j)*x^(j-1))+O(x^{O+2})")
P(f"E=sum(j=0,{O+2},bin(Y,j)*x^j)+O(x^{O+2})")
P(f"q=sum(j=1,{O+2},bin(Y,j)/Y*x^(j-1))+O(x^{O+2})")
P(f"T2=N*E/q^2/(Y^2*x)")
print("vías exp/log y binomial coinciden hasta x^4:",
      P("my(d=Tser-T2); vector(6,k,polcoef(d,k-2,x)==0)"))
# identidad de truncamiento (1+d)^-2 = Σ_{i≤5} (-1)^i (i+1) d^i + d^6 (6d+7)/(1+d)^2
print("identidad de truncamiento:", P("my(d='d); simplify(1/(1+d)^2 - (sum(i=0,5,(-1)^i*(i+1)*d^i) + d^6*(6*d+7)/(1+d)^2))==0"))
for e in range(-1, 6):
    c = P(f"polcoef(Tser,{e},x)")
    L = P(f"subst({c},X,s/Y)")
    # L es racional en Y; exponentes: escribirlo como num/Y^k
    num = P.numerator(L); den = P.denominator(L)
    vden = int(P.valuation(den, P("Y")))
    assert P(f"{den}/Y^{vden}").type() != "t_POL" or int(P.poldegree(P(f"{den}/Y^{vden}"), P("Y"))) == 0
    cden = P(f"{den}/Y^{vden}")
    degs = [i for i in range(int(P.poldegree(num, P("Y"))) + 1) if P.polcoef(num, i, P("Y")) != 0]
    emin, emax = min(degs) - vden, max(degs) - vden
    ct = P(f"polcoef({num},{vden},Y)/{cden}")
    # primos de los denominadores de c_e(X, Y) (como polinomio en X, Y, con s libre)
    dens = P(f"factor(denominator(content({c}*Y^20)))")
    print(f"e={e}: exponentes de Y en [{emin}, {emax}]  −CT = {P(f'-({ct})')}  primos den. = {list(dens[0]) if dens else '-'}")
