# Definiciones formales (P1): operaciones de B10_clustering generalizadas a base b

- **Fecha:** 2026-12-10
- **Responde a:** `pregunta:p1-formalizacion`. Enuncia `hipotesis:h6-explicacion-d-menos` y `hipotesis:h7-equivale-a-rueda`.
- **Fuentes:** `B10_clustering.ipynb` (celdas 5, 9, 12, 16, 23, 30, 59, 66, 73 y 120), `fuentes/notebook-b10-clustering.md` y `fuentes/resumen-proyecto-usuario-2026-12-10.md`.
- **Scripts:**
  - `scripts/p1_contraejemplos_h7.py`: definiciones y H7.
  - `scripts/p1_simetrias_preliminar_h6.py`: H6.
  - `scripts/p1_candidatas_seis_cifras.py`: transformación de seis cifras.
- **Estado:** pendiente del verificador. Todo lo que aparece como "comprobado" se ha comprobado de forma exhaustiva en rangos finitos, con aritmética entera exacta.

Notación: b ≥ 2 es la base y m := b − 1. Escribimos S_k(n) := Σ_i d_i^k, con k ≥ 1.

---

## 1. Cifras en base b

Para un entero n ≥ 1 existe un único L ≥ 1 y unas únicas cifras d_0, …, d_{L−1} ∈ {0, …, b−1}, con d_0 ≠ 0, tales que

  n = Σ_{i=0}^{L−1} d_i · b^{L−1−i}.

Aquí d_0 es la cifra **más significativa**, el mismo orden en que la recorre `str(n)` en el código. Por convención, la representación de 0 es (d_0) = (0), con L = 1. Los enteros negativos no están definidos: en el código, `str(n)` contiene '-' y `int('-')` lanza `ValueError`.

Relleno a e cifras: pad_e(n) es la tupla de longitud e (con n < b^e) que se obtiene añadiendo ceros a la izquierda. Los ceros no alteran S_k para k ≥ 1.

## 2. RB⁺_b (raíz digital; celda 5, `rb_10_addition`)

**Definición (código):** se suman las cifras en base b y se repite mientras el resultado sea mayor que m.

**Forma cerrada:**

  RB⁺_b(0) = 0,  RB⁺_b(n) = 1 + ((n − 1) mod m) ∈ {1, …, m} para n ≥ 1.

- Para n = 0 da 0.
- Para los múltiplos positivos de m da **m** (en base 10, da 9 y no 0). El valor 0 solo aparece con n = 0.

**Proposición.** RB⁺_b(n) ≡ n (mod m).

*Demostración.* Como b ≡ 1 (mod m), se tiene b^j ≡ 1, y por tanto n = Σ d_i b^{L−1−i} ≡ Σ d_i = S_1(n). Cada iteración de la suma de cifras conserva la clase módulo m. Si n ≥ 1, entonces S_1(n) ≥ 1, de modo que la iteración no llega nunca a 0. Además, S_1(x) < x para x ≥ b, así que el proceso termina en un valor de {1, …, m}, que es el único representante de la clase en ese conjunto. ∎

Comprobado: la versión iterativa coincide con la cerrada y se cumple la congruencia para n < b⁴, con b ∈ {8, 10, 12, 16}.

**Consecuencia:** RB⁺_b(x) es función de (x mod m) **y** de si x = 0. Este detalle del 0 es el que explica el "casi" 100 % (sección 9).

## 3. RB⁻_b (celda 9, `rb_10_subtraction`)

**Definición (código, con 9 sustituido por m):**

```
r ← d_0
para i = 1, …, L−1:
    r ← r − d_i
    mientras r < 0: r ← r + m
```

**Forma cerrada.** Sea S′ := Σ_{i≥1} d_i = S_1(n) − d_0.
- Si d_0 ≥ S′, entonces RB⁻_b(n) = d_0 − S′ ∈ {0, …, m}, **sin reducir**.
- Si d_0 < S′, entonces RB⁻_b(n) = (d_0 − S′) mod m ∈ {0, …, m−1}.

*Justificación.* Las sumas parciales decrecen. Mientras no sean negativas, r es exactamente d_0 menos lo ya restado. La primera vez que r < 0, el bucle lo lleva al representante de su clase en {0, …, m−1}. A partir de ahí, r ≤ m−1, y cada nuevo paso deja r en {0, …, m−1}, conservando la clase.

**Propiedades:**
- RB⁻_b(n) ≡ d_0 − S′ = 2·d_0 − S_1(n) (mod m).
- Rango real: {0, …, m}. El valor m aparece **solo** cuando n = m·b^j (en base 10: 9, 90, 900, …). En los demás casos, un valor ≡ 0 sale como 0. Por ejemplo, RB⁻(99) = 0 pero RB⁻(9) = RB⁻(90) = 9. Además, RB⁻(0) = 0.
- **No es función de n mod m.** Contraejemplo: RB⁻_10(2) = 2 y RB⁻_10(11) = 0, aunque 2 ≡ 11 (mod 9). El resultado depende de la cifra más significativa.
- No es la suma alterna. La suma alterna (Σ (−1)^i d_i, empezando por las unidades) sí es ≡ n (mod b+1). RB⁻ usa la **primera** cifra con signo + y todas las demás con signo −, así que no aporta información de divisibilidad por b+1.

Comprobado: el código literal coincide con la forma cerrada y con la congruencia para n < 10⁶ (b = 10) y para n < b⁵ (b = 8, 12, 16).

## 4. exp_k (celda 30)

**Código (b = 10):** `int("".join(str(d**k) for d in str(n)))`. Concatena, como cadena de texto, las representaciones decimales de d_i^k.

**Generalización natural a base b.** Sea rep_b(x) la cadena de cifras de x en base b, con rep_b(0) = "0". Entonces

  exp_{k,b}(n) := valor en base b de rep_b(d_0^k) ‖ rep_b(d_1^k) ‖ … ‖ rep_b(d_{L−1}^k).

Equivalentemente, exp_{k,b}(n) = Σ_i d_i^k · b^{λ_i}, donde λ_i es el número de cifras en base b de los bloques situados a la derecha del bloque i.

**Proposición.** RB⁺_b(exp_{k,b}(n)) ≡ S_k(n) (mod m).

*Demostración.* Como b^{λ_i} ≡ 1 (mod m), se tiene exp_{k,b}(n) ≡ Σ d_i^k = S_k(n), y se aplica la proposición de la sección 2. ∎

En consecuencia, RB⁺(exp_k(n)) **no depende de la concatenación**: solo depende de S_k(n) mod m y de si n = 0, porque exp_k(n) = 0 ⇔ n = 0 cuando k ≥ 1. Con RB⁻ no ocurre lo mismo: RB⁻(exp_k(n)) depende de la primera cifra de d_0^k, es decir, del texto concreto.

Comprobado:
- exp_{k,b}(n) ≡ S_k(n) (mod m) para b ∈ {8, 10, 12, 16}, k = 1…6 y n < b³;
- exp_{k,10} coincide con el código para n < 5000 y k = 1…6.

Casos borde:
- k = 0 da exp_0(n) = 11…1, porque en Python 0**0 = 1.
- La cifra 0 genera el bloque "0".
- No hay ceros a la izquierda cuando n > 0, porque d_0 ≥ 1.

## 5. Producto de cifras (celda 23)

