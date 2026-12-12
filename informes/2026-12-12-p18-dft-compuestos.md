# P18: la DFT del cuadrado védico con m compuesto (informe de resultados)

- **Fecha:** 2026-12-12.
- **Rama:** `investigacion/p18-dft-refinamiento-compuestos`.
- **Estado:** teoremas VERIFICADOS; genericidad (C1–C3) CONFIRMADA con datos nuevos pero **sin demostrar** (conjeturas).
- **Definiciones y demostraciones:** `informes/definiciones-formales.md` §13 (m primo) y §14 (m compuesto).
- **Verificaciones:** `informes/2026-12-12-verificacion-h23.md` y `informes/2026-12-12-verificacion-p6.md`.
- **Informe previo del que parte:** `informes/2026-12-11-p11-espectro-cuadrado-vedico.md` (C2′).

## 1. Contexto

### Pregunta

P11 demostró (C2′) que, si m = p es primo ≥ 7, la DFT 2D del cuadrado védico toma p − 1 valores distintos fuera del origen y de los ejes. **¿Qué pasa si m es compuesto?** En concreto:

1. ¿De qué depende el valor F(a, c)?
2. ¿Cuántos valores distintos hay y cuándo coinciden?
3. ¿Se heredan los casos excepcionales de los módulos pequeños (m = 3 y m = 5)?
4. ¿Es nuevo, y sirve para algo frente a un método de referencia?

Además, el informe recoge el **refinamiento P6 de C2′**, que en P11 era una hipótesis confirmada en 15 primos y ahora es un teorema.

### Objetos (de §13 y §14)

- V0[i][j] = (i·j mod m), ω = e^{−2πi/m} y F(a, c) = Σ_{i,j} V0[i][j]·ω^{a·i + c·j}.
- **Clase de un par (a, c):** g = mcd(a, c, m) y t = (a/g)(c/g) mod m/g. Sea n₀ = m/g.
- **Valores primitivos:** H_n(r) = Σ_{u ∈ U_n} η_n^{r·ū}/(η_n^u − 1), con η_n = e^{−2πi/n}, U_n = (Z/n)^× y ū = u⁻¹ mod n.
- **Notación F[g, t]:** el valor de F en la clase (g, t), es decir, F(g, g·t). Con g = 1, F[1, t] = F(1, t).
- «m genérico» significa que F toma exactamente σ(m) valores distintos (uno por clase).

### Alcance

- Dentro: la fórmula de F por clases, sus identidades (T1, LD, herencia, R, P3p, P5q), la genericidad y el refinamiento P6.
- Fuera: aplicaciones, la prueba de C1–C3 y la lectura de la literatura relacionada que no se ha podido leer (§5).

## 2. Método

1. **Exploración (no confirmatoria)**, m = 2..60: `scripts/p18_exploracion_compuestos.py` (commit 4952456). De ahí salieron los patrones.
2. **Teoremas:** T1, LD, herencia, R, P3p, P5q y λ(n) ≤ 2 ⇒ H_n racional, demostrados en §14.
3. **Preregistro de H23:** commit f391dad y etiqueta `prereg/h23`. Contiene el script con las predicciones, el dominio (49 módulos, todos con m > 60) y las semillas. Los m > 60 no se habían usado antes para valores de F.
4. **Experimento:** commit bda71a2, que solo añade los dos CSV. `git diff f391dad bda71a2 -- scripts/` no muestra cambios.
5. **Verificación independiente:** commit e1b35ab, con scripts en `verificacion/2026-12-12-h23/`. Usó PARI, FLINT, gmpy2, huellas mod ℓ y Wolfram.

Un patrón hallado al explorar se confirma con datos no usados para hallarlo (regla 2). Por eso H23 usa solo m > 60.

## 3. Hallazgos con fuentes

### 3.1 VERIFICADOS (demostrados y comprobados)

Fuente de todos: `informes/definiciones-formales.md` §14 y `informes/2026-12-12-verificacion-h23.md`.

**T1. F solo depende de la clase (g, t).** VERIFICADO.

F(a, c) = m²·Σ_{n₀ | n | m, n > 1} H_n(t·(n/n₀)²)/n + [g = m]·m²(m−1)/2.

