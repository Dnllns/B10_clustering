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

## 15. P19: H_n, Kloosterman, Galois y separación 𝔓-ádica (estado al 2026-12-12)

**Objetos y notación.** Se mantienen H_n(r), F, F[g, t], c_n(r), μ y λ de §14. Además:
- η_n = e^{−2π₀i/n} y U_n = (Z/n)^*; ū = u⁻¹ mod n. Todo se escribe en Q(η_n) = Q(e^{2π₀i/n}).
  - **No se usa ζ**, porque en §13 (bloque C2) ζ denota e^{−2π₀i/p} y en `scripts/p18_nucleo.py` denota e^{2π₀i/m}.
  - Para la constante 3,14159… se escribe **π₀**, porque π está reservado (ver π_p).
- σ_k (k ∈ U_n) es el automorfismo de Q(η_n) con σ_k(η_n) = η_n^k.
- ρ(z) = 1/(z − 1) y ρ₂(z) = z/(z − 1)². Si |z| = 1 y z ≠ 1:
  - ρ(z) = −1/2 + (i/2)·cot(π₀·u/n) cuando z = η_n^u;
  - ρ₂(z) = 1/(z + z̄ − 2) = −1/|z − 1|², que es real y negativo.
- **Kloosterman:** K(a, b; n) = Σ_{u∈U_n} η_n^{a·u + b·ū}.
- **Núcleo de segundo orden (nuevo):** J_n(s) = Σ_{w∈U_n} η_n^{s·w̄}·ρ₂(η_n^w).
- π_ℓ = η_ℓ − 1 para todo primo ℓ (en S2 se usa π_q). π_p coincide con el π de §13, donde π = ω − 1 y ω = e^{−2π₀i/p}.
- 𝔮 = (π_p) es el primo de Z[η_p] sobre p, como en §13.
- 𝔓 es cualquier primo de Z[η_n] sobre p; en S2, 𝔔 es cualquier primo de Z[η_{pq}] sobre q.
- O_{(p)} es el anillo de elementos p-enteros del cuerpo en cuestión: O_{(p)} = {x ∈ Q(η_m) : v_𝔓(x) ≥ 0 para todo 𝔓 | p} (la localización de Z[η_m] en p). Z_{(𝔮)} es la localización en un solo primo 𝔮.
- rad(p) = Π_{𝔓 | p} 𝔓. Para x ∈ Q(η_n), «x ≡ y (mod 𝔓^k)» significa v_𝔓(x − y) ≥ k.
- C_p = Σ_{u=1}^{p−1} 1/sen(π₀·u/p) = 2·Σ_{u=1}^{p−1} 1/|η_p^u − 1|.
- **Caracteres:** χ recorre los caracteres de U_n.
  - τ(χ) = Σ_{x∈U_n} χ(x)·η_n^x. **No es** el G(χ) de §13, que usa e^{−2π₀i/p} sin signo.
  - S_χ = Σ_{u∈U_n} χ(u)·ρ(η_n^u).
  - A_n(χ) = τ(χ)·S_χ.
  - B_{1,χ} = (1/f)·Σ_{a=1}^{f} χ(a)·a, con f el conductor (aquí f = n).
- **Etiquetas renombradas respecto al informe de exploración**, para no chocar con §13 y §14:
  - el lema K pasa a ser **LK** (K es la suma de Kloosterman);
  - A1–A6 pasan a ser **RC1–RC6** (A1 es una representación de D4 en §13 (v));
  - V pasa a ser **CO** (V0 y Vm son matrices de §13);
  - T pasa a ser **TT** (T1 es un teorema de §14);
  - P2 y P3 pasan a ser **SA** y **SA-v** (P3p y P5q son resultados de §14);
  - J1, J2 y J4 pasan a ser **LJ1**, **LD₂** y **LJ**; J3 y J5 (observados) pasan a ser **OJ3** y **OJ5**, para no chocar con J_3 y J_5; OJ5 queda demostrado como **LJ4**;
  - los hechos auxiliares (F1)–(F5) de E𝔓 pasan a ser **(E𝔓-1)–(E𝔓-5)**.

**Fuentes.**
- `scripts/p19_exploracion.py` (exploración, dominio 2 ≤ n ≤ 60) y `scripts/test_p19.py`. La guarda de dominio cubre todas las funciones Python de este script que devuelven H_n o J_n (`nh`, `nj`, `h_pari`, `h_fft`, `h_directa` y `h_ld`, con `_dominio`), y `hdir` en PARI, que comprueba n ≤ 60 dentro de la propia función. También están protegidas `kloosterman_exps` y `plegar`, con las que se podría rehacer la vía B a mano. Hay un test por vía en n = 61. Hasta la revisión del 2026-12-12 solo tenían guarda `nh` y `nj`. `scripts/p18_nucleo.py`, que ya se usó en H23, **no** tiene guarda.
- CSV: `datos/p19_exploracion_*.csv`. Son cotas_s2, lema_k, galois, reciprocidad_pslq, trazas, trazas_relaciones, trazas_reciprocidad_cuadratica, multiplicatividad, separacion, coincidencias, expansion, salie, c2prima_en_H, valores, ceros_J, ceros_J_herencia, lema_J, lema_J_orden4, lema_J_orden4_formal, salie_valoracion, salie_pares, salie_todos_distintos, salie_constantes, ep_p3_fallos, potencias_primo, certificados, soporte_normas y tiempos.
- Commits f807d2d y 56058f6 (función `cotas_s2`, su test y `cotas_s2.csv`). Python 3.12.3, python-flint 0.9.0, PARI 2.17.2 (cypari2), mpmath 1.3.0, sympy 1.14.0 y numpy 2.5.5.
- Contraste con Wolfram: H_13(1), el grado 6 de H_13(1), H_5(1) = H_5(2), Tr H_7(1) = 10, Tr H_7(3) = −4, H_25(2) por SA, H_12(5) = 2, la identidad de LJ1 con n = 2..9 y la tabla de C_p de S2. Todo coincide.

**Estado: las demostraciones de esta sección están VERIFICADAS** (tres rondas, `informes/2026-12-12-verificacion-p19.md`): LK, G1–G4, RC1, RC3, RC4 (con dependencias citadas), M1, M2, E𝔓, LJ1, LD₂, LJ, LJ4, S2, S3 (con los corolarios 2p y 3p), SA y SA-v (a)–(e). Lo «observado» sigue sin demostrar. «Demostrado» quiere decir que hay una prueba escrita aquí; «observado», que solo se ha comprobado en n ≤ 60.

### 15.1 Lema K, Galois y reflexión

**LK. Para n ≥ 2 y todo r: H_n(r) = (1/n)·Σ_{y=0}^{n−1} y·K(y, r; n).**
- Sea z una raíz n-ésima de 1 con z ≠ 1. Entonces
  (z − 1)·Σ_{y<n} y·z^y = Σ_{y=1}^{n} (y−1)·z^y − Σ_{y=0}^{n−1} y·z^y = (n−1)·z^n − Σ_{y=1}^{n−1} z^y = (n − 1) + 1 = n.
  Por tanto ρ(z) = (1/n)·Σ_{y<n} y·z^y.
- Se aplica con z = η_n^u (u ∈ U_n, así que z ≠ 1), se multiplica por η_n^{r·ū}, se suma en u y se intercambian las sumas. ∎
- Consecuencia: n·H_n(r) ∈ Z[η_n].
- Comprobado de forma exacta en los 1829 pares (n, r) con 2 ≤ n ≤ 60, frente al inverso exacto en Q[x]/Φ_n calculado con PARI: 0 discrepancias.

**G1. σ_k(H_n(r)) = H_n(k²·r) para k ∈ U_n. En particular, H_n(r) es real.**
- σ_k(H_n(r)) = Σ_u η^{k·r·ū}·ρ(η^{k·u}).
- Con v = k·u, que recorre U_n, se tiene ū = k·v̄ y k·r·ū = k²·r·v̄.
- Con k = −1, que es la conjugación compleja, sale H real. ∎
- Lo mismo vale para J: σ_k(J_n(s)) = J_n(k²·s), con la misma prueba.

**G2. Reflexión general: H_n(r) + H_n(−r) = −c_n(r) para todo r.**
- ρ(z) + ρ(z⁻¹) = 1/(z−1) + z/(1−z) = −1.
- Por tanto H_n(r) + H_n(−r) = Σ_u η^{r·ū}·[ρ(η^u) + ρ(η^{−u})] = −Σ_u η^{r·ū} = −c_n(r), cambiando u por −u en el segundo sumando. ∎
- Si r es unidad, c_n(r) = μ(n) y se recupera R de §14.

**G3. Si r ∈ U_n, entonces H_n(r̄) = σ_{r̄}(H_n(r)). Si además r² ≡ −1 (mod n), entonces H_n(r) + H_n(r̄) = −μ(n).**
- Como r̄ = r̄²·r, basta aplicar G1 con k = r̄.
- Si r² ≡ −1, entonces r̄ ≡ −r y se aplica G2. ∎
- Es el análogo, dentro de un solo nivel, de la condición a² ≡ −1 de Girstmair (Du–Zhang).
- Comprobado en los 27 casos de n ≤ 60.

**G4. El número de órbitas de r ↦ k²·r (k ∈ U_n) en Z/n es Σ_{e | n} [U_e : U_e²] = Σ_{e | n} #{x ∈ U_e : x² = 1}.**
- Las clases con mcd(r, n) = n/e son (n/e)·s con s ∈ U_e, y k²·r = (n/e)·(k²·s mod e).
- La reducción U_n → U_e es sobreyectiva, así que los cuadrados de U_n cubren U_e².
- Las órbitas de esa capa son, por tanto, las clases de U_e/U_e².
- En un grupo abeliano finito, [U : U²] = |U[2]|. ∎
- En las unidades hay |U_n[2]| órbitas de tamaño φ(n)/|U_n[2]|. Ese tamaño es el grado máximo de H_n(r).
- **Lectura para la genericidad:**
  - dentro de una órbita, los valores son distintos si y solo si el grado de H_n(r) es igual al tamaño de la órbita;
  - entre órbitas vale el «todo o nada» de §13;
  - si λ(n) ≤ 2, todas las órbitas son puntos y los valores son racionales (§14).
- Comprobado en n ≤ 60: 0 discrepancias.

### 15.2 Reciprocidad y trazas

**RC1. No hay reciprocidad lineal entre niveles con coeficientes fijos.**
- **Lema (disyunción).** Si mcd(n, r) = 1, entonces Q(η_n) ∩ Q(η_r) = Q, porque [Q(η_{nr}) : Q] = φ(n)·φ(r). Por tanto, si x ∈ Q(η_n), y ∈ Q(η_r) y x + y ∈ Q, entonces x ∈ Q y y ∈ Q.
- **Enunciado.** Sean α, β, γ, δ ∈ Q fijos y f(n, r) ∈ span_Q{1, n/r, r/n, 1/(nr)}. Si
  α·H_n(r) + β·H_n(r̄) + γ·H_r(n) + δ·H_r(n̄) = f(n, r)
  (con r̄ = r⁻¹ mod n, n̄ = n⁻¹ mod r, y H_r evaluado en n mod r) se cumple en una familia de pares coprimos que contiene:
  - un par con {H_n(r), H_n(r̄), 1} Q-independiente;
  - un par con {H_r(n), H_r(n̄), 1} Q-independiente;
  - cuatro pares en los que las columnas 1, n/r, r/n y 1/(nr) son independientes;

  entonces α = β = γ = δ = 0 y f = 0.
- **Prueba.** Por el lema, α·H_n(r) + β·H_n(r̄) ∈ Q en cada par. En el primer par, eso fuerza α = β = 0; en el segundo, γ = δ = 0. Queda f = 0 en la familia, y los cuatro pares anulan los coeficientes. ∎
- **Datos (2 ≤ r < n ≤ 60, 1042 pares coprimos).**
  - 469 pares tienen rango 3 en los dos lados.
  - PSLQ a 60 dígitos (maxcoeff 10⁴) no encuentra relación en esos 469, cuya dimensión exacta es 0.
  - Encuentra 573 relaciones, todas exactas e intra-nivel; ninguna espuria y ninguna omitida.
  - Tipos de esas relaciones: valor racional, r² ≡ ±1, órbita de tamaño 2 (H + H′ ∈ Q) o grado deficiente. Solo n = 32 queda sin clasificar (ver CO).

**RC3. Traza. Si r ∈ U_n, entonces Tr_{Q(η_n)/Q} H_n(r) = −μ(n)·φ(n)/2 + Σ_{χ real impar} χ(r)·A_n(χ), con A_n(χ) ∈ Q, y A_n(χ) = −n·B_{1,χ} si χ es primitivo de conductor n.**
1. *Fourier en U_n.* Σ_{r∈U_n} χ(r)·H_n(r) = Σ_u ρ(η^u)·Σ_r χ(r)·η^{r·ū}. Con r = x·u, la suma interior vale χ(u)·τ(χ). Por tanto Ĥ(χ) = τ(χ)·S_χ y H_n(r) = (1/φ(n))·Σ_χ χ̄(r)·τ(χ)·S_χ.
2. *Traza.* Por G1, Tr H_n(r) = Σ_{k∈U_n} H_n(k²·r) = (1/φ(n))·Σ_χ χ̄(r)·τ(χ)·S_χ·Σ_k χ̄(k)², y la última suma vale φ(n)·[χ² = 1].
3. *Caracteres reales pares.* Al emparejar u con −u, como ρ(z) + ρ(z̄) = −1, se obtiene S_χ = −(1/2)·Σ_u χ(u) = −(φ(n)/2)·[χ = χ₀]. Además τ(χ₀) = c_n(1) = μ(n).
4. *Racionalidad.* σ_k(τ(χ)) = χ̄(k)·τ(χ) y σ_k(S_χ) = χ̄(k)·S_χ, así que σ_k fija A_n(χ) para χ real.
5. *χ primitivo.* Σ_{u∈U_n} χ(u)·η^{u·y} = χ̄(y)·τ(χ) para todo y (si mcd(y, n) > 1, ambos lados valen 0). Con LK, S_χ = τ(χ)·B_{1,χ̄}. Si χ es real, primitivo e impar, τ(χ)² = χ(−1)·n = −n (con η en lugar de e^{2π₀i/n} cambia χ(−1), que se cancela al elevar al cuadrado). Por tanto A = −n·B_{1,χ}. ∎
- En el paso 5 se usan dos hechos estándar: Σχ(u)η^{uy} = χ̄(y)τ(χ) para χ primitivo, y τ(χ)·τ(χ̄) = χ(−1)·n. Por ejemplo, Washington, *Cyclotomic Fields*, cap. 4 (sin ficha en `fuentes/`). No están reproducidos aquí.
- Comprobado en las unidades de n ≤ 60: 0 fallos.

**RC4. Reciprocidad de trazas en primos.** Sean p y q primos impares distintos.
- Tr H_p(q) − (p−1)/2 vale 0 si p ≡ 1 (mod 4), y (q/p)·(−p·B_{1,(·/p)}) si p ≡ 3 (mod 4).
- Sale de RC3, porque los caracteres reales módulo p son χ₀ y (·/p), y este es impar si y solo si p ≡ 3 (mod 4). ∎
- Si p ≡ q ≡ 3 (mod 4), los signos de Tr H_p(q) − (p−1)/2 y de Tr H_q(p) − (q−1)/2 son opuestos. Sale de la reciprocidad cuadrática y de B_{1,χ} < 0 para χ real impar (fórmula del número de clases; hecho citado, no reproducido).
- Es decir, para p > 3 la «reciprocidad de trazas» es la reciprocidad cuadrática ponderada por h(−p), porque B_{1,(·/p)} = −2h(−p)/w con w = 2. Con p = 3, w = 6 y −B_{1,(·/3)} = 1/3, así que el peso es 1/3.
- Comprobado en 240 pares ordenados de primos ≤ 60: 0 fallos. El control con el signo cambiado se acepta 0 veces.

### 15.3 Multiplicatividad

**M1 (clásico).** Si n = n₁n₂ con mcd(n₁, n₂) = 1, a = n₂⁻¹ mod n₁ y b = n₁⁻¹ mod n₂, entonces K(y, r; n) = K(a·y, a·r; n₁)·K(b·y, b·r; n₂).
- Sale del teorema chino del resto y de η_n^z = η_{n₁}^{a·z}·η_{n₂}^{b·z}, porque a·n₂ + b·n₁ ≡ 1 (mod n).
- 64 385 comprobaciones exactas en Z[C_n]: 0 fallos.

