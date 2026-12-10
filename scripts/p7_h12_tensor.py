"""P7 · H12 CONFIRMATORIO: el tensor de cifras y las simetrías heredadas de B_L.

Preregistro: etiqueta git ``prereg/h11-h12`` (``sesion_2026_12_10_preregistro_h11_h12``).

Formulación
-----------
``m = b-1``; ``T[d_1..d_L] = RB⁺(exp_k(n)) = RB⁺(Σ d_i^k)`` con ``n = Σ d_i·b^(L-i)``.
``g = (σ, A) ∈ B_L`` actúa como ``(g·T) = flip_A(transpose(T, σ))``
(``transformar_tensor``). Discrepancias de ``g``: ``#{x : T[x] ≠ (g·T)[x]}``.

a) L = 3, 4; b ∈ {5, 7, 8, 10}; k = 1..4: las L! permutaciones (A = ∅) → 0 discrepancias.
b) k par (2, 4), σ = id, todo A ≠ ∅ → exactamente 2 discrepancias: el origen y su imagen.
c) k impar (1, 3), σ = id, A = todos los ejes:
   c1) ``(g·T)[x] ≡ -T[x] (mod m)`` en toda celda salvo el origen ``0…0`` y su imagen ``m…m``;
   c2) coincidencia = fracción de celdas con ``2·S_k ≡ 0 (mod m)``.
   Lectura literal de c2 (fijada antes de ejecutar): la frase no repite la excepción, así que
   se predicen ``b^L - #{x : 2·S_k(x) ≡ 0}`` discrepancias. Se da también, como información, la
   lectura en que la excepción "salvo el origen y su imagen" afecta a las dos cláusulas.
d) Supermatriz b = 10, bloques 100×100, mw = mh = 10, offset = 10⁴, n0 = 0 (imagen 1000×1000):
   transpuesta global 0 discrepancias (k = 1..4); con k = 2, 4 las otras 6 de D4 → 2 cada una;
   intercambio de bloques ``S[p,q] ↔ S[q,p]`` sin transponer el interior → 0 (k = 1..4).
e) Mismo montaje con offset = 9973: la transpuesta global baja de 100 %. El texto no fija k;
   se toma la lectura literal "mismo montaje que d)", es decir, k = 1..4, y se exige en cada k.

Vías de cálculo y verificación cruzada: ``tensor_vectorizado`` con ``rb_suma_exp_k_mod_vec``
(índices) frente a ``tensor_rb_exp_k`` (por ejes) en todos los casos, y frente a ``tensor``
exacto (enteros de Python) en L = 3. En d) la supermatriz se compara con el tensor L = 6.
Coste: el mayor es L = 4, b = 10: 10⁴ celdas × 24 permutaciones. d) y e): 10⁶ celdas × 8.
Salidas: ``datos/p7_h12.csv`` y ``informes/figuras/p7_h12_tensor_expk_b10_L3.png``.
Uso: ``.venv/bin/python -m scripts.p7_h12_tensor``
"""

from __future__ import annotations

import csv
import itertools
import time
from collections.abc import Callable
from functools import partial
from pathlib import Path

import numpy as np

from scripts.p7_h11_vedico import figura_cubo
from scripts.simetrias import (
    TRANSFORMACIONES,
    discrepancias,
    ensamblar,
    exp_k,
    rb_suma,
    rb_suma_exp_k_mod_vec,
    supermatriz_vectorizada,
    tensor,
    tensor_rb_exp_k,
    tensor_vectorizado,
    transformar_tensor,
)

RAIZ = Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "datos" / "p7_h12.csv"
FIG = RAIZ / "informes" / "figuras"
LS = (3, 4)
BASES = (5, 7, 8, 10)
KS = (1, 2, 3, 4)
Fila = dict[str, object]


def construir(b: int, L: int, k: int) -> np.ndarray:
    """Tensor por índices, contrastado con la vía por ejes (y la exacta si L = 3)."""
    t = tensor_vectorizado(lambda ns: rb_suma_exp_k_mod_vec(ns, k, b), b, L)
    if not np.array_equal(t, tensor_rb_exp_k(k, b, L)):
        raise AssertionError(f"vía por ejes ≠ vía por índices (b={b}, L={L}, k={k})")
    if L == 3 and not np.array_equal(
        t, tensor(partial(exp_k, k=k, b=b), partial(rb_suma, b=b), b, L)
    ):
        raise AssertionError(f"vía exacta ≠ vía por índices (b={b}, L={L}, k={k})")
    return t


