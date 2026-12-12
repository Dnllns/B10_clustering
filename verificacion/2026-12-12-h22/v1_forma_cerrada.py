"""Verificación independiente de la forma cerrada RB⁻(n) = (2L − n) mod m frente a la definición
literal de §3 (implementación propia, sin importar código del proyecto). Semilla fija."""
import random

def cifras(n, b):
    if n == 0:
        return [0]
    out = []
    while n:
        n, d = divmod(n, b)
        out.append(d)
    return out[::-1]

def rb_literal(n, b):
    # §3: r <- d0; para i>=1: r <- r - d_i; mientras r < 0: r <- r + m
    m = b - 1
    ds = cifras(n, b)
    r = ds[0]
    for d in ds[1:]:
        r -= d
        while r < 0:
            r += m
    return r

def cerrada(n, b):
    m = b - 1
    L = cifras(n, b)[0]
    return (2 * L - n) % m

def es_m_bj(n, b):
    m = b - 1
    if n <= 0:
        return False
    while n % b == 0:
        n //= b
    return n == m

random.seed(20261212)
resumen = {}
for b in range(3, 41):
    m = b - 1
    lim = max(10**5, min(b**5, 2 * 10**5))
    excep = []
    for n in range(0, lim):
        if rb_literal(n, b) != cerrada(n, b):
            excep.append(n)
    # aleatorios grandes
    for _ in range(20000):
        n = random.randrange(1, 10**18)
        if rb_literal(n, b) != cerrada(n, b):
            excep.append(n)
    # todas las m·b^j hasta 10^18
    j, mbj = 0, []
    while m * b**j < 10**18:
        mbj.append(m * b**j); j += 1
    for n in mbj:
        if rb_literal(n, b) != cerrada(n, b):
            excep.append(n)
    excep = sorted(set(excep))
    ok_set = all(es_m_bj(n, b) for n in excep) and all(n in excep for n in mbj)
    ok_val = all(rb_literal(n, b) == m for n in excep)
    resumen[b] = (lim, len(excep), excep[:4], ok_set, ok_val)
    assert ok_set and ok_val, b
for b, v in resumen.items():
    print(b, v)
# casos de una cifra, n = 0, n = m
for b in (3, 5, 10, 14):
    m = b - 1
    print("b", b, "n=0:", rb_literal(0, b), cerrada(0, b), "| una cifra:",
          [(n, rb_literal(n, b), cerrada(n, b)) for n in range(1, b)][-3:])
print("OK: excepciones = exactamente {m·b^j : j >= 0}, con valor m, en b = 3..40")