- Hay σ(m) clases: cada g | m aporta m/g valores de t.
- *Intuición.*
  1. La función x ↦ (x mod m) es una «diente de sierra». Su transformada de Fourier vale m/(ω^s − 1) para s ≢ 0 (y m(m−1)/2 para s = 0).
  2. Al sustituir V0[i][j] = (i·j mod m), F pasa a ser una suma de esos coeficientes por sumas de caracteres sobre las soluciones de s·i ≡ c (mod m).
  3. Esas sumas de caracteres solo «ven» los divisores comunes de a, c y m. Todo lo demás se reabsorbe con cambios de variable.
  4. Lo que sobrevive es g y el producto (a/g)(c/g) módulo m/g, es decir, t.
- Las clases son **más gruesas** que las órbitas de las simetrías de §13 (i). Por ejemplo, m = 10 tiene 19 órbitas y 18 clases, y m = 30 tiene 85 y 72.
- Con m = p primo, T1 se reduce a F(a, c) = F(a·c), como en P11.
- Comprobado exactamente en Z[ζ_m] (suma directa frente a fórmula) en m = 2..60, y la constancia en los m² pares de cada m, con 0 discrepancias. El verificador lo repitió con `fft2` y PARI, y la constancia mod ℓ en los m² pares de los 49 módulos (0 fallos).

**LD. Relación de distribución.** VERIFICADO. Sea n = q·n′, con q primo y n′ > 1.

- Si q ∤ n′: H_n(q·s) = q·H_{n′}(s) − H_{n′}(q̄·s), con q̄ = q⁻¹ mod n′.
- Si q | n′: H_n(q·s) = q·H_{n′}(s).
- Además, H_n(0) = −φ(n)/2.
- *Intuición.* Es la versión de estas sumas de la identidad Σ_k 1/(y·ζ_q^k − 1) = q/(y^q − 1). Las q elevaciones de una unidad de nivel n′ a nivel n se suman en una sola. Si q ∤ n′, una de las elevaciones no es unidad, y hay que restarla, y de ahí sale el término H_{n′}(q̄·s). Si q | n′, todas son unidades y no se resta nada.
- *Por qué H_n(0) = −φ(n)/2.* Cada sumando 1/(z − 1), con |z| = 1 y z ≠ 1, tiene parte real −1/2. La suma total es real, porque U_n es cerrado por u ↦ −u.

**Corolario de herencia.** VERIFICADO. Si g es libre de cuadrados, mcd(g, n₀) = 1 y n₀ > 1:

F[g, t] = (m²/n₀)·Σ_{e | g} (φ(g/e)/(g/e))·H_{n₀}(e·t).

- *Intuición.* Los valores de nivel n₀·k se obtienen de los de nivel n₀ por una inducción sobre los primos de k con LD, más Σ_{f|N} μ(f)/f = φ(N)/N. Todo el nivel superior queda expresado con H_{n₀}.
- Consecuencia: una coincidencia H_{n₀}(t₁) = H_{n₀}(t₂) que se conserva al multiplicar por cada e | g pasa al nivel g.
- Las hipótesis son necesarias: la identidad falla con n₀ = 2 y k = 2, y hay 5012 fallos numéricos fuera de ellas.

**R. Reflexión y antiperiodicidad.** VERIFICADO.

- Si t ∈ U_n, H_n(t) + H_n(−t) = −μ(n).
- Si n es par, H_n(r + n/2) = −H_n(r), porque ū es impar y η_n^{(n/2)·ū} = −1.
- Corolario: si m es par y t ∈ U_m, F[1, m/2 − t] = F[1, t] + m·μ(m).
- Por tanto, **si m es par y μ(m) = 0, m no es genérico** (con m ≥ 8): las clases [1, t] y [1, m/2 − t] son distintas y tienen el mismo valor.

**P3p. Herencia del cero de p = 3.** VERIFICADO. Sea m = 3p, con p primo ≠ 3.

- Si p ≡ 1 (mod 3): F[p, 2] = F[1, 2p] = 0.
- Si p ≡ 2 (mod 3): F[p, 2] = F[1, p] = 3p².
- *Intuición.* Con H_3(1) = 1, H_3(2) = 0 y H_3(0) = −1, el corolario da F[p, t] = 3p²·[H_3(t)(1 − 1/p) + H_3(p·t)]. Con t = 2, el segundo término depende de si p·2 ≡ 2 o 1 (mod 3), y el primero vale 0. El cero de P11 (iii) se «hereda» a nivel 3p.

