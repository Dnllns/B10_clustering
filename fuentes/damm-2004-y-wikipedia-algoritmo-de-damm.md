# Algoritmo de Damm (Damm 2004; Wikipedia)

- **Fuentes:**
  - Wikipedia, "Damm algorithm": https://en.wikipedia.org/wiki/Damm_algorithm (SECUNDARIA, leída).
  - H. M. Damm, tesis "Totally anti-symmetric quasigroups" / "Total anti-symmetrische Quasigruppen", Universität Marburg, defendida el 12-05-2004 (registro en https://open.uni-marburg.de/entities/thesis/f7ecfb27-9887-40c8-8dbd-e0c64bc4d50f; solo vi su existencia en resultados de búsqueda; el PDF en core.ac.uk devolvió HTTP 403: NO LEÍDA).
  - Damm, "Check digit systems over groups and anti-symmetric mappings", Arch. Math. 75, 413-421 (2000), según el registro de Springer visto en búsqueda (https://link.springer.com/doi/10.1007/s000130050524); no leída, solo el resumen del buscador.
- **Fecha de consulta:** 2026-12-10

## Resumen
El algoritmo de Damm usa un cuasigrupo de orden 10 (cuadrado latino 10×10) débilmente totalmente antisimétrico para calcular un dígito de control de 10 símbolos. Detecta todos los errores de una cifra y todas las transposiciones adyacentes, como Verhoeff, pero sin permutaciones construidas a propósito y con una sola tabla de 10×10.

## Hechos
- Presentado por H. Michael Damm en 2004 como parte de su tesis doctoral (Wikipedia).
- Detecta todos los errores de una cifra y todas las transposiciones adyacentes (Wikipedia).
- Parte esencial: un cuasigrupo de orden 10, débilmente totalmente antisimétrico.
- Resumen de Springer (2000, visto en búsqueda): un sistema de dígito de control sobre un grupo que detecta todos los errores simples y transposiciones adyacentes existe si y solo si el grupo posee una aplicación antisimétrica.
- Para orden 4k+2 se conjeturó (Ecker-Poch, 1986) que no hay cuasigrupos totalmente antisimétricos; la tesis construye uno para n distinto de 2 y 6 (según resumen de la tesis visto en el buscador; no leído).
- La página de Wikipedia no compara con Luhn.

## Cifras
- Orden del cuasigrupo: 10; tabla 10×10. No hay porcentajes de detección de gemelos, saltos ni fonéticos en lo leído. NO confirmado qué fracción de otros errores detecta.

## Opiniones o interpretaciones del autor
- Wikipedia: es "similar to the Verhoeff algorithm" pero evita "the dedicatedly constructed permutations".

## Método de referencia y utilidad
- Junto con Luhn (módulo 10, débil) y Verhoeff (diedral), es la referencia de 10 símbolos con detección total de errores de una cifra y transposiciones adyacentes. Pendiente: cifras de gemelos y saltos (no leí la tesis).

## Fiabilidad
**Media**: Wikipedia es secundaria y las fuentes primarias no se leyeron.

## Citas textuales
- Wikipedia: "It was presented by H. Michael Damm in 2004" (la página dice: dissertación "Totally Antisymmetric Quasigroups").
- Wikipedia: "all single-digit errors and all adjacent transposition errors".
- Wikipedia: "Its essential part is a quasigroup of order 10 (i.e. having a 10 × 10 Latin square as the body of its operation table)."
