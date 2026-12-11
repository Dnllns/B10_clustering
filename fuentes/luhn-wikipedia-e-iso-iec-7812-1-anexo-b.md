# Algoritmo de Luhn: Wikipedia e ISO/IEC 7812-1, anexo B

- **Fuentes:**
  - Wikipedia, "Luhn algorithm": https://en.wikipedia.org/wiki/Luhn_algorithm (SECUNDARIA, leída).
  - ISO/IEC 7812-1:2015 (4.ª ed.), anexo B (normativo), "Luhn formula for computing modulus-10 'double-add-double' check digits", p. 6. Leído en una copia PDF alojada en https://unpkg.com/cc-luhn@1.0.0/ISO_IEC_7812-1_2015(en).PDF (copia con marca de agua de licencia individual, publicada por terceros; PRIMARIA en el contenido, dudosa en la procedencia). La edición vigente es ISO/IEC 7812-1:2017 (5.ª); según una búsqueda, la revisión de 2017 solo cambió el ejemplo del anexo B a un IIN de 8 dígitos (no leí la edición de 2017).
- **Fecha de consulta:** 2026-12-10

## Resumen
El algoritmo de Luhn (módulo 10, "double-add-double") calcula el dígito de control de números de tarjeta (PAN). El anexo B de la norma da el procedimiento en tres pasos y un ejemplo. La norma NO enuncia qué errores detecta; esa información (todos los errores de una cifra, casi todas las transposiciones adyacentes salvo 09↔90, la mayoría de los gemelos salvo 22↔55, 33↔66, 44↔77) viene de Wikipedia.

## Hechos
- Anexo B (ISO/IEC 7812-1:2015, p. 6): paso 1, doblar las cifras alternas empezando por la primera de la derecha; paso 2, sumar las cifras individuales de los productos y las cifras no afectadas; paso 3, restar el total del siguiente múltiplo de 10 (si el total acaba en 0, el dígito de control es 0).
- Ejemplo de la norma: 612345 123456789 → dígito de control 3 (suma 67, 70 − 67 = 3).
- Wikipedia: detecta todos los errores de una cifra y casi todas las transposiciones adyacentes; no detecta 09↔90; no detecta los gemelos 22↔55, 33↔66, 44↔77, pero sí "most of the possible twin errors".

## Cifras
- Ejemplo del anexo B: suma 67, siguiente múltiplo de 10 = 70, dígito de control = 3 (PAN de 6 dígitos de IIN + 9 de cuenta).
- Una búsqueda (no leída en fuente primaria) atribuye a la página "Check digit" de Wikipedia que Luhn captura el 98 % de las transposiciones de dígitos contiguos; NO verificado.

## Opiniones o interpretaciones del autor
- Ninguna relevante (Wikipedia describe; la norma especifica).

## Confirmación de los hechos pedidos
- Todos los errores de una cifra: CONFIRMADO (Wikipedia).
- Transposiciones adyacentes salvo 09↔90: CONFIRMADO, con matiz textual: "almost all transpositions" y la excepción 09/90.
- Gemelos 22↔55, 33↔66, 44↔77: CONFIRMADO (Wikipedia).
- ISO/IEC 7812-1 anexo B: ACCESIBLE (edición 2015), pero solo da el procedimiento, no las propiedades de detección.

## Método de referencia y utilidad
- Luhn es el método de referencia de 10 símbolos más extendido (tarjetas, IMEI). Rendimiento: detección total de errores de una cifra; fallo exacto en 09↔90 y tres pares de gemelos.

## Fiabilidad
**Alta** para el procedimiento (norma ISO, aunque copia no oficial); **media** para las propiedades de detección (Wikipedia, secundaria; son comprobables por enumeración exhaustiva en el proyecto).

## Citas textuales
- Wikipedia, intro: "The Luhn algorithm will detect all single-digit errors, as well as almost all transpositions of adjacent digits."
- Wikipedia: "It will not, however, detect transposition of the two-digit sequence 09 to 90 (or vice versa)."
- Wikipedia: "It will detect most of the possible twin errors (it will not detect 22 ↔ 55, 33 ↔ 66 or 44 ↔ 77)."
- Wikipedia: "It is specified in ISO/IEC 7812-1."
- ISO/IEC 7812-1:2015, anexo B, p. 6: "Step 1: Double the value of alternate digits beginning with the first right-hand digit (low order)."
- Ídem: "Step 3: Subtract the total obtained in Step 2 from the next higher number ending in 0 [this is the equivalent of calculating the “tens complement” of the low-order digit (unit digit) of the total]."
