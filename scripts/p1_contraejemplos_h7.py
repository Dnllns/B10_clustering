"""P1/H7: comprobaciones exhaustivas de las definiciones formales y contraejemplos de H7.

Formulación (ver informes/definiciones-formales.md)
--------------------------------------------------
Base b >= 2, n = sum_{i=0}^{L-1} d_i b^{L-1-i}, d_0 la cifra más significativa (d_0 != 0 si n > 0).
m = b - 1.

* RB+_b(n): raíz digital. RB+_b(0) = 0; para n > 0, RB+_b(n) = 1 + (n - 1) mod m in {1..m}.
  Propiedad: RB+_b(n) ≡ n (mod m).
* RB-_b(n) (fiel al código rb_10_subtraction, generalizado con m en lugar de 9):
  r <- d_0; para cada i >= 1: r <- r - d_i; mientras r < 0: r <- r + m.
  Forma cerrada: sea S' = sum_{i>=1} d_i. Si d_0 >= S', RB- = d_0 - S' (en {0..m});
  si no, RB- = (d_0 - S') mod m (en {0..m-1}). En particular RB- ≡ 2 d_0 - S_1(n) (mod m).
* exp_k,b(n): concatenación de las representaciones en base b de d_i^k.
  Propiedad: exp_k,b(n) ≡ S_k(n) := sum_i d_i^k (mod m).
* H7: S_k(n) mod m es función de n mod m  <=>  d^k ≡ d (mod m) para todo d in {0..m}
  (para b >= 3). Para un primo q | m: S_k mod q es función de n mod q <=> (q-1) | (k-1).
  Para un primo q que no divide a m existen n, n' con el mismo multiconjunto de cifras no nulas
  (luego mismo S_k para todo k) con q | n y q no divide a n'.

Verificación: todo se comprueba de forma exhaustiva en rangos finitos (enteros exactos, sin
coma flotante: no hay condicionamiento ni redondeo). La congruencia (m-d)^k ≡ (-1)^k d^k
(mod m) se comprueba además simbólicamente con sympy.

Uso: .venv/bin/python scripts/p1_contraejemplos_h7.py
"""

from __future__ import annotations

import sympy as sp

BASES = (8, 10, 12, 16)
K_MAX = 13
SEED = 0  # no hay aleatoriedad; se deja por convención del proyecto


def cifras(n: int, b: int) -> list[int]:
    """Cifras de n >= 0 en base b, de la más significativa a la menos (0 -> [0])."""
    if n < 0:
        raise ValueError("n debe ser >= 0")
    if n == 0:
        return [0]
    out: list[int] = []
    while n:
        n, r = divmod(n, b)
        out.append(r)
    return out[::-1]


def de_cifras(ds: list[int], b: int) -> int:
    v = 0
    for d in ds:
        v = v * b + d
    return v


def rb_mas_iterativo(n: int, b: int) -> int:
    """Raíz digital por iteración de la suma de cifras (como rb_10_addition)."""
    n = sum(cifras(n, b))
    while n > b - 1:
        n = sum(cifras(n, b))
    return n


def rb_mas_cerrada(n: int, b: int) -> int:
    return 0 if n == 0 else 1 + (n - 1) % (b - 1)


def rb_menos_codigo(n: int, b: int) -> int:
    """Traducción literal de rb_10_subtraction con 9 -> b-1."""
    m = b - 1
    rb = 0
    first = True
    for d in cifras(n, b):
        if first:
            rb = d
            first = False
            continue
        rb -= d
        while rb < 0:
            rb += m
    return rb


def rb_menos_cerrada(n: int, b: int) -> int:
    ds = cifras(n, b)
    resto = sum(ds[1:])
    if ds[0] >= resto:
        return ds[0] - resto
    return (ds[0] - resto) % (b - 1)


def exp_k(n: int, k: int, b: int) -> int:
    """Concatenación de d^k escritos en base b."""
    trozos: list[int] = []
    for d in cifras(n, b):
        trozos.extend(cifras(d**k, b))
    return de_cifras(trozos, b)


def s_k(n: int, k: int, b: int) -> int:
    return sum(d**k for d in cifras(n, b))


def factores_primos(x: int) -> list[int]:
    return sorted(int(p) for p in sp.factorint(x))