**M2. Triángulo.** Con n = n₁n₂ coprimos, n₁, n₂ ≥ 2 y a, b como en M1:
H_n(r) = −Σ_{0≤x₁<n₁, 0≤x₂<n₂, x₁·n₂ + x₂·n₁ ≥ n} K(x₁, a·r; n₁)·K(x₂, b·r; n₂).
1. Sea y ∈ [0, n) con y₁ = y mod n₁ e y₂ = y mod n₂. El entero Y = a·n₂·y₁ + b·n₁·y₂ es congruente con y módulo n, así que y = n·{a·y₁/n₁ + b·y₂/n₂}.
2. Con x₁ = a·y₁ mod n₁ y x₂ = b·y₂ mod n₂, que son biyecciones, se tiene {·} = x₁/n₁ + x₂/n₂ − [x₁/n₁ + x₂/n₂ ≥ 1].
3. Por M1, K(y, r; n) = K(x₁, a·r; n₁)·K(x₂, b·r; n₂), porque K(a·y, ·; n₁) solo depende de a·y mod n₁ = x₁.
4. Se sustituye en LK. Σ_{x₂} K(x₂, b·r; n₂) = Σ_u η_{n₂}^{b·r·ū}·Σ_{x₂} η_{n₂}^{x₂·u} = 0, porque u ≢ 0 y n₂ ≥ 2. Por tanto el término x₁/n₁ se anula, y por simetría también x₂/n₂.
5. Queda el término de la indicatriz. ∎
- La igualdad x₁·n₂ + x₂·n₁ = n no tiene solución en el rango, así que «≥» y «>» dan lo mismo. Por eso el control de M2 es la versión sin torsión, no la desigualdad estricta.
- Comprobado en las 40 factorizaciones de n ≤ 60 y en todo r: 0 fallos.

### 15.4 La expansión 𝔓-ádica E𝔓

**Hechos auxiliares.** Sean n = p·n′ con p ≥ 5 primo, p ∤ n′ y n′ ≥ 2, y 𝔓 un primo de Z[η_n] sobre p.
- **(E𝔓-1) v_𝔓(π_p) = 1 y v_𝔓(p) = p − 1 ≥ 4.**
  - En Z[η_p] se tiene (p) = 𝔮^{p−1} con 𝔮 = (π_p).
  - p no ramifica en Q(η_{n′}). En Q(η_n), el índice de ramificación de p es φ(p) = p − 1.
  - Como e(𝔓/p) = e(𝔓/𝔮)·(p − 1), se sigue que e(𝔓/𝔮) = 1. ∎
- **(E𝔓-2) Si θ ≠ 1 es una raíz n′-ésima de 1, entonces θ − 1 ∉ 𝔓.**
  - Π_{j=1}^{n′−1}(1 − η_{n′}^j) = n′, así que (1 − θ) divide a n′.
  - Si 1 − θ estuviera en 𝔓, se tendría n′ ∈ 𝔓 ∩ Z = pZ, lo que es falso. ∎
- **(E𝔓-3)** Para un entero 0 ≤ ν < p, η_p^ν = (1 + π_p)^ν = 1 + ν·π_p + C(ν, 2)·π_p² + π_p³·c, con c ∈ Z[η_p].
- **(E𝔓-4)** Si p ≥ 5, entonces Σ_{x=1}^{p−1} x^e ≡ 0 (mod p) para e ∈ {1, 2}, porque p − 1 ∤ e.
- **(E𝔓-5)** Si N y N₀ son enteros con N ≡ N₀ (mod p), entonces N − N₀ ∈ 𝔓^{p−1} ⊂ 𝔓⁴. Por tanto, al multiplicar por π_p^j y por un elemento 𝔓-entero, el error queda en 𝔓^{4+j} ⊂ 𝔓³.

**E𝔓. Teorema.** Sean n = p·n′ con p ≥ 5 primo, p ∤ n′ y n′ ≥ 2; α ∈ Z con α·n′ ≡ 1 (mod p) y β ∈ Z con β·p ≡ 1 (mod n′). Para todo r ∈ Z y todo primo 𝔓 | p de Z[η_n]:
H_n(r) ≡ −H_{n′}(β²·r) + α²·r·J_{n′}(β²·r)·π_p²  (mod 𝔓³).
- Todos los términos son 𝔓-enteros: los denominadores de H_{n′} y de J_{n′} solo contienen primos de 2n′ (LK y LJ1), y p ∤ 2n′ porque p ≥ 5. H_n(r) es 𝔓-entero por el paso 2.
- El enunciado no depende de los representantes:
  - si r cambia en un múltiplo de n, no cambia nada salvo el factor r de α²·r·J·π_p², que, como α, solo importa módulo p, porque p·(…)·π_p² ∈ 𝔓^{p+1} ⊂ 𝔓³;
  - β solo interviene módulo n′.

**Demostración.**
1. *Teorema chino del resto.* Como α·n′ + β·p ≡ 1 (mod n) (se comprueba módulo p y módulo n′), para todo entero z se cumple η_n^z = η_p^{α·z}·η_{n′}^{β·z}. Cada u ∈ U_n corresponde a un par (u_p, u′) ∈ U_p × U_{n′}, con u_p ∈ {1, …, p−1}; además ū ≡ ū_p (mod p) y ū ≡ ū′ (mod n′). Se definen:
   - ν ∈ {1, …, p−1} con ν ≡ α·u_p (mod p);
   - ν′ ∈ {0, …, p−1} con ν′ ≡ α·r·ū_p (mod p);
   - θ = η_{n′}^{β·u′} y ψ = η_{n′}^{β·r·ū′}.

   Entonces η_n^u = η_p^ν·θ y η_n^{r·ū} = η_p^{ν′}·ψ. Además θ ≠ 1, porque β·u′ es unidad módulo n′.
2. *Núcleo.* Sea D = θ − 1, que es unidad en 𝔓 por (E𝔓-2). Por (E𝔓-3), η_n^u − 1 = D·(1 + ε), con ε = (θ/D)·(ν·π_p + C(ν, 2)·π_p²) + π_p³·c′ ∈ 𝔓. Como 1/(1 + ε) = 1 − ε + ε² − ε³/(1 + ε), con ε³ ∈ 𝔓³ y 1 + ε unidad, y como ε² ≡ (θ/D)²·ν²·π_p² (mod 𝔓³), se obtiene
   ρ(η_n^u) ≡ D⁻¹ − θD⁻²·(ν·π_p + C(ν, 2)·π_p²) + θ²D⁻³·ν²·π_p²  (mod 𝔓³).
   En particular, η_n^u − 1 es unidad en 𝔓 y H_n(r) es 𝔓-entero.
3. *Producto.* Con (E𝔓-3) para η_p^{ν′} y despreciando 𝔓³:
   η_n^{r·ū}·ρ(η_n^u) ≡ ψ·[D⁻¹ + π_p·(ν′·D⁻¹ − ν·θD⁻²) + π_p²·(C(ν′, 2)·D⁻¹ − C(ν, 2)·θD⁻² + ν²·θ²D⁻³ − ν·ν′·θD⁻²)].
4. *Suma en u_p con u′ fijo* (θ, ψ y D fijos). Las sumas Σ_{u_p} f(ν, ν′) son enteras. Módulo p:
   - Σ 1 = p − 1 ≡ −1;
   - Σν ≡ Σν² ≡ 0 por (E𝔓-4), porque ν ≡ α·u_p recorre F_p^*;
   - Σν′ ≡ Σν′² ≡ 0, porque ν′ recorre F_p^* si p ∤ r y ν′ = 0 si p | r;
   - Σ C(ν, 2) = (Σν² − Σν)/2 ≡ 0, porque p es impar; lo mismo para ν′;
   - Σ ν·ν′ ≡ α²·r·Σ u_p·ū_p = α²·r·(p − 1) ≡ −α²·r, lo que también vale si p | r.

   Por (E𝔓-5), se pueden sustituir las sumas por sus restos. Queda
   Σ_{u_p} η_n^{r·ū}·ρ(η_n^u) ≡ −ψ·D⁻¹ + α²·r·θ·ψ·D⁻²·π_p²  (mod 𝔓³).
5. *Suma en u′.* Con w = β·u′ mod n′, que es una biyección de U_{n′}, se tiene θ = η_{n′}^w, ū′ = β·w̄ y ψ = η_{n′}^{β²·r·w̄}. Entonces
   - Σ_{u′} ψ/(θ − 1) = H_{n′}(β²·r);
   - Σ_{u′} θ·ψ/(θ − 1)² = J_{n′}(β²·r). ∎
- *Dónde se usa p ≥ 5:* en (E𝔓-4) con e = 2 y en (E𝔓-5), que solo necesita v_𝔓(p) ≥ 3; p ≥ 5 lo da, porque v_𝔓(p) = p − 1 ≥ 4 (con p = 3, v_𝔓(3) = 2). La hipótesis es necesaria: con p = 3 la congruencia falla módulo 𝔓³ en los 13 módulos con 3 ∥ n, n/3 ≥ 2 y n ≤ 60 (n = 6, 12, …, 57, 60; `fallos_ep_p3`, `datos/p19_exploracion_ep_p3_fallos.csv`; por ejemplo, 2 valores de r fallan en n = 6 y 54 en n = 57).
- Si n′ = 1, D = 0 y el desarrollo no vale. Ese caso es C2′, que en términos de H se escribe H_p(t) ≡ 1/2 − (t/12)·π_p² (mod 𝔮³) para p ≥ 7; comprobado en p = 7..59.
- **Comprobación.** En los 28 casos (n, p) de n ≤ 60, con todo r y todo 𝔓 | p, v_𝔓(resto) ≥ 3.
  - El control sin el término π_p² baja a v = 2 en algún r con p ∤ r en los 28 casos (columna `v_min_control_sin_pi2_r_no_div_p`).
  - No baja en todas las unidades. Con n′ = 4 (n = 20, 28, 44 y 52) no baja en ninguna, porque s = β²·r es impar y J_4(s) = 0. Con n′ = 5 baja solo en la mitad, porque J_5(±1) = 0 y s = β²·r recorre U_5 de forma uniforme.

**Corolario (separación en n = p·n′).** Sean r₁ y r₂ unidades módulo n con r₁ ≢ r₂, y s_i = β²·r_i mod n′.
- Si r₁ ≢ r₂ (mod n′), entonces H_n(r₁) − H_n(r₂) ≡ −(H_{n′}(s₁) − H_{n′}(s₂)) (mod rad(p)²).
- Si r₁ ≡ r₂ (mod n′), entonces H_n(r₁) − H_n(r₂) ≡ α²·(r₁ − r₂)·J_{n′}(s₁)·π_p² (mod rad(p)³).
- Los certificados son:
  - caso A: H_{n′}(s₁) − H_{n′}(s₂) ∉ p·O_{(p)};
  - caso B: J_{n′}(s₁) ∉ p·O_{(p)}.
- Cualquiera de los dos implica H_n(r₁) ≠ H_n(r₂).

### 15.5 El núcleo J

**LJ1.**
- (a) Si z^n = 1 y z ≠ 1, entonces ρ₂(z) = (1/(2n))·Σ_{y<n} y·(n − y)·z^y. Por tanto J_n(s) = (1/(2n))·Σ_{y<n} y·(n−y)·K(y, s; n) y 2n·J_n(s) ∈ Z[η_n].
- (b) J_p(0) = −(p² − 1)/12 para p primo.
- Prueba de (a):
  - como en LK, (z − 1)·Σ y²·z^y = (n−1)² + Σ_{y=1}^{n−1}(1 − 2y)·z^y = n² − 2n − 2n/(z−1);
  - por tanto Σ y²·z^y = (n² − 2n)/(z − 1) − 2n/(z − 1)²;
  - con LK, Σ y·(n − y)·z^y = 2n/(z − 1) + 2n/(z − 1)² = 2n·z/(z − 1)².
- Prueba de (b): por (a) con s = 0, K(y, 0; p) = c_p(y), que vale −1 si p ∤ y. El término y = 0 es nulo. Entonces J_p(0) = −(1/(2p))·Σ_{y=1}^{p−1} y·(p − y) = −(1/(2p))·p(p−1)·(p/2 − (2p−1)/6) = −(p − 1)(p + 1)/12. ∎

**LD₂. Si n = q·n′ con q primo y n′ ≥ 2, entonces J_n(q·s) = q²·J_{n′}(s) − [q ∤ n′]·J_{n′}(q̄·s), con q̄ = q⁻¹ mod n′.**
1. Se parte de Σ_{j<q} 1/(y·η_q^j − 1) = q/(y^q − 1) (paso 2 de LD en §14), se deriva respecto a y y se multiplica por −y. Sale Σ_j ρ₂(y·η_q^j) = q²·ρ₂(y^q).
2. η_n^{q·s·ū} = η_{n′}^{s·ū} solo depende de w = u mod n′.
3. Las q elevaciones u = w + n′·j cumplen η_n^u = η_n^w·η_q^j y (η_n^w)^q = η_{n′}^w ≠ 1.
4. Si q | n′, todas las elevaciones son unidades.
5. Si q ∤ n′, hay que restar la elevación u₀ = q·v, con v ≡ q̄·w (mod n′). Su término es η_{n′}^{s·w̄}·ρ₂(η_{n′}^v), y como w̄ = q̄·v̄, la suma en v da J_{n′}(q̄·s). ∎
- Comprobado en 822 casos: 0 fallos.
- **Ceros heredados (demostrado).**
  - J_4(s) = −(1/2)·((−i)^s + i^s) = 0 si s es impar, porque ρ₂(±i) = −1/2.
  - J_5(±1) = 0 se calcula de forma exacta (`ceros_J`).
  - Por LD₂, si J_{n′}(s) = 0 y además J_{n′}(q̄·s) = 0 cuando q ∤ n′, entonces J_{q·n′}(q·s) = 0.

**LJ. Lema J: para p ≥ 7 primo y todo s ∈ Z, J_p(s) ≡ 1/12 (mod 𝔮). Por tanto J_p(s) ∈ Z[η_p], J_p(s) ≠ 0 y v_𝔮(J_p(s)) = 0.**
Se trabaja en Z_{(𝔮)}, el anillo local de Z[η_p] en 𝔮. Abreviamos π = π_p, con v_𝔮(p) = p − 1 ≥ 6.
1. *Desarrollo de η^w − 1.* Para w ∈ {1, …, p−1}:
   η^w − 1 = Σ_{j=1}^{w} C(w, j)·π^j = w·π·(1 + δ_w), con δ_w = Σ_{j=2}^{w} (C(w−1, j−1)/j)·π^{j−1}.
   - Los denominadores j ≤ p − 1 son primos con p, así que δ_w ∈ 𝔮.
   - δ_w = ((w−1)/2)·π + π²·c_w, con c_w ∈ Z_{(𝔮)}.
   - w es unidad p-ádica.
2. *ρ₂.* (1 + δ_w)⁻² = 1 − (w − 1)·π + π²·(…) y η^w = 1 + w·π + π²·(…). Por tanto
   ρ₂(η^w) = w⁻²·π⁻²·(1 + π + π²·e_w), con e_w ∈ Z_{(𝔮)}.
3. *Numerador.* Sea m_w ∈ {0, …, p−1} con m_w ≡ s·w̄ (mod p). Por (E𝔓-3), η^{s·w̄} − 1 = η^{m_w} − 1 = m_w·π + C(m_w, 2)·π² + π³·f_w.
4. *Producto.* (η^{s·w̄} − 1)·ρ₂(η^w) = w⁻²·[m_w·π⁻¹ + (C(m_w, 2) + m_w) + π·g_w], con g_w ∈ Z_{(𝔮)}.
5. *Suma en w.* J_p(s) − J_p(0) = Σ_w (η^{s·w̄} − 1)·ρ₂(η^w) = A·π⁻¹ + B + π·(…), con
   A = Σ_w m_w/w² ∈ Z_{(p)} y B = Σ_w (C(m_w, 2) + m_w)/w² ∈ Z_{(p)}.
   Módulo p, 1/w² ≡ w̄² y m_w ≡ s·w̄. Por tanto:
   - A ≡ s·Σ_x x³ ≡ 0, porque p − 1 ∤ 3;
   - B ≡ (s²·Σ_x x⁴ + s·Σ_x x³)/2 ≡ 0, porque p − 1 ∤ 4 y p − 1 ∤ 3, es decir, **p ≥ 7**.

   De A ∈ p·Z_{(p)} se deduce A·π⁻¹ ∈ 𝔮^{p−2} ⊂ 𝔮, y de B ∈ p·Z_{(p)}, que B ∈ 𝔮. Así, J_p(s) ≡ J_p(0) (mod 𝔮).
