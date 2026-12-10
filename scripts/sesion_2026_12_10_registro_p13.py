"""Registra H13 verificada (2026-12-10). Idempotente.

Uso: .venv/bin/python -m scripts.sesion_2026_12_10_registro_p13
"""

from scripts.grafo import Grafo

SESION = "2026-12-10"
HID = "hipotesis:h13-duplicar-base"
FV = "fuente:verificacion-p13-2026-12-10"
FE = "fuente:experimento-p13"
DID = "dato:h13-confirmada-32-bases"


def main() -> None:
    g = Grafo.cargar()
    for fid, et, url in [
        (
            FV,
            "Informe y scripts de la verificación de H13",
            "informes/2026-12-10-verificacion-p13.md",
        ),
        (
            FE,
            "Experimento H13 (script y CSV)",
            "scripts/p13_duplicar_base.py; datos/p13_duplicar_base.csv",
        ),
    ]:
        if fid in g.G:
            g.actualizar(fid, etiqueta=et, url=url)
        else:
            g.nodo(fid, "fuente", et, url=url, fiabilidad="alto", sesion=SESION)
    attrs: dict[str, object] = {
        "valor": "32/32 bases; lista (c) = [4, 6, 14, 20, 30]",
        "estado": "VERIFICADO",
        "verificado": SESION,
        "commits": "prereg 903e867 (prereg/h13); exp e58bed4",
        "demostracion": "RB⁺ es biyección resto↔1..m ⇒ x_t ≡ 2^t (mod m); con m = 2^a·m′, "
        "preperiodo a y periodo ord_{m′}(2); (c) ⇔ m primo impar y ord_m(2) = m−1",
        "sesion": SESION,
    }
    if DID in g.G:
        g.actualizar(DID, **attrs)
    else:
        g.nodo(
            DID, "dato", "H13 confirmada y demostrada: duplicar y reducir en base b", False, **attrs
        )
    for f in (FV, FE):
        g.arista(DID, f, "cita")
    g.arista(DID, HID, "apoya")
    g.actualizar(HID, estado="confirmada", nota="confirmada y demostrada (ver dato)", sesion=SESION)
    print("Problemas:", g.guardar() or "ninguno")
    print("Resumen:", g.resumen())


if __name__ == "__main__":
    main()