P_b(n) := Π_i d_i. En particular, P_b(0) = 0, y P_b(n) = 0 si n tiene alguna cifra 0.

Se cumple RB⁺_b(P_b(n)) ≡ Π d_i (mod m), y RB⁺ da 0 **exactamente** cuando hay un cero entre las cifras. Por eso, en las imágenes del producto, el "color 0" marca los n con alguna cifra 0, y el color m corresponde a un producto ≡ 0 (mod m) no nulo.

El producto no es invariante por la sustitución d → m−d, porque no es aditivo. H6 no se aplica a P.

## 6. Sucesión, matriz y supermatriz (celdas 16, 59, 66, 73 y 120)

**Sucesión (`an_k`):** a_k(f, n, K) = (f(n), f(n+1), …, f(n+K−1)), y con argumentos f(·, args). En el código, `exp_k` recibe `args = (k,)`.

**Matriz.** Sean f: ℕ → ℕ, RB ∈ {RB⁺, RB⁻}, n_0 ≥ 0 y w, h ≥ 1. Se define M = M(f, RB, n_0, w, h) ∈ {0, …, m}^{h×w} por

  M[i][j] = RB(f(n_0 + i·w + j)),  0 ≤ i < h, 0 ≤ j < w.

El recorrido es por filas: n crece de izquierda a derecha y de arriba abajo. El notebook usa por defecto **n_0 = 0** (celdas 61, 68 y 115).

**Lista de bloques (`gen_matrix_list`):**

  B_c = M(f, RB, n_0 + c·offset, w, h),  c = 0, …, count−1.

**Supermatriz (`build_supermatrix`).** Con W = `clusters_wide` y H = `clusters_high`, el bloque (I, J) es B_{I·W + J}, colocado por filas. Como matriz única de tamaño (H·h) × (W·w):

  SM[I·h + i][J·w + j] = RB(f(n_0 + (I·W + J)·offset + i·w + j)).

Requisitos y avisos:
- Exige count ≥ W·H. Si count es menor, da `IndexError`; si es mayor, los bloques sobrantes se ignoran sin aviso.
- La supermatriz con offset = w·h **no** coincide con la matriz contigua de tamaño (H·h) × (W·w) salvo que W = 1.

**Reducción (`reduce_matrix`):** red(M) = RB(Σ_{i,j} RB(M[i][j])). Con RB⁺:
- red(M) ≡ Σ_{i,j} f(n_0 + i·w + j) (mod m);
- RB⁺ es idempotente sobre {0, …, m}, de modo que la doble aplicación no cambia nada.

Con RB⁻, red(M) no es congruente con nada sencillo en general. En la disposición alineada sí hay una ley exacta (H19, abajo).

**Reducción por bloques de la supermatriz (P12).** Estado: H18 VERIFICADA (`informes/2026-12-11-verificacion-p12.md`); H19 VERIFICADA en el dominio preregistrado y autómatas VERIFICADOS (`informes/2026-12-11-verificacion-h19-automatas.md`).

Disposición alineada: n_0 = 0, w = h = b y offset = b². El bloque c = I·W + J contiene los n = c·b² + l con 0 ≤ l < b². Se escribe R(c) = red(B_c), T(c) = RB(f(c)) y m = b − 1.

- **RB⁺∘exp_k (k ≥ 1):** R(c) ≡ T(c) + K_k (mod m), con K_k = 2b·Σ_{d<b} d^k. Al reducir otra vez en bloques b×b de R (con W = b²), el nivel 2 da T₂ + 2K.
  - Demostración: S_k(c·b² + l) = S_k(c) + S_k(l), con l rellenado a dos cifras (q-aditividad).
- **f = id, cualquier disposición:** R ≡ wh·n_0 + wh·off·c + wh(wh−1)/2 (mod m).
- **Producto, para c ≥ 1:**
  - R ≡ P(c)·(m(m+1)/2)² (mod m), y R = 0 ⇔ P(c) = 0.
  - El coeficiente vale m/2 si b ≡ 3 (mod 4) y 0 en otro caso. Por eso, en esas bases, R distingue la paridad de P(c).
  - En c = 0 no hay relleno: R(0) = m/2 si b ≡ 1 (mod 4) y R(0) = m en otro caso.
  - El esqueleto {P(c) ≠ 0} reescalado a [0, 1]² tiende a C × C′ (C = Cantor de las cifras sin 0), de dimensión 2·log m/log b. Ninguna matriz finita tiene dimensión fraccionaria. Es conocido: Maynard 2019 §1; Abram–Lagarias, teorema 1.1.
  - Recuento exacto de cajas en la rejilla b^L × b^L: N_L(b^s) = A_n·mⁿ + A_n + [s ≥ 1], con A_n = Σ_{r=1..n} m^r y n = L − s.
- **RB⁻ con f = id (H19):**
  - Σ(c) = A + τ(c), con A = (m+2)·m·(m−1)/2, τ(0) = 2m y τ(c) = RB⁻(c) si c ≥ 1.
  - En las bases impares, R = (m − 2 − T) mod m, porque la primera cifra de Σ es m/2 − 1.
  - En las pares, R = (m − 1 − T) mod m si τ ≥ (m−1)/2 y (m − 3 − T) mod m en otro caso.
  - Estado: VERIFICADA en el dominio preregistrado (`informes/2026-12-11-verificacion-h19-automatas.md`). Las leyes por celda son teoremas para todo W. El ajuste afín único (m−1, m−2) de las bases impares exige W ≥ 2.
  - La cláusula de q de las bases pares, con ajuste (m−1, m−1), es un teorema con W ∈ {b, 2b}, está respaldada con W ≥ b y **falla con algunos W < b** (b = 16 con W = 10 y 11; b = 30 con W = 20).
- **Autómatas (H10, H14b; `scripts/p12_automatas_h10_h14b.py`):**
  - RB⁺∘S_k, RB⁻, RB⁻∘exp_k y RB⁺∘P son b-automáticas. Estados mínimos (VERIFICADO, minimización de Moore): b (la construcción usa 2m, con m − 1 inalcanzables), b + 1, como mucho b + 1 y m + 2.
  - Las matrices 2D de RB⁺∘S_k y de RB⁻ no dependen de e (M_e es la esquina de M_{e+1}). Las del producto sí, por los ceros de relleno.
- **Convención de agrupación:** `reduce_matrix_list` del notebook agrupa las reducciones con `row_len = w` (ancho del bloque), no con W. Aquí se usa W (la rejilla de bloques), que coincide con el notebook solo si W = w. Las congruencias celda a celda no cambian; sí cambian la agrupación del nivel 2 y la geometría de los recuentos.

## 7. Transformaciones geométricas (no existen en el código; se fija la convención)

Para una matriz cuadrada A de N×N, con índices 0…N−1:

| Nombre | Definición | numpy |
|---|---|---|
| transpuesta (diagonal principal) | T(A)[i][j] = A[j][i] | `A.T` |
| antitranspuesta (antidiagonal) | T(A)[i][j] = A[N−1−j][N−1−i] | `A[::-1, ::-1].T` |
| reflexión horizontal (eje horizontal: se invierten las filas) | T(A)[i][j] = A[N−1−i][j] | `A[::-1, :]` = `flipud` |
| reflexión vertical (eje vertical: se invierten las columnas) | T(A)[i][j] = A[i][N−1−j] | `A[:, ::-1]` = `fliplr` |
| rotación de 90° (antihoraria) | T(A)[i][j] = A[j][N−1−i] | `np.rot90(A, 1)` |
| rotación de 180° | T(A)[i][j] = A[N−1−i][N−1−j] | `np.rot90(A, 2)` |
| rotación de 270° | T(A)[i][j] = A[N−1−j][i] | `np.rot90(A, 3)` |