6. *Valor.* Por LJ1 (b), J_p(0) = −(p² − 1)/12. Como J_p(0) − 1/12 = −p²/12 ∈ 𝔮, se tiene J_p(s) ≡ 1/12 (mod 𝔮), y 12 es unidad p-ádica.
7. *Integralidad.* Cada ρ₂(η^w) está en 𝔮⁻², porque (η^w − 1) = 𝔮. Así que J_p(s) ∈ 𝔮⁻² solo tiene denominadores en 𝔮, y como v_𝔮(J_p(s)) = 0, J_p(s) ∈ Z[η_p]. ∎
- Con p = 5, el paso 5 falla en Σx⁴, y de hecho J_5(±1) = 0.
- Comprobado en p = 7..59: v_𝔮(J_p(s) − 1/12) ≥ 2 con p = 7 y ≥ 4 con p ≥ 11.

**LJ4. Lema J de orden 4 (VERIFICADO, segunda ronda).** Para p ≥ 11 primo y todo s ∈ Z:
J_p(s) − J_p(0) ≡ −(s²/480)·π_p⁴  (mod 𝔮⁵).
En consecuencia, para todo s ∈ U_p se tiene v_𝔮(J_p(s) − J_p(0)) = 4 (antes era el observado OJ5).

Se trabaja en Z_{(𝔮)}. Abreviamos π = π_p y η = η_p, con v_𝔮(p) = p − 1 ≥ 10. Para un entero o una indeterminada Z, C(Z, j) = Z(Z − 1)⋯(Z − j + 1)/j!.
1. *Serie formal.* En Q[X, Y][[t]] se definen:
   - N = Σ_{j≥1} C(X, j)·t^{j−1}, de modo que (1 + t)^X − 1 = t·N;
   - E = Σ_{j≥0} C(Y, j)·t^j = (1 + t)^Y;
   - d = Σ_{j≥2} (C(Y, j)/Y)·t^{j−1}, de modo que (1 + t)^Y − 1 = Y·t·(1 + d). C(Y, j)/Y = (Y − 1)⋯(Y − j + 1)/j! es un polinomio.

   Sea c_e(X, Y) el coeficiente de t^{e+1} en N·E·(1 + d)⁻², para e = −1, …, 4. Así, T(X, Y; t) = ((1+t)^X − 1)·(1+t)^Y/((1+t)^Y − 1)² = Y⁻²·Σ_e c_e(X, Y)·t^e + O(t⁵).
2. *Especialización.* Sean w ∈ {1, …, p−1} y m ∈ {0, …, p−1}. Al poner X = m, Y = w y t = π, las sumas binomiales son finitas y exactas:
   - η^m − 1 = π·N(m, π);
   - η^w = E(w, π);
   - η^w − 1 = w·π·(1 + d_w), con d_w = d(w, π).

   La especialización conmuta con las series: como polinomios, C(m, j) = 0 si j > m y C(w, j)/w = 0 si j > w, así que al poner X = m e Y = w las series N, E y d se convierten en los polinomios finitos de arriba. Los coeficientes C(m, j), C(w, j) y C(w, j)/w (j ≤ p − 1) están en Z_{(p)}, así que d_w ∈ 𝔮 y 1 + d_w es unidad. Por tanto (η^m − 1)·ρ₂(η^w) = w⁻²·π⁻¹·N(m, π)·E(w, π)·(1 + d_w)⁻².
3. *Truncamiento.* Se cumple la identidad (1 + d)⁻² = Σ_{i=0}^{5} (−1)^i·(i + 1)·d^i + d⁶·(6d + 7)/(1 + d)², comprobada con sympy. Con d_w ∈ 𝔮, el último término está en 𝔮⁶. El resto es un polinomio en π con coeficientes en Z_{(p)}, cuyos coeficientes de π^{e+1} con e ≤ 4 son los c_e(m, w). Por tanto
   (η^m − 1)·ρ₂(η^w) ≡ w⁻²·Σ_{e=−1}^{4} c_e(m, w)·π^e  (mod 𝔮⁵).
   - Los denominadores de c_e solo contienen los primos 2, 3 y 5 (`coeficientes_formales_J`), que son primos con p, así que c_e(m, w) ∈ Z_{(p)}.
4. *Suma en w.* Sea m_w ∈ {0, …, p−1} con m_w ≡ s·w̄ (mod p). Como en LJ, J_p(s) − J_p(0) = Σ_w (η^{s·w̄} − 1)·ρ₂(η^w), de donde
   J_p(s) − J_p(0) ≡ Σ_{e=−1}^{4} S_e·π^e (mod 𝔮⁵), con S_e = Σ_w w⁻²·c_e(m_w, w) ∈ Z_{(p)}.
   - Si S_e ∈ p·Z_{(p)}, entonces S_e·π^e ∈ 𝔮^{p−1+e} ⊂ 𝔮⁵, porque p − 2 ≥ 5. Así que solo importa S_e módulo p.
5. *Reducción a un polinomio de Laurent.* Módulo p, w⁻² ≡ w̄² y m_w ≡ s·w̄. Como c_e tiene coeficientes en Z_{(p)}, S_e ≡ Σ_{w∈F_p^*} L_e(w) (mod p), donde L_e(Y) = Y⁻²·c_e(s/Y, Y) ∈ Z_{(p)}[s][Y, Y⁻¹].
6. *Sumas de potencias.* Para todo e′ ∈ Z, Σ_{w∈F_p^*} w^{e′} ≡ −[p − 1 | e′] (mod p).
   - Los exponentes de Y en L_e, para e ≤ 4, están en [−8, 1] (`coeficientes_formales_J`).
   - Si p − 1 > 8, el único múltiplo de p − 1 en ese rango es 0, y S_e ≡ −CT_Y(L_e), donde CT_Y es el término independiente de Y.
7. *Coeficientes.* Con sympy, y coincidiendo con Wolfram (`Series` del mismo T): −CT_Y(L_e) = 0 para e = −1, 0, 1, 2 y 3, y −CT_Y(L_4) = −s²/480.
   - Por tanto J_p(s) − J_p(0) ≡ −(s²/480)·π⁴ (mod 𝔮⁵).
   - Como 480 = 2⁵·3·5 y p ≥ 11, −s²/480 está en Z_{(p)}, y es unidad si y solo si p ∤ s. En ese caso v_𝔮(J_p(s) − J_p(0)) = 4. ∎
- *Dónde se usa p ≥ 11:* en p − 1 > 8 (paso 6) y en p ∤ 480 (paso 7). Con p = 7, p − 1 = 6 divide a −6, que está en el rango de exponentes, y de hecho la valoración es 2.
- Los términos e = −1 y e = 0 son los A·π⁻¹ y B de LJ, así que LJ4 refina LJ.
- **Comprobación exacta** (`comprobar_lj4`, `datos/p19_exploracion_lema_J_orden4.csv`). En p = 11..59 y para todo s ∈ U_p, v_𝔮(J_p(s) − J_p(0) + (s²/480)·π⁴) ≥ 5 y v_𝔮(J_p(s) − J_p(0)) = 4.
  - Control: con 240 en lugar de 480, el resto se queda en v = 4.
  - Con p = 7, v = 2.
  - Los coeficientes formales están en `datos/p19_exploracion_lema_J_orden4_formal.csv`.

### 15.6 Separación: S2, S3, SA y SA-v

**Cotas de tamaño (para S2 y S3).** Para todo k ∈ U_n:
- |σ_k(H_n(s))| ≤ Σ_{u∈U_n} 1/|η_n^u − 1|, porque k permuta U_n y |η^{s·ū}| = 1;
- |σ_k(J_n(s))| ≤ Σ_{u∈U_n} 1/|η_n^u − 1|², usando ρ₂(z) = −1/|z − 1|².

Con n = p primo, estas cotas valen C_p/2 y −J_p(0) = (p² − 1)/12.

**Lema N.** Sean ℓ un primo con ℓ ∤ n′ y x ∈ Z[η_{n′}].
- (a) Si x ∈ 𝔏 para todo primo 𝔏 de Z[η_{ℓn′}] sobre ℓ, entonces x ∈ ℓ·Z[η_{n′}].
  - Motivo: ℓ no ramifica en Q(η_{n′}), así que ℓ·Z[η_{n′}] = 𝔩₁⋯𝔩_g con primos distintos.
  - Cada 𝔩_i es 𝔏 ∩ Z[η_{n′}] para algún 𝔏, porque en una extensión entera todo primo tiene alguno encima.
  - Por tanto x ∈ ∩𝔩_i = Π𝔩_i.
- (b) Si además x ≠ 0, entonces |N(x)| = ℓ^{φ(n′)}·|N(x/ℓ)| ≥ ℓ^{φ(n′)}, así que máx_k |σ_k(x)| ≥ ℓ. ∎

**S2. Proposición.** Sean p ≥ 7 y q primos con q > máx(C_p, (p² − 1)/12). Entonces los φ(pq) valores H_{pq}(r), r ∈ U_{pq}, son distintos dos a dos.
- Como 1/sen x ≥ 1 y 1/sen x ≥ 1/x en (0, π₀/2], C_p ≥ (p − 3) + 2p/π₀ > p para p ≥ 5. Por tanto q > p (en particular, q ≠ p) y q ≥ 11.
- Valores de C_p y q mínimo cubierto (`datos/p19_exploracion_cotas_s2.csv`, función `cotas_s2`: C_p por dos vías a 50 dígitos; control: el primo anterior a q mínimo no supera el umbral; coincide con Wolfram):

  | p | 7 | 11 | 13 | 17 | 19 | 23 | 29 | 31 |
  |---|---|---|---|---|---|---|---|---|
  | C_p | 9,22 | 17,66 | 22,26 | 32,02 | 37,13 | 47,75 | 64,48 | 70,25 |
  | (p²−1)/12 | 4 | 10 | 14 | 24 | 30 | 44 | 70 | 80 |
  | q mínimo | 11 | 19 | 23 | 37 | 41 | 53 | 71 | 83 |

- Asintóticamente, la condición es q ≳ p²/12.
- **Demostración.** Se aplica E𝔓 con el primo q en el papel de p y n′ = p. Vale porque q ≥ 5, q ∤ p y p ≥ 2. Sean α = p⁻¹ mod q y β = q⁻¹ mod p. Para todo 𝔔 | q:
  H_{pq}(r) ≡ −H_p(β²·r) + α²·r·J_p(β²·r)·π_q²  (mod 𝔔³).

  Supongamos H_{pq}(r₁) = H_{pq}(r₂) con r₁ ≢ r₂, y sea s_i = β²·r_i mod p.
  - **Integralidad de H_p (con C2′).** Por C2′ (§13, VERIFICADO), 2·H_p(t) − 1 ≡ −(t/6)·π_p² (mod 𝔮³) para p ≥ 7; es la forma 2F(t) − p ≡ … dividida por p, con F(t) = p·H_p(t). Por tanto v_𝔮(H_p(t)) ≥ 0. Como H_p(t) ∈ (1/p)·Z[η_p] (LK) y solo 𝔮 divide a p, H_p(t) ∈ Z[η_p]. Además, si s₁ ≢ s₂, entonces v_𝔮(H_p(s₁) − H_p(s₂)) = 2, así que la diferencia no es 0.
  - **Caso A: r₁ ≢ r₂ (mod p).**
    1. s₁ ≢ s₂. Al restar las congruencias, d = H_p(s₁) − H_p(s₂) ∈ 𝔔² ⊂ 𝔔 para todo 𝔔 | q; el término π_q² es 𝔔-entero, porque J_p(s) ∈ (1/2p)·Z[η_p] (LJ1) y q ∤ 2p. LJ solo hace falta en el caso B.
    2. d ∈ Z[η_p] y d ≠ 0, así que por el lema N, máx_k |σ_k(d)| ≥ q.
    3. Pero σ_k(d) = H_p(k²·s₁) − H_p(k²·s₂) por G1, cuyo módulo es ≤ C_p/2 + C_p/2 = C_p < q. Contradicción.
  - **Caso B: r₁ ≡ r₂ (mod p).**
    1. s₁ = s₂ = s y r₁ ≢ r₂ (mod q).
    2. 0 ≡ α²·(r₁ − r₂)·J_p(s)·π_q² (mod 𝔔³). Como v_𝔔(π_q) = 1 por (E𝔓-1) en q, se tiene α²·(r₁ − r₂)·J_p(s) ∈ 𝔔.
    3. El entero α²·(r₁ − r₂) no es divisible por q, así que no está en 𝔔. Como 𝔔 es primo, J_p(s) ∈ 𝔔 para todo 𝔔.
    4. Por LJ, J_p(s) ∈ Z[η_p] y J_p(s) ≠ 0. Por el lema N, máx_k |σ_k(J_p(s))| ≥ q.
    5. Pero |σ_k(J_p(s))| = |J_p(k²·s)| ≤ (p² − 1)/12 < q. Contradicción. ∎
- No hay casos en n ≤ 60 (el primero es 77): **solo están comprobados sus ingredientes** (C2′, E𝔓 y LJ).
- **No cubre:**
  - pares de primos cercanos, por ejemplo 11·13 y 11·17;
  - las clases no unidad;
  - las combinaciones de T1 que dan F[g, t] con g > 1.

**S3. Proposición.** Sea n′ ≥ 2 tal que:
- (a) los valores H_{n′}(s), s ∈ U_{n′}, son distintos dos a dos;
- (b) J_{n′}(s) ≠ 0 para todo s ∈ U_{n′}.

Sean M_H = máx_{s≠s′, k} |σ_k(H_{n′}(s) − H_{n′}(s′))| y M_J = máx_{s, k} |σ_k(J_{n′}(s))|. Entonces, para todo primo p ≥ 5 con p ∤ n′, p > n′·M_H y p > 2n′·M_J, los valores H_{pn′}(r), r ∈ U_{pn′}, son distintos dos a dos.
- **Demostración.** Es la de S2, con E𝔓 en p y n′:
  - en el caso A se usa x = n′·(H_{n′}(s₁) − H_{n′}(s₂)), que está en Z[η_{n′}] por LK;
  - en el caso B se usa x = 2n′·J_{n′}(s), que está en Z[η_{n′}] por LJ1;
  - como p ∤ 2n′, x ∈ 𝔓 para todo 𝔓 | p, y el lema N (b) da p ≤ máx|σ_k(x)|. Contradicción. ∎
- **Corolarios (demostrados).**
  - n′ = 2: U_2 = {1}, así que solo hay caso B. J_2(1) = (−1)·ρ₂(−1) = 1/4, de donde 2n′·M_J = 1. Por tanto, **para todo primo p ≥ 5, los valores de H_{2p} en las unidades son distintos**.
  - n′ = 3: H_3(1) = 1 y H_3(2) = 0, así que M_H = 1. J_3(s) = −(1/3)·c_3(s) = 1/3 en las unidades, así que 2n′·M_J = 2. Por tanto, **para todo primo p ≥ 5, los valores de H_{3p} en las unidades son distintos**.
  - Los datos lo confirman en 10, 14, 15, 21, 22, 26, 33, 34, 38, 39, 46, 51, 57 y 58.
  - En n′ = 4 y n′ = 5 falla (b) (J_4(±1) = J_5(±1) = 0), y en n′ = 5 también falla (a).

