"""Verificador P6 · vía 5: comprobaciones simbólicas (sympy) de los pasos algebraicos de la prueba."""

import sympy as sp

p, P = sp.symbols("p pi")
# Paso 1, j = 2: (1/2)(p(p−1)/2 − (p−1)) − 1/2 = p(p−3)/4 ∈ p·Z_p (4 unidad si p impar)
d = sp.factor(sp.Rational(1, 2) * (p * (p - 1) / 2 - (p - 1)) - sp.Rational(1, 2))
print("j=2: diferencia con 1/2 =", d)
# Paso 1, cuadrado
print("(−π + π²/2)² =", sp.expand((-P + P**2 / 2) ** 2))
# Paso 2: 2p·(−1/12) = −p/6
print("2p·(−1/12) =", sp.simplify(2 * p * sp.Rational(-1, 12)))
# 1/(p−1) ≡ −1 (mod p): (p/12)/(p−1) + p/12 = p²/(12(p−1)) ∈ p²Z_p
print("c + p/12 =", sp.factor((p / 12) / (p - 1) + p / 12))
# Orden siguiente con p = 7: 11/72 ≡ 2 (mod 7) y 2t + 2/t ≢ 0 para todo t
print("11/72 mod 7 =", 11 * pow(72, -1, 7) % 7,
      "; 2t+2/t mod 7:", [(2 * t + 2 * pow(t, -1, 7)) % 7 for t in range(1, 7)])
print("primos ≤ 200 con 11/72 ≡ 0 (mod p):", [q for q in sp.primerange(5, 200) if 11 % q == 0])
# Cotas de valoración (lista de desigualdades usadas), en función de p
for q in [5, 7, 11, 13]:
    print(q, {"p−1 ≥ 4": q - 1 >= 4, "2p−4 ≥ p+3": 2 * q - 4 >= q + 3,
              "p−1+6 ≥ p+3": q + 5 >= q + 3, "2p ≥ p+3 (indep. del representante t)": 2 * q >= q + 3})