def s_k_mod(b: int, L: int, k: int) -> np.ndarray:
    """``Σ d_i^k mod m`` por ejes (exacto)."""
    m = b - 1
    tabla = np.array([pow(c, k, m) for c in range(b)], dtype=np.int64)
    s = np.zeros((1,) * L, dtype=np.int64)
    for i in range(L):
        s = s + tabla[np.arange(b).reshape((1,) * i + (b,) + (1,) * (L - 1 - i))]
    return s % m


def fila(apartado: str, L: int, b: int, k: int, trans: str, pred: int, obs: int, nota: str = ""):
    return {
        "apartado": apartado,
        "L": L,
        "b": b,
        "k": k,
        "transformacion": trans,
        "discrepancias_predichas": pred,
        "discrepancias_observadas": obs,
        "cumple": pred == obs,
        "nota": nota,
    }


def apartados_abc(filas: list[Fila]) -> None:
    for L, b, k in itertools.product(LS, BASES, KS):
        t = construir(b, L, k)
        m = b - 1
        origen = (0,) * L
        # a) permutaciones
        for sigma in itertools.permutations(range(L)):
            u = transformar_tensor(t, sigma)
            filas.append(fila("a_permutaciones", L, b, k, f"σ={sigma}", 0, discrepancias(t, u)))
        if k % 2 == 0:  # b) complementos de todo A ≠ ∅
            for r in range(1, L + 1):
                for A in itertools.combinations(range(L), r):
                    u = transformar_tensor(t, None, A)
                    malas = {tuple(int(v) for v in x) for x in np.argwhere(t != u)}
                    imagen = tuple(m if i in A else 0 for i in range(L))
                    nota = "celdas = {origen, imagen}" if malas == {origen, imagen} else str(malas)
                    filas.append(
                        fila("b_complemento_k_par", L, b, k, f"A={A}", 2, len(malas), nota)
                    )
        else:  # c) complemento de todos los ejes
            todos = tuple(range(L))
            u = transformar_tensor(t, None, todos)
            imagen = (m,) * L
            excep = np.zeros(t.shape, dtype=np.bool_)
            excep[origen] = excep[imagen] = True
            clase_opuesta = (t + u) % m == 0
            c1_malas = int(np.count_nonzero(~clase_opuesta & ~excep))
            en_excep = f"en origen/imagen: {int(np.count_nonzero(~clase_opuesta & excep))} de 2"
            filas.append(fila("c1_clase_opuesta", L, b, k, "A=todos", 0, c1_malas, en_excep))
            n_cero = int(np.count_nonzero((2 * s_k_mod(b, L, k)) % m == 0))
            obs = discrepancias(t, u)
            pred_literal = t.size - n_cero
            filas.append(
                fila(
                    "c2_coincidencia_literal",
                    L,
                    b,
                    k,
                    "A=todos",
                    pred_literal,
                    obs,
                    f"#{{2S≡0}}={n_cero}; coinc. obs={t.size - obs} de {t.size}",
                )
            )
            filas.append(
                fila(
                    "c2_info_excepcion_en_ambas",
                    L,
                    b,
                    k,
                    "A=todos",
                    pred_literal + 2,
                    obs,
                    "lectura no literal: origen e imagen excluidos también en c2",
                )
            )


def supermatriz_b10(k: int, offset: int) -> np.ndarray:
    g = partial(rb_suma_exp_k_mod_vec, k=k, b=10)
    return supermatriz_vectorizada(g, 0, 100, 100, 10, 10, offset)  # (p, q, i, j)


def apartados_de(filas: list[Fila]) -> None:
    for k in KS:
        s = supermatriz_b10(k, 10**4)
        t6 = tensor_rb_exp_k(k, 10, 6)
        if not np.array_equal(s, t6.reshape(10, 10, 100, 100)):
            raise AssertionError("la supermatriz no es el tensor de 6 cifras")
        img = ensamblar(s)
        for nombre, (tr, _) in TRANSFORMACIONES.items():
            if nombre == "identidad":
                continue
            obs = discrepancias(img, tr(img))
            if nombre == "transpuesta":
                filas.append(fila("d_transpuesta_global", 6, 10, k, nombre, 0, obs))
            elif k % 2 == 0:
                filas.append(fila("d_D4_k_par", 6, 10, k, nombre, 2, obs))
            else:
                filas.append(fila("d_info_D4_k_impar", 6, 10, k, nombre, -1, obs, "sin predicción"))
        obs_bloques = discrepancias(s, s.transpose(1, 0, 2, 3))
        filas.append(fila("d_intercambio_bloques", 6, 10, k, "(p,q)↔(q,p)", 0, obs_bloques))
        # e) offset desalineado
        img_e = ensamblar(supermatriz_b10(k, 9973))
        obs_e = discrepancias(img_e, img_e.T)
        filas.append(
            {
                **fila("e_offset_9973", 6, 10, k, "transpuesta", -1, obs_e),
                "cumple": obs_e > 0,
                "nota": f"predicción: > 0 discrepancias (coincidencia < 100 %); "
                f"coincidencia={1 - obs_e / img_e.size:.6f}",
            }
        )


