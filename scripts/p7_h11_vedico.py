"""P7 · H11 CONFIRMATORIO: cuadrado y cubo védicos dentro del motor (producto de cifras + RB⁺).

Preregistro: etiqueta git ``prereg/h11-h12`` (``sesion_2026_12_10_preregistro_h11_h12``).

Formulación
-----------
``m = b-1``, ``P(n)`` = producto de las cifras de ``n`` SIN ceros a la izquierda
(``P(0) = 0``, ``P(0c) = P(c) = c``) y ``R = RB⁺``.

* Matriz (del motor): ``M = matriz(P, R, n0=0, w=b, h=b)``, ``M[i][j] = R(P(i·b + j))``.
* Cubo (del motor): ``T = tensor(P, R, b, 3)``, ``T[a][c][e] = R(P(a·b² + c·b + e))``.
* Predicciones (texto preregistrado, comprobado celda a celda, sin muestreo, b = 3..16):
  a) ``M[i][j] = R(i·j)`` si ``i ≥ 1``; ``M[0][j] = R(j)``.
  b) ``T = R(a·c·e)`` si ``a ≥ 1``; ``R(c·e)`` si ``a = 0, c ≥ 1``; ``R(e)`` si ``a = c = 0``.
  c) (solo b = 10) c1 fila 9 del bloque 1..9 = 9; c2 filas 3 y 6 del bloque ⊂ {3,6,9};
     c3 ``M[9-i][j] = M[i][9-j]`` (i, j ∈ 1..8); c4 ``M = Mᵀ`` en TODO el b×b.
  d) d1 ``M[m-i][j] = M[i][m-j]`` (i, j ∈ 1..m-1); d2 "la fila m es constante = m".

Interpretación literal (documentada ANTES de mirar los resultados):
* c4 dice "en todo el b×b": se comprueba en las b² celdas, fila y columna 0 incluidas.
* d2 no restringe las columnas: se comprueba la fila m entera (j = 0..m). Como información
  (no como prueba de la predicción) se dan también c4 en el bloque 1..m y d2 con j = 1..m.

Las predicciones se construyen con difusión numpy a partir de las fórmulas (vía
independiente del motor). Coste: O(b³) por base; trivial.
Salidas: ``datos/p7_h11.csv`` y figuras ``informes/figuras/p7_h11_*.png``.
Uso: ``.venv/bin/python -m scripts.p7_h11_vedico``
"""

from __future__ import annotations

import csv
import time
from functools import partial
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.colors import BoundaryNorm, ListedColormap  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402

from scripts.simetrias import matriz, producto, rb_suma, rb_suma_vec, tensor  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "datos" / "p7_h11.csv"
FIG = RAIZ / "informes" / "figuras"
BASES = range(3, 17)
Fila = dict[str, object]


def motor(b: int) -> tuple[np.ndarray, np.ndarray]:
    f, rb = partial(producto, b=b), partial(rb_suma, b=b)
    return matriz(f, rb, 0, b, b), tensor(f, rb, b, 3)


def prediccion_a(b: int) -> np.ndarray:
    i = np.arange(b)[:, None]
    j = np.arange(b)[None, :]
    return np.where(i >= 1, rb_suma_vec(i * j, b), rb_suma_vec(np.broadcast_to(j, (b, b)), b))


def prediccion_b(b: int) -> np.ndarray:
    a = np.arange(b)[:, None, None]
    c = np.arange(b)[None, :, None]
    e = np.arange(b)[None, None, :]
    forma = (b, b, b)
    ace = np.broadcast_to(a * c * e, forma)
    ce = np.broadcast_to(c * e, forma)
    e3 = np.broadcast_to(e, forma)
    return np.where(
        a >= 1, rb_suma_vec(ace, b), np.where(c >= 1, rb_suma_vec(ce, b), rb_suma_vec(e3, b))
    )


