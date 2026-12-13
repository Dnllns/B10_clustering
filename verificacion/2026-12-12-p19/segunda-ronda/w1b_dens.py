"""Primos de los denominadores numéricos de c_e(X, Y) (coef. de x^(e+1) en N·E·q^-2), e = -1..4.
Recorre recursivamente todos los coeficientes racionales (PARI)."""
import cypari2
P = cypari2.Pari()
P("L=log(1+x+O(x^10))")
P("B=(exp(X*L)-1)/x*exp(Y*L)/((exp(Y*L)-1)/(Y*x))^2")
P("dd(p)=if(type(p)==\"t_POL\",my(v=Vec(p),r=1);for(i=1,#v,r=lcm(r,dd(v[i])));r,denominator(p))")
for e in range(-1, 5):
    d = P(f"dd(polcoef(B,{e+1},x))")
    print(e, "mcm de denominadores:", d, "primos:", [int(q) for q in P.factor(d)[0]] if d != 1 else "-")