Las ocho operaciones (incluida la identidad) forman el grupo diédrico D₄. Por ejemplo:
- rot180 = refl_h ∘ refl_v;
- antitranspuesta = transpuesta ∘ rot180.

Las reflexiones también tienen sentido para matrices rectangulares; la transpuesta y las rotaciones de 90° exigen w = h para comparar con M.

**Ambigüedad:** "reflexión horizontal" puede referirse al eje horizontal (flipud) o a un volteo de izquierda a derecha (fliplr). Aquí se usa la convención de la tabla. El usuario debe confirmar cuál usó.

## 8. Métrica de coincidencia

  c(M, T) = (1 / (h·w)) · #{(i, j) : M[i][j] = T(M)[i][j]} ∈ [0, 1].

Referencias para interpretarla:
- **Puntos fijos triviales.** La transpuesta fija siempre la diagonal (1/N del total). Las reflexiones con N impar fijan la fila o columna central, y rot180 fija el centro.
- **Línea base de independencia.** c₀ = Σ_v p_v², donde p_v es la frecuencia empírica del valor v en M. Es del orden del 9–18 % según la base y k. Un valor de c solo es notable si se aleja claramente de c₀.

---

## 9. H6: enunciado preciso (estado: **parcialmente comprobado**, prueba completa en el paso 3)

**Lemas:**
- (L1) (m − d)^k ≡ (−1)^k d^k (mod m), porque (m−d)^k − (−d)^k = Σ_{j≥1} C(k,j) m^j (−d)^{k−j}. Comprobado con sympy como identidad polinómica para k = 1…10.
- (L2) S_k es invariante por cualquier permutación de las cifras y por la inserción de ceros.
- (L3, complemento de bloque) Si x < b^e, entonces S_k(b^e − 1 − x) ≡ (−1)^k S_k(x) (mod m). Se obtiene aplicando L1 cifra a cifra sobre pad_e(x).

**Lema de alineación.** Sean w = b^e, h = b^f y n_0 ≡ 0 (mod b^{e+f}), con c := n_0 / b^{e+f}. Para 0 ≤ i < h y 0 ≤ j < w, las cifras de n = n_0 + i·b^e + j son la concatenación rep(c) ‖ pad_f(i) ‖ pad_e(j), sin acarreos. Por tanto,

  S_k(n) = S_k(c) + S_k(i) + S_k(j)  (igualdad entera)

y M[i][j] = RB⁺(exp_k(n)) = R(S_k(c) + S_k(i) + S_k(j)), donde R(x) es el representante de x mod m en {1, …, m}. La **única excepción** es la celda n = 0, que solo existe si n_0 = 0 y vale 0 en lugar de m.

**Enunciado H6.** Sea f = exp_{k,b}, RB = RB⁺_b, w = h = b^e y n_0 ≡ 0 (mod b^{2e}).
- (a) **Transpuesta:** c = 100 % exactamente, para todo k y toda base. La celda n = 0 está en la diagonal. Se debe a L2, porque intercambiar i y j es una permutación de bloques de cifras.
- (b) **k par:** refl_h, refl_v, antitranspuesta y las tres rotaciones dan c = 100 % si n_0 ≠ 0. Si n_0 = 0, dan 1 − 2/N² (L3). Para refl_v basta con n_0 ≡ 0 (mod b^e) (ver (d)).
- (c) **k impar:** la reflexión invierte la clase del bloque reflejado. Por ejemplo, M[i][N−1−j] − A_i ≡ −(M[i][j] − A_i), con A_i = S_k(c) + S_k(i). La coincidencia en refl_v es exactamente #{j < b^e : 2·S_k(j) ≡ 0 (mod m)} / b^e (si n_0 ≠ 0). Caso particular: si d^k ≡ d (mod m) para todo d (sección 10), el comportamiento es el de k = 1.
- (d) **Condiciones mínimas por transformación:**
  - refl_v solo necesita w = b^e y n_0 ≡ 0 (mod b^e), con h arbitrario;
  - refl_h necesita además h = b^f y n_0 ≡ 0 (mod b^{e+f});
  - la transpuesta necesita w = h = b^e y n_0 ≡ 0 (mod b^{2e}).
- (e) **Supermatriz:** cada bloque cumple (a)–(c) si offset ≡ 0 (mod b^{2e}).
- (f) **k = 1, o k con d^k ≡ d (mod m) para todo d:** M depende solo de n mod m, y M[i][j] ≡ n_0 + i + j cuando w ≡ 1 (mod m). La transpuesta da 100 % para **cualquier** n_0 y cualquier w ≡ 1 (mod m) (comprobado con w = 19, 28 y 37).

**Cuándo NO cabe esperar el 100 %:**
- n_0 no está alineado. Con w = h = 100, k = 2 y n_0 = 1 se obtiene: transpuesta 12,88 %, refl_v 2,24 % y refl_h 99,04 %. Con n_0 = 100: refl_v 100 % y transpuesta 11,12 %. Con n_0 = 12 345, la mayoría de las transformaciones quedan cerca de c₀ (≈ 11,3 %), salvo refl_v (20,1 %), que conserva una alineación parcial en las dos últimas cifras (corrección del verificador, 2026-12-10).
- w no es potencia de b (con k ≥ 2).
- RB⁻ en lugar de RB⁺. Con n_0 = 0 y k = 2, la transpuesta da 17,7 %. Solo se recupera el 100 % cuando la primera cifra de exp_k(n) es constante en todo el bloque, por ejemplo con n_0 = 10⁴.
- Producto de cifras (no es aditivo).

**El "casi 100 %" con k = 2 en 100×100 queda explicado.** Con n_0 = 0, valor por defecto del notebook, el script da **99,98 %** en las seis transformaciones distintas de la transpuesta. Los únicos dos fallos son la celda n = 0 (RB⁺ = 0) y su imagen, donde S_2 ≡ 0 (mod 9) pero RB⁺ = 9. Con k = 3, refl_v y refl_h dan 33,98 % (34 % exacto con n_0 = 10⁴, que coincide con la predicción (c)). Con k = 4 se reproduce el resultado de k = 2. En bloques de b×b, con k par y n_0 = 0, se obtiene 1 − 2/b²: 96,88 % (b = 8), 98 % (b = 10), 98,61 % (b = 12) y 99,22 % (b = 16).

## 10. H7: enunciado preciso (estado: **refutada tal como está en el grafo; reformulada y comprobada de forma exhaustiva en rango finito**)

La etiqueta actual de H7 en el grafo dice: "Solo Σd (k=1) es función de n mod (b−1)". **Es falsa en general.**

**Proposición H7-a.** Sea b ≥ 3. S_k(n) mod m es función de n mod m si y solo si d^k ≡ d (mod m) para todo d ∈ {0, …, m−1}, y en ese caso S_k(n) ≡ n (mod m).

