# Verhoeff (1969), "Error detecting decimal codes" (MC Tract 29) y Wikipedia "Verhoeff algorithm"

- **Fuentes:**
  - Verhoeff, J., *Error Detecting Decimal Codes*, Mathematical Centre Tract 29, Mathematisch Centrum, Amsterdam, 1969 (tesis doctoral; promotor A. van Wijngaarden). Escaneo en CWI: https://ir.cwi.nl/pub/32080/32080D.pdf (PDF escaneado, leído como imágenes: portada, prefacio, índice y pp. 10-14). PRIMARIA.
  - Wikipedia, "Verhoeff algorithm": https://en.wikipedia.org/wiki/Verhoeff_algorithm (SECUNDARIA, leída).
- **Fecha de consulta:** 2026-12-10
- **Alcance de lectura:** solo capítulo 0 (pp. 10-14, estadística de errores). NO leí la sección 2.4 (p. 58, "Results of a test on life errors") ni los capítulos 3-5.

## Resumen
Verhoeff construyó el primer código decimal con un dígito de control que detecta todos los errores de transcripción (una cifra) y todas las transposiciones adyacentes, refutando "pruebas" de inexistencia de la literatura; usa el grupo diedral de orden 10. En el capítulo 0 resume las frecuencias de los tipos de error observadas en la literatura y en muestras de las cámaras de compensación holandesas, y da el desglose de la muestra principal (12 112 pares de números de 6 dígitos). Wikipedia reproduce la clasificación detallada de esa muestra.

## Hechos
- Prefacio: "chapters 4 and 5 give pure decimal codes, which detect all transcription errors and all transpositions of adjacent symbols."
- Rangos de frecuencia por clase (literatura y muestras, pp. 10-12): errores de una cifra 60-95 %; errores dobles 10-20 % (la gran mayoría en cifras adyacentes); gemelos, saltos y fonéticos, clases menores de "0.5 to 1.5%" en conjunto; omisión o adición de un dígito, 10-20 %; aleatorios 5-15 % en cámaras de compensación.
- Definiciones: transposición ab→ba; gemelo aa→bb; transposición con salto abc→cba; fonético ab→ca (b=0, c=1, p. ej. 12↔20, "much more numerous than expected"); gemelo con salto aba→cbc (frecuencia "say 50%" de la de los gemelos).
- Wikipedia: Verhoeff publicó el algoritmo en 1969; Gumm lo redescubrió de forma independiente en 1985; detecta "most twin, twin jump, jump transposition and phonetic errors".

## Cifras
Tract, p. 14, muestra de números de 6 dígitos (12 112 pares): difieren en 1 lugar 9574 (78,9 % según el tract); 2 lugares 1870 (15,6 %); 3 lugares 169 (1,4 %); 4 lugares 118 (1,0 %); 219 (1,8 %); 162 (1,3 %). La tabla del tract rotula dos veces "3 places" y dos veces "4 places" (errata; corresponden a 3, 4, 5 y 6 lugares).
Wikipedia (misma muestra, 12 112 errores), desglose: transcripción 9574 (79,05 %); transposiciones 1237 (10,21 %); gemelos 67 (0,55 %); fonéticos 59 (0,49 %); otros adyacentes 232 (1,92 %); transposiciones con salto 99 (0,82 %); gemelos con salto 35 (0,29 %); otros con salto 43 (0,36 %); otros 98 (0,81 %); 3 cifras 169 (1,40 %); 4 cifras 118 (0,97 %); 5 cifras 219 (1,81 %); 6 cifras 162 (1,34 %).
Comprobación propia aritmética: 1237+67+59+232+99+35+43+98 = 1870 (coincide con el tract); 9574/12112 = 79,05 %, así que el 78,9 % del tract y 1870/12112 = 15,44 % frente a su 15,6 % son pequeñas inconsistencias internas del tract; Wikipedia usa 79,05 %.
Esos desgloses (twins 67, etc.) los toma Wikipedia de otra sección del tract que no he leído; no confirmados en el original.

## Opiniones o interpretaciones del autor
- Las transposiciones son "a notorious error type of a typical human nature"; los fonéticos se explican por la semejanza al pronunciar (inglés, neerlandés, alemán).
- Los errores aleatorios son "pleasant and nasty": ningún código puede hacerlo mejor que otro.

## Contraste con lo pedido
- Única 60-95 %: CONFIRMADO (p. 10). Transposición/dobles 10-20 %: CONFIRMADO como "dobles"; las transposiciones puras son el 10,21 % en la muestra (Wikipedia). Gemelos 0,5-1,5 %: CONFIRMADO como rango de las clases menores en conjunto (p. 11), no solo de gemelos; en la muestra gemelos 0,55 %, fonéticos 0,49 %. Salto: 0,82 % (transposiciones) y 0,29 % (gemelos) según Wikipedia.
- Aviso: el rango "0,5-1,5 %" del tract es para la suma de clases menores; no debe atribuirse por separado a gemelos y a fonéticos sin cuidado.

## Método de referencia y utilidad
- Verhoeff (diedral D5) es la referencia de 10 símbolos con detección completa de errores de una cifra y transposiciones adyacentes; no es una operación aritmética simple (tablas d, p, inv).

## Fiabilidad
**Alta** para pp. 10-14 (fuente primaria, escaneo del CWI); **media** para los desgloses finos tomados de Wikipedia.

## Citas textuales
- Tract, p. 10: "It is by far the largest class of errors in all known cases. Its frequency ranges from 60 to 95%."
- Tract, p. 11: "The frequency ranges from 10 to 20%. The vast majority concerns adjacent digits".
- Tract, p. 11: "Their frequency is small, say 0.5 to 1.5% of all errors."
- Tract, p. 12: "Their frequency is, as is to be expected, lower than that of the twin errors, say 50%." (gemelos con salto).
- Tract, p. 12: "The frequency lies somewhere between the 10 and 20%." (omisión o adición de un dígito).
- Wikipedia: "first published by Dutch mathematician Jacobus Verhoeff in 1969."