**SA. Salié en p². Si p es primo impar y r ∈ U_{p²}, entonces H_{p²}(r) = (1/p)·Σ_{ℓ∈U_{p²}} ⟨ℓ²·r̄⟩·η_{p²}^{2ℓ}, donde ⟨x⟩ ∈ [0, p²) es el resto.**
1. Se parametriza U_{p²} con u = x̃ + p·t, donde x̃ es un representante cualquiera de cada clase x ∈ F_p^* y t = 0..p−1. Con x̃⁻¹ el inverso de x̃ módulo p², ū ≡ x̃⁻¹ − p·t·x̃⁻² (mod p²).
2. *K se anula si p | y.* En ese caso y·u ≡ y·x̃ (mod p²), así que la suma en t es Σ_t η_p^{−r·t·x̃⁻²} = 0, porque p ∤ r. Por tanto K(y, r; p²) = 0.
3. *K si p ∤ y.* El exponente es y·x̃ + r·x̃⁻¹ + p·t·(y − r·x̃⁻²), y la suma en t da p·[y·x² ≡ r (mod p)].
   - Para cada solución x, se toma el levantamiento de Hensel x̃ con y·x̃² ≡ r (mod p²), que es único porque 2y·x ≢ 0 (p impar). Entonces r·x̃⁻¹ ≡ y·x̃ y la fase es η^{2y·x̃}.
   - Con ℓ = y·x̃ se tiene ℓ² ≡ y·r, y x ↦ ℓ es una biyección sobre {ℓ : ℓ² ≡ y·r (mod p²)}.
   - Por tanto K(y, r; p²) = p·Σ_{ℓ² ≡ y·r} η^{2ℓ}.
4. Se sustituye en LK. Cada ℓ ∈ U_{p²} aparece exactamente con y = ⟨ℓ²·r̄⟩. ∎
- Comprobado con p = 3, 5 y 7. El control p = 2 falla, como debe.

**SA-v. Teorema: valoraciones en p² (VERIFICADO, segunda ronda).** Sean p primo impar, η = η_{p²}, λ = η − 1 y 𝔓 = (λ).
- 𝔓 es el único primo de Z[η] sobre p (p es totalmente ramificado), con v_𝔓(λ) = 1 y v_𝔓(p) = p(p − 1).
- Aquí 𝔮 **no** es primo: π_p·Z[η] = 𝔓^p, y v_𝔓(π_p) = p.

Para r, r₁, r₂ ∈ U_{p²}:
- (a) H_{p²}(r) ≡ −(p·r̄/2)·λ⁻² (mod 𝔓^{p²−p−1}). En particular, v_𝔓(H_{p²}(r)) = p² − p − 2.
- (b) Si r₁ ≢ r₂ (mod p), entonces v_𝔓(H_{p²}(r₁) − H_{p²}(r₂)) = p² − p − 2.
- (c) Si r₁ ≡ r₂ (mod p) y r₁ ≢ r₂ (mod p²), entonces v_𝔓(H_{p²}(r₁) − H_{p²}(r₂)) = p² − 3.
- (d) **Corolario:** para todo primo impar p, los φ(p²) valores H_{p²}(r), r ∈ U_{p²}, son distintos dos a dos.
- (e) Si p = 3 o p ≥ 7, también lo son los p² valores en todas las clases r mod p² (véase SA-v (e), más abajo).

**Lema W (Wilson).** Sean p primo impar, j ∈ {1, 2} y b_j(k) = Σ_{a=1}^{p−1} a^j·C(2a, k) ∈ Z. Entonces:
- b₁(k) ≡ 0 (mod p) para 0 ≤ k ≤ p − 3, y b₁(p − 2) ≡ −1/2;
- b₂(k) ≡ 0 (mod p) para 0 ≤ k ≤ p − 4, y b₂(p − 3) ≡ 1/2.

*Demostración.* Para k ≤ p − 1, C(2a, k) es un polinomio en a, con coeficientes en Z_{(p)} y término principal (2^k/k!)·a^k; si k ≥ 1, no tiene término constante. Así, a^j·C(2a, k) solo tiene monomios a^e con j ≤ e ≤ k + j, y Σ_{a=1}^{p−1} a^e ≡ −[p − 1 | e] (mod p) para e ≥ 1.
- Si k + j ≤ p − 2, ningún e es múltiplo de p − 1, así que b_j(k) ≡ 0.
- Si k + j = p − 1, solo contribuye e = p − 1, y b_j(k) ≡ −2^k/k!.
- Por Wilson, (p − 2)! ≡ 1 y (p − 3)! ≡ −1/2. Como 2^{p−1} ≡ 1:
  - b₁(p − 2) ≡ −2^{p−2} ≡ −1/2;
  - b₂(p − 3) ≡ 2^{p−2} ≡ 1/2. ∎
- Comprobado en p = 3..59 (`constantes_sa_v`, `datos/p19_exploracion_salie_constantes.csv`) y con Wolfram en p = 3, 5, 7 y 11. Son sumas de enteros; no se calcula ningún H_n.

**Demostración de SA-v.**
1. *Fórmula cerrada.* En SA se escribe ℓ = a + p·b, con a ∈ {1, …, p−1} y b ∈ {0, …, p−1}. Sea ⟨a²·r̄⟩ = α₀(a) + p·α₁(a), con 0 ≤ α₀, α₁ < p.
   - Como ℓ²·r̄ ≡ a²·r̄ + 2ab·p·r̄ (mod p²), se tiene ⟨ℓ²·r̄⟩ = α₀ + p·t, con t = ⟨α₁ + 2a·r̄·b⟩_p.
   - b ↦ t es una biyección de {0, …, p−1}, y 2b ≡ x_a·(t − α₁) (mod p), con x_a ≡ r·ā (mod p).
   - Como η^{2ℓ} = η^{2a}·η_p^{2b}, y con θ_a = η_p^{x_a} ≠ 1, Σ_t θ_a^t = 0 y Σ_{t=0}^{p−1} t·θ^t = p/(θ − 1), se obtiene
     Σ_b ⟨ℓ²·r̄⟩·η^{2ℓ} = η^{2a}·θ_a^{−α₁}·Σ_t (α₀ + p·t)·θ_a^t = p²·η^{2a}·θ_a^{−α₁}/(θ_a − 1).
   - La identidad Σ t·θ^t = p/(θ − 1) sale de (θ − 1)·Σ_{t<p} t·θ^t = (p − 1)·θ^p − Σ_{t=1}^{p−1} θ^t = (p − 1) + 1.

   Así que **(SA′)** H_{p²}(r) = p·Σ_{a=1}^{p−1} η^{2a}·θ_a^{−α₁(a)}/(θ_a − 1).
   - Comprobado de forma exacta con p = 3, 5 y 7 (columna `fallos_formula_cerrada`): 0 fallos.
2. *Descomposición.* Para un entero α ≥ 0, θ^{−α}/(θ − 1) = 1/(θ − 1) + g(θ, α), con g(θ, α) = (θ^{−α} − 1)/(θ − 1) = −θ^{−1}·Σ_{i=0}^{α−1} θ^{−i} ∈ Z[η_p].
   - g(θ, α) solo depende de α módulo p.
   - g(θ, α) ≡ −α (mod π_p), porque θ ≡ 1 (mod π_p).

   Por tanto H_{p²}(r) = p·A(r) + p·G(r), con A(r) = Σ_a η^{2a}/(θ_a − 1) y G(r) = Σ_a η^{2a}·g(θ_a, α₁(a)) ∈ Z[η]. A(r) solo depende de r módulo p, a través de x_a.
3. *Valoraciones básicas.*
   - π_p = (1 + λ)^p − 1 = λ^p·(1 + μ), con μ = Σ_{j=1}^{p−1} C(p, j)·λ^{j−p} y v_𝔓(μ) ≥ p(p − 1) − (p − 1) = (p − 1)² ≥ 1. Así, π_p⁻¹ − λ^{−p} = −λ^{−p}·μ/(1 + μ), con v_𝔓(π_p⁻¹ − λ^{−p}) = v_𝔓(μ) − p ≥ p² − 3p + 1. En particular está en 𝔓^{1−p}, que es lo que se usa.
   - Por el paso 1 de LJ, θ_a − 1 = x_a·π_p·(1 + δ) con δ ∈ π_p·Z_{(𝔮)}, de modo que 1/(θ_a − 1) − 1/(x_a·π_p) es 𝔓-entero.
4. *(a).*
   - Por el paso 3, A(r) ≡ π_p⁻¹·Σ_a η^{2a}/x_a, módulo elementos 𝔓-enteros.
   - Como 1/x_a ≡ a·r̄ (mod p) y p·π_p⁻¹ ∈ 𝔓^{p²−2p} es entero, A(r) ≡ r̄·π_p⁻¹·Σ_{a=1}^{p−1} a·η^{2a}, módulo elementos 𝔓-enteros.
   - Σ_a a·η^{2a} = Σ_k b₁(k)·λ^k. Por el lema W, los b₁(k) con k ≤ p − 3 están en pZ ⊂ 𝔓^{p²−p}, así que Σ_a a·η^{2a} ≡ −(1/2)·λ^{p−2} (mod 𝔓^{p−1}).
   - Por el paso 3, A(r) ≡ −(r̄/2)·λ^{p−2}·λ^{−p} = −(r̄/2)·λ⁻² (mod 𝔓⁻¹).
   - G(r) es entero. Multiplicando por p (v_𝔓(p) = p² − p), H_{p²}(r) ≡ −(p·r̄/2)·λ⁻² (mod 𝔓^{p²−p−1}).
   - El término principal tiene valoración p² − p − 2, porque r̄/2 es unidad (p impar).
5. *(b).* Al restar (a) para r₁ y r₂: H(r₁) − H(r₂) ≡ −(p/2)·(r̄₁ − r̄₂)·λ⁻² (mod 𝔓^{p²−p−1}). Además, r̄₁ − r̄₂ es unidad p-ádica si y solo si r₁ ≢ r₂ (mod p).
6. *(c).* Sean r₂ = r₁ + p·m, con p ∤ m.
   - Los x_a coinciden, así que A(r₁) = A(r₂) exactamente y H(r₁) − H(r₂) = p·(G(r₁) − G(r₂)).
   - r̄₂ ≡ r̄₁ − p·m·r̄₁² (mod p²), así que α₀ no cambia y α₁(a; r₂) ≡ α₁(a; r₁) − c·a² (mod p), con c = m·r̄₁² y p ∤ c.
   - Por el paso 2, G(r₁) − G(r₂) ≡ −Σ_a η^{2a}·(α₁(a; r₁) − α₁(a; r₂)) ≡ −c·Σ_a a²·η^{2a} (mod 𝔓^p). Los errores están en π_p·Z[η] = 𝔓^p y en p·Z[η] ⊂ 𝔓^p.
   - Σ_a a²·η^{2a} = Σ_k b₂(k)·λ^k ≡ (1/2)·λ^{p−3} (mod 𝔓^{p−2}) por el lema W, así que v_𝔓 = p − 3 < p.
   - Por tanto v_𝔓(G(r₁) − G(r₂)) = p − 3, y v_𝔓(H(r₁) − H(r₂)) = p(p − 1) + p − 3 = p² − 3.
7. *(d).* Por (b) y (c), la diferencia de dos valores en unidades distintas tiene valoración finita, así que no es 0. ∎
- *Dónde se usa p impar:* en SA (el levantamiento de Hensel), en el factor 1/2 y en el lema W. Con p = 3, (c) usa b₂(0) = 1 + 4 ≡ 1/2 (mod 3).
- **Comprobación exacta** (`comprobar_sa_v`, `datos/p19_exploracion_salie_valoracion.csv`), con p = 3, 5 y 7 (n = 9, 25 y 49 ≤ 60):
  - v_𝔓(H) = p² − p − 2 en todas las unidades;
  - v_𝔓(resto de (a)) ≥ p² − p − 1;
  - control: con r en lugar de r̄, el resto baja a p² − p − 2 en algún r si p = 5 o 7. Con p = 3 no puede fallar, porque r ≡ r̄ (mod 3);
  - (b) y (c) por pares (`pares_sa_v`, `datos/p19_exploracion_salie_pares.csv`): v_𝔓(H_B(r₁) − H_A(r₂)) para todos los pares de unidades, incluido r₁ = r₂, cruzando la vía B (lema K) y la vía A (PARI). Da +∞, p² − 3 y p² − p − 2, como se espera, con 0 fallos (36, 400 y 1764 pares ordenados con p = 3, 5 y 7).
    - Cruzar las vías detecta la mutación r → r + p, que deja invariante la estructura de pares de una sola vía.
- (d) es **nuevo** respecto a §14: separa H_{p²} en las unidades para todo primo impar p, sin datos con n > 60.

**SA-v (e). Todas las clases en p² (VERIFICADO, tercera ronda).** Si p = 3 o p ≥ 7, los p² valores H_{p²}(r), r ∈ Z/p², son distintos dos a dos. Con p = 5 es falso.
1. *No unidades.* Por LD con q = p y n′ = p (q | n′), H_{p²}(p·s) = p·H_p(s) para todo s. Por LD, H_{p²}(0) = −φ(p²)/2 = −p(p − 1)/2 = p·H_p(0). Así que las p clases no unidad, s mod p, dan p·H_p(s), con H_p(s) ∈ Q(η_p) ⊂ Q(η_{p²}).
2. *Las no unidades son distintas entre sí (p ≥ 7).* Por C2′ (§13, VERIFICADO), 2·H_p(t) − 1 ≡ −(t/6)·π_p² (mod 𝔮³) para p ≥ 7 y t ∈ U_p. Con t ≡ 0 también vale, porque 2·H_p(0) − 1 = −p ∈ 𝔮^{p−1} ⊂ 𝔮³. Por tanto, si s₁ ≢ s₂ (mod p), v_𝔮(H_p(s₁) − H_p(s₂)) = 2, porque (s₁ − s₂)/12 es unidad p-ádica, y la diferencia no es 0.
3. *Las no unidades difieren de las unidades.* Por el paso 2, H_p(s) ≡ 1/2 (mod 𝔮), así que v_𝔮(H_p(s)) = 0. Como 𝔮·Z[η_{p²}] = 𝔓^p, v_𝔓(p·H_p(s)) = p(p − 1) = p² − p. Por (a), las unidades tienen v_𝔓 = p² − p − 2 ≠ p² − p.
4. *Las unidades son distintas entre sí:* es (d). ∎
- *p = 3.* H_3(0) = −1, H_3(1) = 1 y H_3(2) = 0 son distintos, así que las no unidades dan −3, 3 y 0, con v_𝔓 = 6, 6 y +∞. Las unidades tienen v_𝔓 = 4, y entre sí son distintas por (d).
- *p = 5.* El paso 2 falla, porque C2′ exige p ≥ 7. De hecho, H_5(1) = H_5(2) y H_5(3) = H_5(4), así que H_25(5) = H_25(10) y H_25(15) = H_25(20).
- **Comprobación exacta** (`todos_distintos_p2`, `datos/p19_exploracion_salie_todos_distintos.csv`):
  - n = 49: 49 valores distintos, LD en las no unidades con 0 fallos, v_𝔓 = 42 en las no unidades y 40 en las unidades;
  - n = 9: 9 valores distintos;
  - control n = 25: 23 valores distintos, con las coincidencias 5–10 y 15–20.
- **Relación con H23 (sin tocar el preregistro).** Por T1 con g = 1 (n₀ = m), F[1, t] = m·H_m(t) para t ∈ Z/m (véase R, §14). Con m = p² y p ≥ 7, (d) y (e) prueban que las p² clases [1, t] tienen valores distintos dos a dos, y ninguno es 0, porque v_𝔓 vale p² − p − 2 en las unidades y p² − p en las no unidades (finitas). Así queda cubierta toda la parte g = 1 de C1 («σ(m) valores distintos y ninguna clase vale 0»).
  - Es la parte g = 1 de la genericidad C1 de H23 en los módulos m = p² de su dominio, m = 121 y 169 (`C_GEN` de `scripts/p18_h23_compuestos.py`). Allí pasa de confirmada a **teorema** (VERIFICADO, tercera ronda; `informes/2026-12-12-verificacion-p19.md`).
  - No dice nada de las clases con g > 1 ni de la comparación entre clases de g distintos. m = 343 = 7³ no está cubierto.

### 15.7 Observado en n ≤ 60, sin demostrar