def fila(b: int, apartado: str, ok: np.ndarray, indices: np.ndarray, literal: bool = True) -> Fila:
    """``ok`` booleano (celdas comprobadas); ``indices`` da las coordenadas de cada celda."""
    malas = np.argwhere(~ok)
    ejemplo = ""
    if malas.size:
        ejemplo = str(tuple(int(x) for x in indices[tuple(malas[0])]))
    return {
        "b": b,
        "apartado": apartado,
        "prueba_de_la_prediccion": literal,
        "celdas": int(ok.size),
        "discrepancias": int(malas.shape[0]),
        "primer_contraejemplo": ejemplo,
    }


def comprobar(b: int) -> tuple[list[Fila], dict[str, str]]:
    m = b - 1
    M, T = motor(b)
    filas: list[Fila] = []
    idx2 = np.moveaxis(np.indices((b, b)), 0, -1)  # idx2[i, j] = (i, j)
    idx3 = np.moveaxis(np.indices((b, b, b)), 0, -1)
    pa, pb = prediccion_a(b), prediccion_b(b)
    filas.append(fila(b, "a_matriz", M == pa, idx2))
    filas.append(fila(b, "b_cubo", T == pb, idx3))
    detalle: dict[str, str] = {}
    for nombre, M_, P_ in (("a", M, pa), ("b", T, pb)):
        malas = np.argwhere(M_ != P_)
        if malas.size:
            x = tuple(int(v) for v in malas[0])
            detalle[nombre] = f"celda {x}: motor {int(M_[x])}, predicho {int(P_[x])}"
    # d1: M[m-i][j] = M[i][m-j] para i, j ∈ 1..m-1
    blq = slice(1, m)
    izq = M[::-1, :][1:-1, :][:, blq]  # M[m-i][j], i, j ∈ 1..m-1
    der = M[:, ::-1][blq, :][:, 1:-1]  # M[i][m-j]
    sub = idx2[blq, blq]
    filas.append(fila(b, "d1_reflexion", izq == der, sub))
    # d2 (literal): fila m entera constante = m; informativo: solo j = 1..m
    filas.append(fila(b, "d2_fila_m_constante", M[m, :] == m, idx2[m, :]))
    filas.append(fila(b, "d2_info_fila_m_j1..m", M[m, 1:] == m, idx2[m, 1:], literal=False))
    if b == 10:
        bq = slice(1, 10)
        filas.append(fila(b, "c1_fila9_bloque", M[9, bq] == 9, idx2[9, bq]))
        f36 = np.isin(M[[3, 6], bq], [3, 6, 9])
        filas.append(fila(b, "c2_filas3y6_bloque", f36, idx2[[3, 6], bq]))
        c3_izq = M[::-1, :][1:9, 1:9]  # M[9-i][j]
        c3_der = M[:, ::-1][1:9, 1:9]  # M[i][9-j]
        filas.append(fila(b, "c3_reflexion", c3_izq == c3_der, idx2[1:9, 1:9]))
        filas.append(fila(b, "c4_simetrica_todo_bxb", M == M.T, idx2))
        filas.append(fila(b, "c4_info_bloque_1..9", M[bq, bq] == M.T[bq, bq], idx2[bq, bq], False))
    return filas, detalle


# ---------------------------------------------------------------------------
# Figuras
# ---------------------------------------------------------------------------


def paleta(b: int) -> tuple[ListedColormap, BoundaryNorm]:
    """Paleta categórica (las clases mod m no tienen orden): 0 casi negro, 1..m sin grises.

    Se quitan los grises de tab10/tab20 para que ningún valor 1..m se confunda con el 0.
    """
    nombre = "tab10" if b <= 10 else "tab20"
    base = plt.get_cmap(nombre)
    grises = {7} if nombre == "tab10" else {14, 15}
    utiles = [base(i) for i in range(base.N) if i not in grises]
    colores = [(0.15, 0.15, 0.15, 1.0)] + [utiles[i % len(utiles)] for i in range(b - 1)]
    return ListedColormap(colores), BoundaryNorm(np.arange(-0.5, b), b)


