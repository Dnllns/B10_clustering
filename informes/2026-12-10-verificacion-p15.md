# Verificación de H15: operadores del proyecto como dígito de control (utilidad)

- **Fecha:** 2026-12-10.
- **Agente:** `verificador`.
- **Commits:** preregistro 571e92f (`prereg/h15`, que incluye el script) y experimento 3ad59ef.
- **Scripts:** `verificacion/2026-12-10-p15/`.
- **Dominio:** base 10, carga útil de L = 4 cifras (todas las 10⁴), un dígito de control a la derecha y errores solo en la carga.

## Resultado

| Esquema | Única | Adyacente | Salto |
|---|---|---|---|
| A = RB⁺ | 0,9778 | 0 | 0 |
| B = RB⁻ | 0,9778 | 0,326 | 0,489 |
| C = RB⁺∘exp_3 | 0,733 | 0 | 0 |
| D = RB⁺∘exp_2 | 0,800 | 0 | 0 |
| Suma mod 10 | 1 | 0 | 0 |
| Luhn | 1 | 0,978 | 0 |
| Verhoeff | 1 | 1 | 0,942 |

- **Procedimiento: VERIFICADO.** El orden prereg → etiqueta → experimento es correcto, el script y la predicción no cambiaron y el dominio está declarado.
- **Las 21 filas: VERIFICADO**, evento a evento, con una reimplementación propia y con `python-stdnum`. Las tablas de Verhoeff coinciden casilla a casilla con las publicadas (y con una construcción propia de D5). Wolfram da los mismos dígitos de control.
- **P1–P4: VERIFICADO.**
  - P1 (A, C, D y la suma no detectan transposiciones) está demostrada: dependen solo del multiconjunto de cifras.
  - Los excesos sobre las tasas teóricas son exactamente efectos de borde de la representación 0 frente a 9:
    - A: +2L (0000 ↔ un 9);
    - B: +2L en única y +2 en adyacente y en salto (9000 es la única cadena con RB⁻ = 9);
    - C y D: +6L.
- **P5 (utilidad): VERIFICADO.**
  - Verhoeff es mejor o igual que todos los esquemas del proyecto en las tres clases de error.
  - Luhn supera a todos ellos en una cifra cambiada y en intercambio de contiguas.
  - Solo RB⁻ supera a Luhn, y solo en el intercambio con salto.

## Matices
- **Coherencia del preregistro:** la frase «P5 se sigue de P2–P4» es exagerada. «Verhoeff ≥ proyecto en salto» se apoya en la literatura (94,2 %), no en una derivación. La lectura del código («solo B supera a Luhn en salto») es equivalente.
- **La ventaja de RB⁻ en salto depende de L:** vale (88/90)/(L−2), y con números largos se diluye. Depende además del convenio de que la primera cifra puede ser 0.
- **Cifras de Verhoeff:** el 94,222 % en salto y el 95,556 % en gemelos reproducen las citadas habitualmente (Gallian 1996). La cita está pendiente de confirmar en la fuente.
- **Futuros preregistros:** predecir recuentos enteros exactos en lugar de usar una tolerancia.

## Información adicional (fuera del preregistro)
| Esquema | Gemelo aa→bb | Fonético 1a↔a0 |
|---|---|---|
| A, C, D | ≈0,73–0,98 | 1 |
| B (RB⁻) | 0,652 | 0,958 |
| Luhn | 0,933 | 0,875 |
| Verhoeff | 0,956 | 0,792 |
| Damm | 0,914 | 0,992 |

- En gemelos y fonéticos, los esquemas del proyecto superan a Luhn y a Verhoeff. Pero esos errores son raros: según la tabla de Verhoeff, un 0,5 % cada uno, frente a cerca del 10 % de las transposiciones.
- Ponderando por la frecuencia de cada clase: A ≈ 86 %, B ≈ 90 %, Luhn ≈ 98,7 % y Verhoeff ≈ 99,8 %.
- Mod 11 (ISBN-10) y mod 97 (IBAN) detectan más, pero usan 11 y 100 símbolos de control, así que no son comparables.

## Conclusión (regla 9)
- **Novedad: ninguna.** Todo se deriva de la teoría.
- **Utilidad como dígito de control: ninguna frente a Verhoeff o Damm.** Es un resultado negativo documentado.
- **Lo único rescatable:** RB⁻ detecta el intercambio con salto, que Luhn no ve, pero un método conocido ya lo hace mejor.