- **G5.** Si 4 ∤ n, toda órbita tiene grado completo. Las deficiencias solo aparecen en n = 16, 20, 32, 40, 48, 52 y 60.
- **OJ3.** Todos los ceros de J_n son heredados (36 de 36), así que no hay ceros si 4 ∤ n y 5 ∤ n. La suficiencia está demostrada; la exhaustividad no.
- **OJ5.** mín_{s∈U_p} v_𝔮(J_p(s) − J_p(0)) = 4 para 11 ≤ p ≤ 59; con p = 7 vale 2. **Ahora demostrado** como LJ4 (§15.5, VERIFICADO): v = 4 para todo s ∈ U_p y todo p ≥ 11.
- **SA-v (observado).** Para r₁ ≠ r₂ unidades módulo p², v_𝔓(H_{p²}(r₁) − H_{p²}(r₂)) vale p² − p − 2 si r₁ ≢ r₂ (mod p), y p² − 3 si r₁ ≡ r₂ (mod p). Aquí 𝔓 = (η_{p²} − 1) y v_𝔓(p) = p(p − 1); 𝔮 no es primo en Z[η_{p²}]. Visto con p = 3, 5 y 7. **Ahora demostrado** para todo p impar en §15.6 (VERIFICADO).
- **S1.** Los certificados de E𝔓 cubren todos los pares de unidades en los 19 módulos con p ∥ n, p ≥ 5, n/p ≥ 2 y 4 ∤ n, con 0 inconsistencias.
- **CO.** Con mcd(n, 30) = 1, los n valores H_n(r) son distintos. Con n impar solo coinciden en n = 5 y en sus herencias a no unidades (n = 25 y 55). Con n = 32 hay 16 pares de unidades sin explicar (potencia de 2).

### 15.8 Descartado

- **G6⇐.** El recíproco de «λ(n) ≤ 2 ⇒ H_n(r) racional» es falso: hay valores racionales en unidades con λ = 4 (n = 16, 20, 48).
- **RC5.** No hay relación lineal universal entre las trazas y las columnas elementales: el núcleo racional exacto sobre 1042 pares tiene dimensión 0.
- **RC6.** Las normas no separan: son invariantes de Galois, H_n(r) es unidad algebraica en 16 de 1101 casos, y las normas de las diferencias contienen primos ajenos a n (no hay estructura de S-unidades).
- **M3.** El producto ingenuo H_{n₁}(a²·r)·H_{n₂}(b²·r) no vale: error relativo mediano ≈ 1. La causa es la adición de la cotangente, 1/(αβ − 1) = AB/(A + B + 1).
- **TT.** La traza torcida Tr(H·η⁻¹) (en el script, `_por_zeta`) no separa: con n = 59, 12 valores distintos de 58.

### 15.9 El fallo de H24 en m = 1183: herencia de la reflexión (VERIFICADO)

**Estado: VERIFICADO** (verificación independiente del 2026-12-13, `informes/2026-12-13-verificacion-hr.md`). Lo verificado: LDg, T1 por niveles, P_p, lema N, HR (a) y (b) con su valor racional, proposición 𝔮, corolario c_{n′} y fórmula de B. Una afirmación fue ERRÓNEA y está corregida abajo: «B exige m ≥ 5929». La conjetura C1″ sigue siendo conjetura: su acuerdo con los 440 módulos usados es una retrodicción, porque se formuló después de ver 1183. Script: `scripts/p19_fallo_1183.py`. Test: `scripts/test_p19_fallo_1183.py`. Datos: `datos/p19_fallo_1183_{modulos,exacto,qadico}.csv`. Las comprobaciones solo usan módulos ya usados (m ≤ 60, H23, los 390 de H24, 539, 1001, 1309, 2002, m ≤ 500 con mcd(m, 30) = 1 y los módulos del verificador de H24) y H_n con n ≤ 60. Una guarda (`_guarda`) bloquea cualquier otro m antes de calcular.

**Notación.** Se mantiene la de §14 y §15. En una clase [g, t]:
- h = mcd(t, n₀), con h = n₀ si t ≡ 0;
- **L₀ = n₀/h** es el *nivel superior*;
- x₀ = t/h mod L₀ ∈ U_{L₀}.

La **familia (g, h)** es el conjunto de las φ(L₀) clases [g, h·x], con x ∈ U_{L₀}. Las familias parten las σ(m) clases. Para cada primo p | m se escribe α_p = v_p(n₀) y γ_p = v_p(g). [u] es la base de Q[U_L], N_K = Σ_{k∈K}[k] y ψ(n) = φ(n)/n.

**LDg (LD generalizada).** Sean n ≥ 2, e | n con n′ = n/e ≥ 2, y s ∈ Z. Entonces
H_n(e·s) = Σ_{f | e libre de cuadrados, mcd(f, n′) = 1} μ(f)·(e/f)·H_{n′}(f̄·s), con f̄ = f⁻¹ mod n′.
- *Prueba.* η_n^{e·s·ū} = η_{n′}^{s·ū} solo depende de w = u mod n′ ∈ U_{n′}. Sea P el conjunto de primos de e que no dividen a n′.
  1. Una elevación u = w + n′k (0 ≤ k < e) es unidad módulo n si y solo si ningún p ∈ P divide a u. Por inclusión y exclusión, Σ_{u ∈ U_n, u ≡ w} ρ(η_n^u) = Σ_{f | ΠP} μ(f)·Σ_{u ≡ w, f | u} ρ(η_n^u).
  2. Con u = f·v, la condición es v ≡ f̄·w (mod n′), con v módulo n/f = n′·(e/f). Las e/f elevaciones de v dan los puntos y·ζ^k, con ζ una raíz (e/f)-ésima primitiva de 1 e y^{e/f} = η_{n′}^{f̄·w} ≠ 1. Por Σ_k ρ(y·ζ^k) = (e/f)·ρ(y^{e/f}) (paso 2 de LD), la suma interior vale (e/f)·ρ(η_{n′}^{f̄w}).
  3. Al cambiar w = f·w′ en la suma sobre w, el exponente s·w̄ pasa a ser f̄·s·w̄′, y sale H_{n′}(f̄·s). ∎
- Con e primo se recupera LD.
- Comprobación exacta en Q(η_n) para todo 4 ≤ n ≤ 60, todo e y todo s (`ldg_exacta`): 0 fallos.

**T1 por niveles.** Para d | g con n₀d > 1, sean e_d = mcd(t·d², n₀d), L_d = n₀d/e_d y s_d = t·d²/e_d. Entonces
F[g, t] = m²·Σ_{d | g} T_d + [g = m]·m²(m−1)/2, donde:
- T_d = −φ(n₀d)/(2n₀d) si L_d = 1;
- T_d = (1/L_d)·Σ_{f | e_d libre de cuadrados, (f, L_d) = 1} (μ(f)/f)·H_{L_d}(f̄·s_d) si L_d ≥ 2.

Sale de T1 y LDg, porque (1/(n₀d))·μ(f)·(e_d/f) = μ(f)/(f·L_d).

**Factor local.** Sea p | m con p ∤ L₀, es decir, p^{α_p} | t.
- Para d = p^δ·d′ (p ∤ d′, 0 ≤ δ ≤ γ_p) se tiene v_p(e_d) = α_p + δ, el nivel L_d = L_{d′} no depende de δ, y s_d = p^δ·s_{d′}.
- La parte p de f puede ser p si y solo si α_p + δ ≥ 1.
- Por tanto, la suma en δ y en f_p actúa en Q[U_L] como
  P_p = Σ_{δ=0}^{γ} ([p^δ] − [α + δ ≥ 1]·p⁻¹·[p^{δ−1}]).
- Si α ≥ 1, esto es P_p = [p^γ] + (1 − 1/p)·Σ_{δ<γ}[p^δ] − p⁻¹·[p⁻¹].
- El coeficiente de cada nivel L | L₀ es [x₀]·Π_{p ∤ L₀} P_p·(resto). Los representantes x₀ se toman primos con m, cosa que permite el teorema chino del resto.

**Lema N (norma).** Si α_p ≥ 1, r = ord_L(p) y γ_p ≡ −1 (mod r), entonces P_p = ((γ + 1)(p − 1)/(p·r))·N_⟨p⟩.
- *Prueba.* Como [p^γ] = [p⁻¹] y Σ_{δ<γ}[p^δ] = ((γ + 1)/r)·N_⟨p⟩ − [p⁻¹], se sustituye. ∎
- Comprobado con sympy (p simbólico) para r = 2..6 y γ = r − 1, 2r − 1 y 3r − 1. El control γ = r no es múltiplo de la norma.

**Teorema HR (herencia de la reflexión).** Sea [g, t] una clase con L₀ ≥ 3, y sean
S = {p | m : p ∤ L₀, α_p ≥ 1, r_p = ord_{L₀}(p) ≥ 2, γ_p ≡ −1 (mod r_p)} y K = ⟨S⟩ ≤ U_{L₀}.
- (a) F[g, h·x] = F[g, h·x·k] para todo x ∈ U_{L₀} y todo k ∈ K.
- (b) Si −1 ∈ K, las φ(L₀) clases de la familia valen lo mismo, y ese valor es el racional
  F = m²·Σ_{d|g} T_d^Q + [g = m]·m²(m−1)/2, donde:
  - T_d^Q = −φ(n₀d)/(2n₀d) si L_d = 1;
  - T_d^Q = −(μ(L_d)/(2L_d))·Π_{ℓ | e_d, ℓ ∤ L_d}(1 − 1/ℓ) si L_d ≥ 2.
- *Prueba.*
  - (a) En cada nivel L | L₀, el orden de p módulo L divide a r_p, así que el lema N vale con L. El coeficiente del nivel es un múltiplo de Π_{p∈S} N_⟨p⟩, que es un múltiplo entero de N_K porque N_A·N_B = |A ∩ B|·N_{AB}. Por tanto es invariante por traslación por K. La clase h·x·k tiene el coeficiente trasladado por k, y los términos con L_d ≤ 2 no dependen de x.
  - (b) Si −1 ∈ K, el coeficiente c de cada nivel L ≥ 3 es par. Por R, Σ_x c(x)·H_L(x) = −(μ(L)/2)·Σ_x c(x). La suma de los coeficientes de T_d es Π_{ℓ|e_d, ℓ∤L_d}(1 − 1/ℓ). Con L = 2, H_2(1) = 1/2 = −μ(2)/2 da la misma fórmula. ∎
- **1183:** g = 13, h = 13, L₀ = 7, S = {13} y 13 ≡ −1 (mod 7), así que K = {±1}. Se obtiene F[13, 13j] = m²·(12/91) = m·p·(p−1) = 1183·13·12 = **184 548** para j = 1..6. Es exacto en Z[ζ_1183] (vía `f_formula` + Φ_1183) y coincide con Wolfram (T1 numérico a 20 dígitos).
- **Corolario (fórmula del verificador).** Si m = n′p² con p ∤ n′, n′ ≥ 3 y p ≡ −1 (mod n′), entonces F[p, pj] = −m·p·(p−1)·c_{n′}(j) para todo j mod n′.
  - Con e = mcd(j, n′) y L = n′/e, los dos términos d = 1 y d = p tienen nivel L y factor (1 − 1/p)·Π_{ℓ|e, ℓ∤L}(1 − 1/ℓ).
  - Por (b) y por c_{n′}(j) = μ(L)·φ(n′)/φ(L) (Hölder), con φ(n′)/φ(L) = e·Π_{ℓ|e, ℓ∤L}(1 − 1/ℓ), sale la fórmula. Si L = 1, sale −m·p·(p−1)·φ(n′).
  - Comprobado de forma exacta en m = 36, 75, 392 y 1183.
  - Si n′ = q es primo, la familia [p, pj] con j ∈ U_q pierde exactamente q − 2 valores (en 1183, 1464 − 5 = 1459).
- **Casos r ≥ 3 (colapso parcial).** Si −1 ∉ K, los valores de la familia solo dependen de la coclase x·K. Se comprobó de forma exacta en m = 56 = 2³·7, con g = 4, h = 2, L₀ = 7 y K = ⟨2⟩ = {1, 2, 4} (r = 3, γ₂ = 2): 6 clases dan 2 valores.
- Comprobación exacta de (a) y (b), y del valor racional, en todas las familias que colapsan con m ≤ 60, en 75, 392 y 1183, y en todas las clases [g, 0] (`comprobar_hr_exacto`): 0 fallos.

**Proposición 𝔮 (la familia [p, pj] en m = q·p², con q ≥ 7 primo y p ≠ q primo).**
- Por T1 por niveles, F[p, pj] = p³q·E(j), con E(j) = (p−1)·H_q(j) − H_q(p̄·j) + p·H_q(p·j).
- Por C2′ en la forma H_q(t) ≡ 1/2 − (t/12)·π_q² (mod 𝔮³), se tiene E(j) ≡ (p − 1) − (j·κ/12)·π_q² (mod 𝔮³), con κ = p² + p − 1 − p̄ ≡ (p − 1)(p + 1)²/p (mod q).
- Por tanto:
  - si p ≢ ±1 (mod q), v_𝔮(E(j₁) − E(j₂)) = 2 para j₁ ≢ j₂, y los q − 1 valores son distintos;
  - si p ≡ 1, E = 2(p−1)·H_q(j), que también da valores distintos por C2′;
  - si p ≡ −1, E es constante.
- Es decir, la familia es **distinta si y solo si p ≢ −1 (mod q)**. Esto formaliza el esbozo del verificador.
- Comprobado en los 416 pares (q, p mod q) con 7 ≤ q ≤ 59 (`qadico`):
  - la valoración del resto es ≥ 3 en todos los j;
  - el número de valores es el que se predice;
  - control: con κ + 1, el resto baja a valoración 2.
- La factorización p³ + p² − p − 1 = (p−1)(p+1)² coincide con Wolfram.

**Mecanismo B (coincidencias entre clases racionales).** Son racionales las clases con L₀ ≤ 2 y las familias con −1 ∈ K. Su valor es el racional explícito de HR (b), así que dos de ellas coinciden si y solo si coinciden esos racionales (teorema; es aritmética racional).
- Para t ≡ 0 y g ≠ m: F[g, 0] = −(m²ψ(m)/2)·Π_{ℓ | m} A_ℓ(γ_ℓ), donde A_ℓ(γ) = γ + 1 si γ < v_ℓ(m), y A_ℓ(v_ℓ(m)) = v_ℓ(m) + ℓ/(ℓ − 1).
- En particular, **si p² | m y q² | m con p ≠ q, entonces F[p, 0] = F[q, 0]**. En 8281 = 7²·13² se cumple [7, 0] = [13, 0], además de dos familias HR, y salen 10 420 valores = σ − 11.

**Modelo libre y fórmula cerrada.**
- El *modelo libre* escribe cada F[g, t] como combinación racional de 1 y de símbolos H_L(x). Usa T1, LDg, R, H_n(0) = −φ(n)/2, H_2(1) = 1/2 y la antiperiodicidad: si L = 2L′ con L′ ≥ 3 impar, H_L(x) = −2·H_{L′}(2̄x) + H_{L′}(4̄x); si 4 | L, H_L(x + L/2) = −H_L(x).
- Dos clases con la misma expresión valen lo mismo; es un teorema, porque solo se usan identidades demostradas. N_libre(m) es el número de expresiones distintas.
- La fórmula cerrada es N_HR(m) = Σ_{familias con −1 ∉ K, L₀ ≥ 3} [U_{L₀} : K] + #{valores racionales distintos}.
- **Comprobación en los módulos usados con recuento observado** (498 módulos; `datos/p19_fallo_1183_modulos.csv`):
  - en los 440 de D″ (390 de H24, 28 de H23 y 22 con m ≤ 60), N_libre = N_HR = observado, sin excepción;
  - en particular, 1183 da 1459 y los otros 389 de H24 y C_GEN de H23 dan σ(m);
  - el modelo no predice ningún cero en D″.
- Fuera de D″, N_libre no ve las relaciones de nivel pequeño, que no son T1 + LD + R:
  - los valores racionales de H_3, H_4, H_8, H_12 y H_24 (Galois con λ ≤ 2);
  - H_5(1) = H_5(2);
  - las relaciones entre niveles a través de los primos 3 y 2^a: H_{3n′} ∈ Q(η_{n′}), porque k ≡ −1 (mod 3) y k ≡ 1 (mod n′) cumple k² ≡ 1.
  - N_HR no incluye el corolario de R para m par con μ(m) = 0 (98, 100 y 104), pero N_libre sí lo reproduce (98: 129 observado).

