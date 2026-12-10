# Resumen del proyecto: simetrías aritméticas y búsqueda de números primos

- **Autor:** usuario (documento de planteamiento del proyecto)
- **Fecha:** 2026-12-10
- **URL / ubicación:** aportado en la conversación de la sesión del 2026-12-10 (no publicado)
- **Fiabilidad:** media. Son resultados propios aún no reproducidos en este entorno; el código de los experimentos de varias bases, de reflexiones y de la transformación de seis cifras no está en `B10_clustering.ipynb`.

## Resumen
El proyecto propone estudiar las transformaciones de cifras de enteros (potencias de cifras, raíz digital) representadas en matrices y supermatrices, para detectar simetrías y periodicidades, explicarlas matemáticamente y evaluar si permiten filtrar candidatos a primos mejor que una criba convencional.

## Hallazgos que el documento declara (sin verificar en este entorno)
- **Hechos declarados**
  - Periodicidad y simetría diagonal del 100 % en las bases 8, 10, 12 y 16.
  - La simetría diagonal se explicaría porque ciertas permutaciones de cifras conservan la suma de potencias módulo b−1.
  - Los exponentes pares conservan las clases residuales y los impares pueden invertirlas.
  - Con k = 2, las reflexiones horizontal y vertical coinciden "prácticamente" por completo en bloques de 100×100. Con k = 3, la coincidencia baja.
- **Cifras declaradas**: transformación de seis cifras, pares primo→primo:
  - hasta 10⁴: 237 de 1.229 primos;
  - hasta 10⁵: 1.862 de 9.592;
  - hasta 10⁶: 15.560 de 78.498.
  - En total, entre el 19,3 % y el 19,8 %. El control "aproximado" no muestra una desviación significativa.
- **Opiniones del autor**: hay una estructura que merece estudio formal. La línea algorítmica de búsqueda de primos es todavía una hipótesis. Ningún patrón es un descubrimiento útil sin una explicación matemática y una validación independiente.

## Plan propuesto por el autor
1. Formalización.
2. Motor experimental.
3. Simetrías.
4. Primos (clases residuales en varias bases).
5. Comparación con Eratóstenes, criba segmentada, ruedas y pruebas de primalidad.