*Esbozo.*
- (⇐) Se tiene S_k ≡ S_1 ≡ n.
- (⇒) Para 2 ≤ d ≤ m, los números n = d (una cifra) y n′ = (d−1)·b + 1 (cifras d−1 y 1) cumplen n ≡ n′. Por tanto, d^k ≡ (d−1)^k + 1, y por inducción d^k ≡ d.

Por el criterio de Korselt, **para k ≥ 2** la condición equivale a que m sea libre de cuadrados y (q−1) | (k−1) para todo primo q | m. Con k = 1 la equivalencia no vale: S_1 ≡ n siempre, aunque m no sea libre de cuadrados (falla en b = 5, 9, 10, 13, 17, 19, 21, 25, 26, 28, 29 y 33; corrección del verificador, 2026-12-10).

**Contraejemplo explícito (k ≥ 2):** n = 2 frente a n′ = b + 1 (cifras 1, 1). Ambos son ≡ 2 (mod m), pero S_k vale 2^k frente a 2.
- b = 10, k = 2: S_2(2) = 4 y S_2(11) = 2.
- Este par falla siempre que 2^k ≢ 2 (mod m).

**Exponentes k ≥ 2 en los que SÍ es función** (comprobado para k ≤ 13 y n < b⁴):

| b | m | k con S_k ≡ n (mod m) |
|---|---|---|
| 8 | 7 | k ≡ 1 (mod 6): 7, 13, … |
| 10 | 9 = 3² | ninguno (9 no es libre de cuadrados: 3^k ≢ 3 (mod 9)) |
| 12 | 11 | k ≡ 1 (mod 10): 11, 21, … |
| 16 | 15 = 3·5 | k ≡ 1 (mod 4): 5, 9, 13, … |

**Proposición H7-b (por primos q | m).** S_k mod q es función de n mod q ⇔ (q−1) | (k−1). Por ejemplo, en base 10, con k impar, S_k ≡ n (mod 3).

**Proposición H7-c (q ∤ m).** Para todo primo q que no divide a m existen n y n′ con el mismo multiconjunto de cifras no nulas, y por tanto con el mismo S_k para todo k y el mismo RB⁺(exp_k), tales que q | n y q ∤ n′.
- Si q | b: n = b y n′ = 1.
- Si no: se toma n ≡ b (mod b²) con q | n (por el teorema chino del resto) y n′ = n − m, que intercambia las dos últimas cifras (1, 0) → (0, 1).

El script construye estos pares para todos los primos menores que 40. Ejemplo en base 10: 210 y 201 para q = 7.

**Conclusión (H7 reformulada).** Ninguna función de (S_k mod m) para cualquier k, ni en general del multiconjunto de cifras, decide la divisibilidad de n por un primo que no divida a b−1. Por tanto, la información de divisibilidad que dan estas reducciones se limita a los primos de b−1. Otras reducciones que **no** están en el código añaden:
- la última cifra: primos de b;
- la suma alterna: primos de b+1;
- las sumas por bloques de j cifras: primos de b^j ± 1.

| b | primos de b−1 | primos de b | primos de b+1 |
|---|---|---|---|
| 8 | 7 | 2 | 3 |
| 10 | 3 | 2, 5 | 11 |
| 12 | 11 | 2, 3 | 13 |
| 16 | 3, 5 | 2 | 17 |

**Matiz para el paso 4.** H7-c prueba que no hay *decisión*. Un filtro unilateral ("si S_k = v, entonces n es compuesto") requeriría que todas las clases de un mismo multiconjunto de cifras fuesen compuestas. Que eso no ocurra es heurísticamente claro, pero falta demostrarlo.

---

## 11. Transformación de seis cifras: candidatas (no se encontró la del usuario)

**Datos del usuario:** 237/1229 (19,28 %), 1862/9592 (19,41 %) y 15 560/78 498 (19,82 %).

**Métrica.** A(N) = #{p ≤ N primo : T(p) primo}, con p escrito con 6 cifras (rellenando con ceros a la izquierda). A′(N) es la misma cuenta excluyendo los puntos fijos T(p) = p.

**Por qué se prueban permutaciones de grupos.** En el chat original del usuario, la "simetría diagonal" era la transposición de una matriz b²×b², que en números de 4 cifras intercambia grupos de 2 cifras: (ab)(cd) → (cd)(ab). Por eso las candidatas principales son permutaciones de grupos.

**Restricciones que impone cada tipo de permutación (demostradas):**
- **Permutar grupos de 2 cifras** conserva n mod 99, porque 100 ≡ 1 (mod 99). En consecuencia, T(p) nunca es múltiplo de 3 ni de 11.
- **Rotar cíclicamente r cifras** de un número de 6 cifras da T(p) ≡ 10^r·p (mod 999 999 = 3³·7·11·13·37). En consecuencia, T(p) es primo con 3, 7, 11, 13 y 37. Este caso incluye los dos ciclos de grupos de 2 (r = 2 y r = 4) y el intercambio de grupos de 3 (r = 3).
- **Solo las permutaciones que fijan el grupo de las unidades** garantizan además que T(p) es primo con 2 y con 5.

**Modelo nulo por elemento.** Si T(p) es divisible por algún primo de Q, la probabilidad de que sea primo es 0. En caso contrario, es la densidad local de primos entre los enteros coprimos con ∏Q en una ventana de ±5000 alrededor de T(p). Se calcula con dos conjuntos:
- E1, con Q = {2, 3, 5, 11}, que es lo pedido;
- E2, con Q = {2, 3, 5, 7, 11, 13, 37}.

Las cifras en negrita son las que coinciden con las del usuario.

| T | 10⁴: A / A′ / E1 | 10⁵: A / A′ / E1 | 10⁶: A / A′ / E1 / E2 | T(p) primo con |
|---|---|---|---|---|
| (ab)(cd)(ef) → (cd)(ab)(ef) | 396 / 371 / 408 | 3 133 / 3 018 / 3 128 | 25 700 (32,7 %) / 24 912 / 25 427 / 25 387 | 2, 3, 5, 11 |
| → (ef)(cd)(ab) | 0 / 0 / 0 | 1 220 / 1 120 / 1 218 | 10 485 (13,4 %) / 9 720 / 10 085 / 10 092 | 3, 11 |
| → (ab)(ef)(cd) | 219 / 218 / 231 | 1 479 / 1 386 / 1 524 | 10 477 (13,3 %) / 9 716 / 10 267 / 10 252 | 3, 11 |
| → (cd)(ef)(ab) (ciclo) | 0 / 0 / 0 | 1 590 / 1 590 / 1 224 | 13 227 (16,9 %) / 13 227 / 10 124 / 13 150 | 3, 7, 11, 13, 37 |
| → (ef)(ab)(cd) (ciclo) | 208 / 208 / 152 | 1 634 / 1 634 / 1 240 | 13 227 (16,9 %) / 13 227 / 10 159 / 13 194 | 3, 7, 11, 13, 37 |
| abc·def → def·abc (grupos de 3) | 195 / 195 / 154 | 1 606 / 1 606 / 1 246 | 12 996 (16,6 %) / 12 996 / 10 127 / 13 153 | 3, 7, 11, 13, 37 |
| inversión de las 6 cifras | 0 | 0 | 9 538 (12,2 %) | 3, 11 |
| inversión sin relleno (emirp y palíndromos) | 260 / 240 | 1 759 / 1 646 | 11 297 (14,4 %) | 3, 11 |
| d → 9−d en las 6 cifras (999 999 − p) | 0 | 0 | 0 (siempre par) | — |
| d → 9−d salvo las unidades | 264 | 2 039 | 17 754 (22,6 %) / E2 17 028 | 2, 5 |
| inversión de las 5 primeras, unidades fijas | 388 | 3 093 | 25 555 (32,6 %) | 2, 3, 5, 11 |
| intercambio de cifras adyacentes por pares | **237** / 236 | 1 352 | 10 275 (13,1 %) | 3, 11 |
| d → d² mod 10 | 387 | 2 369 | 15 713 (20,0 %) / E2 15 554 | 2, 5 |
| **control: entero al azar de [0, 10⁶) acabado en 1, 3, 7 o 9** | 236 (19,2 %) | 1 899 (19,8 %) | 15 539 (19,8 %) | 2, 5 |