def figura_cuadrado(M: np.ndarray, ruta: Path) -> None:
    b = M.shape[0]
    cmap, norm = paleta(b)
    fig, ax = plt.subplots(figsize=(6.4, 5.6), dpi=150)
    im = ax.imshow(M, cmap=cmap, norm=norm)
    for (i, j), v in np.ndenumerate(M):
        color = "white" if v == 0 else "black"
        ax.text(j, i, str(v), ha="center", va="center", fontsize=10, color=color)
    # Costura: fila 0 (n = j, identidad) y columna 0 (cifra 0 final → producto 0).
    ax.add_patch(Rectangle((-0.5, -0.5), b, 1, fill=False, ec="red", lw=2.2))
    ax.add_patch(Rectangle((-0.5, -0.5), 1, b, fill=False, ec="red", lw=2.2, ls="--"))
    ax.set_xticks(range(b))
    ax.set_yticks(range(b))
    ax.set_xlabel("j = cifra de las unidades")
    ax.set_ylabel("i = cifra de las decenas")
    ax.set_title(
        "Cuadrado védico en el motor: M[i][j] = RB⁺(producto de cifras de 10·i + j)\n"
        "costuras (rojo): fila 0 = identidad (n = j, sin cero a la izquierda); columna 0 = 0",
        fontsize=9,
    )
    fig.colorbar(im, ax=ax, ticks=range(b), label="valor RB⁺ (0 = producto nulo)")
    fig.tight_layout()
    fig.savefig(ruta)
    plt.close(fig)