**La trampa del par (p, 2) frente a la clase [p, 2].**

- El *par* (p, 2) tiene g = mcd(p, 2, 3p) = 1, así que pertenece a la clase **[1, 2p]**, no a [p, 2].
- Ejemplo, m = 69 = 3·23 (23 ≡ 2 mod 3):
  - F(23, 2) = −69 (el par, de la clase [1, 46]);
  - F[23, 2] = 3·23² = 1587 (la clase).
- Con la lectura de par, P3p parecía falso. La notación F[g, t] lo resuelve. El enunciado preregistrado escribía «F(p, 2)», pero aclaraba que las clases se evalúan en los representantes (g, g·t), es decir, es la lectura de clase.

**P5q. Herencia de la excepción de p = 5.** VERIFICADO. Sea m = 5q, con q primo ≡ ±1 (mod 5). Entonces:

- F[q, 1] = F[q, 2] y F[q, 3] = F[q, 4];
- F[1, q] = F[1, 2q] y F[1, 3q] = F[1, 4q].
- *Intuición.* De partida, H_5(1) = H_5(2) (la excepción de H17-C2) y H_5(t) + H_5(−t) = 1 (R). Con q ≡ ±1, multiplicar por q manda t a ±t y preserva esos pares. Con q ≡ ±2 mezcla {1, 2} con {3, 4}, y la herencia se rompe: m = 35 y m = 10 son genéricos.

**λ(n) ≤ 2 ⇒ H_n(r) ∈ Q.** VERIFICADO.

- Se tiene σ_k(H_n(r)) = H_n(k²·r) para el automorfismo σ_k de Q(ζ_n).
- Si λ(n) ≤ 2, entonces k² ≡ 1 (mod n) para todo k ∈ U_n. Todo automorfismo fija H_n(r), así que es racional.
- Esto explica que los múltiplos de 8 colapsen tanto (m = 24: 14 valores para 60 clases).

**Refinamiento P6 de C2′ (m = p primo).** VERIFICADO como teorema para **p ≥ 7** (`informes/2026-12-12-verificacion-p6.md`).

2F(t) − p ≡ −(p/6)·t·(π² − π³) (mod 𝔮^{p+3}).

- Aquí 𝔮 es el primo sobre p en Z[ζ_p], π = ζ − 1 y t es un representante entero (el resultado no depende de él).
- *Esquema de la prueba:*
  1. Con ζ = 1 + π, se tiene G(ω⁻¹) ≡ −π + π²/2 (mod π³), y por tanto G(ω⁻¹)² ≡ π² − π³ (mod π⁴). En realidad G(ω⁻¹) ≡ −log(1 + π) coeficiente a coeficiente.
  2. El término a = 1 de L3 es G(χ)² (no G(χ)·G(χ̄)), con c_{ω⁻¹} = p·u, u ≡ −1/12 (mod p). Da −(p/6)·t·(π² − π³) módulo 𝔮^{p+3}.
  3. El resto de términos tienen valoración ≥ p + 3 (justo en el borde si p = 7).
- La cota v(G(ω^{−a})) ≥ a sale del argumento binomial, sin Stickelberger.
- **Fuera del dominio:** en p = 5, la valoración es 6 = p + 1 (falla el paso 3). En p = 3 vale 2.
- Verificado por cuatro vías en p = 7..31 y todo t (194 pares): PARI p-ádico, `nfeltval`, FLINT y Wolfram (p ≤ 17).
- **Optimalidad:** la valoración de 2F(t) − p + (p/6)·t·(π² − π³) es exactamente p + 3 para p ≥ 7, **salvo p = 11, donde es p + 4**. Los datos están VERIFICADOS en p = 7..31, y coinciden con H20 (v = p + 3 en 53..113). La explicación general es solo un esbozo (§3.4).

### 3.2 CONFIRMADOS sin demostrar (conjeturas C1–C3 de H23)

Estado: **CONFIRMADAS con datos nuevos y sin demostrar** (regla 4: una coincidencia del 100 % en una muestra no es una demostración). Se evalúan con la vía directa (suma por definición).

