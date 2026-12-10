# Teorema de Cobham (1969) y generalización de Semenov (1977)

- **Autores:** Alan Cobham; Alexei Semenov (resumen en Wikipedia)
- **URL consultada:** https://en.wikipedia.org/wiki/Cobham%27s_theorem (SECUNDARIA; no he leído los originales)
- **Referencias que cita:** A. Cobham, "On the base-dependence of sets of numbers recognizable by finite automata", Mathematical Systems Theory 3(2):186-192 (1969), doi 10.1007/BF01746527. A. Semenov, "Predicates regular in two number systems are Presburger", Sib. Mat. Zh. 18:403-418 (1977).
- **Fecha de consulta:** 2026-12-10

## Resumen
Si un conjunto de enteros es reconocible por autómatas en dos bases multiplicativamente independientes, es finalmente periódico. En dimensión m, un subconjunto de N^m reconocible en dos bases multiplicativamente independientes es definible en la aritmética de Presburger (Semenov).

## Hechos
- Enunciado de Cobham (versión Wikipedia): si m y n son multiplicativamente independientes, S es reconocible en ambas bases si y solo si es finalmente periódico.
- Semenov: la versión en N^m da definibles en Presburger. Muchnik (2003) dio una prueba por inducción (Theoretical Computer Science 290(3)).
- Nota de errata sobre la prueba de Perrin (1990) y la del libro de Allouche-Shallit (2003).

## Cifras
- Ninguna.

## Opiniones o interpretaciones
- Relevancia para el proyecto (asistente): la dependencia de la base es lo que cabe esperar. Si una sucesión de cifras en base b NO es finalmente periódica, no puede ser automática en una base independiente (b'), por Cobham. Eso es una limitación para cualquier "ley" que compare bases independientes (por ejemplo 8 y 10, o 6 y 10), pero no afecta a bases que son potencias de una misma (4 y 16).

## Fiabilidad
**Media**: la fuente es Wikipedia, pero cita referencias primarias con doi; no verificadas en el original.
