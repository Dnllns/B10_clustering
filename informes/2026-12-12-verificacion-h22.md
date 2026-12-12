# Verificación de H22: RB⁻ sobre los primos (2026-12-12)

- **Qué se verifica:**
  - `prereg/h22` (238f892, `scripts/p17_h22_rb_resta_primos.py`);
  - el experimento (29b6a04, `datos/p17_h22_*.csv`);
  - el informe `informes/2026-12-11-p17-h22-rb-resta-primos.md`.
- **Verificador:** el agente `verificador`, sobre una copia de la rama y sin escribir en el proyecto. Sus scripts están en `verificacion/2026-12-12-h22/`.

## Veredicto

- **H22 VERIFICADA en su dominio preregistrado.**
  - Los recuentos se rehicieron en las 10 bases y en toda la rejilla, hasta N = 1 423 082 304, por dos vías independientes: PARI `forprime` y una criba propia. Coinciden exactamente entre sí y con los CSV.
  - π(1 423 082 304) = 71 080 813 en PARI, en la criba propia y en Wolfram.
  - P1–P4 se cumplen con holgura: máx |d|/ε = 0,15 en P1 y 0,11 en P2.
  - P2 discrimina: la ley de los enteros o la asintótica habrían fallado en b = 6, 7, 11, 13 y 19.
- **Teoría VERIFICADA.**
  - Basta con el teorema de los números primos en progresiones con módulo fijo. Siegel–Walfisz es más de lo necesario.
  - La dicotomía «las frecuencias convergen si y solo si m = 2^a» es correcta en las dos direcciones (comprobación exacta en m = 2..1024). No hay otros m.
- **Contradicción de la fuente, resuelta a favor de la derivación propia.**
  - En base 10, los límites de la fracción de primos con primera cifra 1 son **1/9 y 5/9**, como para los enteros.
  - La afirmación de Glunz (1/5 y 1/2) es errónea, aunque la ficha la cita bien.
- **Procedimiento correcto.** La etiqueta es anterior al experimento y el commit exp solo añade CSV. El script y la predicción son idénticos y la predicción con li no lee primos.

## Tabla

| resultado | etiqueta | método | motivo o discrepancia |
|---|---|---|---|
| Etiqueta anterior al experimento | VERIFICADO | `merge-base`, reflog y fechas | Prereg a las 16:05:04, etiqueta a las 16:05:16 y exp a las 16:06:03. La reejecución tarda 25 s más 19 s del hook: es compatible. |
| El commit exp solo añade resultados | VERIFICADO | Blobs | La reejecución reproduce los 4 CSV byte a byte. |
| Predicción con li anterior al recuento | VERIFICADO | Código y blobs | Es función determinista de li. |
| Dominio no usado con primos | VERIFICADO (con matiz) | `git grep` del historial | Las bases sí se habían usado con RB⁻ fuera de los primos (P14, H18 y H19). El informe decía «nunca usadas»; ahora dice «nunca usadas con primos». |
| Forma cerrada RB⁻(n) = (2L − n) mod m | VERIFICADO (redacción imprecisa) | Implementación literal propia, b = 3..40 | Vale para todo n ≥ 0 salvo n = m·b^j, donde RB⁻ = m. Para primos solo afecta a p = m, que está fuera de π*. El informe se ha corregido a «p > m». |
| Teoría asintótica y dicotomía | VERIFICADO | Derivación propia y comprobación exacta en m ≤ 1024 | — |
| Recuentos (10 bases, rejilla completa) | VERIFICADO | PARI y criba propia | Coinciden exactamente. f_obs, con error ≤ 5·10⁻⁹ por el redondeo. |
| Predicción con li (4316 filas) | VERIFICADO | mpmath `li` y `quad`; Wolfram | Diferencia ≤ 5·10⁻⁹. |
| Tabla de amplitudes | VERIFICADO | Recalculada | — |
| «Coincide hasta la cuarta cifra» | ERRÓNEO (redacción) | CSV | La diferencia es ≤ 1,4·10⁻⁴ (b = 6). Corregido. |
| «V de Cramér ≤ 3·10⁻⁴» | ERRÓNEO (menor) | Recalculado | Es 3,1·10⁻⁴ en b = 17 y 33. Corregido. |
| `log10_p = -inf` en el CSV | DUDOSO (defecto numérico) | mpmath | Es un subdesbordamiento de scipy; los valores reales van de −1,8·10⁵ a −4,8·10⁶. El nulo multinomial no está calibrado para primos: el contraste es solo descriptivo. Anotado en el informe. |
| Base 10: 1/9 y 5/9 | VERIFICADO | PARI, criba, Wolfram (k ≤ 12) y li (k = 10⁴) | Series monótonas hacia 1/9 y 5/9. |
| Afirmación de Glunz (1/5 y 1/2) | ERRÓNEO (en la fuente) | Lo anterior | La ficha se ha anotado y la fiabilidad de esa afirmación se ha rebajado. |
| Calidad | VERIFICADO | ruff, pyright y pytest | No había tests del script. Se ha añadido `scripts/test_p17.py`. |

## Acciones tomadas

- Informe de H22: forma cerrada para p > m (con su dominio general), «nunca usadas con primos», diferencia ≤ 1,4·10⁻⁴, V ≤ 3,1·10⁻⁴, nota del χ² y TNP en progresiones en lugar de Siegel–Walfisz.
- Ficha `fuentes/primera-cifra-primos-whitney-cohen-katz-glunz.md`: contradicción resuelta y fiabilidad baja para la afirmación de Glunz.
- `scripts/test_p17.py`:
  - forma cerrada frente a la literal, con las excepciones m·b^j;
  - criba frente a `primepi`;
  - acumulación frente a fuerza bruta.
- El docstring del script de preregistro no se toca. Su frase «para n > m» es imprecisa en n = m·b^j, pero la frase siguiente ya nombra la excepción y no afecta a los datos.