def _cronometrar(fn: Callable[[], np.ndarray], reps: int) -> tuple[np.ndarray, float]:
    """Mejor tiempo de ``reps`` ejecuciones (el mínimo es el estimador menos ruidoso)."""
    mejor, r = float("inf"), fn()
    for _ in range(reps):
        t0 = time.perf_counter()
        r = fn()
        mejor = min(mejor, time.perf_counter() - t0)
    return r, mejor


def tiempos() -> list[tuple[str, float]]:
    """Tiempos de las tres vías (misma máquina, mismos datos), con igualdad comprobada."""
    out: list[tuple[str, float]] = []
    f, rb = partial(exp_k, k=2, b=10), partial(rb_suma, b=10)
    g = partial(rb_suma_exp_k_mod_vec, k=2, b=10)
    for L in (4, 6):
        vias: dict[str, tuple[Callable[[], np.ndarray], int]] = {
            "exacta (tensor, enteros Python)": (partial(tensor, f, rb, 10, L), 1),
            "por índices (rb_suma_exp_k_mod_vec)": (partial(tensor_vectorizado, g, 10, L), 5),
            "por ejes (tensor_rb_exp_k)": (partial(tensor_rb_exp_k, 2, 10, L), 5),
        }
        ref: np.ndarray | None = None
        for nombre, (fn, reps) in vias.items():
            r, mejor = _cronometrar(fn, reps)
            if ref is None:
                ref = r
            elif not np.array_equal(ref, r):
                raise AssertionError(f"{nombre} difiere en L={L}")
            out.append((f"b=10, k=2, L={L} ({10**L} celdas): {nombre}", mejor))
    return out


def main() -> None:
    t0 = time.perf_counter()
    filas: list[Fila] = []
    apartados_abc(filas)
    t_abc = time.perf_counter() - t0
    apartados_de(filas)
    t_de = time.perf_counter() - t0 - t_abc

    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    with SALIDA.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)

    print("Resumen por apartado:")
    for ap in dict.fromkeys(str(f["apartado"]) for f in filas):
        fs = [f for f in filas if f["apartado"] == ap]
        n_ok = sum(bool(f["cumple"]) for f in fs)
        obs = sorted({int(str(f["discrepancias_observadas"])) for f in fs})
        fallo = next((f for f in fs if not f["cumple"]), None)
        ej = (
            f" | 1er fallo: L={fallo['L']} b={fallo['b']} k={fallo['k']} {fallo['transformacion']}"
            f" pred={fallo['discrepancias_predichas']} obs={fallo['discrepancias_observadas']}"
            f" ({fallo['nota']})"
            if fallo
            else ""
        )
        print(f"  {ap:28s} {n_ok:3d}/{len(fs):3d} cumplen; discrepancias observadas={obs}{ej}")
    print("\nDetalle d) y e):")
    for f in filas:
        if str(f["apartado"]).startswith(("d_", "e_")):
            print(
                f"  {f['apartado']:22s} k={f['k']} {f['transformacion']:22s} "
                f"pred={f['discrepancias_predichas']:>3} obs={f['discrepancias_observadas']:>6} "
                f"{'OK' if f['cumple'] else 'FALLA'} {f['nota']}"
            )

    FIG.mkdir(parents=True, exist_ok=True)
    figura_cubo(
        construir(10, 3, 2),
        FIG / "p7_h12_tensor_expk_b10_L3.png",
        "Tensor de exp_k (k = 2, b = 10, L = 3): T[a][c][e] = RB⁺(a² + c² + e²)",
        "valor RB⁺",
    )
    print(f"\nTiempo a)-c): {t_abc:.2f} s; d)-e): {t_de:.2f} s")
    print("Tiempos de construcción del tensor (mejor de 5 tras calentar; exacta: 1):")
    for nombre, seg in tiempos():
        print(f"  {nombre:70s} {seg * 1e3:10.2f} ms")
    print(f"Tiempo total: {time.perf_counter() - t0:.2f} s")
    print(f"Escrito {SALIDA.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