def figura_cubo(T: np.ndarray, ruta: Path, titulo: str, etiqueta: str) -> None:
    """Scatter 3D (izquierda) y cortes por el eje de la cifra más significativa (derecha)."""
    b = T.shape[0]
    cmap, norm = paleta(b)
    fig = plt.figure(figsize=(14, 6.2), dpi=130)
    ax = fig.add_subplot(1, 2, 1, projection="3d")
    a, c, e = np.indices(T.shape)
    sc = ax.scatter(
        e.ravel(),
        c.ravel(),
        a.ravel(),  # pyright: ignore[reportArgumentType]  (el stub tipa zs como escalar)
        c=T.ravel(),
        cmap=cmap,
        norm=norm,
        s=28,
        depthshade=False,
    )
    ax.set_xlabel("e (unidades)")
    ax.set_ylabel("c (decenas)")
    ax.set_zlabel("a (centenas)")
    ax.set_title("Vista 3D", fontsize=10)
    fig.colorbar(sc, ax=ax, ticks=range(b), shrink=0.6, label=etiqueta)
    filas_c = 2
    cols = int(np.ceil(b / filas_c))
    gs = fig.add_gridspec(filas_c, cols, left=0.52, right=0.98, top=0.88, bottom=0.08)
    for k in range(b):
        axk = fig.add_subplot(gs[k // cols, k % cols])
        axk.imshow(T[k], cmap=cmap, norm=norm)
        axk.set_title(f"a = {k}", fontsize=8)
        axk.set_xticks([])
        axk.set_yticks([])
        if k % cols == 0:
            axk.set_ylabel("c", fontsize=8)
        if k // cols == filas_c - 1:
            axk.set_xlabel("e", fontsize=8)
    fig.suptitle(titulo, fontsize=11)
    fig.savefig(ruta)
    plt.close(fig)


def _toro(ax, M: np.ndarray, titulo: str, b: int, R: float = 2.0, r: float = 1.0) -> None:
    """Superficie de un toro con una cara por celda: fila i → ángulo mayor, columna j → menor."""
    h, w = M.shape
    cmap, norm = paleta(b)
    u = np.linspace(0, 2 * np.pi, h + 1)  # ángulo alrededor del eje (filas)
    v = np.linspace(0, 2 * np.pi, w + 1)  # ángulo del tubo (columnas)
    U, V = np.meshgrid(u, v, indexing="ij")
    X = (R + r * np.cos(V)) * np.cos(U)
    Y = (R + r * np.cos(V)) * np.sin(U)
    Z = r * np.sin(V)
    caras = cmap(norm(M))
    ax.plot_surface(
        X, Y, Z, facecolors=caras, rstride=1, cstride=1, shade=False, lw=0.4, edgecolor="white"
    )
    ax.set_box_aspect((1, 1, 0.55))
    ax.view_init(elev=42, azim=-60)
    ax.set_axis_off()
    ax.set_title(titulo, fontsize=10)


def figura_toro(M: np.ndarray, ruta: Path) -> None:
    b = M.shape[0]
    fig = plt.figure(figsize=(12, 5.6), dpi=140)
    ax1 = fig.add_subplot(1, 2, 1, projection="3d")
    _toro(ax1, M, f"Matriz completa {b}×{b}: (i, j) ↦ ángulos (2πi/{b}, 2πj/{b})", b)
    ax2 = fig.add_subplot(1, 2, 2, projection="3d")
    _toro(ax2, M[1:, 1:], f"Bloque i, j ∈ 1..{b - 1}: toro Z_{b - 1}×Z_{b - 1} sin costuras", b)
    cmap, norm = paleta(b)
    sm = plt.cm.ScalarMappable(cmap=cmap, norm=norm)
    fig.colorbar(sm, ax=[ax1, ax2], ticks=range(b), shrink=0.7, label="valor RB⁺")
    fig.suptitle(
        "Cuadrado védico (producto de cifras + RB⁺, b = 10) sobre un toro: "
        "fila i → vuelta grande, columna j → vuelta del tubo",
        fontsize=11,
    )
    fig.subplots_adjust(left=0.0, right=0.86, top=0.9, bottom=0.0, wspace=0.0)
    fig.savefig(ruta)
    plt.close(fig)


def main() -> None:
    t0 = time.perf_counter()
    filas: list[Fila] = []
    for b in BASES:
        fb, detalle = comprobar(b)
        filas.extend(fb)
        malas = {str(f["apartado"]): f["discrepancias"] for f in fb if f["discrepancias"]}
        print(f"b={b:2d} discrepancias={malas or 'ninguna'} {detalle or ''}")
    t_calc = time.perf_counter() - t0

    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    with SALIDA.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)

    print("\nResumen por apartado (solo pruebas de la predicción, lectura literal):")
    apartados = sorted({str(f["apartado"]) for f in filas})
    for ap in apartados:
        fs = [f for f in filas if f["apartado"] == ap]
        celdas = sum(int(str(f["celdas"])) for f in fs)
        disc = sum(int(str(f["discrepancias"])) for f in fs)
        bases_malas = [f["b"] for f in fs if f["discrepancias"]]
        tipo = "PRUEBA" if fs[0]["prueba_de_la_prediccion"] else "info  "
        ejemplo = next((f["primer_contraejemplo"] for f in fs if f["discrepancias"]), "")
        print(
            f"  [{tipo}] {ap:26s} celdas={celdas:6d} discrepancias={disc:4d} "
            f"bases con fallo={bases_malas} primer contraejemplo={ejemplo}"
        )

    FIG.mkdir(parents=True, exist_ok=True)
    M10, T10 = motor(10)
    figura_cuadrado(M10, FIG / "p7_h11_cuadrado_vedico_b10.png")
    figura_cubo(
        T10,
        FIG / "p7_h11_cubo_vedico_b10.png",
        "Cubo védico en el motor (b = 10): T[a][c][e] = RB⁺(producto de cifras de 100a+10c+e)",
        "valor RB⁺",
    )
    figura_toro(M10, FIG / "p7_h11_toro_b10.png")
    print(
        f"\nTiempo de cálculo: {t_calc:.3f} s; total con figuras: {time.perf_counter() - t0:.2f} s"
    )
    print(f"Escrito {SALIDA.relative_to(RAIZ)} y 3 figuras en {FIG.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