El script `scripts/p1_candidatas_seis_cifras.py` contiene 19 candidatas. Las que no aparecen en la tabla tampoco reproducen las cifras.

**Lectura de los resultados:**
1. **Ninguna candidata reproduce las tres cifras**, ni contando los puntos fijos ni sin contarlos. El intercambio de cifras adyacentes da 237 en 10⁴, pero falla en 10⁵ y 10⁶: es una coincidencia.
2. **El modelo nulo explica cada candidata.**
   - Con E2, las permutaciones de grupos se quedan a menos del 4 % del valor observado. La desviación residual llega a unas 4 sd en N = 10⁶ con (ef)(cd)(ab), ya que el modelo nulo es aproximado: usa una ventana de densidad y no tiene en cuenta otras congruencias.
   - Con E1, los ciclos y el intercambio de grupos de 3 superan lo esperado en 12 a 38 sd. Se debe solo a que E1 no incluye 7, 13 y 37, que la rotación conserva.
   - En ningún caso hay "estructura" más allá de las congruencias módulo 99 o módulo 999 999.
3. **Las permutaciones de grupos dan ~32,7 % si fijan las unidades y ~13–17 % si no.** Ninguna da el ~19,6 % del usuario.
4. **Las cifras del usuario son indistinguibles del control "entero aleatorio primo con 10".**
   - La referencia exacta es (π(10⁶) − 2)/4·10⁵ = 19,62 %.
   - Con N = 10⁶, el IC de Wilson al 95 % es [19,54, 20,10] % para el usuario y [19,52, 20,08] % para el control.
   
   Lo compatible con sus cifras es una T que garantice que T(p) es primo con 2 y con 5, pero **no** con 3 ni con 11. Eso **descarta** todas las permutaciones de cifras o de grupos que fijan las unidades, porque conservan n mod 3. Otra posibilidad es que las cifras declaradas correspondan al propio control.

**Qué hace falta para identificar T:** la definición exacta y qué se cuenta. ¿Se cuentan los p con T(p) primo o los pares no ordenados? ¿Se exige T(p) ≤ N?

## 12. Ambigüedades y defectos del código

1. **0 frente a 9.** RB⁺ da 9 para los múltiplos positivos de 9 y 0 solo para n = 0. RB⁻ da 0 para la mayoría de los valores ≡ 0 y 9 solo para 9·10^j. Las dos escalas de color no son comparables.
2. **RB⁻ no reduce** cuando d_0 ≥ S′, y depende de la cifra más significativa. No es función de n mod 9 y no es la suma alterna.
3. **RB_10 devuelve `None` sin aviso** si `method` no es "+" ni "-".
4. **Negativos:** todas las funciones fallan con n < 0 (`ValueError`).
5. **Concatenación de exp_k:** en base 10 se hace con representaciones decimales. En otra base hay que fijar si d^k se escribe en base b (convención propuesta, que conserva la proposición de la sección 4) o en decimal (en ese caso, la proposición falla).
6. **build_supermatrix** no comprueba count ≥ W·H y coloca los bloques por filas. Con offset = w·h, el resultado no es la matriz contigua grande.
7. **Transpuesta y diagonal:** la transpuesta siempre coincide en la diagonal (1/N). La métrica conviene darla también fuera de la diagonal y frente a c₀.
8. El sentido de "reflexión horizontal" o "vertical" no está fijado (ver la sección 7).
9. `exp_k` con k = 0 devuelve 11…1, porque 0**0 = 1.

## 13. P11: el cuadrado védico sobre el toro y su DFT (estado al 2026-12-11)

**Objetos.**
- m = b − 1 y ω = e^{−2πi/m}.
- V0[i][j] = (i·j mod m), con índices en Z_m. Es la matriz C_m de Shi (2026).
- Vm = V0 + m·Z, con Z[i][j] = [i·j ≡ 0 (mod m)]. Es el cuadrado védico del motor (P7) restringido al bloque 1..m × 1..m y reindexado con m ↦ 0, es decir, el 0 se escribe como m.
- DFT: F(a, c) = Σ_{i,j} X[i][j]·ω^{a·i + c·j}.
- Si m = p es primo, se escribe F(t) = F_{V0}(1, t), π = ω − 1 y 𝔮 = (π), con v_𝔮(p) = p − 1.

**Fuentes.**
- `informes/2026-12-11-verificacion-p11-p16.md`, para (i)–(v).
- `informes/2026-12-11-verificacion-h17-c1-c2.md`, para C1′ y C2′.
- `scripts/p11_demostraciones_c1_c2.py`, para las pruebas con todos sus pasos.

**(i) Para todo m: F es real y F(u·a, u⁻¹·c) = F(a, c) si u ∈ U_m. VERIFICADO.**
- Con i′ = u·i y j′ = u⁻¹·j, el producto i·j no cambia, de donde sale la invariancia.
- Con u = −1 se obtiene F(−a, −c) = F(a, c), que es el conjugado de F(a, c) porque X es real. Por tanto, F es real.
- En particular, si m = p y a·c ≠ 0, entonces F_{V0}(a, c) = F(a·c).

**(ii) Para todo m y c ∈ U_m: F(a, c) + F(a, −c) = −m·c_m(a) para V0 y +m·c_m(a) para Vm. VERIFICADO.**
- c_m es la suma de Ramanujan. Si a ∈ U_m, entonces c_m(a) = μ(m).
- Demostración:
  - g(x) + g(−x) = m + β′·[x ≡ 0], con β′ = −m para V0 y +m para Vm.
  - Σ_{i,j} ω^{a·i + c·j} = 0.
  - Σ_{i·j ≡ 0} ω^{a·i + c·j} = Σ_{i ∈ U_m} ω^{a·i} = c_m(a): para cada i, la suma en j vale 1 si mcd(i, m) = 1 y 0 en otro caso, porque c es unidad.

**(iii) Soporte completo para p primo ≥ 5: F(a, c) ≠ 0 en los p² puntos, tanto para V0 como para Vm. VERIFICADO.**
- La demostración que sigue es nueva y está VERIFICADA. Es más corta que la original (Galois + reflexión + Parseval), cuyo paso de Parseval para Vm no llegó a escribirse.
- Origen y ejes, en forma cerrada (con a ≠ 0):
  - V0: F(0, 0) = p(p−1)²/2 y F(a, 0) = F(0, a) = −p(p−1)/2.
  - Vm: F(0, 0) = p² + p(p−1)(p+1)/2 y F(a, 0) = +p(p−1)/2.
  - En p = 11 salen 550, −55, 781 y +55.
  - Cálculo: la fila i = 0 aporta p·g(0); si i ≠ 0, j ↦ i·j es una biyección y Σ_{i≠0} ω^{a·i} = −1.