**Lista de condiciones aritméticas (coincidencias forzadas en D″).** Las dos primeras son teoremas; la tercera es criterio y recuento.
1. **HR:** existen p | m, L | m con p ∤ L y L ≥ 3, tales que r = ord_L(p) ≥ 2 y p^r | m.
   - Con −1 ∈ ⟨p⟩ módulo L, la familia se vuelve racional y constante. El caso típico es p² | m, q | m y p ≡ −1 (mod q).
   - Con −1 ∉ ⟨p⟩, el colapso es parcial y la familia da φ(L)/|K| valores. Por ejemplo, p² q₁ q₂ con p ≡ 1 (mod q₁) y p ≡ −1 (mod q₂), como 142373; o r = 3, como 7³·19 o 11³·7.
2. **B:** dos clases racionales con el mismo valor exacto. Una condición suficiente es que haya dos primos distintos con exponente ≥ 2. Ese caso es **B₀**, cuyo primer ejemplo en D″ es 5929.
   - B no se reduce a B₀: en **4459 = 7³·13** se cumple A_7(3) = 25/6 = A_7(1)·A_13(1), así que F[343, 0] = F[91, 0] y N = σ − 1. Es el primer caso B en D″ y lo encontró el verificador por aritmética, sin calcular F. Para predecir hay que usar N_HR (`n_formula`), no la lista de condiciones.
3. Fuera de D″: 3 | m (P3p y relaciones a través de 3), 5 | m (P5q), 4 | m (λ ≤ 2 y antiperiodicidad), y m par con μ(m) = 0 (R).

**Comparación con la C1′ del verificador** («C1 si y solo si no hay d | m impar con p² ≡ 1 y p ≢ 1 (mod d), con p² | m»):
- coincide en el caso r = 2;
- **no es un «si y solo si»**: le faltan el caso r ≥ 3 (7³·19 = 6517 y 11³·7 = 9317 colapsan, aunque 7² ≢ 1 (mod 19)) y el mecanismo B (7²·11² = 5929 tiene F[7, 0] = F[11, 0] sin ningún p ≡ −1).
- Estas tres afirmaciones salen de HR y B (teoremas). No se ha calculado F en esos módulos.

**Conjetura C1″ (sustituye a C1).**
- Dominio: D″ = {m > 1 : mcd(m, 30) = 1} ∪ {m = 2k : k impar, libre de cuadrados, mcd(k, 15) = 1, k ≥ 7}.
- Enunciado: F toma exactamente N_HR(m) valores distintos y ninguna clase vale 0.
- Equivalentemente, las únicas coincidencias son las de HR y B.
- Si m no cumple ninguna condición de la lista, F toma σ(m) valores.
- Si solo actúa HR con −1 ∈ K y no hay coincidencias B, el número es σ(m) − Σ_{familias HR}(φ(L₀) − 1). Para m = p²q con p ≡ −1 (mod q) es σ(m) − (q − 2).
- Queda sin demostrar la ausencia de coincidencias no forzadas. HR y B son teoremas; la genericidad sigue siendo conjetura.

### 15.10 Utilidad (regla 9): resultado negativo

- Calcular todos los H_n(r) es una DFT de longitud n de una secuencia soportada en U_n: con O(n log n) operaciones por FFT.
- Tiempos en n = 59: FFT 28 µs, suma directa 113 µs y vía LD 118 µs. El error de la FFT es ≤ 5·10⁻¹⁴.
- Ninguna fórmula de P19 (T1 + LD, triángulo, Salié o Kloosterman) mejora la FFT, ni para un valor suelto, que cuesta O(φ(n)) con la definición.

## 16. P20: cubos de colores, fusión por el TCR y la «sombra» numérica (exploración, 2026-12-13)

**Estado: pendiente de verificación.** Es una línea de **exploración**, no confirmatoria. Las demostraciones están escritas aquí y se han comprobado de forma exacta con m ≤ 60, pero ninguna ha pasado por el verificador. Lo que está marcado como «observado» solo se ha comprobado en ese rango.

**Origen.** `fuentes/aporte-usuario-sueno-cubos-color-fusion-2026-12-13.md`: una sucesión en forma de matriz forma cubos de colores que «se fusionan multiplicando, no solo sumando». Se ha operacionalizado así:
- color = fase, de modo que el cubo de colores es el tensor de fases del producto;
- fusión = producto de Kronecker reindexado por el TCR;
- reducción = la reducción por bloques RB de §6 (`fuentes/aporte-usuario-reduccion-fractal-2026-12-11.md`).

**Fuentes.**
- Script: `scripts/p20_cubos_color.py`. Tests: `scripts/test_p20_cubos_color.py`.
- Datos: `datos/p20_cubos_color_{fusion,fusion_parcial,despliegue,rb,espectro,clases,coincidencias,t1d,paridad}.csv`.
- Semilla 20261213, que solo se usa para elegir las muestras estratificadas. Python 3.12.3, numpy 2.5.5, python-flint 0.9.0 y sympy 1.14.0.
- Contraste con Wolfram (todo coincide):
  - σ^{(3)}(m) para m = 1..20 y la igualdad de sus dos fórmulas para m ≤ 60;
  - Ĉ₃(7)(1, 1, 1) = 7·K(1, −1; 7) y Ĉ₃(12)(1, 4, 6) = 12·[K(1, −24; 12) + 2·K(1, −6; 6)] = 24;
  - los 45 y 127 gradientes de FP con p = 5 y 7;
  - los ceros exactos (`RootReduce`) F₃(9)(1, 1, 3) = F₃(27)(1, 3, 9) = F₃(27)(1, 1, 0) = 0, y como control, F₃(27)(1, 9, 9) ≠ 0 y F₃(27)(1, 3, 3) ≠ 0;
  - Re F₃(7)(1, 1, 1) = −7/2 y Re F₃(9)(1, 1, 1) = 0.

**Dominio (regla de 2026-12-13).**
- Todo cálculo usa m ≤ 60, con una guarda (`_guarda`) que bloquea cualquier otro m antes de calcular.
- Con d = 2 y 3 se usan m = 2..60. Con d = 4, las clases y los valores usan m = 2..30, y el espectro se comprueba de forma exacta, por muestra, en m = 2..60. Con d = 5, m = 2..12.
- Los m = 61..200 quedan **sin tocar**: se reservan para confirmar las conjeturas de P20.
- La DFT 2D solo se calcula con m ≤ 60, así que no se toca ningún módulo de H25.

**Notación de §16** (se suma a la de §13–§15; ningún símbolo cambia de significado).
- η_m = e^{−2π₀i/m}, como en §15. El encargo lo llamaba ζ_m; no se usa ζ, que ya tiene dos significados en el proyecto (§13 y `p18_nucleo.py`). η_m es el ω de §13, así que la DFT 2D es la de P11.
- **Cubo de colores:** C_d(m)[i₁, …, i_d] = η_m^{i₁⋯i_d}, con índices en Z_m. **Cubo torcido:** C_d^{(s)}(m)[i] = η_m^{s·i₁⋯i_d}.
- **Espectro del cubo de colores:** Ĉ_d(m)(a) = Σ_{i∈Z_m^d} η_m^{i₁⋯i_d + a·i}. Si no hay ambigüedad, se escribe Ĉ_d.
- **Cubo numérico:** V_d(m)[i] = (i₁⋯i_d mod m), y **F_d(a) = Σ_i V_d[i]·η_m^{a·i}**. Con d = 2, V_2 = V0 y F_2 = F (§13, §14).
- **Función espectral:** Γ_a(y) = Σ_{i∈Z_m^d, i₁⋯i_d ≡ y} η_m^{a·i} para a ∈ Z_m^d e y ∈ Z_m. Dos vectores a y a′ están en la misma **clase espectral** si Γ_a = Γ_{a′}. σ_esp^{(d)}(m) es el número de clases espectrales.
- **Hiper-Kloosterman:** Kl_r(α₁, …, α_r; n) = Σ_{x∈U_n^r, x₁⋯x_r ≡ 1} η_n^{α·x} y Kl_r(t; n) = Σ_{y∈U_n^r, y₁⋯y_r ≡ t} η_n^{y₁+…+y_r}.
  - Kl_2(t; n) = K(1, t; n), así que el «Kl(t·x)» informal de §13 es Kl_2(t·x; p).
  - Se toma K(·, ·; 1) = Kl_r(·; 1) = 1.
- **ϑ_k(n)** es el número de factorizaciones ordenadas de n en k factores (función divisor de Piltz: ϑ_1 = 1 y ϑ_2(n) es el número de divisores). No se usa τ, que en §6 y en §15 significa otras cosas.
- **σ^{(d)}(m)** es el número de clases de F_d (CL), con σ^{(2)} = σ (§14). σ_k sigue siendo el automorfismo η ↦ η^k de §15.
- **TCR(x, y)** es el único i ∈ Z_m con i ≡ x (mod m₁) e i ≡ y (mod m₂). **Good(x, y)** = m₂x + m₁y mod m. El índice de Kronecker de (x, y) es x·m₂ + y.
- m̄₂ = m₂⁻¹ mod m₁ y m̄₁ = m₁⁻¹ mod m₂. |b| es el número de coordenadas impares de b ∈ Z_2^d.
- Etiquetas nuevas, comprobadas libres en el documento: FK, FP, RBc, E3, Ed, SO, CL, T1d, LKd, Rd, G1d, AN, PD y D₃.

### 16.1 Fusión: Kronecker con el TCR, fusión parcial y reducción por bloques

**FK (fusión de Kronecker).** Sean m = m₁m₂ con mcd(m₁, m₂) = 1 y d ≥ 1. Entonces:
- (a) con TCR en todos los ejes, C_d(m)[TCR(x₁, y₁), …, TCR(x_d, y_d)] = C_d^{(m̄₂)}(m₁)[x]·C_d^{(m̄₁)}(m₂)[y]; es decir, el cubo reindexado es C_d^{(m̄₂)}(m₁) ⊗ C_d^{(m̄₁)}(m₂);
- (b) con Good en un eje y TCR en los demás, el cubo reindexado es C_d(m₁) ⊗ C_d(m₂), sin giro;
- (c) iterando, C_d(m) es, salvo una permutación de cada eje, ⊗_{p^k ∥ m} C_d(p^k). Los «átomos» de la fusión son los cubos de las potencias de primo.
- *Prueba.*
  - Como m₂m̄₂ + m₁m̄₁ ≡ 1 (mod m) (se comprueba módulo m₁ y módulo m₂), se tiene η_m^z = η_{m₁}^{m̄₂z}·η_{m₂}^{m̄₁z} para todo z.
  - (a) Si i_k = TCR(x_k, y_k), entonces Πi ≡ Πx (mod m₁) y Πi ≡ Πy (mod m₂).
  - (b) Con i₁ = Good(x₁, y₁) ≡ m₂x₁ (mod m₁) y ≡ m₁y₁ (mod m₂), el factor m₂ cancela el giro m̄₂, y lo mismo pasa con m₁. ∎
- **Lectura.** «Fusionar multiplicando» es literal: el color de cada celda del cubo fusionado es el *producto* de los colores de las dos celdas que se fusionan. Es el algoritmo de **Good–Thomas** (factor primo), que es clásico. Good (1958) y Thomas (1963) no tienen ficha en `fuentes/`.
- **Consecuencia espectral.** Ĉ_d(m)(a) = Ĉ_d^{(m̄₂)}(m₁)(m̄₂·a)·Ĉ_d^{(m̄₁)}(m₂)(m̄₁·a), y Γ_a(y) = Γ^{(m₁)}_{m̄₂a}(y mod m₁)·Γ^{(m₂)}_{m̄₁a}(y mod m₂).
  - Con d = 3 es la multiplicatividad torcida M1 de §15.3, que es clásica.
  - Por inducción, **Γ_a = ⊗_p Γ^{(p^k)}_{c_p·a}**, con c_p = (m/p^k)⁻¹ mod p^k.
- **Comprobación.** Exhaustiva en enteros módulo m: los 95 casos (m, m₁, m₂, d) con m ≤ 60, d = 2 y 3, y d = 4 con m ≤ 30 (34 módulos). 0 fallos en (a) y en (b). El control, TCR sin giro, falla en los 95.

**FP (fusión parcial: m no coprimo).** Sean m = n·n′ con n′ | n (por ejemplo, m = p², n = n′ = p) e i = x + n·y, con x ∈ [0, n)^d e y ∈ Z_{n′}^d. Entonces
- (a) C_d(m)[x + n·y] = η_m^{Πx}·η_{n′}^{Σ_k y_k·∂_kΠ(x)}, con ∂_kΠ(x) = Π_{l≠k} x_l;
- (b) Ĉ_d(m)(a) = n′^d·Σ_{x∈[0,n)^d : ∂_kΠ(x) + a_k ≡ 0 (mod n′) ∀k} η_m^{Πx + a·x}.
- *Prueba.*
  - (a) En el desarrollo de Π(x_k + n·y_k), los términos con dos o más factores n·y son múltiplos de n², y m | n² porque n′ | n.
  - (b) Se suma en y: Σ_{y∈Z_{n′}^d} η_{n′}^{y·(∇Π(x) + a)} = n′^d·[∇Π(x) ≡ −a (mod n′)]. ∎
- **Lectura.** La cifra alta y entra de forma *lineal* (una onda plana). La cifra baja x entra con un «twiddle» η_m^{Πx} y con la frecuencia ∇Π(x). Es la factorización de **Cooley–Tukey**: con d = 2 y m = p² es la de la DFT de tamaño p². En el espectro, la suma se concentra en los **puntos críticos** módulo n′, que es el método de **fase estacionaria** para sumas módulo potencias de primo (hecho clásico, citado sin reproducir; no hay ficha en `fuentes/`).
- **No hay fusión de Kronecker en p².**
  - C_d(p²) contiene η_{p²}, por ejemplo en i = (1, …, 1). En cambio, cualquier producto de Kronecker de dos cubos con entradas en μ_p tiene entradas en μ_p. Por tanto, ninguna reindexación lo factoriza en dos cubos de nivel p.
  - El rango de Kronecker del despliegue por cifras (filas x y columnas y) es el número de gradientes distintos ∇Π(x) mod p:
    - las filas con la misma frecuencia son proporcionales;
    - las filas con frecuencias distintas son ortogonales.
  - Con d = 2 son p², es decir, rango completo.
  - Con d = 3 y p impar son (p−1)³/2 + 3(p−1) + 1:
    - con x ∈ (F_p^*)³, el gradiente determina x salvo el signo, porque x₁² = g₂g₃/g₁;
    - con un solo cero hay 3(p − 1) gradientes;
    - con dos o más ceros, el gradiente es 0.
  - Con p = 2 son 5.
  - La «fusión parcial» es, pues, un producto *torcido*: un cubo de nivel n′ cuya frecuencia depende de la celda del nivel n.
- **Comprobación.**
  - (a): exhaustiva en los 56 casos (m, n, d) de m ≤ 60 (23 módulos), con 0 fallos. El control sin el término del gradiente falla en los 56.
  - (b): exacta en Z[η_m], con un a por estrato (mcd(a_k, m))_k: 11 930 casos y 0 fallos.
  - Rango (`despliegue.csv`): SVD en p = 2, 3, 5 y 7, con d = 2 y 3.
    - El rango numérico coincide con el predicho en los 8 casos, con tolerancia σ_máx·N·ε.
    - El hueco espectral es limpio: σ_mín no nulo ≥ 2 y σ_máx nulo ≤ 7.5·10⁻¹⁴.
    - El número de condición de la parte no nula es √(multiplicidad máxima/mínima) ≤ 3.08 (p = 7, d = 3), así que se pierden menos de 0.5 dígitos.

