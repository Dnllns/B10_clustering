# Allouche y Shallit (2000): aplicación para H10 y H14b (regular módulo m es automática)

- **Remite a:** fuentes/allouche-shallit-2000-sums-of-digits-overlaps-palindromes.md (ficha existente, otro objetivo).
- **Título:** Sums of Digits, Overlaps, and Palindromes (DMTCS, 2000)
- **URL:** https://dmtcs.episciences.org/282 (PDF: https://dmtcs.episciences.org/282/pdf)
- **Fecha de consulta:** 2026-12-11
- **LIMITACIÓN:** NO leí el texto en esta consulta; las frases proceden de un resumen del buscador que cita el artículo y de la página de DMTCS. Pendiente de lectura directa.

## Resumen
Para la sucesión t_{k,m} = (s_k(n) mod m), el artículo (según el buscador) la presenta como punto fijo del morfismo φ(a) = a (a+1) … (a+k−1) con sumas mod m, de modo que es k-automática (Lema 2 según el buscador), y demuestra que es libre de solapamientos si y solo si m ≥ k (k > 2). El buscador también cita el enunciado general: si (a_n) es k-regular y m ≥ 1, entonces (a_n mod m) es k-automática.

## Hechos (de segunda mano)
- t_{k,m} es k-automática (con s_k = suma de cifras en base k).
- Si (a_n) es k-regular, (a_n mod m) es k-automática.
- Libre de solapamientos ⇔ m ≥ k (k > 2).

## Cifras
- Ninguna.

## Aplicación al proyecto (derivación propia)
- H10 (RB⁺∘S_k b-automática): S_k es b-regular (S_k(bn + r) = S_k(n) + r^k, núcleo de dimensión finita) y RB⁺ depende solo de la clase mod m salvo en n = 0; el enunciado general anterior lo da casi directo. Una construcción explícita con m + 1 estados lo prueba sin citar.
- Dato comprobable por cálculo (NO verificado): como la raíz digital usa m = b − 1 < b, el criterio «m ≥ k» no se cumple con k = b, de modo que la sucesión (s_b(n) mod (b − 1)) tendría solapamientos para b > 2. Es una predicción cuya veracidad hay que comprobar contando, no un resultado de la fuente.

## Fiabilidad
**Media.** Solo segunda mano en este momento (buscador); el artículo es de revista con revisión por pares (DMTCS) y la ficha anterior ya lo recoge.

## Citas textuales
- Ninguna literal comprobada por lectura en esta consulta.
