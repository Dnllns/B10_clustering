"""P3 · Barrido CONFIRMATORIO de H8 (periodo de Carmichael) y H9 (k impar biyectivo).

Preregistro: etiqueta git ``prereg/h8-h9`` (script ``sesion_2026_12_10_preregistro_h8_h9``).
Las predicciones se LEEN del grafo; este script no las recalcula ni las modifica.

Formulación
-----------
Base ``b`` (solo las de confirmación: 3..36 excepto 8, 10, 12 y 16), ``m = b-1``,
``M_k ∈ {0..m}^{b²×b²}`` con ``M_k[i, j] = RB⁺(exp_k(n))`` y ``n = i·b² + j`` (n0 = 0).
Vía vectorizada exacta para cualquier k: ``rb_suma_exp_k_mod_vec`` (tabla ``d^k mod m``).

* H8. Con ``K = 3·λ_pred + k0_pred`` se calculan ``M_1..M_K``. Se asigna a cada ``k`` la clase
  de igualdad EXACTA de ``M_k`` (diccionario indexado por los bytes del array uint8).
  - Periodo y arranque observados: primera repetición ``M_j = M_i`` (i < j mínimos):
    ``k0_obs = i`` y ``p_obs = j - i``. Justificación: la fila 0 de ``M_k`` contiene
    ``RB⁺(d^k)`` para ``d = 1..m``, que determina ``v_k = (d^k mod m)_d``, y a su vez ``v_k``
    determina ``M_k``; como ``v_{k+1} = v_k ⊙ v_1`` es una iteración determinista, la primera
    repetición da el preperiodo y el periodo exactos (algoritmo rho).
  - Además se comprueba la estructura completa en la ventana: ``M_i = M_j`` (i < j ≤ K) ⇔
    ``i ≥ k0`` y ``p | (j - i)``, con los valores PREDICHOS. Es la lectura literal de "periodo
    mínimo y arranque mínimo" y no depende del argumento anterior.
* H9. Para los k impares preregistrados, ``informe_simetrias(M_k) == informe_simetrias(M_1)``
  (igualdad exacta del diccionario de floats, que son cocientes ``cuenta/N²``). Control
  negativo: los k ∈ {3, 5, 7} que NO cumplen la condición se informan sin valor de refutación.

Coste: O(K·b⁴·L) operaciones numpy; el mayor caso es b = 32 (K = 91, 1 048 576 celdas).
Salidas: ``datos/p3_barrido_h8_h9.csv`` (por base y k) y ``datos/p3_barrido_h8_h9_resumen.csv``.
Uso: ``.venv/bin/python -m scripts.p3_barrido_h8_h9``
"""

from __future__ import annotations

import csv
import platform
import time
from pathlib import Path

import numpy as np

from scripts.grafo import Grafo
from scripts.simetrias import TRANSFORMACIONES, informe_simetrias, rb_suma_exp_k_mod_vec

RAIZ = Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "datos" / "p3_barrido_h8_h9.csv"
SALIDA_RESUMEN = RAIZ / "datos" / "p3_barrido_h8_h9_resumen.csv"
H8 = "hipotesis:h8-periodo-carmichael"
H9 = "hipotesis:h9-k-impar-biyeccion"
K_IMPARES = (3, 5, 7)


def matriz_k(b: int, k: int) -> np.ndarray:
    """``M_k`` de b²×b² con n0 = 0 (uint8: los valores son < b ≤ 36)."""
    ns = np.arange(b**4, dtype=np.int64).reshape(b * b, b * b)
    return rb_suma_exp_k_mod_vec(ns, k, b).astype(np.uint8)


def clases(ms: list[np.ndarray]) -> list[int]:
    """Etiqueta de clase de igualdad exacta (la primera aparición define la etiqueta)."""
    vistos: dict[bytes, int] = {}
    return [vistos.setdefault(m.tobytes(), len(vistos)) for m in ms]


def periodo_observado(etiquetas: list[int]) -> tuple[int, int] | None:
    """(k0, p) por primera repetición (k empieza en 1); None si no hay repetición."""
    primera: dict[int, int] = {}
    for idx, e in enumerate(etiquetas, start=1):
        if e in primera:
            return primera[e], idx - primera[e]
        primera[e] = idx
    return None


def estructura_cumple(etiquetas: list[int], k0: int, p: int) -> tuple[bool, str]:
    """¿M_i = M_j ⇔ (i ≥ k0 y p | j-i) para todo 1 ≤ i < j ≤ K? Devuelve el primer fallo."""
    K = len(etiquetas)
    for i in range(1, K + 1):
        for j in range(i + 1, K + 1):
            igual = etiquetas[i - 1] == etiquetas[j - 1]
            predicho = i >= k0 and (j - i) % p == 0
            if igual != predicho:
                return False, f"M_{i} {'=' if igual else '≠'} M_{j}"
    return True, ""


def conteos(m: np.ndarray) -> dict[str, int]:
    return {n: int(np.count_nonzero(m == t(m))) for n, (t, _) in TRANSFORMACIONES.items()}


