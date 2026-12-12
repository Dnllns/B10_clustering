# P17 · H22: RB⁻ sobre los primos (primera cifra, oscilación y rueda) (informe de resultados)

- **Fecha:** 2026-12-11.
- **Rama:** `investigacion/p17-literatura-aplicada`.
- **Estado:** CONFIRMADA en 10/10 bases y **VERIFICADA** (`informes/2026-12-12-verificacion-h22.md`).
- **Script:** `scripts/p17_h22_rb_resta_primos.py` (`prereg/h22`).
- **Datos:** `datos/p17_h22_*.csv`.
- **Origen:** literatura de la primera cifra de los primos (Whitney 1972, Cohen–Katz 1984, Glunz 2022), en la ficha `fuentes/primera-cifra-primos-whitney-cohen-katz-glunz.md`. No hubo exploración con datos.

## Resumen

1. RB⁻(p) = (2L − p) mod m para todo primo p > m, donde L es la primera cifra de p en base b y m = b − 1. En general, la forma cerrada vale para todo n ≥ 0 salvo n = m·b^j, donde RB⁻ = m (verificación de 2026-12-12). Mientras que RB⁺ solo ve p mod m, **RB⁻ ve también la primera cifra**.
2. Teorema (asintótico; basta con el teorema de los números primos en progresiones con módulo fijo, de la Vallée Poussin, sin necesidad de Siegel–Walfisz): dentro de cada bloque [L·b^j, (L+1)·b^j), los primos se reparten por igual entre las unidades mod m. Por eso, las frecuencias de RB⁻ sobre los primos ≤ N heredan la oscilación de la primera cifra: **no convergen y oscilan con periodo 1 en log_b N, salvo si b − 1 es potencia de 2**. En ese caso, la paridad hace que la primera cifra deje de importar.
3. Prueba preregistrada con 10 bases nunca usadas con primos y primos hasta 1,42·10⁹:
   - P1 (independencia entre la primera cifra y p mod m): 0 fallos.
   - P2 (ley con N finito, calculada con li antes de contar): 0 fallos en toda la rejilla.
   - P3 (dicotomía): en m = 2^a, amplitud observada ≤ 2,5·10⁻⁴ frente a 0 predicha. En el resto, la amplitud observada difiere de la predicha en ≤ 1,4·10⁻⁴ (coincide en la tercera cifra decimal).
   - P4 (pares (L, r) posibles): exactamente los de la rueda mod m.
4. **Consecuencia para el proyecto (H7b):** los filtros que da RB⁻ son exactamente los de la rueda mod m. Depender de la primera cifra no aporta información sobre la primalidad.

## Amplitud de la oscilación (máximo en r de máx_N f_r − mín_N f_r)

| b | m | ¿potencia de 2? | Predicha (li, antes de contar) | Observada |
|---|---|---|---|---|
| 5 | 4 | sí | 0 | 0,000083 |
| 9 | 8 | sí | 0 | 0,000240 |
| 17 | 16 | sí | 0 | 0,000247 |
| 33 | 32 | sí | 0 | 0,000179 |
| 6 | 5 | no | 0,094106 | 0,094245 |
| 7 | 6 | no | 0,157963 | 0,157962 |
| 11 | 10 | no | 0,094738 | 0,094769 |
| 13 | 12 | no | 0,079354 | 0,079396 |
| 14 | 13 | no | 0,036647 | 0,036647 |
| 19 | 18 | no | 0,052974 | 0,053052 |

## Modelo nulo (regla 3)

Contraste χ² de independencia entre la primera cifra y RB⁻ (descriptivo):
- **m = 2^a:** compatible con la independencia (V de Cramér ≤ 3,1·10⁻⁴).
- **Resto:** rechazo extremo (V entre 0,08 y 0,5; p por debajo de 10⁻³⁰⁰).
- El CSV guarda `log10_p = -inf` por un subdesbordamiento de scipy. Con mpmath, los valores van de −1,8·10⁵ (b = 6) a −4,8·10⁶ (b = 19).
- El nulo multinomial no está calibrado para los primos, que están infradispersos (b = 33: χ² = 93 con 465 grados de libertad). Por eso el contraste es solo descriptivo.

## La contradicción de la fuente (descriptivo)

La ficha comparaba dos valores para la fracción límite de primos con primera cifra 1 en N = b^k y en N = 2·b^k:
- derivación propia: 1/m y (1/m + 1)/2, es decir, 1/9 y 5/9 en base 10;
- Glunz: 1/5 y 1/2 en base 10.

En las 10 bases, los valores observados se acercan a la derivación propia. Por ejemplo, en b = 6: 0,2106 y 0,5871, frente a 0,2 y 0,6. El verificador lo comprueba también en base 10.

## Novedad y utilidad

- **Novedad:** baja-moderada. Es un corolario directo de resultados conocidos (Siegel–Walfisz y primera cifra de los primos) aplicado a un operador propio. La dicotomía «m potencia de 2» no aparece en la literatura consultada.
- **Utilidad:** negativa, pero útil para cerrar una línea: demuestra que RB⁻ no da un filtro de primos mejor que la rueda mod m (método de referencia).