def comprobar_definiciones() -> None:
    print("== 1. RB+_b: iterativa = cerrada y RB+ ≡ n (mod b-1) ==")
    for b in BASES:
        lim = b**4
        ok = all(rb_mas_iterativo(n, b) == rb_mas_cerrada(n, b) for n in range(lim))
        ok2 = all((rb_mas_cerrada(n, b) - n) % (b - 1) == 0 for n in range(lim))
        print(f"  b={b:2d}: n<{lim}: iterativa==cerrada {ok}; congruencia {ok2}")
        assert ok and ok2

    print("== 2. RB-_b: código literal = forma cerrada; rango; ≡ 2d0 - S1 ==")
    for b in BASES:
        m = b - 1
        lim = 10**6 if b == 10 else b**5
        valores: set[int] = set()
        nueves: list[int] = []
        for n in range(lim):
            r = rb_menos_codigo(n, b)
            assert r == rb_menos_cerrada(n, b), (b, n)
            ds = cifras(n, b)
            assert (r - (2 * ds[0] - sum(ds))) % m == 0, (b, n)
            valores.add(r)
            if r == m and len(nueves) < 6:
                nueves.append(n)
        print(f"  b={b:2d}: n<{lim}: OK; rango={sorted(valores)}; primeros n con RB-=b-1: {nueves}")
        # n con RB- = m: exactamente (b-1)*b^j  (d0 = m, resto 0)
    # No es función de n mod 9
    b = 10
    print("  RB-_10 no es función de n mod 9: ", end="")
    vistos: dict[int, tuple[int, int]] = {}
    for n in range(1, 200):
        c = n % 9
        r = rb_menos_codigo(n, b)
        if c in vistos and vistos[c][1] != r:
            print(f"n={vistos[c][0]} -> {vistos[c][1]}, n={n} -> {r} (ambos ≡ {c} mod 9)")
            break
        vistos.setdefault(c, (n, r))
    print(
        "  Ejemplo del 9 y el 0: RB-(9)=",
        rb_menos_codigo(9, 10),
        " RB-(90)=",
        rb_menos_codigo(90, 10),
        " RB-(99)=",
        rb_menos_codigo(99, 10),
        " RB-(18)=",
        rb_menos_codigo(18, 10),
        " RB+(18)=",
        rb_mas_cerrada(18, 10),
    )

    print("== 3. exp_k,b(n) ≡ S_k(n) (mod b-1); base 10 coincide con el código (str) ==")
    for b in BASES:
        for k in range(1, 7):
            ok = all((exp_k(n, k, b) - s_k(n, k, b)) % (b - 1) == 0 for n in range(b**3))
            assert ok, (b, k)
    for k in range(1, 7):
        for n in range(5000):
            codigo = int("".join(str(int(c) ** k) for c in str(n)))
            assert codigo == exp_k(n, k, 10)
    print("  OK para b in", BASES, ", k=1..6, n < b^3; y exp_k(·,10) == código para n<5000")

    print("== 4. sympy: (m-d)^k - (-1)^k d^k es divisible por m (polinomios en m, d) ==")
    m_s, d_s = sp.symbols("m d", integer=True)
    for k in range(1, 11):
        expr = sp.expand((m_s - d_s) ** k - (-1) ** k * d_s**k)
        cociente, resto = sp.div(expr, m_s, m_s)
        assert resto == 0, k
        assert sp.expand(cociente * m_s - expr) == 0
    print("  OK para k=1..10 (resto 0 en la división polinómica por m)")


def es_funcion_de_n_mod(q: int, k: int, b: int, lim: int) -> tuple[bool, tuple[int, int] | None]:
    """¿S_k(n) mod q es función de n mod q para n < lim? Devuelve un contraejemplo si no."""
    vistos: dict[int, tuple[int, int]] = {}
    for n in range(lim):
        c, v = n % q, s_k(n, k, b) % q
        if c in vistos and vistos[c][1] != v:
            return False, (vistos[c][0], n)
        vistos.setdefault(c, (n, v))
    return True, None


def criterio(q: int, k: int) -> bool:
    """d^k ≡ d (mod q) para todo d."""
    return all(pow(d, k, q) == d % q for d in range(q))


def comprobar_h7() -> None:
    print("== 5. H7: ¿S_k mod (b-1) es función de n mod (b-1)? (n < b^4, exhaustivo) ==")
    for b in BASES:
        m = b - 1
        filas: list[str] = []
        for k in range(1, K_MAX + 1):
            es_f, ce = es_funcion_de_n_mod(m, k, b, b**4)
            assert es_f == criterio(m, k), (b, k)
            if es_f:
                filas.append(f"k={k}: SÍ")
            else:
                assert ce is not None
                n1, n2 = ce
                filas.append(f"k={k}: no ({n1}->{s_k(n1, k, b) % m}, {n2}->{s_k(n2, k, b) % m})")
        print(f"  b={b} (m={m}): " + "; ".join(filas))
        # Contraejemplo canónico n=2 frente a n=b+1 (cifras 1,1)
        ks = [k for k in range(2, K_MAX + 1) if (2**k - 2) % m != 0]
        print(
            f"    canónico 2 vs {b + 1}: ambos ≡ 2 (mod {m}); S_k = 2^k vs 2; distinto para k={ks}"
        )
        for q in factores_primos(m):
            ks_si = [k for k in range(1, K_MAX + 1) if es_funcion_de_n_mod(q, k, b, b**3)[0]]
            ks_crit = [k for k in range(1, K_MAX + 1) if (k - 1) % (q - 1) == 0]
            assert ks_si == ks_crit, (b, q, ks_si, ks_crit)
            print(
                f"    primo q={q} | m: S_k mod q es función de n mod q para k={ks_si} "
                f"(= k ≡ 1 mod {q - 1})"
            )

    print("== 6. Primos q que no dividen a b-1: mismo multiconjunto de cifras, distinta q|n ==")
    for b in BASES:
        m = b - 1
        ejemplos: list[str] = []
        for q in [int(p) for p in sp.primerange(2, 40)]:
            if m % q == 0:
                continue
            if b % q == 0:
                n, n2 = b, 1  # cifras (1,0) y (1): S_k iguales
            else:
                # n ≡ b (mod b^2) y q | n  (CRT, gcd(q, b^2) = 1)
                t = (-b * pow(b * b, -1, q)) % q
                n = b + b * b * (t if t else q)
                n2 = n - m  # intercambia las dos últimas cifras (1,0) -> (0,1)
            assert n % q == 0 and n2 % q != 0
            assert all(s_k(n, k, b) == s_k(n2, k, b) for k in range(1, 8))
            ejemplos.append(f"q={q}: {n}/{n2}")
        print(f"  b={b}: " + ", ".join(ejemplos[:6]) + ", ...")

    print("== 7. Primos de b-1, b y b+1 ==")
    for b in BASES:
        print(
            f"  b={b:2d}: b-1={b - 1}:{factores_primos(b - 1)}  b={b}:{factores_primos(b)}  "
            f"b+1={b + 1}:{factores_primos(b + 1)}"
        )


def main() -> None:
    comprobar_definiciones()
    comprobar_h7()


if __name__ == "__main__":
    main()