**RBc (reducción por bloques del cubo numérico).** Sean m = s·M, con 1 < s < m, bloques de lado s e índices con origen o ∈ {0, 1}; o = 1 es la convención 1..m del motor. Sea R[P] = Σ_{i en el bloque P} V_d[i] mod m, con P ∈ Z_M^d. RB⁺ de §6 es congruente con esta suma módulo m.
- (a) R[P] ≡ Π_{k=1}^{d} (s²·P_k + B) (mod m), con B = s(s−1)/2 + o·s.
- (b) Si mcd(s, M) = 1, entonces R ≡ B^d (mod s), que es constante, y R ≡ s^{2d}·Π_k (P_k + c) (mod M), con c = B·s̄² mod M. En colores, por FK, η_m^{R[P]} = η_s^{M̄·B^d}·C_d^{(s^{2d−1})}(M)[P + c·𝟙]. Es decir, **la reducción con bloques de lado s borra el factor s de la fusión y devuelve el factor M**, girado por s^{2d−1} y trasladado por c. Proyecta sobre un factor.
- (c) Si p es impar, m = p^k y s = p^j, entonces R ≡ p^{jd}·Π_k u(P_k) (mod p^k), con u(P) ≡ (p^j ∓ 1)/2 (mod p^j) una unidad. Por tanto, **R es constante si k ≤ j(d + 1)**: colapso total, como en 9, 25, 27 y 49 con s = p. En 2^k con s = 2, R = Π_k (4P_k + 1 + 2o) toma 2^{k−2} valores (8, 16 y 32 dan 2, 4 y 8).
- *Prueba.*
  - (a) La suma de un producto sobre un bloque producto es el producto de las sumas por eje: Σ_{r∈[0,s)^d} Π_k (sP_k + r_k + o) = Π_k Σ_{r_k} (sP_k + r_k + o). En colores, el color de un bloque es el **producto** de los colores de sus celdas.
  - (b) y (c) se obtienen reduciendo (a) módulo s, M y p^k. ∎
- Es la versión cúbica de la ley del producto de P12 (§6), que ya era un producto de sumas.
- **Comprobación.**
  - 568 casos (m ≤ 60, todo s | m, d = 2 y 3, o = 0 y 1): (a) con 0 fallos.
  - De ellos, 320 son coprimos: (b) con 0 fallos. El control sin la traslación c falla en 248; en los otros, c ≡ 0.
  - Los 248 no coprimos: 124 son constantes, incluidos todos los de potencias de primo impar.

### 16.2 El espectro del cubo de colores: Kloosterman e hiper-Kloosterman (clásico)

**E3.** Para todo m ≥ 1 y todo (a, b, c) ∈ Z_m³:
Ĉ₃(a, b, c) = m·Σ_{ik ≡ −b} η^{ai + ck} = m·Σ_{e | mcd(b, c, m)} e·K(a, −(b/e)(c/e); m/e).
- Si b ∈ U_m, solo queda e = 1: **Ĉ₃ = m·K(a, −bc; m)**.
- Si b = c = 0: m·Σ_{e|m} e·c_{m/e}(a), con sumas de Ramanujan.
- Si b = 0 y c ∈ U_m: m·c_m(a), como en §13 (ii).
- *Prueba.*
  1. La suma en j da m·[ik ≡ −b].
  2. Se agrupa i por e = mcd(i, m), con i = e·i′ e i′ ∈ U_{m/e}. Hay solución en k si y solo si e | b, y entonces hay e soluciones k ≡ −(b/e)·ī′ (mod m/e).
  3. La suma de η^{ck} sobre ellas vale e·[e | c]·η_{m/e}^{(c/e)k₀}, y η^{ai} = η_{m/e}^{a·i′}. Para e = m, U_1 = {0} da el término m. ∎
- Ĉ₃ es simétrico en (a, b, c), así que valen también las dos fórmulas permutadas. La igualdad entre ellas es una identidad no trivial entre sumas de Kloosterman degeneradas; su caso a = 1 es LK (ver SO).
- **Comprobación.**
  - Exhaustiva en dos imágenes F_ℓ (η ↦ w de orden m, con ℓ ≡ 1 (mod m) primo y ℓ < 2^24) en todos los (a, b, c) de los 59 módulos m = 2..60: 0 fallos. El control que solo conserva e = 1 falla en 872 950 comprobaciones.
  - Exacta en Z[η_m]: exhaustiva con m ≤ 10, y con m ≤ 60 un trío por estrato (mcd(a, m), mcd(b, m), mcd(c, m)). En total, 12 804 casos y 0 fallos.

**Ed (dimensión d: hiper-Kloosterman).** Si a_d ∈ U_m, entonces Ĉ_d(a) = m·Kl_{d−1}(a₁, …, a_{d−2}, −a_{d−1}a_d; m). Si todas las a_k son unidades, Ĉ_d(a) = m·Kl_{d−1}(−a₁⋯a_d; m).
- Con d = 2 es el «chirp» m·η^{−ab}: Kl_1(t) = η^t.
- Con d = 3 es E3. Con d = 4 sale Kl₃.
- *Prueba.*
  - La suma en i_d da m·[i₁⋯i_{d−1} ≡ −a_d]. Como a_d es unidad, todos esos i_j son unidades.
  - Se toma x_j = i_j (j ≤ d − 2) y x_{d−1} = Π_{j≤d−2} x̄_j, de modo que i_{d−1} = −a_d·x_{d−1} y Πx = 1.
  - Con todas unidades, se reescala y_j = a_j·x_j (j ≤ d − 2) e y_{d−1} = −a_{d−1}a_d·x_{d−1}. ∎
- **Comprobación.**
  - d = 2: imagen F_ℓ exhaustiva en m = 2..60.
  - d = 4: imagen F_ℓ exhaustiva con a₄ ∈ U_m en m = 2..30, y exacta por estratos en m = 2..60 (295 casos).
  - d = 5: exacta por estratos en m = 2..12 (66 casos).
  - 0 fallos en todo.
- **Clásico.** Que la suma trilineal Σ η^{xyz + ax + by + cz} sea m·K es un hecho conocido, y las Kl_{d−1} son las sumas de Deligne (SGA 4½) y Katz (*Gauss sums, Kloosterman sums, and monodromy groups*, 1988). Ninguno de los dos tiene ficha en `fuentes/`. Aquí no se reclama nada de E3 ni de Ed como nuevo.

### 16.3 El puente con P19: el cuadrado numérico es la «sombra» del cubo de colores

**SO (sombra).** Para todo d ≥ 1 y todo a ∈ Z_m^d:
F_d(a) = Σ_{y<m} y·Γ_a(y) = (1/m)·Σ_{y<m} y·Ĉ_{d+1}(a, −y).
- En el espacio de posiciones, V_d[i] = (1/m)·Σ_{j<m} G̃(j)·C_{d+1}[i, j], con G̃(0) = m(m−1)/2 y G̃(j) = m·ρ(η^{−j}) si j ≠ 0.
- Es decir, **el cubo numérico de dimensión d es la proyección ponderada (la «sombra») del cubo de colores de dimensión d + 1** a lo largo del eje extra. Los pesos son los mismos ρ que definen H_n.
- *Prueba.* Agrupando por y = Πi se obtiene la primera igualdad. Para la segunda, Σ_j η^{j(Πi − y)} = m·[Πi ≡ y]. ∎

**T1 como corolario (d = 2).** Por la simetría de Ĉ₃ y por E3 aplicada al índice central:
Ĉ₃(a, −y, c) = m·Σ_{e | g} e·K(y, ac/e²; m/e), con g = mcd(a, c, m), y
F(a, c) = Σ_{e|g} e·Σ_{y<m} y·K(y mod m/e, ac/e²; m/e).
- Con n = m/e e y = y₀ + n·l se tiene Σ_{y<m} y·f(y mod n) = e·Σ_{y₀<n} y₀·f(y₀) + n·e(e−1)/2·Σ_{y₀} f(y₀).
- Σ_{y₀} K(y₀, r; n) = 0 si n ≥ 2, y el término e = m da [g = m]·m²(m−1)/2.
- Por LK, Σ_{y₀<n} y₀·K(y₀, r; n) = n·H_n(r), y queda F(a, c) = m·Σ_{e | g, e<m} e·H_{m/e}(ac/e²) + [g = m]·m²(m−1)/2, que es el paso 5 de la prueba de T1 (§14).
- **Por tanto, T1 = SO + E3 + LK. LK es el corte a = 1 de la sombra:** F(1, t) = Σ_y y·K(y, t; n).
- **Comprobación.**
  - Imagen F_ℓ exhaustiva de m·F(a, c) = Σ_y y·Ĉ₃(a, −y, c) en todos los (a, c) de m = 2..60: 0 fallos.
  - La versión d = 3 (F₃ como sombra de Ĉ₄), en imagen F_ℓ exhaustiva con m = 2..30: 0 fallos.
  - Exacta con la fórmula de Kloosterman en un representante de cada una de las 3013 clases (g, t) de m = 2..60, contra la suma directa y contra `p18_nucleo.f_bruto` (otra base y otro código): 0 fallos.

### 16.4 El análogo numérico en dimensión d: clases, T1d, reflexión y Galois

**CL (clases de invariancia).**
- (a) F_d(a) solo depende de la **clase** de a. Para cada p^k ∥ m, la clase es la órbita de a mod p^k bajo T_{p^k} ⋊ S_d, con T_{p^k} = {u ∈ U_{p^k}^d : Πu = 1}. En cada primo actúan una permutación y un toro **independientes**.
- (b) Invariante completo de la órbita local: el multiconjunto {v_p(a_j)} (con tope k) y la unidad t_p = Π_j (a_j/p^{v_j}) mod p^{k − máx v}. Si máx v = k, t_p no existe.
- (c) Globalmente, una clase es [g₁ | g₂ | ⋯ | g_d ; t]:
  - g_j = Π_p p^{(j-ésima valoración más pequeña en p)} forma una cadena g₁ | ⋯ | g_d | m, con g₁ = mcd(a, m);
  - t ∈ U_{m/g_d}, con t = 0 si g_d = m;
  - el representante es (g₁, …, g_{d−1}, g_d·t).
- (d) **σ^{(d)}(m) = Σ_{e|m} φ(e)·ϑ_d(m/e) = Σ_{e|m} e·ϑ_{d−1}(m/e)**, que es multiplicativa. σ^{(1)}(m) = m, σ^{(2)} = σ (§14) y σ^{(3)}(m) = Σ_{e|m} σ(e) (1, 4, 5, 11, 7, 20, 9, 26, 18, 28, …). En un primo, σ^{(d)}(p) = p − 1 + d.
- *Prueba.*
  - (a) Por FK, Γ_a = ⊗_p Γ^{(p^k)}_{c_p a}. Cada factor local es invariante por T ⋊ S_d (se cambian las variables i_j ↦ ū_j·i_j y se permutan), y la multiplicación por c_p conmuta con esa acción. F_d = Σ_y y·Γ_a(y) por SO.
  - (b) Πu ≡ 1 conserva t_p. Recíprocamente, se elige u_j ≡ w′_j·w̄_j (mod p^{k − v_j}) en todas las coordenadas salvo una con v = máx v, y la coordenada restante cuadra si y solo si t_p = t′_p.
  - (d) Hay ϑ_d(p^M) = C(M + d − 1, d − 1) multiconjuntos de {0..k} con máximo M, cada uno con φ(p^{k−M}) valores de t. Por tanto, σ^{(d)}(p^k) = Σ_M ϑ_d(p^M)·φ(p^{k−M}). Además, φ * 1 = id. ∎
- Con d = 2, las clases de CL son las (g, t) de §14. Está comprobado par a par en m = 10, 12, 18 y 30 (test), y σ_esp^{(2)}(m) = σ(m) en m = 2..60 (abajo).
- **Comprobación de (a)–(d).**
  - Realización: el conjunto de los invariantes de todos los a ∈ Z_m^d es exactamente el de los σ^{(d)}(m) representantes, que son distintos dos a dos. Se comprobó con d = 2 y 3 en m = 2..60 y con d = 4 en m = 2..30.
  - Constancia en imagen F_ℓ exhaustiva (todas las a).
  - Constancia exacta en un miembro aleatorio de cada clase, construido con permutaciones y toros independientes en cada primo.
  - 0 fallos en todo.

**T1d (análogo de T1).** Sean g₁ = mcd(a₁, …, a_d, m) y, para n | m, H^{(d)}_n(b) = Σ_{s∈U_n} ρ(η_n^s)·(1/n)·Σ_{x∈Z_n^d} η_n^{−s·Πx + b·x}. Entonces
F_d(a) = m·Σ_{e | g₁, e < m} e^{d−1}·H^{(d)}_{m/e}(a/e) + [a = 0]·m^d(m−1)/2.
- Si b ∈ U_n^d, H^{(d)}_n(b) solo depende de t = Πb y es una **convolución multiplicativa**:
  H^{(d)}_n(t) = Σ_{s·y₁⋯y_{d−1} ≡ t} ρ(η_n^s)·η_n^{y₁+…+y_{d−1}} = Σ_{s∈U_n} ρ(η_n^s)·Kl_{d−1}(s̄·t; n).
- Con d = 2, H^{(2)}_n(t) = H_n(t). En particular, **F_d(a) = m·H^{(d)}_m(a₁⋯a_d) si a ∈ U_m^d**.
- **LKd:** H^{(d)}_n(t) = (1/n)·Σ_{x<n} x·Kl_d(x, 1, …, 1, t; n). Con d = 2 es LK.
- *Prueba.*
  - Es la de T1: (x mod m) = (1/m)·Σ_s G(s)·η^{−sx}, con G(s) = m·ρ(η^s).
  - Se agrupa s por e = mcd(s, m). La suma en las coordenadas que sobran módulo m/e da e^d·[e | a].
  - Si b ∈ U_n^d, por Ed y por σ_{−s}, (1/n)·Σ_x η^{−sΠx + b·x} = Kl_{d−1}(s̄·Πb; n).
  - LKd sale de ρ(z) = (1/n)·Σ_x x·z^x. ∎
- **Comprobación.**
  - T1d exacta (m·F_d en enteros de Python):
    - todas las clases con m ≤ 12;
    - con m ≤ 30 (d = 2 y 3) y m ≤ 12 (d = 4), una clase al azar por cada g₁.
  - La forma de convolución: d = 3 con n ≤ 30 y d = 4 con n ≤ 12.
  - 0 fallos en todo (`t1d.csv`).

**Rd (reflexión).** Si a ∈ U_m^d, entonces F_d(a) + F_d(a₁, …, a_{d−1}, −a_d) = −m·μ(m)^{d−1}.
- *Prueba.*
  - Con i_d ↦ −i_d, el segundo sumando es Σ_i g(−Πi)·η^{a·i}, con g(x) = x mod m, y g(x) + g(−x) = m − m·[x ≡ 0].
  - Queda −m·Γ_a(0), y por Ed, Γ_a(0) = (1/m)·Ĉ_{d+1}(a, 0) = Kl_d(a₁, …, a_{d−1}, 0; m) = Π_{j<d} c_m(a_j) = μ(m)^{d−1}. ∎
- Con d = 2 es §13 (ii).
- Si d es impar, F_d(−a) es el conjugado de F_d(a) y la clase de −a tiene −t, así que **Re F₃[1|1|1; t] = −m·μ(m)²/2**. En particular, **si μ(m) = 0, los valores de unidades de F₃ son imaginarios puros**.
- Si d es par, la clase de −a es la de a y F_d es real.

**G1d (Galois).** σ_k(F_d(a)) = F_d(k·a), porque V_d es entero, y la clase de k·a tiene t ↦ k^d·t.
- Con d = 2 es G1. Con d = 3, el grupo que actúa es U_m³ = {k³}.
- Si λ(m) | d, los valores de las clases son racionales: con d = 4 ocurre, por ejemplo, en m = 3, 5, 15, 16 y 24.

**Comprobación de Rd y G1d.** Exacta en todas las clases de unidades (Rd) y en todos los pares (clase, k ∈ U_m) (G1d), con d = 2, 3 y m = 2..60, y con d = 4 y m = 2..30: 0 fallos.

### 16.5 Coincidencias y ceros nuevos, exclusivos de d ≥ 3

**Clases espectrales.** Como F_d = Σ_y y·Γ_a(y) (SO), F_d es constante en cada clase espectral. Las clases de CL son siempre más finas que las espectrales.
- Con d = 2 coinciden en m = 2..60 (observado; no está demostrado para todo m): σ_esp^{(2)}(m) = σ(m). En ese rango, las coincidencias de §14 (P3p, P5q y R) son, pues, coincidencias de *valores* entre clases espectrales distintas. Para HR y B (1183, 4459, …) no se ha comprobado, porque esos módulos están fuera del dominio.
- Con d ≥ 3, las clases espectrales son estrictamente más gruesas por dos mecanismos demostrados, AN y PD.
- Como Γ_a = ⊗_p Γ^{(p^k)} (FK), las clases espectrales se calculan por primos, con una salvedad: ⊗ identifica f ⊗ g con (−f) ⊗ (−g). Por eso σ_esp^{(d)} no es multiplicativa; por ejemplo, σ_esp^{(3)}(12) = 41 ≠ 9·5.

