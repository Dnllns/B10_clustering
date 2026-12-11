# Verificación de P12 / H18: reducción por bloques de la supermatriz (2026-12-11)

**Qué se verifica.** La exploración `scripts/p12_reduccion_bloques_exploracion.py` (solo b = 10), el preregistro `prereg/h18` (`scripts/p12_h18_reduccion.py`) y el experimento `exp(p12)` (`datos/p12_h18_reduccion.csv`, 81/81).
**Verificador:** agente `verificador`, sin escribir en el proyecto. Sus scripts están en `verificacion/2026-12-11-p12/`.
**Versiones:** Python 3.12.3, numpy 2.5.5, PARI/GP 2.15.4 y Wolfram.
**Origen de la línea:** intuición del usuario (`fuentes/aporte-usuario-reduccion-fractal-2026-12-11.md`).

## Veredicto

**H18 queda VERIFICADA en sus cuatro partes.** (a), (b) y (c) son congruencias módulo m = b − 1 y (d) es una igualdad exacta de recuentos. Se reprodujeron por cuatro vías independientes:

- una reimplementación propia en Python puro;
- PARI/GP;
- Wolfram por fuerza bruta;
- la comparación con el código vectorizado.

Las cinco demostraciones están completas para b ≥ 2. **No es nueva**: es un corolario de la q-aditividad (Gelfond) y de los conjuntos de cifras prohibidas (Maynard 2019, §1; Abram–Lagarias). **No tiene utilidad demostrada** frente a ningún método de referencia (regla 9).

## Tabla de resultados

| resultado | etiqueta | método | motivo o discrepancia |
|---|---|---|---|
| La etiqueta `prereg/h18` es anterior al experimento | VERIFICADO | Fechas del objeto etiqueta, del reflog y del CSV | Orden: commit prereg 66424d8 → etiqueta → CSV → commit exp edec971. |
| El script es idéntico en `prereg/h18` y en HEAD | VERIFICADO | `git diff` | 0 líneas. El commit exp solo añade el CSV. |
| La predicción del grafo no ha cambiado | VERIFICADO | Nodo JSON en 4 versiones | Es idéntico en el commit prereg, en el commit exp y en el árbol, y no existe antes. |
| Las bases de confirmación excluyen la 10 | VERIFICADO | Código | `BASES = [4..9, 11, 12, 13]`. |
| El código solo se probó con b = 10 antes del preregistro | VERIFICADO (con límite) | Contenido del commit y mtimes | `--ejecutar` exige el nodo del grafo, que no existía antes del commit prereg. Git no puede excluir ejecuciones sueltas. |
| Dominio y coherencia | VERIFICADO con matiz | Recálculo | El dominio declarado es el de prueba. El de validez teórica (k ≥ 1, n0 = 0, w = h = b, offset = b², W = b² en el nivel 2, c ≥ 1 en (c)) quedaba implícito. |
| (a) niveles 1 y 2 | VERIFICADO | Demostración; Python independiente (9 bases × k = 1, 2, 3); PARI (b = 4…7) | 0 violaciones. Solo 3 de los 27 casos (k = 2 en b = 4, 7 y 13) prueban un K ≠ 0. |
| (b) ley afín con f = id | VERIFICADO | Demostración; Python independiente (36 casos) | 0 violaciones. Es una consecuencia trivial de RB⁺ ≡ id (mod m). |
| (c) producto con c ≥ 1 | VERIFICADO | Demostración; Python independiente | 0 violaciones. Era necesario excluir c = 0: R(0) = m/2 si b ≡ 1 (mod 4). |
| (d) recuentos de cajas | VERIFICADO | Conteo; Python; PARI (b = 4…9); Wolfram (b = 3…6) | Igualdad exacta. |
| Reducción vectorizada frente a celda a celda | VERIFICADO | 327 972 bloques y 42 247 860 celdas | 0 discrepancias. |
| El CSV se reproduce | VERIFICADO | Copia de `prereg/h18` | Idéntico byte a byte. |
| La dimensión por nivel tiende a 2·log m/log b | VERIFICADO con precisión | Fórmula general y Wolfram (`Limit`) | N_L(b^s) = A_n·mⁿ + A_n + [s ≥ 1], con A_n = Σ_{r=1..n} m^r y n = L − s. El cociente tiende a m². El preregistro solo daba el caso L = 3. |
| Novedad de (d) y de la dimensión | NO ES NUEVO | Fuentes | Maynard 2019 §1: #{n < X sin una cifra} ≍ X^{log(q−1)/log q}. El caso 2D es el producto de dos de estos conjuntos (y Abram–Lagarias, Teorema 1.1). |
| Conclusión negativa de la exploración («la dimensión de los ceros es igual a la del nulo») | **ERRÓNEO en la justificación; la conclusión se sostiene** | Nulo con 500 semillas (`nulo_dim.py`) | Los 4 valores observados caen **fuera** del IC95 del nulo. Por ejemplo, id 1,548 frente a [1,558, 1,568] y producto 1,948 frente a [1,954, 1,955]. Además se midió la supermatriz ensamblada, no R, y con escalas que no son potencias de b. El argumento válido es analítico: un conjunto de densidad positiva o periódico tiene dimensión de cajas 2. |
| Valores descriptivos de RB⁻ | VERIFICADO | Implementación propia (b = 4…13) | 0,8125 / 1 / 0,6667 / 1 / 0,6094 / 1 / 1 / 0,5625 / 1 y 0,58 en b = 10. |
| Mensaje del commit exp: «en b = 13 llega al 100 %» | ERRÓNEO (menor) | CSV | Llega al 100 % en **todas** las bases impares: 5, 7, 9, 11 y 13. |
| Explicación candidata de RB⁻ («L(Σ) = m/2, 2L ≡ 0, R ≡ −T») | **ERRÓNEO** | Forma cerrada de Σ; desigualdades simbólicas en Wolfram | La primera cifra es L(Σ) = m/2 − 1, así que R = (m − 2 − T) mod m, con el ajuste único (α, β) = (m−1, m−2). Sí es correcto que R ≡ 2L(Σ) − T. |
| Convención del notebook al agrupar R | DUDOSO (convención no declarada) | Celda 75 del notebook | `reduce_matrix_list` agrupa con `row_len = w`, no con W. Las congruencias por celda no cambian, pero la agrupación del nivel 2 y la geometría de (d) usan W. |
| Ficha de Gelfond: «el producto de cifras es fuertemente q-multiplicativo» | ERRÓNEO (menor) | Definición | Con g(0) = 0 falla f(a·q^k) = f(a). |
| ruff, pyright y pytest | VERIFICADO | Copia limpia de HEAD | 106 tests; no había tests de P12 (se añaden). |

