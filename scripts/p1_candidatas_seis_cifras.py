"""P1: candidatas a la "transformación de seis cifras" y conteo de pares primo -> primo.

Formulación
-----------
El usuario declara (sin código): con una transformación T de "seis cifras que conserva parte de
la estructura de las cifras", el número de primos p <= N con T(p) primo es
    N = 10^4: 237 de 1.229;  N = 10^5: 1.862 de 9.592;  N = 10^6: 15.560 de 78.498.
Se desconoce T. Para cada candidata T: {0..10^6-1} -> {0..10^6-1} (p se escribe con 6 cifras
decimales c_5 c_4 c_3 c_2 c_1 c_0, rellenando con ceros a la izquierda) se calcula
    A(N) = #{p primo, p <= N : T(p) primo}
y se compara con las cifras del usuario.

Referencia teórica: si T(p) fuese un entero "al azar" de [0, 10^6) primo con 10, la probabilidad
de que sea primo es (pi(10^6) - 2) / (4 * 10^5) = 78.496 / 400.000 = 19,62 %. Las fracciones del
usuario (19,28 %, 19,41 %, 19,82 %) son compatibles con ello. Si además T conserva la suma de
cifras (permutaciones de cifras), T(p) ≡ p (mod 3) y la fracción sube a ~29 %.

Primalidad: criba de Eratóstenes propia (numpy) hasta 10^6, verificada contra sympy.isprime
en todos los enteros < 10^6 que se consultan, y contra sympy.primepi. Control aleatorio con
semilla fija (SEED = 20261210). Intervalos de Wilson al 95 % para las fracciones.

Candidatas principales (contexto del chat original del usuario): la "simetría diagonal" era la
transposición de una matriz b^2 x b^2, que en números de 4 cifras intercambia grupos de 2 cifras
(a b c d) -> (c d a b). Por analogía se prueban las 5 permutaciones no triviales de los grupos de
2 cifras (ab)(cd)(ef) y el intercambio de grupos de 3 cifras abc|def -> def|abc.
Restricciones que imponen: como 100 ≡ 1 (mod 99), permutar grupos de 2 conserva n mod 99 (luego
mod 3, 9 y 11); como 1000 ≡ 1 (mod 999) y 1000 ≡ -1 (mod 1001), abc|def -> def|abc conserva
n mod 999 (3, 9, 27, 37) y cambia n -> -n mod 1001 (7, 11, 13). Si T fija el grupo de las
unidades, T(p) además es primo con 2 y 5.
Se cuentan los pares con y sin puntos fijos (T(p) = p).
Modelo nulo por elemento: P(T(p) primo) = 0 si algún q de Q divide a T(p); si no, la densidad
local de primos entre los enteros coprimos con prod(Q) en [T(p)-5000, T(p)+5000], con
Q = {2,3,5,11} (pedido) y Q = {2,3,5,7,11,13,37} (ampliado). Esperado E = suma de
probabilidades; sd = sqrt(suma p(1-p)) (Poisson-binomial).

Uso: .venv/bin/python scripts/p1_candidatas_seis_cifras.py
"""

from __future__ import annotations

from collections.abc import Callable

import numpy as np
import sympy as sp
from numpy.typing import NDArray

SEED = 20261210
LIMITE = 10**6
RANGOS = (10**4, 10**5, 10**6)
USUARIO = {10**4: (237, 1229), 10**5: (1862, 9592), 10**6: (15560, 78498)}

Arr = NDArray[np.int64]


def criba(limite: int) -> NDArray[np.bool_]:
    """es_primo[n] para 0 <= n < limite."""
    es = np.ones(limite, dtype=np.bool_)
    es[:2] = False
    for p in range(2, int(limite**0.5) + 1):
        if es[p]:
            es[p * p :: p] = False
    return es