def main() -> None:
    t_inicio = time.perf_counter()
    g = Grafo.cargar()
    pred8: dict[str, dict[str, int]] = g.G.nodes[H8]["prediccion"]
    pred9: dict[str, list[int]] = g.G.nodes[H9]["prediccion"]
    bases: list[int] = list(g.G.nodes[H8]["bases_confirmacion"])
    assert bases == [b for b in range(3, 37) if b not in (8, 10, 12, 16)], bases
    assert sorted(int(b) for b in pred9) == bases

    filas: list[dict[str, object]] = []
    controles: list[bool] = []
    resumen: list[dict[str, object]] = []
    for b in bases:
        t0 = time.perf_counter()
        lam, k0 = pred8[str(b)]["periodo"], pred8[str(b)]["k0"]
        K = 3 * lam + k0
        ms = [matriz_k(b, k) for k in range(1, max(K, 7) + 1)]
        etiq = clases(ms[:K])
        obs = periodo_observado(etiq)
        k0_obs, p_obs = obs if obs else (-1, -1)
        estructura, fallo = estructura_cumple(etiq, k0, lam)
        h8_ok = obs == (k0, lam) and estructura

        inf1 = informe_simetrias(ms[0])
        c1 = conteos(ms[0])
        ks_pred = pred9[str(b)]
        h9_fallos: list[int] = []
        control: dict[int, bool] = {}
        for k in K_IMPARES:
            mk = ms[k - 1]
            igual = informe_simetrias(mk) == inf1
            if k in ks_pred and not igual:
                h9_fallos.append(k)
            if k not in ks_pred:
                control[k] = igual
                controles.append(igual)
            ck = conteos(mk)
            filas.append(
                {
                    "b": b,
                    "k": k,
                    "en_prediccion_h9": k in ks_pred,
                    "informe_igual_a_k1": igual,
                    "M_k_igual_a_M_1": bool(np.array_equal(mk, ms[0])),
                    **{f"coinc_{n}": ck[n] for n in ck},
                    **{f"coinc_{n}_k1": c1[n] for n in c1},
                }
            )
        resumen.append(
            {
                "b": b,
                "lambda_pred": lam,
                "k0_pred": k0,
                "K": K,
                "periodo_obs": p_obs,
                "k0_obs": k0_obs,
                "estructura_ventana_ok": estructura,
                "primer_fallo_estructura": fallo,
                "h8_cumple": h8_ok,
                "h9_k_pred": " ".join(map(str, ks_pred)),
                "h9_k_fallidos": " ".join(map(str, h9_fallos)),
                "h9_cumple": not h9_fallos,
                "control_k_no_pred_coincide": " ".join(
                    f"{k}:{'sí' if v else 'no'}" for k, v in control.items()
                ),
                "segundos": round(time.perf_counter() - t0, 3),
            }
        )
        r = resumen[-1]
        print(
            f"b={b:2d} λ={lam:2d} k0={k0} K={K:3d} | obs p={p_obs:2d} k0={k0_obs} "
            f"estructura={'ok' if estructura else fallo} H8={'OK' if h8_ok else 'FALLA'} | "
            f"H9 k={ks_pred} fallos={h9_fallos} control={control} ({r['segundos']} s)"
        )

    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    for ruta, datos in ((SALIDA, filas), (SALIDA_RESUMEN, resumen)):
        with ruta.open("w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(datos[0]))
            w.writeheader()
            w.writerows(datos)

    n8 = sum(bool(r["h8_cumple"]) for r in resumen)
    casos9 = sum(len(pred9[str(b)]) for b in bases)
    fallos9 = [(b, k) for b in bases for k in pred9[str(b)] if (b, k) in _fallidos(resumen)]
    n9_bases = sum(bool(r["h9_cumple"]) for r in resumen if r["h9_k_pred"])
    n9_tot = sum(1 for r in resumen if r["h9_k_pred"])
    print(f"\nH8: {n8}/{len(bases)} bases cumplen; fallan {len(bases) - n8}.")
    print(
        f"H9: {casos9 - len(fallos9)}/{casos9} pares (b, k) cumplen; fallan {fallos9}. "
        f"Bases con algún k predicho: {n9_bases}/{n9_tot} cumplen."
    )
    print(
        f"Control negativo H9: {sum(controles)}/{len(controles)} k no predichos "
        "coinciden igualmente (información, no refutación)."
    )
    print(f"Python {platform.python_version()}, numpy {np.__version__}")
    print(f"Tiempo total: {time.perf_counter() - t_inicio:.2f} s")
    print(f"Escrito {SALIDA.relative_to(RAIZ)} y {SALIDA_RESUMEN.relative_to(RAIZ)}")


def _fallidos(resumen: list[dict[str, object]]) -> set[tuple[int, int]]:
    out: set[tuple[int, int]] = set()
    for r in resumen:
        for k in str(r["h9_k_fallidos"]).split():
            out.add((int(str(r["b"])), int(k)))
    return out


if __name__ == "__main__":
    main()