| Conjetura | Enunciado (dominio) | Dominio de prueba | Resultado |
|---|---|---|---|
| C1 | m impar con mcd(m, 30) = 1, o m = 2k con k impar libre de cuadrados, mcd(k, 30) = 1 y k ≥ 7, **con m > 1**: hay σ(m) valores distintos y ninguna clase vale 0 | 28 módulos: 77, 91, 119, 121, 133, 143, 161, 169, 187, 343, 1001 y 17 pares 2k con 31 ≤ k ≤ 97 | cumple en 28/28 |
| C2 | m = 3p, p ≥ 7 primo: exactamente un grupo de coincidencias y σ(m) − 1 valores. Con p ≡ 1: {[p, 2], [1, 2p]}, valor 0; con p ≡ 2: {[p, 2], [1, p]}, valor 3p² y sin ceros | 10 módulos, p = 23..61 (4 con p ≡ 1 y 6 con p ≡ 2) | cumple en 10/10 |
| C3 | m = 5q, q ≥ 7 primo: sin ceros. Si q ≡ ±2, m genérico; si q ≡ ±1, exactamente los cuatro pares de P5q (σ(m) − 4 valores) | 8 módulos, q = 13..41 (4 con q ≡ ±1 y 4 con q ≡ ±2) | cumple en 8/8 |

- **C1 se lee con m > 1.** En m = 1, F(0, 0) = 0 y la lectura literal («ninguna clase vale 0») falla. Es un caso trivial. No se toca el preregistro (regla 1); la salvedad consta en la verificación y en el grafo. Ninguno de los 28 módulos de C1 en el dominio de prueba es m = 1.
- Los tres dominios de las conjeturas son disjuntos (3 ∤ m y 5 ∤ m; 3 | m; 5 | m).
- Los teoremas T1, TR, T3p y T5q se cumplen de forma exacta en los 49 módulos del dominio completo (28 + 10 + 8 + 3 con C_R = {98, 100, 104}).
- Regla 3 (modelo nulo): no se aplica ninguno, porque las afirmaciones son exactas y deterministas. La única aleatoriedad es la muestra de pares de T1(c) (semilla 23, 2 000 pares por módulo con m > 100).

### 3.3 Dato de la exploración (m = 2..60), ya explicado por los teoremas

- Son genéricos exactamente: 3, los primos ≥ 7, los 2p con p ≥ 5, 35 y 49. Esto es un recuento de los datos de la exploración, no una demostración.
- Los ceros solo aparecen si 3 | m o 4 | m: m = 3p con p ≡ 1 (mod 3) (clases [p, 2] y [1, 2p]) y m = 4p (clases (2, p) y (2p, 1)).
- Todos los no genéricos son múltiplos de 3, 4 o 5, o m = 2 o m = 5. Los casos 3p, 5q y «par con μ = 0» los explican P3p, P5q y R, y el colapso de los múltiplos de 8 se apoya en λ(n) ≤ 2. Las fuentes no dicen que esto cubra todos los no genéricos (por ejemplo, 9, 25 o 4p); trátalo como no explicado por completo.
- Control: m = 49 = 7² es genérico (σ = 57 valores), y m = 35 también.

### 3.4 Información adicional del verificador (no confirmatoria)

⚠ Esta parte no cuenta como confirmación: el verificador la calculó después, sobre dominios que van más allá de los preregistrados.

- **m ≤ 60:** los módulos genéricos son exactamente los de §3.3.
- **m = 2k con k no libre de cuadrados** (18, 50, 98, 242, 338): ninguno es genérico, como predice R, y ninguno tiene ceros.
- **C1 resiste** en los 195 módulos de su dominio con 1 < m ≤ 500 y en m = 539, 1309 (1 728 valores) y 2002 (4 032 valores). Solo falla m = 1.
- **C2 y C3** se cumplen con p y q de 7 a 109.
- **⚠ DUDOSO: la explicación general de la optimalidad v = p + 3.** Es un esbozo del verificador, pendiente de revisión. Los datos en p = 7..31 son VERIFICADOS. Lo esbozado:
  - En p = 11 es p + 4 porque el término siguiente, −(11p/72)·t·π⁴, se anula (11/12 ≡ 0).
  - En p = 7 también contribuye el término a = p − 2, con coeficiente 2(t + t⁻¹) ≢ 0 (mod 7).

