# Prueba del nueve (casting out nines) y Beejank: historia y límites

- **Fuentes:**
  - Wikipedia, "Casting out nines": https://en.wikipedia.org/wiki/Casting_out_nines (SECUNDARIA, leída).
  - Wikipedia, "Vedic Mathematics": https://en.wikipedia.org/wiki/Vedic_Mathematics (leída; NO menciona Beejank, navasesh ni digit sum ni casting out nines).
  - Tutoriales (DodaTech https://dodatech-tutorial.pages.dev/vedic-maths/checking-calculations/ y documentos de Scribd) que usan "Beejank/Navasesh" como nombre de la raíz digital: solo vistos en el buscador; fiabilidad BAJA, no leídos en profundidad. Uno de ellos tenía un ejemplo erróneo (1234×5678 marcado como fallo cuando el control pasa: 7 006 652 → 8 = 1×8).
  - Tirtha 1965 (*Vedic Mathematics*): no encontré una copia legítima del texto, así que NO pude confirmar el término "Beejank" ni su uso en el libro (ver también tirtha-1965-matematica-vedica-critica-dani-shukla.md).
- **Fecha de consulta:** 2026-12-10

## Resumen
La prueba del nueve sustituye cada número por su raíz digital (resto mod 9, con 9 en lugar de 0) y repite la operación con esos restos. Su origen documentado más antiguo está en la India medieval y su uso como comprobación llegó a Persia y a Europa. Detecta solo errores cuyo resto mod 9 cambia; deja pasar los errores múltiplos de 9 y las transposiciones. Una fuente primaria que use "Beejank" y lo ate a Tirtha 1965 sigue sin encontrarse; el nombre no aparece en fuentes académicas leídas.

## Hechos
- Wikipedia: la obra más antigua conservada que describe la comprobación de cálculos es la Mahâsiddhânta (hacia 950, Aryabhata II).
- Hacia 1020 Ibn Sina (Avicena) la describe como "Hindu method"; Fibonacci la describe en el Liber Abaci.
- Hipólito y Jámblico conocían el cálculo de raíces digitales pero no su uso para comprobar cálculos (según Wikipedia, vista en una búsqueda).
- Límites: no detecta errores que difieren del resultado correcto en un múltiplo de 9; no detecta transposiciones (1324 por 1234); solo detecta resultados erróneos cuya raíz digital cambia.
- Falsos pases: "on average, a ninth of the time" (Wikipedia; supone un error aleatorio con resto uniforme mod 9).
- Un tutorial describe Beejank como raíz digital repetida hasta una cifra (fiabilidad baja).

## Cifras
- 1/9 ≈ 11,1 % de falsos pases en promedio (Wikipedia). Aryabhata II c. 950; Ibn Sina c. 1020.

## Opiniones o interpretaciones del autor
- Wikipedia atribuye la comprobación a una tradición india y no a Tirtha. La crítica de Dani/Shukla sobre los sutras (ver ficha de Tirtha) es independiente.

## Contraste con lo pedido
- Límites (múltiplos de 9, transposiciones): CONFIRMADO por Wikipedia "Casting out nines".
- Fuente seria que use "Beejank" (Tirtha 1965 o historia de las matemáticas): NO CONFIRMADO. Pregunta abierta; Tirtha 1965 en papel o una edición digitalizada de Motilal Banarsidass lo resolvería.
- Relevancia para el proyecto: la prueba del nueve es la raíz digital en base 10 (mod b−1); sus puntos ciegos son exactamente los que mide el proyecto (ver raiz-digital-congruencia-y-divisibilidad-b-1-b-mas-1.md).

## Método de referencia y utilidad
- Como comprobación aritmética, su "tasa de detección" ideal es 8/9 ≈ 88,9 % frente a errores aleatorios, y 0 % frente a transposiciones; los métodos de referencia modernos son Luhn/Verhoeff/Damm para dígito de control y el filtro de GMP para cuadrados.

## Fiabilidad
**Media** (Wikipedia, que cita fuentes de historia de la matemática; no leí las fuentes primarias medievales). Beejank: **baja**.

## Citas textuales
- Wikipedia, "Casting out nines": "casting out nines does not catch all errors made while doing calculations."
- Ídem: "It does not catch transposition errors", p. ej. 1324 en lugar de 1234.
- Ídem: "The earliest known surviving work which describes how casting out nines can be used to check the results of arithmetical computations is the Mahâsiddhânta, written around 950 by the Indian mathematician and astronomer Aryabhata II (c.920–c.1000)."
- Ídem: "on average, a ninth of the time" (falsos pases).
