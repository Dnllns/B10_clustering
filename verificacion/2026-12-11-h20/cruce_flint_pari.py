"""Cruce de la vía (b) del proyecto (det de FLINT) con norm() de PARI, y de base_pi con subst de PARI."""
import sys, random
sys.path.insert(0, "/tmp/claude-1000/s/558474956139/scratchpad/verificador_h20/copia")
import cypari2
from scripts.p11_h20_c2prima import vector_y_b, matriz_mult_rapida, v_norma
from scripts.p11_demostraciones_c1_c2 import matriz_mult, val_p
pari = cypari2.Pari(); pari.allocatemem(2 * 10**9)
random.seed(7)
x = pari("x"); y = pari("y")
for p in (53, 59, 113):
    T = pari.polcyclo(p)
    elem = lambda w: pari.Mod(pari.Polrev(w), T)
    # 1) matriz rápida == matriz original (multiplicación genérica), con vectores aleatorios
    ok_mat = all(matriz_mult_rapida(w, p) == matriz_mult(w, p)
                 for w in ([random.randint(-50, 50) for _ in range(p - 1)] for _ in range(3)))
    # 2) det(FLINT) == ± norm(PARI) y v_p iguales, en elementos de H20
    ok_det = ok_v = True
    ok_b = True
    for t in random.sample(range(1, p), 5) + [1, p - 1]:
        R, B = vector_y_b(p, t)
        dos_f = [2 * c for c in R]; dos_f[0] -= p
        pi2 = [1, -2, 1] + [0] * (p - 4)
        x1 = [6 * c + p * t * e for c, e in zip(dos_f, pi2)]
        for w in (dos_f, x1, R):
            d = int(matriz_mult_rapida(w, p).det())
            n = int(pari.norm(elem(w)))
            ok_det &= abs(d) == abs(n)
            ok_v &= v_norma(w, p) == val_p(abs(n), p)
        # 3) base_pi del proyecto == coeficientes de subst(x -> y+1) en PARI
        bp = [int(c) for c in pari.Vecrev(pari.subst(pari.lift(elem(dos_f)), "x", y + 1))]
        bp += [0] * (p - 1 - len(bp))
        ok_b &= bp == B
    print(f"p={p}: matriz rápida == matriz_mult: {ok_mat} | |det FLINT| == |norm PARI|: {ok_det} | v_p iguales: {ok_v} | base_pi == subst PARI: {ok_b}")