## 4. Análisis

### 4.1 Qué cuenta cada pieza

| Pieza | Papel | Dónde se usa |
|---|---|---|
| T1 | Reduce F a σ(m) valores (una fórmula por clases) | Todo |
| LD | Relaciona el nivel q·n′ con el nivel n′ | Corolario, P3p, P5q |
| Herencia | Lleva una coincidencia del nivel n₀ al nivel g·n₀ | P3p, P5q |
| R | Fuerza coincidencias si m es par y μ(m) = 0 | No genericidad de 2k con k no libre de cuadrados |
| λ(n) ≤ 2 | Fuerza racionalidad y colapso en m = 24, 48… | Múltiplos de 8 |
| P6 | Orden siguiente de la valoración en m = p | Distinción de valores y optimalidad |

### 4.2 Resultados de H23 (49 módulos nuevos)

Fuente: `datos/p18_h23_resumen.csv` y `datos/p18_h23_coincidencias.csv`. Script: [`scripts/p18_h23_compuestos.py`](../scripts/p18_h23_compuestos.py).

| Familia | Módulos | Resultado observado |
|---|---|---|
| GEN (C1) | 28 | valores = σ(m) en todos, sin ceros |
| 3P (C2) | 10 | σ(m) − 1 valores; con p ≡ 1 (31, 37, 43, 61: m = 93, 111, 129, 183) hay un cero doble; con p ≡ 2, sin ceros |
| 5Q (C3) | 8 | q ≡ ±2: σ(m) valores; q ≡ ±1 (95, 145, 155, 205): σ(m) − 4 valores |
| R | 3 (98, 100, 104) | coincidencias por reflexión (TR en los 20 m pares del dominio, 1 178 valores de t, todo exacto) |

Ejemplos concretos, del CSV:

- m = 93 (p = 31 ≡ 1): σ = 128, 127 valores, y el grupo {(1, 62), (31, 2)} vale 0.
- m = 69 (p = 23 ≡ 2): σ = 96, 95 valores, y el grupo es {(1, 23), (23, 2)}.
- m = 95 (q = 19 ≡ −1): σ = 120, 116 valores. Los cuatro pares de P5q coinciden.
- m = 1001 = 7·11·13: σ = 1344, 1344 valores distintos (tiempo 57.9 s).

### 4.3 Reproducción

- Núcleo: [`scripts/p18_nucleo.py`](../scripts/p18_nucleo.py) (aritmética exacta en Z[ζ_m] con python-flint).
- Exploración: [`scripts/p18_exploracion_compuestos.py`](../scripts/p18_exploracion_compuestos.py).
- H23: [`scripts/p18_h23_compuestos.py`](../scripts/p18_h23_compuestos.py).
- No hay figuras en este informe. Las tablas son las de arriba y los CSV.

### 4.4 Novedad y utilidad (regla 9)

**¿Es nuevo?** No se halló precedente, pero con **fiabilidad baja como prueba de ausencia** (`fuentes/busquedas-p18-novedad-resultados-negativos.md`: unas 18 consultas en arXiv y web, sin acceso a MathSciNet, zbMATH, MathOverflow ni libros). No se encontró:

1. Una fórmula cerrada para la DFT 2D de ij mod m en términos de (g, t). Lo más cercano es Shi 2026 (DFT aditiva por filas, con el mismo núcleo 1/(η − 1) con inverso).
2. La suma H_n(r) con nombre propio. Los precedentes son Vasyunin (V(r/b) = −c₀(r̄/b)) y Maier–Rassias (mecanismo, no fórmula).
3. Una relación de distribución del tipo H_{qn′}(qs) = q·H_{n′}(s) − H_{n′}(q⁻¹s). Lo más próximo es Dedekind–Knopp (Hecke) para s(h, k).
4. La conjetura «mcd(m, 30) = 1 ⇒ σ(m) valores distintos» ni un recuento σ(m). Para módulos compuestos no se halló ningún enunciado de «todos distintos» en sumas de Kloosterman.