def cifras6(x: Arr) -> list[Arr]:
    """[c5, c4, c3, c2, c1, c0] (c5 la más significativa)."""
    return [(x // 10**e) % 10 for e in range(5, -1, -1)]


def desde(cs: list[Arr]) -> Arr:
    v = np.zeros_like(cs[0])
    for c in cs:
        v = v * 10 + c
    return v


def inversa_sin_relleno(x: Arr) -> Arr:
    return np.array([int(str(int(v))[::-1]) for v in x], dtype=np.int64)


def complemento_sin_relleno_salvo_unidades(x: Arr) -> Arr:
    out: list[int] = []
    for v in x:
        s = str(int(v))
        out.append(int("".join(str(9 - int(c)) for c in s[:-1]) + s[-1]))
    return np.array(out, dtype=np.int64)


CUBO_MOD10 = np.array([(d**3) % 10 for d in range(10)], dtype=np.int64)  # biyección de cifras
CUAD_MOD10 = np.array([(d**2) % 10 for d in range(10)], dtype=np.int64)


def grupos2(x: Arr) -> list[Arr]:
    """[ab, cd, ef]: grupos de 2 cifras de x con relleno a 6 cifras (ab el más significativo)."""
    return [x // 10**4, (x // 100) % 100, x % 100]


def perm_grupos2(orden: tuple[int, int, int]) -> Callable[[Arr], Arr]:
    """(ab)(cd)(ef) -> (g[o0])(g[o1])(g[o2]); análogo a transponer bloques de una matriz."""

    def t(x: Arr) -> Arr:
        g = grupos2(x)
        return g[orden[0]] * 10**4 + g[orden[1]] * 100 + g[orden[2]]

    return t


CANDIDATAS: dict[str, tuple[str, Callable[[Arr], Arr]]] = {
    "g2_cd.ab.ef": ("grupos de 2: (ab)(cd)(ef) -> (cd)(ab)(ef)", perm_grupos2((1, 0, 2))),
    "g2_ef.cd.ab": ("grupos de 2: (ab)(cd)(ef) -> (ef)(cd)(ab)", perm_grupos2((2, 1, 0))),
    "g2_ab.ef.cd": ("grupos de 2: (ab)(cd)(ef) -> (ab)(ef)(cd)", perm_grupos2((0, 2, 1))),
    "g2_cd.ef.ab": ("grupos de 2: (ab)(cd)(ef) -> (cd)(ef)(ab) (ciclo)", perm_grupos2((1, 2, 0))),
    "g2_ef.ab.cd": ("grupos de 2: (ab)(cd)(ef) -> (ef)(ab)(cd) (ciclo)", perm_grupos2((2, 0, 1))),
    "inv6": ("inversión de las 6 cifras (relleno con ceros)", lambda x: desde(cifras6(x)[::-1])),
    "inv": ("inversión sin relleno (emirp + palíndromos)", inversa_sin_relleno),
    "bloques3": (
        "permutar bloques de 3 cifras: abc|def -> def|abc",
        lambda x: (x % 1000) * 1000 + x // 1000,
    ),
    "comp6": ("d -> 9-d en las 6 cifras (= 999999 - p)", lambda x: 999999 - x),
    "comp5u": (
        "d -> 9-d en las 5 primeras cifras; unidades fijas",
        lambda x: desde([9 - c for c in cifras6(x)[:5]] + [cifras6(x)[5]]),
    ),
    "comp_u": ("d -> 9-d sin relleno salvo unidades", complemento_sin_relleno_salvo_unidades),
    "inv5u": (
        "inversión de las 5 primeras cifras; unidades fijas",
        lambda x: desde(cifras6(x)[:5][::-1] + [cifras6(x)[5]]),
    ),
    "rot_izq": ("rotación cíclica: c5 pasa al final", lambda x: (x % 10**5) * 10 + x // 10**5),
    "rot_der": ("rotación cíclica: c0 pasa al principio", lambda x: (x % 10) * 10**5 + x // 10),
    "pares": (
        "intercambio de cifras adyacentes (c5c4)(c3c2)(c1c0)",
        lambda x: desde([cifras6(x)[i ^ 1] for i in range(6)]),
    ),
    "bloques3_inv": (
        "bloques de 3 invertidos internamente: abc|def -> cba|fed",
        lambda x: desde(cifras6(x)[2::-1] + cifras6(x)[:2:-1]),
    ),
    "cubo": (
        "d -> d^3 mod 10 en las 6 cifras (biyección)",
        lambda x: desde([CUBO_MOD10[c] for c in cifras6(x)]),
    ),
    "cuad": (
        "d -> d^2 mod 10 en las 6 cifras",
        lambda x: desde([CUAD_MOD10[c] for c in cifras6(x)]),
    ),
    "comp_inv6": (
        "inversión + complemento en 6 cifras",
        lambda x: desde([9 - c for c in cifras6(x)[::-1]]),
    ),
}


def wilson(k: int, n: int, z: float = 1.959964) -> tuple[float, float]:
    p = k / n
    den = 1 + z * z / n
    centro = (p + z * z / (2 * n)) / den
    medio = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return centro - medio, centro + medio


Q_BASICO = (2, 3, 5, 11)
Q_AMPLIADO = (2, 3, 5, 7, 11, 13, 37)
VENTANA = 5000  # semiancho de la ventana para la densidad local de primos


def densidad_local(es: NDArray[np.bool_], q: tuple[int, ...]) -> NDArray[np.float64]:
    """dens[x] = (#primos coprimos con prod(q) en [x-V, x+V]) / (#enteros coprimos en ella).

    Modelo nulo: un entero "aleatorio" del tamaño de x que, como x, no es divisible por ningún
    primo de q, es primo con probabilidad dens[x].
    """
    x = np.arange(LIMITE, dtype=np.int64)
    coprimo = x >= 2
    for primo in q:
        coprimo &= x % primo != 0
    pc = np.concatenate([[0], np.cumsum(es & coprimo)])
    cc = np.concatenate([[0], np.cumsum(coprimo)])
    lo = np.clip(x - VENTANA, 0, LIMITE)
    hi = np.clip(x + VENTANA + 1, 0, LIMITE)
    dens = (pc[hi] - pc[lo]) / np.maximum(cc[hi] - cc[lo], 1)
    return np.where(coprimo, dens, 0.0)


def esperado_nulo(
    imagen: Arr, q: tuple[int, ...], dens: NDArray[np.float64]
) -> NDArray[np.float64]:
    """Probabilidad nula por elemento: 0 si q divide a T(p) (y T(p) no es q), si no dens[T(p)]."""
    prob = dens[imagen].copy()
    for primo in q:
        prob[imagen == primo] = 1.0  # T(p) igual a un primo pequeño: es primo
    return prob


def garantias(primos: Arr, imagen: Arr, q: tuple[int, ...]) -> list[int]:
    """Primos de q que nunca dividen a T(p) para p > 37 (restricción impuesta por T)."""
    sel = primos > 37
    return [primo for primo in q if bool(np.all(imagen[sel] % primo != 0))]


def main() -> None:
    es = criba(LIMITE)
    primos = np.flatnonzero(es).astype(np.int64)

    # Verificación de la criba: recuentos y sympy.isprime sobre todo [0, 10^6)
    for n_lim in RANGOS:
        assert int(np.count_nonzero(primos <= n_lim)) == int(sp.primepi(n_lim))
        assert int(sp.primepi(n_lim)) == USUARIO[n_lim][1]
    discrepancias = sum(1 for n in range(LIMITE) if bool(es[n]) != sp.isprime(n))
    print(f"Criba propia vs sympy.isprime en [0, 10^6): {discrepancias} discrepancias")
    assert discrepancias == 0

    print(
        "\nUsuario: "
        + "; ".join(
            f"N=10^{len(str(n)) - 1}: {a}/{t} = {100 * a / t:.2f} %"
            for n, (a, t) in USUARIO.items()
        )
    )
    print(f"Referencia: (pi(10^6)-2)/400000 = {100 * (len(primos) - 2) / 400000:.2f} %")
    dens_b = densidad_local(es, Q_BASICO)
    dens_a = densidad_local(es, Q_AMPLIADO)
    print(
        "\nPor candidata y N: A = #{p<=N : T(p) primo} (con puntos fijos) / A' (sin T(p)=p);"
        "\nE1 = esperado nulo con la divisibilidad de T(p) por 2,3,5,11; z1 = (A-E1)/sd;"
        "\nE2 = ídem con 2,3,5,7,11,13,37. 'reproduce' exige A o A' = cifra del usuario en los 3 N."
    )
    for clave, (desc, t) in CANDIDATAS.items():
        imagen = t(primos)
        assert int(imagen.min()) >= 0 and int(imagen.max()) < LIMITE, clave
        ok = es[imagen]
        fijo = imagen == primos
        p1 = esperado_nulo(imagen, Q_BASICO, dens_b)
        p2 = esperado_nulo(imagen, Q_AMPLIADO, dens_a)
        print(f"\n{clave}: {desc}")
        print(f"  T garantiza que T(p) no es divisible por {garantias(primos, imagen, Q_AMPLIADO)}")
        rep_con, rep_sin = True, True
        for n_lim in RANGOS:
            sel = primos <= n_lim
            tot = int(np.count_nonzero(sel))
            a = int(np.count_nonzero(ok & sel))
            a_sin = int(np.count_nonzero(ok & sel & ~fijo))
            e1 = float(p1[sel].sum())
            sd1 = float(np.sqrt((p1[sel] * (1 - p1[sel])).sum()))
            e2 = float(p2[sel].sum())
            z1 = (a - e1) / sd1 if sd1 > 0 else float("nan")
            au = USUARIO[n_lim][0]
            rep_con &= a == au
            rep_sin &= a_sin == au
            print(
                f"  N=10^{len(str(n_lim)) - 1}: A={a:6d} ({100 * a / tot:5.2f} %)  "
                f"A'={a_sin:6d} ({100 * a_sin / tot:5.2f} %)  "
                f"E1={e1:9.1f} ({100 * e1 / tot:5.2f} %) z1={z1:+6.2f}  "
                f"E2={e2:9.1f} ({100 * e2 / tot:5.2f} %)  usuario={au}"
            )
        print(f"  reproduce (con fijos): {rep_con}; reproduce (sin fijos): {rep_sin}")
        # Contraste independiente: sympy.isprime sobre una muestra de imágenes
        rng = np.random.default_rng(SEED)
        idx = rng.choice(len(primos), size=2000, replace=False)
        assert all(bool(ok[i]) == sp.isprime(int(imagen[i])) for i in idx), clave

    # Control "aproximado": para cada p, un entero al azar de [0, 10^6) primo con 10
    rng = np.random.default_rng(SEED)
    print("\nControl aleatorio (enteros uniformes en [0,10^6) con última cifra 1,3,7,9):")
    for n_lim in RANGOS:
        tot = int(np.count_nonzero(primos <= n_lim))
        x = rng.integers(0, LIMITE // 10, size=tot) * 10 + rng.choice([1, 3, 7, 9], size=tot)
        a = int(np.count_nonzero(es[x]))
        lo, hi = wilson(a, tot)
        au, _ = USUARIO[n_lim]
        lo_u, hi_u = wilson(au, tot)
        print(
            f"  N={n_lim:>7d}: control {a}/{tot} = {100 * a / tot:.2f} % "
            f"[IC95 {100 * lo:.2f}, {100 * hi:.2f}]; usuario {100 * au / tot:.2f} % "
            f"[IC95 {100 * lo_u:.2f}, {100 * hi_u:.2f}]"
        )


if __name__ == "__main__":
    main()
