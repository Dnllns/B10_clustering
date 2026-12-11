# Gelfond (1968), funciones q-aditivas y q-multiplicativas (Delange, Mauduit-Rivat)

- **Autor principal:** A. O. Gelfond (Gel'fond)
- **Título:** Sur les nombres qui ont des propriétés additives et multiplicatives données. Acta Arithmetica 13 (1967/1968), 259-265
- **URLs devueltas por el buscador (todas secundarias; NO he leído a Gelfond ni a Delange):** https://www.numdam.org/articles/10.5802/jtnb.791/ ; https://arxiv.org/pdf/1605.03654 ; https://www.combinatorics.org/ojs/index.php/eljc/article/view/v24i1p60/6840 ; https://projecteuclid.org/journals/acta-mathematica/volume-203/issue-1/La-somme-des-chiffres-des-carrés/10.1007/s11511-009-0040-0.full
- **Fecha de consulta:** 2026-12-10
- **LIMITACION:** el contenido procede de fragmentos devueltos por el buscador. No abrí ninguna de estas páginas con WebFetch.

## Resumen
Una función f es q-aditiva si f(q^k·a + b) = f(q^k·a) + f(b) para 0 <= b < q^k. Se atribuye a Gelfond y, de forma independiente, a Bellman y Shapiro. Es fuertemente q-aditiva si se puede sustituir f(q^k·a) por f(a). La suma de cifras s_q es el ejemplo canónico. La q-multiplicativa es el análogo con productos, y si h es q-aditiva, e(h) es q-multiplicativa. Gelfond demostró que, si m es coprimo con q-1, la suma de cifras se equidistribuye módulo m.

## Hechos
- Definición de q-aditiva y q-multiplicativa (arriba).
- Gelfond (1968): si m1 es coprimo con q-1, existe delta > 0 con #{0 <= n < N : s_q(n) = r mod m1} = N/m1 + O(N^(1-delta)) (según un fragmento del buscador; fórmula no vista en el original).
- Mauduit-Rivat resolvieron las preguntas de Gelfond sobre primos (ver fuentes/mauduit-rivat-2010-suma-cifras-primos.md) y Drmota-Rivat las de la suma de cifras de cuadrados (Acta Math. 203).
- Delange (1975) calculó la media de la suma de cifras (según fragmento).

## Cifras
- Ninguna verificada en el original.

## Opiniones o interpretaciones del autor
- Ninguna extraída.

## Relevancia para el proyecto (derivación del asistente)
- Σ d_i^k es fuertemente q-aditiva (aditiva sobre cifras): S_k(q^e·a + b) = S_k(a) + S_k(b) para b < q^e. Esto es exactamente el "lema de alineación" de H6 (informes/definiciones-formales.md, sección 9). Las simetrías de H6 son consecuencia de q-aditividad más el lema L1 (complemento), no una ley nueva.
- La condición "m coprimo con q-1" de Gelfond es el caso opuesto al del proyecto, que trabaja con m = b-1, justo el caso degenerado donde S_1 mod m es n mod m.
- El producto de cifras NO es fuertemente q-multiplicativo en sentido estricto: con P(0) = 0 falla f(a·q^k) = f(a) (por ejemplo P(10) = 0 ≠ P(1) = 1 en base 10). Sí cumple P(a·q^k + b) = P(a)·P_k(b) si b se escribe con k cifras rellenas con ceros, que es lo que usa H18(c). (Corrección del verificador, 2026-12-11.)

## Fiabilidad
**Media** (definiciones coherentes en varias fuentes secundarias, sin lectura de las primarias).
