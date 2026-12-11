"""Proposiciones A y B: coincidencias dentro de una orbita y entre orbitas, trazas por clase y paridad."""
import cypari2
pari = cypari2.Pari()
x = pari("x")
for p in [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]:
    T = pari.polcyclo(p, x)
    def F(t):
        coef = [0] * p
        for i in range(p):
            for j in range(p):
                coef[(i + t * j) % p] += (i * j) % p
        return pari.Mod(pari.Pol(list(reversed(coef)), x), T)
    Fv = {t: F(t) for t in range(1, p)}
    QR = sorted({(a * a) % p for a in range(1, p)})
    NQR = [t for t in range(1, p) if t not in QR]
    key = {t: str(pari.lift(Fv[t])) for t in Fv}
    cruz = sum(1 for t in QR for s in NQR if key[t] == key[s])
    dentro = sum(1 for A_ in (QR, NQR) for i, t in enumerate(A_) for s in A_[i + 1:] if key[t] == key[s])
    iguales_conj = {key[t] for t in QR} == {key[s] for s in NQR}
    trQR = sum(Fv[t] for t in QR)
    trNQR = sum(Fv[t] for t in NQR)
    trQR_r, trNQR_r = pari.lift(trQR), pari.lift(trNQR)
    total = pari.lift(trQR + trNQR)
    paridad = (p * (p - 1) // 2) % 2
    print(f"p={p} (p mod 4 = {p % 4}): coincidencias entre orbitas={cruz}, dentro={dentro}, conjuntos iguales={iguales_conj}; "
          f"Tr_QR={trQR_r}, Tr_NQR={trNQR_r}, total={total} (p(p-1)/2={p*(p-1)//2}, paridad {paridad})")