- Puntos con a·c ≠ 0:
  - F_{V0}(a, c) = F(a·c), y F_{Vm}(a, c) = F(a·c) − p (por (ii) con c_p(a) = −1).
  - Para todo primo p ≥ 5 y todo t ∈ U_p, v_𝔮(2F(t) − p) = p + 1. Si p ≥ 7 lo da C2′; en p = 5 lo da la congruencia −5π²(t/6 + 2/t), cuyo factor t + 2/t es unidad mod 5.
  - Como v_𝔮(±p) = p − 1 ≠ p + 1, se sigue que F(t) ≠ 0 y F(t) ≠ p.
- Con p = 3 falla: F(2) = 0 (cero de V0) y F(1) = 3 = p (cero de Vm). El dominio p ≥ 5 es necesario.
- En p = 5, las escrituras −5π²(t/6 + 2/t) y −5π²(t + 2t⁻¹) son equivalentes mod 𝔮⁷, porque 6 ≡ 1 (mod 5).
- Estado: VERIFICADO (`informes/2026-12-11-verificacion-h20.md`). Si p ≥ 7, depende del teorema C2′.

**(iv) Para todo m, el espectro se descompone por caracteres de Dirichlet. VERIFICADO (demostración y m = 3..25).**
- Si (T_u f)(i) = f(u·i), entonces V·T_u = T_{u⁻¹}·V, así que V lleva W_χ a W_χ̄.
- Los caracteres no reales dan pares ±σ.
- Los caracteres pares no principales dan bloques nulos.

**(v) Energía bajo D4: solo en A1 ⊕ B_diag, y solo con el D4 toroidal. VERIFICADO.**
- D4 toroidal: centro 0, r(i, j) = (j, −i) y s(i, j) = (j, i).
- Fracción en A1:
  - V0: m²(N − n₀)/(4‖V0‖²);
  - Vm: m²(N + 3n₀)/(4‖Vm‖²);
  - con N = m² y n₀ = #{i·j ≡ 0} = Σ_{d | m} d·φ(m/d) (función de Pillai).
- Si m = p: A1(V0) = 3p/(2(2p−1)) y A1(Vm) = 3p(p²+6p−3)/(2(2p−1)(p²+4p+1)).
- **Es falso con el D4 «visual»**, el que tiene el centro en la imagen del bloque 1..m.

**C1 y C1′ (rango).**
- H17-C1: rango(Vm) = ⌊(m−1)/2⌋ + d(m). Confirmada en 55/55 valores de m y VERIFICADA.
- C1′ es un teorema para todo m ≥ 1: fila(Vm) = fila(V0) ⊕ ⟨𝟙⟩, de donde rango(Vm) = rango(V0) + 1.
- La fórmula cerrada de C1 es C1′ más el teorema 1.1 de Shi (2026), un preprint de fiabilidad media.
- Generalización: para m ≥ 2 y V_g = V0 + g·Z, rango(V_g) = rango(V0) + 1 si y solo si g ∉ {0, m/2}. Con g = m/2, rango(V_{m/2}) = ⌈m/2⌉.

**C2, C2′ y H20 (valores de F(t)).**
- **Notación de este bloque** (la de `scripts/p11_demostraciones_c1_c2.py`):
  - ζ es la raíz ω = e^{−2πi/p} de «Objetos» y π = ζ − 1.
  - **Aquí ω denota el carácter de Teichmüller** ω: F_p^* → μ_{p−1} ⊂ Z_p, con ω(x) ≡ x (mod p).
  - G(χ) = Σ_{x=1}^{p−1} χ(x)·ζ^x (sin signo menos) y c_χ = (1/(p−1))·Σ_{x=1}^{p−1} x·χ̄(x).
  - Las congruencias mod 𝔮^n se leen en Z_p[ζ] como v_𝔮(·) ≥ n. Ningún enunciado depende del signo de la exponencial, porque son algebraicos en ζ.
  - L3: 2F(t) − p = 2·Σ_{a impar, 1 ≤ a ≤ p−2} c_{ω^{−a}}·G(ω^{−a})²·ω(t)^a. El carácter trivial aporta p/2 y los caracteres pares no triviales tienen c_χ = 0.
- **H17-C2 REFUTADA en p = 5**, por una excepción estructural:
  - F(1) = F(2) y F(3) = F(4), de forma exacta en Z[ζ₅].
  - Con ζ = e^{±2πi/5}, F(1) = 5φ.
  - Origen: los caracteres ω y ω⁻¹ empatan en valoración, porque 2p − 4 = p + 1 solo si p = 5.
  - La afirmación «C2 equivale a que el polinomio mínimo tenga grado (p−1)/2» es ERRÓNEA en general: solo vale con p ≡ 3 (mod 4).
- **C2′ es un teorema para todo primo p ≥ 7. VERIFICADO.**
  - Enunciado: 2F(t) − p ≡ −(p/6)·t·π² (mod 𝔮^{p+2}).
  - De ahí, v_𝔮(F(t) − F(t′)) = p + 1 si t ≠ t′, así que los p − 1 valores son distintos.
  - Ingredientes: la expansión en caracteres impares (L3), Stickelberger y una prueba elemental de Σ x^{p+1} ≡ p/12 (mod p²).
