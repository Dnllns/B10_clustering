"""H20 · C2′: los p−1 valores de la DFT del cuadrado védico son distintos si p ≥ 7.

Prueba en primos nuevos del teorema C2′. El matemático lo demostró
(scripts/p11_demostraciones_c1_c2.py) y el verificador lo comprobó solo en los primos de H17
(informes/2026-12-11-verificacion-h17-c1-c2.md). H17-C2 («p ≥ 5») quedó refutada en p = 5, así que
H20 es la hipótesis nueva y corregida (CLAUDE.md, regla 1). La prueba sirve para detectar un posible
error en la demostración con datos no usados.

Notación: p primo, ζ = e^{−2πi/p}, π = ζ − 1, 𝔮 = (π) y v_𝔮(p) = p − 1.
  F(t) = Σ_{i,j∈Z_p} (ij mod p)·ζ^{i+tj}, con t ∈ {1..p−1} como representante entero.
  En la base entera 1, π, …, π^{p−2} de Z[ζ]: 2F(t) − p = Σ_k b_k(t)·π^k, con b_k ∈ Z
  (cambio binomial exacto), y v_𝔮(Σ b_k π^k) = min_k (k + (p−1)·v_p(b_k)).
  Como 𝔮 es el único primo sobre p, con grado residual 1, v_p(N_{Q(ζ)/Q}(x)) = v_𝔮(x).

DOMINIO DE PRUEBA: p ∈ {53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113}, primos que
  el proyecto no ha calculado nunca (7 con p ≡ 1 y 8 con p ≡ 3 mod 4), y todo t ∈ {1..p−1}.
DOMINIO DE VALIDEZ (teórico): p primo ≥ 7. Quedan fuera p = 5 (contraejemplo) y p = 3 (6^{−1} no
  existe mod 3).

PREDICCIONES (lectura literal; vía (a): coeficientes en la base π; vía (b): normas por
determinantes en FLINT):
  P1 (C2′): b_0 ≡ b_1 ≡ 0 (mod p²), b_2 ≡ −p·t·6^{−1} (mod p²) y b_k ≡ 0 (mod p) para
      3 ≤ k ≤ p−2.
      (b): v_p(N(6·(2F(t) − p) + p·t·π²)) ≥ p + 2.
  P2: v_𝔮(2F(t) − p) = p + 1.
      (b): v_p(N(2F(t) − p)) = p + 1.
  P3: v_𝔮(F(t) − F(t′)) = p + 1 en los (p−1)(p−2)/2 pares.
      (b), para los pares (1, s): v_p(N(F(1) − F(s))) = p + 1.
  P4: hay p − 1 valores F(t) distintos (igualdad exacta de vectores en Z[ζ]).
  P5: para todo t, el polinomio mínimo P_t tiene grado (p−1)/2, y P_t = P_{t′} ⇔ t′/t es un
      cuadrado mod p. P_t es el radical de χ_t, el polinomio característico, y se comprueba que
      χ_t = P_t².
  P6 (refinamiento del verificador): además de P1, b_3 ≡ +p·t·6^{−1} (mod p²). Equivale a
      2F(t) − p ≡ −(p/6)·t·(π² − π³) (mod 𝔮^{p+3}).
      (b): v_p(N(6·(2F(t) − p) + p·t·(π² − π³))) ≥ p + 3.
  Coherencia: P6 ⟹ P1 ⟹ P2, P3; P3 ⟹ P4 ⟹ P5 (con σ_a F(t) = F(a²t)). Son compatibles con la
  reflexión y con Galois, y no dependen de p mod 4. En p = 7..47 se cumplen todas (verificador).
  Refutación:
    - C2′ (H20) queda refutada si algún (p, t) viola P1 por cualquiera de las dos vías, o si falla
      P3 o P4.
    - Un fallo de P6 refuta solo el refinamiento.
    - Un fallo de P2 o P5 con P1 cierta, un fallo de un control o una discrepancia entre las vías
      es una inconsistencia lógica (P1 implica todo lo demás). H20 quedaría DUDOSA hasta aclararla.
CONTROLES (no son predicciones):
  - Σ_{x<p} x^{p+1} ≡ p·12^{−1} (mod p²): ya tiene prueba elemental; sustituye la cita de Kummer.
  - L2 y reflexión: σ_a F(1) = F(a²) para todo a, y F(t) + F(−t) = p para todo t.
  - Control negativo: si en P1 se pone t+1 en lugar de t, la congruencia de b_2 debe fallar
    para todo t.
  - Con datos ya usados (antes del preregistro): p = 7, 13 y 47 cumplen todo; en p = 5 falla P1.

Uso: --preregistrar (solo escribe la predicción en el grafo) | --ejecutar (tras el commit prereg).
Sin aleatoriedad. Salida: datos/p11_h20_c2prima.csv
"""

from __future__ import annotations

import argparse
import csv
import time
from pathlib import Path

