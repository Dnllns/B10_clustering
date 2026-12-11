# GMP, mpz_perfect_square_p: filtro de residuos mod 256 y mod factores de 2^24−1 / 2^48−1

- **Fuentes:**
  - Manual de GMP, "Perfect Square Algorithm": https://gmplib.org/manual/Perfect-Square-Algorithm.html (PRIMARIA, leída; la versión sin ".html" dio 404).
  - Código fuente, espejo de GitHub: https://raw.githubusercontent.com/gmp-mirror/gmp/master/mpn/generic/perfsqr.c (PRIMARIA vía espejo, leída; copyright 1991-2012) y https://raw.githubusercontent.com/gmp-mirror/gmp/master/gen-psqr.c (leída; está en la raíz del repo, no en mpn/generic/). Las URL de gmplib.org/repo dieron 404. No tengo números de línea fiables (la herramienta no los muestra; la estimación fue ~187-192 para el test mod 256 y ~220 para PERFSQR_MOD_TEST, sin verificar).
- **Fecha de consulta:** 2026-12-10

## Resumen
GMP filtra los candidatos a cuadrado perfecto con dos pruebas baratas antes de calcular una raíz entera: (1) el byte bajo mod 256 contra una tabla de residuos cuadráticos; (2) restos módulo pequeños primos o potencias cuyos módulos dividen 2^24−1 (o 2^48−1), calculados con `mpn_mod_34lsub1` solo con sumas (o con `mpn_mod_1` si no hay buenos factores). El filtro rechaza en total el 99,25 % (32 bits) o el 99,62 % (64 bits) de las entradas no cuadradas. Lo que pasa los filtros se confirma con la raíz cuadrada.

## Hechos
- Prueba 1: solo 44 valores distintos son cuadrados mod 256, así que se rechaza de entrada el 82,8 % (= 212/256 de los candidatos, según el comentario del código).
- Prueba 2, 32 bits: módulos 9, 5, 7, 13 y 17; total 99,25 % rechazado. En 64 bits se añade 97; total 99,62 %.
- Los módulos se eligen por ser factores de 2^24−1 (en 64 bits la fuente habla de 2^48−1); el resto se calcula "using additions" con `mpn_mod_34lsub1`. Con nails o límbs sin buenos factores, gen-psqr.c elige módulos y se usa `mpn_mod_1`.
- `PERFSQR_MOD_TEST` lo genera gen-psqr.c en perfsqr.h; cada resto se mira en una tabla de bits (aprox. una multiplicación por módulo).
- Algunos no cuadrados pasan los filtros; la prueba definitiva es la raíz entera.
- Nota del proyecto: `mpn_mod_34lsub1` equivale a reducir el número como "raíz digital" en base 2^24 (o 2^48) y luego tomar el resto por submódulos; es la misma idea que la raíz digital en base b−1, aplicada en base de máquina. Es una interpretación mía, no de GMP.

## Cifras
- 44 residuos cuadráticos mod 256; 82,8 % rechazado con mod 256 (212/256).
- 32 bits: módulos 9, 5, 7, 13, 17 → 99,25 % acumulado; 64 bits: + 97 → 99,62 % acumulado.
- gen-psqr.c imprime los porcentajes en tiempo de ejecución ("Grand total sq_res_0x100 and PERFSQR_MOD_TEST, %.2f%% non-squares."); su cabecera no fija un porcentaje.
- Contexto: porcentajes sobre entradas uniformes de límbs; no son una tasa para números "estructurados".

## Opiniones o interpretaciones del autor
- El manual dice que se podrían hacer más pruebas de residuos, pero que se usa un conjunto "compact and efficient".

## Contraste con lo pedido
- ¿Filtro mod 256 y después residuos con mpn_mod_34lsub1 y submódulos 9, 5, 7, 13, 17?: CONFIRMADO. (97 solo en 64 bits.)
- Fracciones: 82,8 % (mod 256), 99,25 % (32 bits) y 99,62 % (64 bits) CONFIRMADAS por el manual.
- La mención explícita de 2^48−1 viene del resumen de la herramienta sobre el manual y del comentario de gen-psqr.c ("2^24-1 and 2^48-1 have nice sets of prime factors"); la frase literal de 2^24−1 sí está en el manual.

## Método de referencia y utilidad
- Es el estado del arte práctico para descartar no cuadrados; coste de O(1) más sumas sobre los límbs. Cualquier "filtro por raíz digital" para cuadrados se mide contra estos 99,25-99,62 %.

## Fiabilidad
**Alta**: documentación oficial y código de la propia biblioteca (vía espejo de GitHub; el manual es de GMP 6.x).

## Citas textuales
- Manual: "Only 44 different values occur for squares mod 256, so 82.8% of inputs can be immediately identified as non-squares."
- Manual: "On a 32-bit system similar tests are done mod 9, 5, 7, 13 and 17, for a total 99.25% of inputs identified as non-squares."
- Manual: "On a 64-bit system 97 is tested too, for a total 99.62% of inputs identified as non-squares."
- Manual: "such a remainder can be quickly taken just using additions (see mpn_mod_34lsub1)."
- perfsqr.c: "The first test excludes 212/256 (82.8%) of the perfect square candidates in O(1) time."
- perfsqr.c: "The second test uses mpn_mod_34lsub1 or mpn_mod_1 to detect non-squares according to their residues modulo small primes (or powers of primes). See perfsqr.h."
- gen-psqr.c: "That function exists specifically because 2^24-1 and 2^48-1 have nice sets of prime factors."