- **Refinamiento P6: 2F(t) − p ≡ −(p/6)·t·(π² − π³) (mod 𝔮^{p+3}) para p ≥ 7. Teorema VERIFICADO** (`informes/2026-12-12-verificacion-p6.md`).
  - t es un representante entero; el resultado no depende de él, porque p²π² ∈ 𝔮^{2p}.
  - Confirmado en 15 primos nuevos (H20).
  - Demostración:
  1. *Gauss en π.* Con ζ = 1 + π, ζ^x = Σ_j C(x, j)·π^j (x = 1..p−1), así que G(ω⁻¹) = Σ_j s_j·π^j con s_j = Σ_x ω⁻¹(x)·C(x, j) ∈ Z_p.
     - s_0 = 0.
     - s_1 ≡ p − 1 ≡ −1, porque ω⁻¹(x)·x ≡ 1 (mod p).
     - s_2 ≡ Σ_x (x−1)/2 = (p−1)(p−2)/4 ≡ ½ (mod p).
     - Los términos j ≥ 3 están en 𝔮³, y los errores p·Z_p·π^j tienen valoración ≥ p.
     - Por tanto, G(ω⁻¹) ≡ −π + π²/2 (mod π³) y G(ω⁻¹)² ≡ π² − π³ (mod π⁴). En general, s_j ≡ (−1)^j/j (mod p) para j ≤ p − 2, así que G(ω⁻¹) ≡ −log(1 + π) coeficiente a coeficiente.
  2. *Término a = 1 de L3* (χ = ω⁻¹ y χ̄(t) = ω(t)). Es G(χ)², no G(χ)·G(χ̄) = χ(−1)·p.
     - c_{ω⁻¹} = (1/(p−1))·Σ_x x·ω(x) = p·u, con u ∈ Z_p y u ≡ −1/12 (mod p). Sale de L5 y de 1/(p−1) ≡ −1.
     - Como p·Z_p ⊂ 𝔮⁴ si p ≥ 5, se tiene u ≡ −1/12 y ω(t) ≡ t (mod 𝔮⁴), así que u·G²·ω(t) ≡ −(t/12)·(π² − π³) (mod 𝔮⁴).
     - Al multiplicar por 2p, que tiene v = p − 1: 2·c_{ω⁻¹}·G(ω⁻¹)²·ω(t) ≡ −(p/6)·t·(π² − π³) (mod 𝔮^{p+3}).
  3. *Resto de términos de L3* (contabilidad de C2′, con v(G(ω^{−a})) ≥ a):
     - a = p − 2 (χ = ω): c_ω ∈ Z_p, así que v ≥ 2p − 4 ≥ p + 3 si p ≥ 7. Con p = 7 la igualdad es justa.
     - a impar con 3 ≤ a ≤ p − 4: c_{ω^{−a}} ∈ p·Z_p, porque Σ_x x^{a+1} ≡ 0 (mod p) cuando p − 1 ∤ a + 1. Así, v ≥ (p − 1) + 2a ≥ p + 5. ∎
  - La cota v(G(ω^{−a})) ≥ a no necesita Stickelberger. Sale del argumento binomial del paso 1: para j < a, Σ_x x^{p−1−a}·C(x, j) es la suma de un polinomio de grado < p − 1, que vale 0 mod p.
  - **Optimalidad.** Los datos están VERIFICADOS en p = 7..31 y v = p + 3 en 53..113 (H20). La explicación general es un esbozo del verificador, pendiente de revisión.
    - La valoración de 2F(t) − p + (p/6)·t·(π² − π³) es exactamente p + 3 para todo t, si p ≥ 7 y p ≠ 11.
    - En p = 11 es p + 4, porque el término siguiente, −(11p/72)·t·π⁴, se anula.
    - En p = 7 también contribuye a = p − 2, con coeficiente 2(t + t⁻¹) ≢ 0 (mod 7).
  - **Fuera del dominio:**
    - En p = 5 la valoración es 6 = p + 1. Solo falla el paso 3, porque a = 3 = p − 2 empata con a = 1.
    - En p = 3 es 2: c_{ω⁻¹} es unidad y 6 no lo es.
- **H20 CONFIRMADA en 15/15 primos nuevos (p = 53..113) y VERIFICADA** (PARI, por Kloosterman y `nfeltval`, en todos los pares). Prueba C2′ y el refinamiento (`scripts/p11_h20_c2prima.py`, `prereg/h20`). Son 8 primos con p ≡ 1 (mod 4) y 7 con p ≡ 3; el docstring los da al revés.
- Proposición A («todo o nada»): una coincidencia entre órbitas de Galois arrastra a todo el coset.
- Proposición B: si p ≡ 3 (mod 4), los valores son distintos sin usar Kummer.
- Observado por el verificador en p ≤ 47 y deducible de L3; no verificado por otra vía: con p ≡ 3 (mod 4), Tr_QR − Tr_NQR = p²·h(−p).

**Novedad y utilidad (regla 9).**
- El espectro por caracteres y su relación con h⁻ son conocidos: Carlitz–Olson, Wang, Hur–Lubberts.
- C1′ es una aplicación directa del determinante de semigrupo (Steinberg 2021).
- C2′ y el soporte completo no aparecen publicados. Usan la técnica de Wan y Lin para sumas de Kloosterman (Stickelberger y valoración π-ádica), pero no son corolarios suyos, porque F(t) = Σ x·Kl(t·x) es una combinación ponderada.
- **Utilidad: ninguna** frente a un método de referencia (Rader, Good–Thomas, matrices de Paley).

## 14. P18: la DFT del cuadrado védico con m compuesto (estado al 2026-12-12)

**Objetos.** Los de §13: V0[i][j] = i·j mod m, F(a, c) = Σ_{i,j} V0[i][j]·ω^{a·i + c·j} y ω = e^{−2πi/m}. Además:
- **Clase (g, t)** de un par (a, c): g = mcd(a, c, m), con mcd(0, 0, m) = m; n₀ = m/g; t = (a/g)·(c/g) mod n₀, con t = 0 si n₀ = 1.
- **Valores primitivos:** H_n(r) = Σ_{u ∈ U_n} η_n^{r·ū}/(η_n^u − 1), con η_n = e^{−2πi/n} y ū = u⁻¹ mod n.
- **m genérico:** F toma exactamente σ(m) valores distintos, uno por clase.
- **Notación de clase:** F[g, t] es el valor en la clase (g, t), es decir, F(g, g·t); F(a, c) sigue siendo el valor en el par (a, c). Con g = 1 coinciden: F[1, t] = F(1, t). **Ojo:** el *par* (p, 2) pertenece a la clase [1, 2p]; si p ≡ 2 (mod 3), F(p, 2) = −3p (en m = 69, −69), mientras que F[p, 2] = 3p².

**Fuentes.**
- Exploración: `scripts/p18_exploracion_compuestos.py` (m = 2..60) y `datos/p18_exploracion_compuestos_*.csv`.
- Núcleo de cálculo: `scripts/p18_nucleo.py`.
- Estado: T1, LD, el corolario de herencia, R, P3p y P5q están **VERIFICADOS**: revisión de las demostraciones paso a paso, comprobación exacta con PARI y huellas mod ℓ en los 49 módulos de H23 (`informes/2026-12-12-verificacion-h23.md`, `verificacion/2026-12-12-h23/`). La genericidad sigue siendo **conjetura** (C1–C3 de H23, confirmadas con datos nuevos y sin demostrar).

**T1. F solo depende de la clase (g, t):**
F(a, c) = m²·Σ_{n₀ | n | m, n > 1} H_n(t·(n/n₀)²)/n + [g = m]·m²(m−1)/2.
- Hay σ(m) clases, porque cada g | m aporta m/g valores de t, y (g, g·t) realiza cada una.
- Las clases son más gruesas que las órbitas de las simetrías de §13 (i):
  - m = 10 tiene 19 órbitas y 18 clases, porque (0, 1) y (2, 5) son la clase (1, 0);
  - m = 30 tiene 85 órbitas y 72 clases.
- Si m = p, T1 es F_{V0}(a, c) = F(a·c), como en §13 (i).
- Demostración:
  1. (x mod m) = (1/m)·Σ_s G(s)·ω^{−s·x}, con G(0) = m(m−1)/2 y G(s) = Σ_{y<m} y·ω^{s·y} = m/(ω^s − 1) si s ≢ 0.
  2. Sustituyendo: F(a, c) = Σ_s G(s)·Σ_{i: s·i ≡ c} ω^{a·i}.
  3. Término s = 0: Σ_{i: 0 ≡ c} ω^{a·i} = m·[a ≡ c ≡ 0], de donde sale [g = m]·m²(m−1)/2.
  4. Términos con s ≠ 0 y d = mcd(s, m):
     - hay solución si y solo si d | c, y entonces hay d soluciones i ≡ i₀ (mod m/d);
     - la suma vale d·[d | a]·ω^{a·i₀}, así que solo contribuyen los d con d | a y d | c, es decir, d | g.
  5. Con n = m/d, s = d·s′ (s′ recorre U_n), a = d·a′ y c = d·c′, queda ω^{a·i₀} = η_n^{a′c′·s̄′} y ω^s = η_n^{s′}. Por tanto, F = … + m·Σ_{d | g, d < m} d·H_{m/d}(a·c/d² mod m/d).
  6. Por último, a·c/d² ≡ t·(g/d)² (mod m/d), sin depender del representante, y g/d = n/n₀. ∎
