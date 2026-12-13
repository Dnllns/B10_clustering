import sys; sys.path.insert(0,'.')
from familia3 import F
from math import gcd
for m, g, n0 in [(7*11*13**2, 143, 91), (7*11*13**2, 13, 1001)]:
    ts = sorted({13*j % n0 for j in range(1, n0) if gcd(13*j % n0, n0) == 13})
    vals = {}
    for t in ts: vals.setdefault(round(F(m, g, t), 1), []).append(t)
    print(m, 'g', g, 'n0', n0, len(ts), 'clases t=13·u', len(vals), 'valores; repetidos:', [v for v in vals.values() if len(v) > 1][:4])