**AN (anulación espectral). Teorema (d ≥ 3).** Sean p^k ∥ m con k ≥ 2 y a ∈ Z_m^d. Supongamos que existe j₀ con p ∤ a_{j₀} tal que las valoraciones v_j = v_p(a_j) (con tope k) de las otras d − 1 coordenadas no son todas iguales y su mínimo v* cumple v* ≤ k − 2. Entonces **Γ_a ≡ 0**, de modo que F_d(a) = 0 y Ĉ_{d+1}(a, s) = 0 para todo s.
- *Prueba.*
  1. Por FK basta el factor local, así que se toma m = p^k.
  2. Por Ed, con a_{j₀} como coordenada unidad, Γ_a(y) = Σ_{x∈U^{d−1}} η^{Σ_{j≠j₀} a_j·x_j + y·a_{j₀}·Π x̄_j}.
  3. Se eligen j₁ con v_{j₁} = v* y j₂ con v_{j₂} > v*; existen porque las valoraciones no son todas iguales y d − 1 ≥ 2.
  4. Sea λ = 1 + p^{k−v*−1}·t, que es unidad porque k − v* − 1 ≥ 1, con t ∈ Z_p. Se sustituye x_{j₁} ↦ λ·x_{j₁} y x_{j₂} ↦ λ̄·x_{j₂}, que es una biyección de U^{d−1}.
  5. El producto Πx̄ no cambia, y el término a_{j₂}·x_{j₂} tampoco: cambia en a_{j₂}·x_{j₂}·(λ̄ − 1), de valoración ≥ v_{j₂} + k − v* − 1 ≥ k.
  6. El término a_{j₁}·x_{j₁} cambia en w·x_{j₁}·p^{k−1}·t, con w = a_{j₁}/p^{v*} unidad.
  7. Promediando en t: Γ_a(y) = Σ_x η^{(…)}·(1/p)·Σ_t η_p^{w·x_{j₁}·t} = 0, porque w·x_{j₁} es unidad. ∎
- **Por qué solo con d ≥ 3:** hace falta una coordenada compañera j₂, además de j₀ y j₁. Con d = 2 no existe, y en efecto, en 2D no hay ceros de este tipo.
- **Caso u ≥ 2** (u es el número de coordenadas unidad). Si 2 ≤ u ≤ d − 1, AN siempre se aplica. Es la ausencia de puntos críticos módulo p en FP (b), así que es la parte clásica de la fase estacionaria.
- **Caso u = 1** (por ejemplo, F₃(27)(1, 3, 9) = 0). Necesita la sustitución en dos coordenadas no unidad. Con d = 3 equivale a v₂ < v₃ y v₂ ≤ k − 2.
- **Comprobación** (`clases.csv`): toda clase AN tiene Γ ≡ 0, con 0 excepciones, con d = 3 en m ≤ 60 y d = 4 en m ≤ 30.
- **Completitud (observado, sin demostrar).** Con d = 3, las únicas clases con Γ ≡ 0 fuera de AN son 18: 2 en m = 16, 6 en 32 y 10 en 48.
  - Todas son 2-ádicas y **sin coordenada unidad**: patrones v₂ = (1, 1, ≥ 3) y (1, 2, ≥ 4), como [2|2|8] en 16.
  - En m = 8, [2|2|4] no se anula.
  - Con d = 4 (m ≤ 30) hay 28: 2 en 8, 11 en 16, 12 en 24 y 3 en 27. También todas carecen de coordenada unidad módulo el primo que anula (por ejemplo, (1, 1, 1, ≥ 2) en 8, 16 y 27).
  - **Completitud observada:** entre las clases con alguna coordenada unidad módulo p, Γ ≡ 0 si y solo si se cumple AN (d = 3 con m ≤ 60 y d = 4 con m ≤ 30). Las de v_min ≥ 1 se anulan por un mecanismo de «descenso» sin demostrar; no es el AN de nivel p^{k−1}, porque F₃(27)(3, 3, 9) ≠ 0.
- Los ceros de F con Γ ≢ 0 solo aparecen con 4 | m o 9 | m (d = 3: 8, 9, 16, 18, 24, 27, 32, 36, 40, 45, 48, 54 y 56).

**PD (paridad diádica). Teorema.** Sean m = 2k, con k impar, y d ≥ 1. Para todo a con a ≢ 0 (mod 2),
F_d(a) = (−1)^{|a mod 2|}·Φ(a mod k), donde Φ(b) = k·Σ_{z<k} (−1)^z·Γ^{(k)}_{2̄b}(z) solo depende de la parte impar.
- *Prueba.*
  - En m = 2, para b ≠ 0, Γ^{(2)}_b(1) = (−1)^{|b|}, porque solo contribuye i = (1, …, 1). Además, Γ^{(2)}_b(0) = −Γ^{(2)}_b(1), porque la suma total es 0.
  - Por FK, Γ_a(y) = Γ^{(2)}_{a}(y mod 2)·Γ^{(k)}_{2̄a}(y mod k).
  - Con y = z + k·[z ≢ y₂ (mod 2)], Σ_{y₂} y·(−1)^{y₂+1} = k·(−1)^z. ∎
- **Consecuencias.**
  - (a) Dos clases con la misma parte impar y partes 2-ádicas no nulas de pesos con la **misma paridad** valen lo mismo. Con d ≥ 3 eso funde clases distintas: pesos 1 y 3 con d = 3; pesos 1 y 3, o 2 y 4, con d = 4. Con d = 2 los pesos son 1 y 2, así que no funde nada.
  - (b) Con paridad opuesta, el valor cambia de signo.
  - (c) **R + PD.** Si además μ(m) = 0 y a ∈ U_m^d, Rd da F_d(a₁, …, −a_d) = −F_d(a), y (b) da F_d(a′) = −F_d(a) para a′ = (a₁, …, a_{d−1}, a_d + k). Por tanto, [a′] y [(a₁, …, −a_d)] valen lo mismo. **Con d = 2 es exactamente el corolario de R de §14** («m par con μ(m) = 0 no es genérico»), que queda así explicado por la estructura 2-ádica. Con d = 3 explica las 20 coincidencias de m = 50.
- **Comprobación** (`paridad.csv`): exacta en los 15 módulos m = 2k (k impar) ≤ 60 con d = 2 y 3, y con m ≤ 30 también con d = 4. 4372 comparaciones y 0 fallos.

### 16.6 Exploración (m ≤ 60): ¿cuántos valores toma F_d?

`datos/p20_cubos_color_clases.csv` (una fila por (d, m)) y `coincidencias.csv` (grupos de clases espectrales distintas con el mismo valor).

**d = 2 (control).**
- σ_esp^{(2)} = σ en los 59 módulos.
- Los recuentos de valores reproducen los de §14; por ejemplo, 24 da 14.
- El exceso (clases espectrales menos valores) es 0 exactamente en 3, 7, 10, 11, 13, 14, 17, 19, 22, 23, 26, 29, 31, 34, 35, 37, 38, 41, 43, 46, 47, 49, 53, 58 y 59, como en §14.

**d = 3.**
- **F₃ toma exactamente σ^{(3)}(m) valores si y solo si m es impar y libre de cuadrados.** Son los 24 módulos 3, 5, 7, 11, 13, 15, 17, 19, 21, 23, 29, 31, 33, 35, 37, 39, 41, 43, 47, 51, 53, 55, 57 y 59.
  - **Diferencia con 2D:** 3, 5, 15, 21, 33, 35, 39, 51, 55 y 57 son genéricos en 3D, aunque en 2D no lo son (P3p, P5q). Los mecanismos del 3 y del 5 de §13 y §14 **desaparecen** en 3D.
- **Exceso 0 (F₃ separa las clases espectrales) exactamente en los 37 módulos de D₃ ∩ [3, 60]**, donde D₃ = {m : 4 ∤ m, 9 ∤ m, p³ ∤ m para todo p, y m libre de cuadrados si es par}.
  - En todos ellos, el número de valores es σ₃^{pred}(m) = (1 + 2·[2 | m])·Π_{p ∥ m, p impar}(p + 2)·Π_{p² ∥ m}(p² + p + 3) + [∃ p² | m].
  - Los ceros son exactamente las clases AN, cuyo número es Z₃(m) = σ^{(3)}(m) − Π_p (σ^{(3)}(p^k) − z(p^k)), con z(p) = 0 y z(p²) = p.
  - Fuera de D₃ el exceso es > 0 en los 22 módulos restantes (2, 4, 8, 9, 12, 16, 18, 20, 24, 27, 28, 32, 36, 40, 44, 45, 48, 50, 52, 54, 56 y 60). Ninguno tiene exceso 0.
  - m = 2 es trivial: con k = 1, F(0) = F(peso par) = 1. Por eso se excluye.
- **Mecanismos del exceso fuera de D₃:**
  - R + PD con m par y μ = 0 (50 lo explica entero);
  - coincidencias 3-ádicas con 9 | m (en 9, F₃[1|1|1; 1] = F₃[1|1|1; 7] = 46.77·i, entre órbitas de Galois distintas, porque los cubos de U_9 son {±1});
  - ceros con Γ ≢ 0 (9 | m o 4 | m);
  - colapsos 2-ádicos con 4 | m.
- **Reales:** con m primo, 3 valores reales (las clases con algún cero). Si μ(m) = 0, los valores de unidades son imaginarios puros (Rd).

**¿Hay versiones 3D de HR y de B?**
- En 3 ≤ m ≤ 60 no se ve ninguna: en D₃ no hay coincidencias fuera de AN y PD.
- Pero en ese rango tampoco hay ningún módulo de D₃ donde actúe HR en 2D. El primero es **75 = 3·5²** (5 ≡ −1 mod 3), que es de P19 en 2D y está reservado para P20 en 3D.
- B₀ necesita dos primos al cuadrado (el primero de D₃ es 25·49), fuera de alcance.
- La pregunta queda abierta, y H-P20a la pone a prueba en 75.

**d = 4 (m ≤ 30).**
- F₄ es real (la clase de −a es la de a).
- Toma σ^{(4)}(p) = p + 3 valores en los primos p = 7..29.
- En 3, 5 y en todo m con λ(m) | 4 (2, 3, 4, 5, 6, 8, 10, 12, 15, 16, 20, 24 y 30), todos los valores son racionales (G1d) y colapsan: 15 da 44 de 48, y 30 da 133 de 240.
- Exceso 0 en 7, 11, 13, 14, 17, 19, 22, 23, 26 y 29.
- En 21 y 25 hay coincidencias entre valores racionales: el análogo de B en 4D, por ejemplo F₄[1|1|1|7; 1] = F₄[1|1|1|21; 0] = −126 en 21.

### 16.7 Novedad y utilidad (regla 9)

**Clásico** (se cita como tal; no se reclama nada):
- el espectro del cubo de colores (E3 y Ed: Kloosterman e hiper-Kloosterman, Deligne y Katz);
- la fusión FK (Good–Thomas y la multiplicatividad torcida de Kloosterman);
- la fusión parcial FP (Cooley–Tukey y fase estacionaria);
- el caso u ≥ 2 de AN (ausencia de puntos críticos).

**Elemental, aunque no lo hemos visto escrito** (sin búsqueda bibliográfica específica; la debería hacer el `investigador`):
- la sombra SO y la lectura «T1 = SO + E3 + LK», que reduce §14 a una línea;
- RBc (la reducción por bloques proyecta sobre el cofactor coprimo);
- PD, que explica el corolario de R de §14.

**Posiblemente nuevo, en el contexto de la DFT del cuadrado numérico:**
- la clasificación CL de F_d con σ^{(d)} = φ * ϑ_d;
- T1d y LKd;
- el caso u = 1 de AN y los ceros masivos de F_d con d ≥ 3;
- la observación de que F₃ es «genérico» (separa clases espectrales) en todo D₃, incluidos 3p y 5q, donde 2D no lo es.

Las sumas involucradas son de tipo Kloosterman módulo potencias de primo. Es probable que la anulación por sustitución esté en la literatura de sumas exponenciales (Cochrane y Zheng), así que hay que buscarla antes de afirmar novedad.

**Utilidad frente al método de referencia** (FFT d-dimensional, `numpy.fft.fftn`, equivalente a Good–Thomas/Cooley–Tukey): `tiempos.csv`.
- Con d = 3 y m = 60, la FFT da los 216 000 valores en 4.7 ms.
- La vía por clases (CL: 385 representantes, suma directa) tarda 1.27 s, más 0.02 s de reducción exacta.
- Error relativo de la FFT frente a lo exacto: ≤ 7.3·10⁻¹⁰. Con d = 4 y m = 30: FFT 16 ms frente a 4.28 s, con error ≤ 5.3·10⁻¹².
- **Ninguna fórmula de P20 mejora la FFT.** La «fusión» del sueño es exactamente el algoritmo de factor primo, que ya existe.
- La única ventaja es conceptual: CL dice qué valores coinciden y AN dónde hay ceros, sin calcular. Resultado de utilidad **negativo**, como en §15.10.

### 16.8 Hipótesis propuestas para preregistrar (no ejecutadas)

Dominio de confirmación: m = 61..200, reservado y sin tocar. Los dominios se cuentan desde el script (`dominio_h_p20a`, `dominio_h_p20b`), que solo hace aritmética y no evalúa F.

**H-P20a (genericidad espectral en 3D).**
- *Dominio:* D₃ ∩ [61, 200], **90 módulos**: 29 pares, 22 múltiplos de 3, 17 de 5 y 5 con p² (75, 121, 147, 169 y 175).
- *Predicción (a):* F₃ toma exactamente σ₃^{pred}(m) valores distintos (fórmula de §16.6). Por ejemplo, 75 → 166, 121 → 136, 147 → 296, 169 → 186 y 175 → 298.
- *Predicción (b):* F₃[c] = 0 si y solo si c es AN, y hay Z₃(m) ceros.
  - La parte «si» es un teorema (AN) y no se pone a prueba.
  - La parte comprobable es «solo si».
- *Consistencia entre apartados:* el «+1» de (a) es la clase del 0, que existe si y solo si hay AN, es decir, si y solo si p² | m (con p ≥ 5 en D₃). Un cero fuera de AN violaría (b) y en general también (a). Ningún apartado está implicado por el otro.
- *Criterio de refutación:* un solo m del dominio con otro número de valores o con un cero fuera de AN. La comparación ha de ser exacta en Z[η_m], o en dos imágenes F_ℓ con confirmación exacta de toda igualdad.
- *Por qué puede fallar:*
  - aparecería un análogo 3D de HR en 75;
  - aparecerían coincidencias en p² con p ≥ 11 (solo hay datos de 25 y 49);
  - o aparecerían coincidencias no forzadas en m grandes.
- *Coste estimado:* σ^{(3)}(m)·m³ operaciones por módulo (m = 195: 525 clases × 7.4·10⁶). Es factible con la vía de `f_d`.

**H-P20b (genericidad en 4D en primos).**
- *Dominio:* primos 61 ≤ p ≤ 200, **29 primos**.
- *Predicción:* F₄ toma p + 3 valores distintos: los p − 1 de las unidades, F₄[1|1|1|1; t] = p·H^{(4)}_p(t), y los 4 racionales de las clases con ceros. Ninguno es 0.
- *Base:* p = 7..29 (7 primos).
- *Independencia de H-P20a:* trata de d = 4, mientras que H-P20a trata de d = 3.
- *Criterio de refutación:*
  - dos valores iguales en algún p del dominio (confirmado de forma exacta), o
  - un cero.
- *Vía de cálculo barata:* T1d con la convolución H^{(4)}_p(t) = Σ_s ρ(η_p^s)·Kl₃(s̄t; p), que es exacta en Z[η_p]·(1/p).
- La distinción se puede certificar de forma numérica con cota de error, porque probar que dos valores son *distintos* solo exige que |diferencia| supere el error.
