import sys, time
sys.path.insert(0, '.')
import numpy as np, cypari2, mpmath as mp
from nucleo_v import *
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
m = 1183
phi = pari.polcyclo(m)
vals = []
for j in range(1, 7):
    a, c = 13, 13 * 13 * j % m   # par (g, g*t) con g=13, t=13j
    v = vec_exacto(m, a, c)
    red = pari.lift(pari.Mod(pari.Polrev([int(x) for x in v]), phi))
    vals.append(red)
    with mp.workdps(50):
        num = mp.fsum(int(x) * mp.cospi(mp.mpf(2*e)/m) for e, x in enumerate(v) if x)
        imn = mp.fsum(int(x) * mp.sinpi(mp.mpf(2*e)/m) for e, x in enumerate(v) if x)
    print(j, (a, c), 'PARI reducido:', red, '| num:', mp.nstr(num, 30), mp.nstr(imn, 5))
print('todas iguales a 184548:', all(x == 184548 for x in vals))
# control: otra clase [13, t] con 13 ∤ t no vale lo mismo
v = vec_exacto(m, 13, 13*1 % m); print('control [13,1]:', pari.lift(pari.Mod(pari.Polrev([int(x) for x in v]), phi)) == 184548)
# otra representación de la clase [13,13]: (a,c) = (13*2, 13*13*inv2)
inv2 = pow(2, -1, 91)
v = vec_exacto(m, 26, 13*(13*inv2 % 91)); print('rep alternativo [13,13]:', pari.lift(pari.Mod(pari.Polrev([int(x) for x in v]), phi)))
