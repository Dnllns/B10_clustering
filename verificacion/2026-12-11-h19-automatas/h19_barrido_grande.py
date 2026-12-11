"""Barrido completo (todas las (α, β)) con W hasta b² para bases pequeñas, en las dos paridades."""
import sys

import numpy as np

sys.argv = [sys.argv[0], "0", "0"]
exec(open(__file__.replace("h19_barrido_grande.py", "h19_barrido_W.py")).read().split("for b in range(5, BMAX + 1):")[0])

for b in list(range(5, 17)):
    Wmax = b * b
    f = barrido(b, Wmax)
    print(f"b={b}, W=1..{Wmax}: fallos en W = {[x[0] for x in f]}", flush=True)
