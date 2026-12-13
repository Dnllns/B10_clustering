"""P20 (exploración): una ecuación para todas las dimensiones a la vez.

Intuición: si se mira desde arriba, la dimensión solo es un exponente. Para m = p primo y a ∈ U_p^d,
con t = a₁⋯a_d y η = e^{−2πi/p}:

    F_d(a) = Σ_{i ∈ (Z/p)^d} (i₁⋯i_d mod p)·η^{a·i}
           = Σ_χ f̂(χ)·χ̄(t)·g(χ)^d,

donde χ recorre los caracteres de U_p, g(χ) = Σ_{x∈U_p} χ(x)·η^x es la suma de Gauss y
f̂(χ) = (1/(p−1))·Σ_{w=1}^{p−1} w·χ̄(w), que es (p/(p−1))·B_{1,χ̄} si χ ≠ χ₀ y p/2 si χ = χ₀.

Prueba (tres líneas): los términos con Πi ≡ 0 valen 0; en U_p^d se desarrolla w ↦ (w mod p) en
caracteres de Mellin, y la suma se factoriza eje a eje, Σ_{x∈U} χ(x)η^{a_k x} = χ̄(a_k)·g(χ).

Consecuencias que se comprueban aquí (exploración con p ≤ 23, d ≤ 4; los módulos están dentro
de m ≤ 60 y no tocan los reservados para P20, 61..200, ni los de H25):
  E1. la fórmula, frente a la FFT d-dimensional;
  E2. reflexión: F_d[t] + F_d[−t] = p·(−1)^d, porque B_{1,χ} = 0 si χ es par;
  E3. modo cuadrático (p ≡ 3 mod 4, p > 3):
      Σ_t (t/p)·F_d[t] = −p·h(−p)·g(χ_2)^d, con g(χ_2) = −i√p (giro de −90° por dimensión,
      periodo 4 en d). Aparece el número de clases h(−p) de Q(√−p).
Sin azar: SEMILLA no interviene.
"""

from __future__ import annotations

import csv
from pathlib import Path

import numpy as np

SEMILLA = 20261213
PRIMOS = (5, 7, 11, 13, 19, 23)
DMAX = {5: 4, 7: 4, 11: 4, 13: 4, 19: 3, 23: 3}
H_CLASES = {7: 1, 11: 1, 19: 1, 23: 3}  # h(−p), valores clásicos (se recalculan en E3)
SALIDA = Path("datos/p20_ecuacion_general.csv")


def raiz_primitiva(p: int) -> int:
    fac = [q for q in range(2, p) if (p - 1) % q == 0 and all(q % r for r in range(2, q))]
    return next(g for g in range(2, p) if all(pow(g, (p - 1) // q, p) != 1 for q in fac))


def tabla_caracteres(p: int) -> np.ndarray:
    """X[j, w] = χ_j(w) para w = 0..p−1 (χ_j(0) = 0), con χ_j(r^k) = e^{2πi jk/(p−1)}."""
    r = raiz_primitiva(p)
    log = {pow(r, k, p): k for k in range(p - 1)}
    X = np.zeros((p - 1, p), dtype=complex)
    for j in range(p - 1):
        for w in range(1, p):
            X[j, w] = np.exp(2j * np.pi * j * log[w] / (p - 1))
    return X


def f_por_fft(p: int, d: int) -> np.ndarray:
    idx = np.arange(p)
    prod = np.zeros([p] * d, dtype=np.int64)
    malla = np.meshgrid(*([idx] * d), indexing="ij")
    prod = np.ones_like(malla[0])
    for m_ in malla:
        prod = (prod * m_) % p
    return np.fft.fftn(prod.astype(float))  # Σ X[i]·e^{−2πi a·i/p}


def f_por_formula(p: int, d: int, t: int) -> complex:
    X = tabla_caracteres(p)
    w = np.arange(p)
    eta = np.exp(-2j * np.pi * w / p)
    g = X @ eta  # g(χ) = Σ χ(x) η^x
    fhat = (X.conj() @ w) / (p - 1)  # (1/(p−1)) Σ w χ̄(w)
    return complex(np.sum(fhat * X[:, t].conj() * g**d))


def legendre(t: int, p: int) -> int:
    v = pow(t, (p - 1) // 2, p)
    return -1 if v == p - 1 else v


def h_dirichlet(p: int) -> int:
    """h(−p) = −(1/p)·Σ x·(x/p), p ≡ 3 (mod 4), p > 3 (fórmula de Dirichlet)."""
    return -sum(x * legendre(x, p) for x in range(1, p)) // p


def explorar() -> list[dict[str, object]]:
    filas: list[dict[str, object]] = []
    for p in PRIMOS:
        for d in range(1, DMAX[p] + 1):
            F = f_por_fft(p, d)
            err = 0.0
            refl = 0.0
            valores: dict[int, complex] = {}
            for t in range(1, p):
                a = (t,) + (1,) * (d - 1)
                fv = complex(F[a])
                err = max(err, abs(fv - f_por_formula(p, d, t)) / max(1.0, abs(fv)))
                valores[t] = fv
            for t in range(1, p):
                refl = max(refl, abs(valores[t] + valores[p - t] - p * (-1) ** d))
            fila: dict[str, object] = {
                "p": p,
                "d": d,
                "err_rel_formula": err,
                "err_reflexion": refl,
                "valores_distintos": len(
                    {(round(v.real, 6), round(v.imag, 6)) for v in valores.values()}
                ),
                "clases_unidad": p - 1,
            }
            if p % 4 == 3 and p > 3:
                proy = sum(legendre(t, p) * valores[t] for t in range(1, p))
                pred = -p * h_dirichlet(p) * (-1j * np.sqrt(p)) ** d
                fila["h(-p)"] = h_dirichlet(p)
                fila["err_modo_cuadratico"] = abs(proy - pred) / abs(pred)
            filas.append(fila)
    return filas


def main() -> None:
    filas = explorar()
    campos = sorted(
        {k for f in filas for k in f},
        key=lambda k: list(filas[-1]).index(k) if k in filas[-1] else 99,
    )
    SALIDA.parent.mkdir(exist_ok=True)
    with open(SALIDA, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=campos)
        w.writeheader()
        w.writerows(filas)
    for f in filas:
        print(f)
    assert all(h_dirichlet(p) == h for p, h in H_CLASES.items())


if __name__ == "__main__":
    main()
