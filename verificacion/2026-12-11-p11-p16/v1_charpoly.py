"""V1: polinomios característicos y rangos exactos con PARI y FLINT (m = 9, 11)."""
import cypari2
import flint

pari = cypari2.Pari()

def mats(m):
    V0 = [[(i * j) % m for j in range(m)] for i in range(m)]
    Vm = [[((i * j) % m) or m for j in range(m)] for i in range(m)]
    return {"V0": V0, "Vm": Vm}

esperado = {
    (11, "V0"): "x^5*(x-55)*(x+11)*(x^4-352*x^2+21296)",
    (11, "Vm"): "x^4*(x+11)*(x^2-66*x-605)*(x^4-352*x^2+21296)",
    (9, "V0"): "x^3*(x^2-108)*(x^2-27*x-243)*(x^2+3*x-27)",
    (9, "Vm"): "x^2*(x^2-108)*(x^2+3*x-27)*(x^3-54*x^2+2187)",
}
for m in (9, 11):
    for nom, M in mats(m).items():
        P = pari.matrix(m, m, [v for fila in M for v in fila])
        cp_pari = pari.charpoly(P)
        cp_pari2 = pari.matcharpoly(P) if hasattr(pari, "matcharpoly") else None
        e = pari(esperado[(m, nom)])
        F = flint.fmpz_mat(M)
        cp_fl = F.charpoly()
        # convertir el de FLINT a PARI
        coefs = [int(c) for c in cp_fl.coeffs()]
        cp_fl_pari = pari.Pol(list(reversed(coefs)))
        rk_p = pari.matrank(P)
        rk_f = F.rank()
        print(m, nom, "PARI==esperado:", cp_pari == e, "| FLINT==esperado:", cp_fl_pari == e,
              "| factor PARI:", pari.factor(cp_pari).Col() if False else pari.factor(cp_pari),
              "| rango PARI/FLINT:", rk_p, rk_f)
