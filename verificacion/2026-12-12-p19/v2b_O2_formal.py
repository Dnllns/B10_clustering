"""¿O2 (mín v_𝔮(J_p(s) − J_p(0)) = 4) es ya un teorema? Desarrollo formal.
J_p(s) − J_p(0) = Σ_{w∈F_p^*} T(s·w̄, w), T(X, Y) = ((1+π)^X − 1)(1+π)^Y/((1+π)^Y − 1)².
Para j fijo, el coeficiente de π^j es un polinomio de Laurent en Y (con X = s/Y) de coeficientes
racionales p-enteros si p es grande; Σ_{w} w^e ≡ −[p−1 | e] (mod p). Si p − 1 > máx|e|, el
coeficiente es ≡ −CT_Y(coef_j) (mod p). Se calcula CT_Y para j = −1..4."""
import sympy as sp

pi, X, Y, s = sp.symbols("pi X Y s")
N = 7
L = sp.series(sp.log(1 + pi), pi, 0, N + 2).removeO()
def powser(E):  # (1+π)^E como serie formal
    return sp.series(sp.exp(E * L), pi, 0, N + 2).removeO()
num = sp.expand(powser(X) - 1)
eY = powser(Y)
den = sp.expand(eY - 1)  # = Yπ(1 + …)
q = sp.series(sp.expand(den / (Y * pi)), pi, 0, N + 1).removeO()
invq2 = sp.series(1 / q**2, pi, 0, N + 1).removeO()
Tser = sp.expand(sp.series(num * eY * invq2, pi, 0, N + 1).removeO() / (Y**2 * pi**2))
Tser = sp.expand(Tser.subs(X, s / Y))
for j in range(-1, 5):
    c = sp.expand(Tser.coeff(pi, j))
    # término constante en Y
    c = sp.expand(c * Y**40)
    ct = sp.factor(sp.Poly(c, Y).coeff_monomial(Y**40))
    exps = sp.Poly(sp.expand(Tser.coeff(pi, j) * Y**40), Y).monoms()
    rng = (min(e[0] for e in exps) - 40, max(e[0] for e in exps) - 40) if exps else None
    print(f"π^{j}: −CT = {sp.factor(-ct)}   (exponentes de Y en [{rng}])")