Posibles precedentes **citados y no leídos**: Lewis–Zagier (arXiv 1903.09470, determinantes de matrices de cotangentes), Beck (math/0112077), Akatsuka–Murakami (2402.14216), Kovalenko–Derevyanko (1811.04399). No se puede afirmar que no contengan relaciones de distribución o sumas con inverso.

**¿Sirve para algo?** No hay ninguna aplicación medida contra un método de referencia. Lo que se puede decir:

- Los métodos establecidos que explotan la misma estructura multiplicativa son Rader, Good–Thomas y las matrices de Paley (como en P11). Aquí no se ha comparado nada con ellos.
- **Utilidad: ninguna demostrada.** Es una pregunta abierta si hay alguna aplicación (por ejemplo, para algoritmos de DFT de matrices con estructura multiplicativa o para códigos). No se ha medido y no se afirma.

## 5. Recomendación

1. **¿De qué depende F?** Solo de la clase (g, t). T1 lo demuestra, y está VERIFICADO. Confianza: alta.
2. **¿Cuántos valores y cuándo coinciden?** Hay σ(m) clases. Las coincidencias exactas están demostradas en tres familias: m par con μ(m) = 0 (R), m = 3p (P3p) y m = 5q con q ≡ ±1 (P5q). Confianza: alta para esas familias.
3. **¿Es genérico el resto?** C1–C3 se cumplen en el dominio de prueba (49 módulos de H23, y 195 + 3 más del verificador, estos no confirmatorios), pero no están demostradas. Recomiendo tratarlas como **conjeturas**. Confianza: media-alta en C1–C3 como enunciados; baja como teoremas.
4. **¿Refinamiento P6?** Es un teorema para p ≥ 7. Confianza: alta. La optimalidad v = p + 3 (salvo p = 11) tiene datos verificados (p = 7..31, más H20 en 53..113), pero explicación solo esbozada. Confianza: media.
5. **¿Es nuevo y útil?** No hay precedente hallado, con fiabilidad baja como prueba de ausencia. Utilidad no demostrada. Confianza: baja en novedad, y sin base para afirmar utilidad.

La decisión de cuál es el siguiente paso (probar C1–C3, leer Lewis–Zagier o abandonar la línea) la toma el usuario. Mi sugerencia: leer Lewis–Zagier primero, porque aclara si la novedad se sostiene.

## 6. Riesgos

### Supuestos

- Las comprobaciones exactas tratan F como elemento de Z[ζ_m] reducido módulo Φ_m. Si el código del núcleo tuviera un error sistemático, afectaría a la exploración y a H23 por igual. Lo mitiga que el verificador rehizo los resultados por PARI, FLINT y huellas mod ℓ, con código propio.

### Limitaciones de los datos

- Las conjeturas C1–C3 se apoyan en dominios finitos y concretos. Las cuatro familias están elegidas, no son una muestra aleatoria.
- La constancia de F en las clases se comprobó en todos los pares solo para m ≤ 100. Para m > 100 la muestra de T1(c) es de 2 000 pares con semilla 23, que no cubre las clases grandes en m = 1001; lo cubre la comprobación mod ℓ del verificador.
- T1a (hay σ(m) clases) es tautológica en el código de H23. El verificador recomienda sustituirla por una prueba de realización.
- Que el experimento se ejecutara una sola vez no se puede comprobar. Los tiempos son coherentes.
- El grep de «m > 60 no usado» no detecta cálculos no commiteados.

### Errores detectados y corregidos

- **Notación de clase.** Escribir «F(p, 2)» para el valor de la clase [p, 2] se confundía con el par (p, 2), y con esa lectura P3p es falso si p ≡ 2 (en m = 69, F(23, 2) = −69). Corregido con F[g, t].
- **T1, paso 4:** debía decir «si y solo si d | c», y solo contribuyen los d | g.
- **Corolario de herencia:** era una inducción con LD y no una «inversión de Möbius».
- **P6:** el término a = 1 es G(χ)², no G(χ)·G(χ̄) (que vale χ(−1)·p). Dentro del ítem P6, ω era el carácter de Teichmüller y en «Objetos» es la raíz de la unidad.
- **H17-C2** (P11) se refutó en p = 5, y eso sigue siendo cierto.
- **Cifras del preregistro.** El mensaje del commit prereg decía 46 módulos y omitía C_R. La cifra correcta es 49 = 28 + 10 + 8 + 3; el script y el nodo del grafo estaban bien.
- **Docstring de `p11_h20_c2prima.py`:** da al revés el recuento de primos de H20 (8 con p ≡ 1 y 7 con p ≡ 3 (mod 4)).