from scripts.p11_demostraciones_c1_c2 import base_pi, coef_f, galois, reducir, val_p, val_q

SESION = "2026-12-11"
HID = "hipotesis:h20-c2prima-valores-dft-distintos"
H17 = "hipotesis:h17-cuadrado-vedico-rango-valores"
PRIMOS = [53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113]
RAIZ = Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "datos" / "p11_h20_c2prima.csv"


def legendre(a: int, p: int) -> int:
    return 1 if pow(a % p, (p - 1) // 2, p) == 1 else -1


def vector_y_b(p: int, t: int) -> tuple[list[int], list[int]]:
    """(F(t) reducido en la base ζ^k con k ≤ p−2, coeficientes b_k de 2F(t) − p en la base π)."""
    r = reducir(coef_f(p, t), p)
    w = [2 * c for c in r]
    w[0] -= p
    return r, base_pi(w, p)


def matriz_mult_rapida(x: list[int], p: int):
    """Matriz de la multiplicación por x en la base 1..ζ^{p−2}. Coste O(p²): la columna k es
    x·ζ^k, un desplazamiento cíclico de x seguido de la reducción por Φ_p(ζ) = 0."""
    import flint

    v = list(x) + [0]
    filas = [[0] * (p - 1) for _ in range(p - 1)]
    for k in range(p - 1):
        w = v[-k:] + v[:-k] if k else v
        c = w[p - 1]
        for r in range(p - 1):
            filas[r][k] = w[r] - c
    return flint.fmpz_mat(filas)


def v_norma(x: list[int], p: int) -> int:
    """v_p(N_{Q(ζ)/Q}(x)) = v_𝔮(x), con x en la base ζ^k (k ≤ p−2)."""
    return val_p(int(matriz_mult_rapida(x, p).det()), p)


def kummer(p: int) -> bool:
    q = p * p
    return sum(pow(x, p + 1, q) for x in range(1, p)) % q == (p * pow(12, -1, p)) % q


def p1(p: int, t: int, b: list[int], desplaz: int = 0) -> bool:
    q, inv6 = p * p, pow(6, -1, p)
    return (
        b[0] % q == 0
        and b[1] % q == 0
        and (b[2] + p * (t + desplaz) * inv6) % q == 0
        and all(b[k] % p == 0 for k in range(3, p - 1))
    )


def p6(p: int, t: int, b: list[int]) -> bool:
    return p1(p, t, b) and (b[3] - p * t * pow(6, -1, p)) % (p * p) == 0


def comprobar(p: int) -> dict[str, object]:
    t0 = time.perf_counter()
    ts = list(range(1, p))
    R, B = {}, {}
    for t in ts:
        R[t], B[t] = vector_y_b(p, t)
    pi2 = [1, -2, 1] + [0] * (p - 4)  # π² = ζ² − 2ζ + 1 en la base ζ^k
    pi2_3 = [2, -5, 4, -1] + [0] * (p - 5)  # π² − π³
    fa = {k: 0 for k in ("P1a", "P1b", "P2a", "P2b", "P6a", "P6b")}
    for t in ts:
        dos_f = [2 * c for c in R[t]]
        dos_f[0] -= p
        fa["P1a"] += not p1(p, t, B[t])
        fa["P6a"] += not p6(p, t, B[t])
        fa["P2a"] += val_q(B[t], p) != p + 1
        fa["P2b"] += v_norma(dos_f, p) != p + 1
        x1 = [6 * c + p * t * e for c, e in zip(dos_f, pi2, strict=True)]
        fa["P1b"] += v_norma(x1, p) < p + 2
        x6 = [6 * c + p * t * e for c, e in zip(dos_f, pi2_3, strict=True)]
        fa["P6b"] += v_norma(x6, p) < p + 3
    f_p3a = sum(
        1
        for i, t in enumerate(ts)
        for u in ts[i + 1 :]
        if val_q([x - y for x, y in zip(B[t], B[u], strict=True)], p) != p + 1
    )
    f_p3b = sum(
        1 for s in ts[1:] if v_norma([x - y for x, y in zip(R[1], R[s], strict=True)], p) != p + 1
    )
    distintos = len({tuple(v) for v in R.values()})
    clases: dict[str, set[int]] = {}
    grado_ok = True
    for t in ts:
        chi = matriz_mult_rapida(R[t], p).charpoly()
        P = chi // chi.gcd(chi.derivative())
        grado_ok &= P.degree() == (p - 1) // 2 and P * P == chi
        clases.setdefault(str(P), set()).add(t)
    qr = {t for t in ts if legendre(t, p) == 1}
    p5 = grado_ok and sorted(map(sorted, clases.values())) == sorted(
        [sorted(qr), sorted(set(ts) - qr)]
    )
    l2 = all(reducir(galois(coef_f(p, 1), a, p), p) == R[a * a % p] for a in ts)
    refl = all(
        [x + y for x, y in zip(R[t], R[p - t], strict=True)] == [p] + [0] * (p - 2) for t in ts
    )
    return {
        "p": p,
        "p_mod_4": p % 4,
        **{f"{k}_fallos": v for k, v in fa.items()},
        "P3a_fallos": f_p3a,
        "P3b_fallos": f_p3b,
        "P4_distintos": distintos,
        "P5": p5,
        "ctrl_kummer": kummer(p),
        "ctrl_L2": l2,
        "ctrl_reflexion": refl,
        "ctrl_negativo_aciertos": sum(1 for t in ts if p1(p, t, B[t], desplaz=1)),
        "segundos": round(time.perf_counter() - t0, 1),
    }


def veredicto(f: dict[str, object]) -> str:
    p = int(f["p"])  # type: ignore[arg-type]
    c2 = f["P1a_fallos"] == f["P1b_fallos"] == f["P3a_fallos"] == f["P3b_fallos"] == 0
    c2 = c2 and f["P4_distintos"] == p - 1
    if not c2:
        return "REFUTA_C2prima"
    resto = f["P2a_fallos"] == f["P2b_fallos"] == 0 and f["P5"] is True
    ctrl = f["ctrl_kummer"] is True and f["ctrl_L2"] is True and f["ctrl_reflexion"] is True
    ctrl = ctrl and f["ctrl_negativo_aciertos"] == 0
    if not (resto and ctrl):
        return "INCONSISTENCIA"
    if f["P6a_fallos"] != 0 or f["P6b_fallos"] != 0:
        return "REFUTA_SOLO_P6"
    return "CUMPLE"


def preregistrar() -> None:
    from scripts.grafo import Grafo

    g = Grafo.cargar()
    if HID in g.G:
        raise SystemExit(f"{HID} ya existe: un preregistro no se sobrescribe")
    g.nodo(
        HID,
        "hipotesis",
        "H20. C2′: si p ≥ 7, los p−1 valores F(t) de la DFT del cuadrado védico son distintos "
        "(2F(t) − p ≡ −(p/6)·t·π² mod 𝔮^{p+2}; refinamiento con π² − π³)",
        False,
        origen="teorema del matemático, verificado en p ≤ 47 (Stickelberger + prueba elemental "
        "de L5); corrige H17-C2, refutada en p = 5; scripts/p11_h20_c2prima.py",
        estado="preregistrada",
        prediccion={
            "P1": "b0≡b1≡0, b2≡−pt/6 (mod p²), bk≡0 (mod p) k≥3; y v_p(N(6(2F−p)+ptπ²)) ≥ p+2",
            "P2": "v_𝔮(2F(t) − p) = p+1 (base π y norma)",
            "P3": "v_𝔮(F(t) − F(t′)) = p+1 en todos los pares; v_p(N(F(1)−F(s))) = p+1",
            "P4": "p−1 valores distintos",
            "P5": "grado (p−1)/2; P_t = P_t′ ⇔ (t′/t | p) = 1",
            "P6": "b3 ≡ +pt/6 (mod p²); v_p(N(6(2F−p)+pt(π²−π³))) ≥ p+3",
        },
        criterio_refutacion="C2′ refutada si algún (p, t) viola P1 (cualquier vía), P3 o P4; un "
        "fallo de P6 refuta solo el refinamiento; un fallo de P2/P5 con P1 cierta, de un control o "
        "entre vías = inconsistencia (DUDOSA hasta aclararla)",
        dominio="prueba: p ∈ {53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, "
        "113}, todo t; validez teórica: p primo ≥ 7",
        sesion=SESION,
    )
    g.arista(HID, H17, "deriva_de")
    g.arista(HID, "concepto:aritmetica-modular-grupos-ciclicos", "depende_de")
    print("Problemas:", g.guardar() or "ninguno")


def ejecutar() -> None:
    filas = []
    for p in PRIMOS:
        f = comprobar(p)
        f["veredicto"] = veredicto(f)
        filas.append(f)
        print(f, flush=True)
    with SALIDA.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)
    cuenta: dict[str, int] = {}
    for f in filas:
        cuenta[str(f["veredicto"])] = cuenta.get(str(f["veredicto"]), 0) + 1
    print("Veredictos:", cuenta)
    if cuenta.get("REFUTA_C2prima"):
        print("Resultado: REFUTADA")
    elif cuenta.get("INCONSISTENCIA"):
        print("Resultado: DUDOSA (inconsistencia)")
    elif cuenta.get("REFUTA_SOLO_P6"):
        print("Resultado: CONFIRMADA (C2′); refinamiento P6 refutado")
    else:
        print(f"Resultado: CONFIRMADA ({len(filas)}/{len(filas)}, incluido P6)")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    gr = ap.add_mutually_exclusive_group(required=True)
    gr.add_argument("--preregistrar", action="store_true")
    gr.add_argument("--ejecutar", action="store_true")
    preregistrar() if ap.parse_args().preregistrar else ejecutar()
