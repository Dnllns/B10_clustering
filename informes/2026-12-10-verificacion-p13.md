# Verificación de H13: duplicar y reducir en base b

- **Fecha:** 2026-12-10.
- **Agente:** `verificador`.
- **Commits:** preregistro 903e867 (`prereg/h13`, que incluye el script) y experimento e58bed4.
- **Scripts:** `verificacion/2026-12-10-p13/`.

## Resultado
- **Procedimiento: VERIFICADO.**
  - La etiqueta es anterior al experimento.
  - El script es idéntico en el commit del preregistro y en HEAD.
  - La predicción y el criterio de refutación no han cambiado.
  - Las bases 10 y 12 quedan excluidas de la confirmación.
- **32/32 bases: VERIFICADO.** Coinciden el preperiodo, el periodo, los visitados y los excluidos, con implementación propia (divmod) y con PARI `znorder`.
- **(c): VERIFICADO**, con tres criterios independientes (PARI, sympy y znprimroot/znlog). La lista es [4, 6, 14, 20, 30].

## Demostración (H13 pasa de observada a explicada)
- La raíz digital RB⁺ es una biyección entre los restos mod m y los valores 1..m (el resto 0 se representa como m). Por tanto, x_t ≡ 2^t (mod m).
- Sea m = 2^a·m′ con m′ impar. Entonces 2^t mod m entra en el ciclo en t = a y tiene periodo ord_{m′}(2).
- **(c)** Recorre todos los restos 1..m−1 si y solo si m es primo impar y ord_m(2) = m−1:
  - si m es compuesto impar, todos los 2^t son unidades, así que nunca aparece un factor primo de m;
  - si m es par y m ≥ 4, el único valor impar visitado es 1, así que falta el 3;
  - si m es primo impar, se recorren todos exactamente cuando ord_m(2) = m−1.

## Exploratorio (no es evidencia de H13)
- Ciclo en base 12: 1, 2, 4, 8, 5, 10, 9, 7, 3, 6. Correcto.
- Extensión de (c) hasta b = 200: b−1 es primo con 2 como raíz primitiva (OEIS A001122).
- **Ángulos.** Lo siguiente queda demostrado, no solo observado:
  - 360/2ⁿ tiene raíz digital 9, porque sus cifras son las de 360·5ⁿ y 9 | 360;
  - (n−2)·180 también, porque 9 | 180;
  - el ángulo exterior del eneágono, 40°, da 4.
- **DUDOSO o sin verificar:**
  - lo de los radianes y los gradianes;
  - las resoluciones de pantalla;
  - las afirmaciones históricas y físicas de la fuente.
