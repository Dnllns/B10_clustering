"""Densidad logarítmica empírica de la primera cifra de los primos <= 10^6 (tabla citada de Glunz)."""
import cypari2
pari = cypari2.Pari()
ps = [int(p) for p in pari.primes(int(pari.primepi(10**6)))]
tot = sum(1 / p for p in ps)
for d in range(1, 10):
    s = sum(1 / p for p in ps if str(p)[0] == str(d))
    print(d, round(s / tot, 4))