### Fuentes débiles

- La búsqueda de novedad (`fuentes/busquedas-p18-novedad-resultados-negativos.md`) es de fiabilidad **baja** como prueba de ausencia.
- Shi 2026 es un preprint y los demás precedentes se han visto solo por el abstract.

### Preguntas abiertas

1. Demostrar C1–C3 (una prueba de genericidad para m con mcd(m, 30) = 1). Hace falta separar los valores H_n(r) para varios n a la vez.
2. Leer Lewis–Zagier (arXiv 1903.09470) y Beck (math/0112077).
3. Explicar todos los no genéricos. Falta una explicación unificada para 4 | m, 8 | m y los casos con varios factores 3 y 5.
4. Demostrar la optimalidad de P6 (v = p + 3 salvo p = 11) y revisar el esbozo.
5. ¿Hay alguna aplicación medida frente a Rader, Good–Thomas o Paley? Sin respuesta; no se ha intentado medir.

## 7. Reproducibilidad

| Elemento | Ruta o identificador |
|---|---|
| Exploración | `scripts/p18_exploracion_compuestos.py` (commit 4952456) y `datos/p18_exploracion_compuestos_{resumen,coincidencias}.csv` |
| Núcleo de cálculo | `scripts/p18_nucleo.py` |
| Preregistro H23 | `scripts/p18_h23_compuestos.py`, commit f391dad, etiqueta `prereg/h23` |
| Experimento H23 | commit bda71a2; `datos/p18_h23_resumen.csv` y `datos/p18_h23_coincidencias.csv` |
| Verificación H23 y §14 | commit e1b35ab; `verificacion/2026-12-12-h23/` (PARI, FLINT, gmpy2, mod ℓ, Wolfram) |
| Verificación P6 | `verificacion/2026-12-12-p6/` (PARI p-ádico, `nfeltval`, FLINT, sympy, Wolfram) |
| Demostración P6 en el texto | `informes/definiciones-formales.md` §13 (commit 09c547b) |
| Semillas | 23 (muestra de T1(c), `SEMILLA + m`, 2 000 pares si m > 100); la exploración no tiene aleatoriedad |
| Versiones | las de `verificacion/2026-12-12-h23/versiones.log` y `verificacion/2026-12-12-p6/versiones.log`; las de la exploración no se han verificado aquí |
| Pruebas de calidad | ruff, pyright y pytest (220 pasados), según el verificador |

## Fuentes

1. `informes/definiciones-formales.md` §13 y §14. Proyecto, 2026. Fiabilidad: alta para lo VERIFICADO.
2. `informes/2026-12-12-verificacion-h23.md`. Agente verificador, 2026. Alta.
3. `informes/2026-12-12-verificacion-p6.md`. Agente verificador, 2026. Alta.
4. `fuentes/busquedas-p18-novedad-resultados-negativos.md`. Agente investigador, 2026-12-12. Baja como prueba de ausencia.
5. `scripts/p18_h23_compuestos.py`, `datos/p18_h23_resumen.csv`, `datos/p18_h23_coincidencias.csv`. Proyecto, 2026. Alta.
6. `scripts/p18_exploracion_compuestos.py`, `datos/p18_exploracion_compuestos_resumen.csv`. Proyecto, 2026. Media (exploración, no confirmatoria).
7. Lewis, D. y Zagier, D., *Cotangent sums, quantum modular forms, and the generalized Riemann hypothesis*, arXiv:1903.09470. No leído; solo abstract.
8. Shi, 2026 (preprint sobre el rango de V0 y la DFT aditiva por filas). Citado desde `fuentes/` del proyecto; no releído para este informe. Fiabilidad: media-baja (preprint).

Ids de nodos del grafo: no se ha consultado el grafo para este informe; se usa el id del nodo H23 que figura en el script, `hipotesis:h23-dft-compuestos-clases-genericidad`, y `hipotesis:h20-c2prima-valores-dft-distintos` (H20).