- Comprobado de forma exacta en Z[ζ_m] (vía directa frente a fórmula) en m = 2..60, y la constancia en los m² pares de cada m: 0 discrepancias.

**LD. Relación de distribución** (n = q·n′ con q primo y n′ > 1):
- Si q ∤ n′: H_n(q·s) = q·H_{n′}(s) − H_{n′}(q̄·s), con q̄ = q⁻¹ mod n′.
- Si q | n′: H_n(q·s) = q·H_{n′}(s).
- Además, H_n(0) = −φ(n)/2.
- Demostración:
  1. η_n^{q·s·ū} solo depende de w = u mod n′.
  2. Las q elevaciones u = w + n′k cumplen Σ_k 1/(η_n^w·η_q^k − 1) = q/(η_{n′}^w − 1). Es la relación Σ_k 1/(y·ζ_q^k − 1) = q/(y^q − 1).
  3. Si q ∤ n′, hay que restar la elevación divisible por q, u₀ = q·v con v ≡ w·q̄. Al cambiar w = q·x, esa resta da H_{n′}(q̄·s).
  4. Si q | n′, todas las elevaciones son unidades y no se resta nada.
  5. H_n(0): cada término 1/(z − 1), con |z| = 1 y z ≠ 1, tiene parte real −1/2, y H_n(0) es real porque U_n es cerrado por u ↦ −u (con n = 2 hay un solo término, 1/(−2)). Por tanto, H_n(0) = −φ(n)/2. ∎

**Corolario (herencia).** Si g es libre de cuadrados, mcd(g, n₀) = 1 y n₀ > 1:
F[g, t] = (m²/n₀)·Σ_{e | g} (φ(g/e)/(g/e))·H_{n₀}(e·t).
- Demostración, por inducción sobre los primos de k (k | g, libre de cuadrados y primo con n₀):
  1. Si k = q·k′, LD con n′ = n₀k′ (q ∤ n′) y s = q·k′²·t da H_{n₀k}(t·k²) = q·H_{n₀k′}((q·t)·k′²) − H_{n₀k′}(t·k′²), porque q̄·q ≡ 1 (mod n₀k′).
  2. De ahí, H_{n₀k}(t·k²) = Σ_{e | k} μ(k/e)·e·H_{n₀}(e·t).
  3. Se sustituye en T1 y se agrupa por e: Σ_{f | g/e} μ(f)/f = φ(g/e)/(g/e). ∎
- Las hipótesis son necesarias: la identidad falla, por ejemplo, con n₀ = 2 y k = 2.
- Consecuencia: una coincidencia H_{n₀}(t₁) = H_{n₀}(t₂) que se conserva al multiplicar por cada e | g pasa al nivel g.

**R. Reflexión y antiperiodicidad.**
- Reflexión: si t ∈ U_n, entonces H_n(t) + H_n(−t) = −μ(n). Sale de T1 (F[1, t] = n·H_n(t) cuando m = n) y de §13 (ii).
- Antiperiodicidad: si n es par, H_n(r + n/2) = −H_n(r) para todo r, porque ū es impar y η_n^{(n/2)·ū} = −1.
- Corolario: si m es par y t ∈ U_m, entonces F[1, m/2 − t] = F[1, t] + m·μ(m).
- Por tanto, **si m es par y μ(m) = 0, m no es genérico** (con m ≥ 8): [1, t] y [1, m/2 − t] son clases distintas con el mismo valor.
  - Son distintas porque, si m/2 es impar, t es impar y m/2 − t es par.
  - Si 4 | m, la igualdad 2t ≡ m/2 (mod m) obligaría a t ≡ m/4 (mod m/2), lo que es imposible con t unidad salvo en m = 4.

**P3p. Herencia del cero de p = 3.** Sea m = 3p con p primo ≠ 3.
- Valores de partida: H_3(1) = 1, H_3(2) = 0 y H_3(0) = −1. El cero F_3(2) = 0 es el de §13 (iii).
- Si p ≡ 1 (mod 3): F[p, 2] = F[1, 2p] = 0.
- Si p ≡ 2 (mod 3): F[p, 2] = F[1, p] = 3p².
- Demostración:
  - Por el corolario, F[p, t] = 3p²·[H_3(t)·(1 − 1/p) + H_3(p·t)].
  - Por LD, F[1, p·s] = 3p·[p·H_3(s) − H_3(p·s)], usando p̄ ≡ p (mod 3).
  - Se sustituyen los valores de H_3. ∎
- En m = 15 (p = 5) da F[1, 5] = F[5, 2] = 75, que se observa.

**P5q. Herencia de la excepción de p = 5.** Sea m = 5q con q primo, q ≡ ±1 (mod 5). Entonces:
- F[q, 1] = F[q, 2] y F[q, 3] = F[q, 4];
- F[1, q] = F[1, 2q] y F[1, 3q] = F[1, 4q].
- Demostración:
  - Las relaciones de partida son H_5(1) = H_5(2) (§13, excepción de H17-C2) y H_5(t) + H_5(−t) = 1 (R).
  - Por el corolario, F[q, t] = 5q²·[H_5(t)·(1 − 1/q) + H_5(q·t)].
  - Por LD, F[1, q·s] = 5q·[q·H_5(s) − H_5(q̄·s)].
  - Con q ≡ ±1, q·t ≡ ±t, así que ambos solo dependen de H_5(t). ∎
- Si q ≡ ±2, la multiplicación por q mezcla {1, 2} con {3, 4} y la herencia se rompe: m = 35 y m = 10 son genéricos.

**Lo observado en la exploración (m = 2..60), sin demostrar en general.**
- Son genéricos: 3, los primos ≥ 7 (C2′ más el soporte), 2p con p ≥ 5, 35 y 49.
- Todos los no genéricos son múltiplos de 3, 4 o 5, o m = 2 o 5. Los casos 3p, 5q y «par con μ = 0» se explican por P3p, P5q y R.
- Los ceros solo aparecen si 3 | m o 4 | m:
  - m = 3p con p ≡ 1: las clases (p, 2) y (1, 2p);
  - m = 4p: las clases (2, p) y (2p, 1).
- Los múltiplos de 8 colapsan mucho, porque los valores primitivos de niveles con λ(n) ≤ 2 son racionales (m = 24: 14 valores para 60 clases). Demostración (VERIFICADA): σ_k(H_n(r)) = H_n(k²·r); si λ(n) ≤ 2, k² ≡ 1 para todo k ∈ U_n, así que todo automorfismo de Q(ζ_n) fija H_n(r) y H_n(r) ∈ Q.

**H23 (`prereg/h23`, CONFIRMADA y VERIFICADA).**
- T1, la reflexión TR, P3p y P5q se cumplen de forma exacta en los 49 módulos nuevos.
- La genericidad C1 (mcd(m, 30) = 1, **con m > 1**: en m = 1, F(0, 0) = 0), C2 (m = 2k) y C3 se cumplen en todo el dominio.
- El verificador las amplió, como información y no como confirmación, a los 195 módulos de C1 con m ≤ 500 y a m = 539, 1309 y 2002, con distinción exacta mediante huellas mod ℓ.