## Demostraciones

Notación: RB⁺(x) ≡ x (mod m), exp_k(n) ≡ S_k(n) y b ≡ 1 (mod m).

**(a), nivel 1.** Sea n = c·b² + l con l = i·b + j. Las cifras de n son las de c seguidas de (i, j) rellenados a dos cifras. Los ceros de relleno no suman, porque 0^k = 0 con k ≥ 1.
- S_k(n) = S_k(c) + i^k + j^k.
- R1 ≡ b²·S_k(c) + 2b·Σ_d d^k ≡ T1 + K_k.

**(a), nivel 2.** El índice de las celdas del bloque (P2, Q2) es c1 = P2·b³ + i·b² + Q2·b + j, cuyas cifras con relleno son (P2, i, Q2, j).
- R2 ≡ b²·(S_k(P2) + Q2^k) + 2b·Σd^k + b²·K ≡ T2 + 2K.
- Hace falta W = b².

**(b)** R ≡ Σ_{t<wh} (n0 + c·off + t) = wh·n0 + wh·off·c + wh(wh−1)/2, para cualquier disposición.

**(c)** Para c ≥ 1, P(c·b² + l) = P(c)·d₁(l)·d₀(l). Por tanto:
- R ≡ P(c)·(m(m+1)/2)².
- R = 0 ⇔ P(c) = 0 (basta tomar d₁ = d₀ = 1).
- El coeficiente vale m/2 si b ≡ 3 (mod 4) y 0 en los demás casos. Por eso R es binaria, salvo en b = 7 y 11, donde R ∈ {0, m/2, m} distingue la paridad de P(c).
- En c = 0 no hay relleno: R(0) = m/2 si b ≡ 1 (mod 4) y R(0) = m en los demás casos.

**(d)** Sea X el conjunto de los c ≥ 1 sin cifras 0, y A_r = m + … + m^r.
- **s = 1:** A₃(m³ + 1).
- **s = b:** (m + m²)m² + 1 + m + m².
- **s = b²:** m² + b.
- El +1 aparece solo con s ≥ 1, porque la celda c = 0 está vacía.

**Fractalidad.** Ninguna matriz finita tiene dimensión fraccionaria. La afirmación «dimensión 2·log m/log b» se refiere al límite reescalado a [0, 1]² del esqueleto en rejillas b^L × b^L, con W = b^L. Ese límite es C × C′, donde C es el conjunto de Cantor de cifras sin 0 y C′ = {0} ∪ ⋃_r b^{−r}·C. Es un resultado clásico.

## Correcciones y consecuencias

1. **RB⁻.** La explicación correcta es L(Σ) = m/2 − 1 en las bases impares, de donde R = (m − 2 − T) mod m. En las bases pares, L salta entre (m−3)/2 y (m−1)/2 en τ = (m−1)/2, y la ley es afín a trozos. Se preregistra como **H19** en bases nuevas (14–25).
2. **Exploración.** Se mantiene la conclusión negativa: fuera del esqueleto del producto no hay dimensión fraccionaria. El argumento correcto es analítico (densidad positiva implica dimensión 2), no la comparación con el nulo. No se reescribe la historia: esta corrección queda en este informe y en el mensaje del merge.
3. **Próximos preregistros.** Hay que declarar también el dominio teórico, no solo las bases de prueba, y la convención de agrupación (W frente a `row_len = w`).
4. **Fuentes.** Se corrige la frase de la ficha de Gelfond y se completa la ficha de Maynard con el exponente de §1.
5. **Tests.** Se añaden tests de P12: vectorizado frente a celda a celda, (d) en b = 4 y 5, y (c) con la celda c = 0.
