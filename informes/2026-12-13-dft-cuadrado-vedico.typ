#import "/informes/plantilla/b10.typ": *
#show: informe.with(
  titulo: [El único fallo de la genericidad de la DFT del cuadrado védico en 390 módulos nuevos, #box[$m = 1183$], es una herencia de la reflexión],
  subtitulo: [Resultados de P18 y P19, el experimento H24 y la propuesta de H25],
  autores: ("Proyecto B10",),
  fecha: datetime(year: 2026, month: 12, day: 13),
  estado-doc: none,
  resumen: [
    La transformada discreta de Fourier $F$ de la tabla $i j mod m$ solo depende de una clase $(g, t)$ del par de frecuencias, y hay $sigma(m)$ clases (teorema T1, #verificado). La conjetura C1 afirmaba que, si $op("mcd")(m, 30) = 1$ (o $m = 2k$ con $k$ adecuado), las $sigma(m)$ clases tienen valores distintos y no nulos. El experimento preregistrado H24 la puso a prueba en 390 módulos nuevos ($501 <= m <= 2047$): 389 la cumplen y $m = 1183 = 7 dot 13^2$ la refuta, con 6 clases que valen #num(184548) (#verificado). El teorema HR (#verificado) explica el fallo: si $p^2 divides m$, $q divides m$ y $p equiv -1 med (mod q)$, una familia de $q - 1$ clases toma un solo valor racional. La conjetura corregida C1″ cuenta estas coincidencias forzadas y acierta en los 440 módulos usados, pero es una retrodicción: se propone ponerla a prueba en H25. Ningún resultado mejora la FFT.
  ],
  palabras-clave: ("DFT", "cuadrado védico", "sumas de Kloosterman", "sumas de cotangentes", "preregistro", "resultado negativo"),
  titulo-corto: [DFT del cuadrado védico: P18, P19, H24 y H25],
  indice: true,
)

= En pocas palabras (para no especialistas) <sec-sencillo>

*La tabla.* Escribimos en una cuadrícula de $m times m$ casillas el resto de dividir $i dot j$ entre $m$, como en un reloj de $m$ horas: con $m = 9$, $4 dot 5 = 20$ deja resto 2. Con $m = 9$ es el «cuadrado védico» de la raíz digital (la tabla de multiplicar en la que cada producto se reduce sumando sus cifras). El proyecto la estudia para cualquier $m$.

*La transformada.* La transformada discreta de Fourier (DFT) descompone la tabla en «ondas» de dos frecuencias $(a, c)$. El número $F(a, c)$ mide cuánto pesa cada onda. Hay $m^2$ frecuencias.

*Lo que está demostrado.* Aunque hay $m^2$ frecuencias, $F$ no toma $m^2$ valores sin relación: las frecuencias se agrupan en *clases*, y todas las de una clase dan el mismo número. El número de clases es $sigma(m)$, la suma de los divisores de $m$ (para $m = 1183$, 1464 clases frente a #num(1399489) frecuencias). Esto es un teorema, revisado de forma independiente.

*La pregunta.* ¿Dan números distintos las clases distintas? Si $m$ es primo y $m >= 7$, las $m - 1$ clases fuera de los ejes dan números distintos: también es un teorema. Para $m$ compuesto que no es múltiplo de 2, 3 ni 5 (y para algunos múltiplos de 2), el proyecto conjeturó que todas las clases dan números distintos (conjetura C1), porque así ocurría en todos los casos calculados.

*El experimento.* Escribimos la predicción antes de calcular (preregistro) y la pusimos a prueba en 390 valores de $m$ nunca usados. En 389 se cumplió. En $m = 1183 = 7 dot 13 dot 13$ falló: 6 clases dan exactamente el mismo número, #num(184548). Una sola excepción basta para refutar la conjetura tal como estaba escrita.

*La explicación.* La tabla tiene una simetría de espejo que ya conocíamos: cambiar $t$ por $-t$ (teorema R). En un reloj de 7 horas, 13 equivale a $-1$, porque $13 = 2 dot 7 - 1$. Cuando $m$ contiene $13^2$ y $7$, esa equivalencia hace que el espejo «pliegue» las 6 clases de una familia sobre sí mismas, y todas acaban valiendo lo mismo. Esto ya está demostrado (teorema HR), no solo observado, y dice de antemano en qué otros $m$ ocurrirá.

*Lo que queda abierto.* Con HR y un segundo mecanismo (B) se ha escrito una conjetura corregida, C1″, que predice el número exacto de valores distintos. Acierta en todos los módulos calculados, pero se escribió después de ver el fallo, así que eso no cuenta como prueba. El siguiente experimento (H25) la pondrá a prueba con módulos nuevos y predicciones escritas antes.

*¿Sirve para algo?* No, de momento. Para calcular estas transformadas, la FFT (el algoritmo rápido estándar) sigue siendo más rápida que cualquier fórmula de este trabajo. Es matemática básica sobre un objeto concreto, con un resultado negativo en la utilidad.

= Objeto y notación <sec-objeto>

La notación es la de `informes/definiciones-formales.md`, §13 a §15. Para la constante $3,14159...$ se escribe $pi_0$, porque $pi_p$ denota otra cosa.

#definicion(nombre: [DFT del cuadrado védico])[
  Sea $m >= 2$, $V_0 [i][j] = i j mod m$ con $i, j in ZZ\/m$, y $omega = e^(-2 pi_0 i\/m)$. La DFT es
  $ F(a, c) = sum_(i, j) V_0 [i][j] thin omega^(a i + c j), quad a, c in ZZ\/m. $
  El cuadrado védico de la raíz digital en base $b$ es $V_0$ con $m = b - 1$ y el 0 escrito como $m$; esa matriz $V_m$ difiere de $V_0$ en $m$ veces la indicatriz de $i j equiv 0$, y su DFT se deduce de la de $V_0$ (§13 (ii)).
]

#definicion(nombre: [clase de un par de frecuencias])[
  La clase del par $(a, c)$ es $(g, t)$, con $g = op("mcd")(a, c, m)$ (y $op("mcd")(0, 0, m) = m$), $n_0 = m\/g$ y $t = (a\/g)(c\/g) mod n_0$. Se escribe $F[g, t] = F(g, g t)$ para el valor en la *clase* $(g, t)$; $F(a, c)$ es el valor en el *par* $(a, c)$.
]

Las dos escrituras no deben confundirse. El par $(p, 2)$ tiene $g = 1$, así que pertenece a la clase $[1, 2p]$ y no a $[p, 2]$; en $m = 69$, $F(23, 2) = -69$ mientras que $F[23, 2] = 1587$ (§14).

#definicion(nombre: [valores primitivos y genericidad])[
  Para $n >= 2$, $eta_n = e^(-2 pi_0 i\/n)$, $U_n = (ZZ\/n)^times$ y $overline(u) = u^(-1) mod n$:
  $ H_n (r) = sum_(u in U_n) (eta_n^(r overline(u)))/(eta_n^u - 1). $
  Un módulo $m$ es *genérico* si $F$ toma exactamente $sigma(m)$ valores distintos, uno por clase.
]

Otros símbolos. $K(a, b; n) = sum_(u in U_n) eta_n^(a u + b overline(u))$ es la suma de Kloosterman; $c_n (r)$ es la suma de Ramanujan; $mu$, $phi$ y $sigma$ son las funciones de Möbius, de Euler y suma de divisores; $sigma_k$ ($k in U_n$) es el automorfismo de $QQ(eta_n)$ con $sigma_k (eta_n) = eta_n^k$. Para un primo $p$, $pi_p = eta_p - 1$ y $frak(q) = (pi_p)$ es el primo de $ZZ[eta_p]$ sobre $p$; $frak(P)$ es un primo de $ZZ[eta_n]$ sobre $p$ y $v_frak(P)$ su valoración.

= Resultados demostrados <sec-teoremas>

Todos los enunciados de esta sección tienen una demostración escrita en `definiciones-formales.md`, y su estado es #verificado: el agente verificador rehízo cada prueba paso a paso y la contrastó con cálculo exacto por otra vía (PARI, FLINT, huellas módulo primos $ell$ y Wolfram). Las comprobaciones numéricas que se citan acompañan a las pruebas; no las sustituyen.

== Punto de partida: $m = p$ primo (P11)

Si $m = p$ es primo, $F_(V_0)(a, c) = F(a c)$ para $a c != 0$, con $F(t) = F_(V_0)(1, t)$ (§13 (i)). Los ejes y el origen tienen forma cerrada, y $F$ es real y no se anula en ningún punto si $p >= 5$ (§13 (iii)).

#teorema(nombre: [C2′ y su refinamiento P6])[
  Para todo primo $p >= 7$ y todo $t in U_p$,
  $ 2 F(t) - p equiv -(p\/6) thin t thin (pi_p^2 - pi_p^3) quad (mod frak(q)^(p+3)). $
  En consecuencia $v_frak(q)(F(t) - F(t')) = p + 1$ si $t != t'$, y los $p - 1$ valores $F(t)$ son distintos.
] <teo-c2>

_Idea._ $F(t)$ se desarrolla en caracteres impares de $U_p$ (L3); el término dominante es una suma de Gauss al cuadrado, cuyo desarrollo en $pi_p$ da Stickelberger, y la identidad elemental $sum x^(p+1) equiv p\/12 med (mod p^2)$ fija el coeficiente. Los demás términos tienen valoración $>= p + 3$. _Estado:_ #verificado (`informes/2026-12-12-verificacion-p6.md`); H20 lo confirmó en los 15 primos nuevos $53 <= p <= 113$. La versión original para $p >= 5$ se refutó en $p = 5$, donde $F(1) = F(2)$.

== $m$ compuesto (P18)

#teorema(nombre: [T1])[
  $F$ solo depende de la clase $(g, t)$:
  $ F(a, c) = m^2 sum_(n_0 divides n divides m, thin n > 1) (H_n (t (n \/ n_0)^2))/n + [g = m] thin (m^2 (m - 1))/2. $
  Hay $sigma(m)$ clases, porque cada $g divides m$ aporta $m\/g$ valores de $t$.
] <teo-t1>

_Idea._ La función $x |-> x mod m$ es un diente de sierra cuya DFT vale $m\/(omega^s - 1)$ para $s != 0$. Al sustituirla, $F$ queda como suma de esos coeficientes por sumas de caracteres sobre las soluciones de $s i equiv c$; esas sumas solo ven los divisores comunes de $a$, $c$ y $m$, y lo que sobrevive es $g$ y $t$. _Estado:_ #verificado; comprobado de forma exacta en $ZZ[zeta_m]$ con $m <= 60$ y por el verificador en los $m^2$ pares de los 49 módulos de H23.

#teorema(nombre: [LD, relación de distribución])[
  Si $n = q n'$ con $q$ primo y $n' > 1$: $H_n (q s) = q H_(n') (s) - H_(n') (overline(q) s)$ si $q divides.not n'$, y $H_n (q s) = q H_(n') (s)$ si $q divides n'$. Además, $H_n (0) = -phi(n)\/2$.
] <teo-ld>

_Idea._ Las $q$ elevaciones de una unidad de nivel $n'$ se suman con $sum_k 1\/(y zeta_q^k - 1) = q\/(y^q - 1)$; si $q divides.not n'$ hay que restar la elevación que no es unidad. _Estado:_ #verificado.

#teorema(nombre: [R, reflexión])[
  Si $t in U_n$, $H_n (t) + H_n (-t) = -mu(n)$. Si $n$ es par, $H_n (r + n\/2) = -H_n (r)$. Por tanto, si $m >= 8$ es par y $mu(m) = 0$, $m$ no es genérico.
] <teo-r>

_Idea._ Sale de T1 con $g = 1$ ($F[1, t] = m H_m (t)$) y de la identidad $F(a, c) + F(a, -c) = -m c_m (a)$ de §13 (ii). _Estado:_ #verificado. La reflexión es la pieza que, combinada con LD, explica el fallo de H24 (@sec-explicacion).

Los demás resultados de P18 se resumen en la @tab-p18.

#figure(
  table(
    columns: (auto, 1fr, 1fr, auto),
    align: (left, left, left, center),
    table.header([Resultado], [Enunciado], [Idea de la prueba], [Estado]),
    [Herencia], [Si $g$ es libre de cuadrados, $op("mcd")(g, n_0) = 1$ y $n_0 > 1$: $F[g, t] = (m^2\/n_0) sum_(e divides g) (phi(g\/e)\/(g\/e)) H_(n_0)(e t)$.], [Inducción sobre los primos de $g$ con LD y $sum_(f divides N) mu(f)\/f = phi(N)\/N$.], [#verificado],
    [P3p], [$m = 3p$: $F[p, 2] = F[1, 2p] = 0$ si $p equiv 1 med (mod 3)$, y $F[p, 2] = F[1, p] = 3p^2$ si $p equiv 2$.], [Herencia con $H_3(1) = 1$, $H_3(2) = 0$ y $H_3(0) = -1$.], [#verificado],
    [P5q], [$m = 5q$, $q equiv plus.minus 1 med (mod 5)$: $F[q, 1] = F[q, 2]$, $F[q, 3] = F[q, 4]$ y los dos pares análogos con $g = 1$.], [Herencia de $H_5(1) = H_5(2)$ y R; con $q equiv plus.minus 2$ se rompe.], [#verificado],
    [$lambda(n) <= 2$], [Si el exponente de $U_n$ es $<= 2$, $H_n (r) in QQ$.], [$sigma_k (H_n (r)) = H_n (k^2 r)$ y $k^2 equiv 1$.], [#verificado],
    [C1′ (rango)], [$op("rango")(V_m) = op("rango")(V_0) + 1$ para todo $m$.], [$op("fila")(V_m) = op("fila")(V_0) plus.o chevron.l bb(1) chevron.r$.], [#verificado],
  ),
  caption: [Otros resultados de P18 (§13 y §14). Todos tienen demostración y se verificaron con PARI exacto y huellas módulo $ell$ en los 49 módulos de H23 (`informes/2026-12-12-verificacion-h23.md`).],
) <tab-p18>

*Antes de H24: lo confirmado y lo conjeturado.* El experimento H23 (preregistro `prereg/h23`) confirmó en 49 módulos nuevos T1, R, P3p, P5q y las conjeturas de genericidad C1 (28 módulos), C2 ($m = 3p$, 10) y C3 ($m = 5q$, 8). El verificador comprobó además, como información y no como confirmación, que C1 se cumplía en los 195 módulos de su dominio con $1 < m <= 500$ y en 539, 1309 y 2002. C1, C2 y C3 eran conjeturas: una coincidencia del 100 % en una muestra no es una demostración.

== Las sumas $H_n$ (P19)

P19 estudió $H_n (r)$ como objeto propio, en la exploración $n <= 60$. Los resultados con demostración están en la @tab-p19 y, los que se usan después, como enunciados. «Observado» quiere decir comprobado solo con $n <= 60$.

#teorema(nombre: [E$frak(P)$, expansión $frak(P)$-ádica])[
  Sean $n = p n'$ con $p >= 5$ primo, $p divides.not n'$ y $n' >= 2$; $alpha n' equiv 1 med (mod p)$ y $beta p equiv 1 med (mod n')$. Para todo $r$ y todo primo $frak(P) divides p$ de $ZZ[eta_n]$:
  $ H_n (r) equiv -H_(n') (beta^2 r) + alpha^2 r thin J_(n') (beta^2 r) thin pi_p^2 quad (mod frak(P)^3), $
  donde $J_n (s) = sum_(w in U_n) eta_n^(s overline(w)) eta_n^w \/ (eta_n^w - 1)^2$.
] <teo-ep>

_Idea._ Por el teorema chino, $eta_n^u = eta_p^nu theta$ con $theta$ raíz $n'$-ésima de 1; se desarrolla $1\/(eta_n^u - 1)$ hasta orden 2 en $pi_p$ y la suma sobre la parte $p$ de $u$ se reduce con sumas de potencias módulo $p$. Se usa $p >= 5$; con $p = 3$ la congruencia falla en los 13 módulos comprobados. _Estado:_ #verificado.

#proposicion(nombre: [S2 y S3, separación en las unidades])[
  (S2) Si $p >= 7$ y $q$ son primos con $q > max(C_p, (p^2 - 1)\/12)$, donde $C_p = sum_(u=1)^(p-1) 1\/sin(pi_0 u\/p)$, los $phi(p q)$ valores $H_(p q)(r)$, $r in U_(p q)$, son distintos dos a dos. (S3) Para todo primo $p >= 5$, los valores de $H_(2p)$ y de $H_(3p)$ en las unidades son distintos dos a dos.
] <prop-s2>

_Idea._ Si dos valores coincidieran, E$frak(P)$ en $q$ daría un entero algebraico no nulo de $ZZ[eta_p]$ contenido en todos los primos sobre $q$; su norma sería múltiplo de $q^(phi(p))$, así que algún conjugado tendría módulo $>= q$, lo que contradice la cota de tamaño de $H_p$ y de $J_p$. El caso de dos unidades con el mismo resto módulo $p$ usa el lema J ($J_p (s) equiv 1\/12 med (mod frak(q))$, $p >= 7$). _Estado:_ #verificado; S2 no tiene casos con $n <= 60$, solo están comprobados sus ingredientes.

#teorema(nombre: [SA-v, valoraciones en $p^2$])[
  Sean $p$ primo impar y $frak(P) = (eta_(p^2) - 1)$. Para $r in U_(p^2)$, $v_frak(P)(H_(p^2)(r)) = p^2 - p - 2$, y la diferencia de dos valores en unidades distintas tiene valoración $p^2 - p - 2$ o $p^2 - 3$. Por tanto (d) los $phi(p^2)$ valores en las unidades son distintos, y (e) si $p = 3$ o $p >= 7$, los $p^2$ valores $H_(p^2)(r)$, $r in ZZ\/p^2$, son distintos dos a dos y ninguno es 0.
] <teo-sav>

_Idea._ La fórmula de tipo Salié (SA) da $H_(p^2)$ como suma finita explícita; se desarrolla en $lambda = eta_(p^2) - 1$ y las constantes salen del teorema de Wilson (lema W). _Estado:_ #verificado en tres rondas. Consecuencia: la parte $g = 1$ de C1 en $m = p^2$ ($p >= 7$) es un *teorema*, no solo una conjetura confirmada.

#[
#show figure: set block(breakable: true)
#figure(
  table(
    columns: (auto, 1fr, 1fr, auto),
    align: (left, left, left, center),
    table.header([Resultado], [Enunciado], [Idea de la prueba], [Estado]),
    [LK], [$H_n (r) = (1\/n) sum_(y=0)^(n-1) y thin K(y, r; n)$; por tanto $n H_n (r) in ZZ[eta_n]$.], [$1\/(z - 1) = (1\/n) sum_(y < n) y z^y$ si $z^n = 1 != z$.], [#verificado],
    [G1–G3], [$sigma_k (H_n (r)) = H_n (k^2 r)$; $H_n$ es real; $H_n (r) + H_n (-r) = -c_n (r)$; si $r^2 equiv -1$, $H_n (r) + H_n (overline(r)) = -mu(n)$.], [Cambio de variable $v = k u$ y $1\/(z-1) + 1\/(z^(-1) - 1) = -1$.], [#verificado],
    [G4], [El número de órbitas de $r |-> k^2 r$ es $sum_(e divides n) |{x in U_e : x^2 = 1}|$.], [Por capas $op("mcd")(r, n) = n\/e$ y $[U : U^2] = |U[2]|$.], [#verificado],
    [RC1], [No hay reciprocidad lineal con coeficientes racionales fijos entre $H_n (r)$, $H_n (overline(r))$, $H_r (n)$ y $H_r (overline(n))$.], [$QQ(eta_n) inter QQ(eta_r) = QQ$ si $op("mcd")(n, r) = 1$; PSLQ en 1042 pares sin relaciones entre niveles.], [#verificado],
    [RC3, RC4], [La traza de $H_n (r)$ es $-mu(n) phi(n)\/2$ más una combinación de $-n B_(1, chi)$ con $chi$ real impar; con $n = p$ primo, la «reciprocidad de trazas» es la reciprocidad cuadrática ponderada por $h(-p)$.], [Fourier en $U_n$ y sumas de Gauss de caracteres primitivos; usa dos hechos clásicos citados y no reproducidos, y el valor clásico de Dirichlet $sum chi(n) cot(pi_0 n\/k) = 2 sqrt(k) thin h(-k)$ @berndt-zaharescu-2004-finite-trigonometric-sums-class-numbers[ec. (2.26)].], [#verificado],
    [M2], [Con $n = n_1 n_2$ coprimos, $H_n (r)$ es una suma de productos $K(x_1, dot; n_1) K(x_2, dot; n_2)$ sobre un triángulo $x_1 n_2 + x_2 n_1 >= n$.], [Teorema chino y multiplicatividad torcida de Kloosterman (M1, clásica).], [#verificado],
    [LJ, LJ4], [Si $p >= 7$, $J_p (s) equiv 1\/12 med (mod frak(q))$; si $p >= 11$, $J_p (s) - J_p (0) equiv -(s^2\/480) pi_p^4 med (mod frak(q)^5)$.], [Desarrollo de $eta^w - 1$ en $pi_p$ y sumas de potencias módulo $p$.], [#verificado],
    [SA], [Fórmula de tipo Salié: $H_(p^2)(r) = (1\/p) sum_(ell in U_(p^2)) chevron.l ell^2 overline(r) chevron.r thin eta_(p^2)^(2 ell)$.], [$K(y, r; p^2)$ se anula si $p divides y$ y se evalúa por Hensel si no.], [#verificado],
  ),
  caption: [Otros resultados de P19 (§15.1 a §15.6). $chevron.l x chevron.r in [0, p^2)$ es el resto. Verificación en tres rondas: `informes/2026-12-12-verificacion-p19.md`.],
) <tab-p19>
]

*Observado en $n <= 60$, sin demostrar (§15.7).* Si $4 divides.not n$, toda órbita de Galois tiene grado completo (G5); todos los ceros de $J_n$ son heredados (OJ3); con $op("mcd")(n, 30) = 1$, los $n$ valores $H_n (r)$ son distintos (CO). Son hipótesis, no hallazgos.

= El experimento H24 <sec-h24>

== Preregistro, predicción y dominio

#hallazgo(titulo: [H24 refuta C1 en un solo módulo, $m = 1183$], est: "verificado")[
  En 389 de los 390 módulos nuevos, $F$ toma exactamente $sigma(m)$ valores y ninguna clase vale 0. En $m = 1183 = 7 dot 13^2$, las 6 clases $[13, 13 j]$, $j = 1, ..., 6$, valen #num(184548) y hay 1459 valores en lugar de $sigma(1183) = 1464$. El verificador lo reprodujo por cuatro vías (PARI exacto, mpmath, Wolfram y huellas con otros primos $ell$).
]

*Preregistro.* El script `scripts/p19_h24_c1_nuevo.py` se fijó en el commit `c0b5321` con la etiqueta anotada `prereg/h24`. La etiqueta (09:41:11 UTC) y el push (09:41:20) son anteriores al inicio de la ejecución (09:41:23); la ejecución terminó a las 09:57:13. El commit de resultados (`444db95`) solo añade 4 archivos en `datos/`, y el CSV lleva el hash del commit del preregistro.

*Predicción (lectura literal).* Para cada $m$ del dominio de prueba, $F$ toma exactamente $sigma(m)$ valores distintos, uno por clase (`C1_dist`), y ninguna clase vale 0 (`C1_cero`). Un solo $m$ con C1 falso refuta la hipótesis.

*Dominio de prueba* (390 módulos, $501 <= m <= 2047$; el tope lo decidió el usuario y lo impone la exactitud del producto de matrices en `float64`):
- D1: $m$ compuesto, impar, $op("mcd")(m, 30) = 1$, sin 539, 1001 ni 1309: 195 módulos (171 de la forma $p q$, 6 $p^2$, 13 $p^2 q$, uno $p^3$ y 4 con tres primos);
- D2: $m = 2k$, $k$ impar, libre de cuadrados, $op("mcd")(k, 30) = 1$, $k >= 7$, sin 2002: 195 módulos.

Ninguno se había calculado antes. El análisis de coherencia del preregistro comprobó que R, P3p y P5q no fuerzan coincidencias en el dominio; no examinó la combinación de LD y R en los módulos $p^2 q$, y ahí estaba el fallo (@sec-explicacion).

== Vías, regla de decisión y controles

*Vía A (exacta).* Para cada $m$, la matriz $F mod ell$ completa en los $m^2$ pares, con dos primos $ell > 10^9$, $ell equiv 1 med (mod m)$, y dos raíces de orden $m$: cuatro reducciones de $ZZ[zeta_m]$ a $FF_ell$ (la «huella» de cada clase). Dos clases con huellas distintas son distintas con certeza; si dos coinciden, o una huella es nula, se calcula $F$ exacto con PARI. *Vía B (numérica).* `numpy.fft.fft2` en `float64`, con una tolerancia heurística. *Regla:* manda la vía A; una igualdad o un cero solo refutan si PARI los confirma.

*Modelo nulo.* No se aplica: las afirmaciones son exactas y deterministas. La probabilidad heurística de una colisión espuria de huellas es menor que $10^(-11)$ por módulo, y en ese caso decide PARI.

*Controles.* Los 34 controles, fuera del dominio, se ejecutaron antes y salieron como se esperaba: negativos de `C1_dist` (25, 55 y 98), de `C1_cero` (21, con los ceros $[1, 14]$ y $[7, 2]$) y de los teoremas (25 y 32); positivos (49, 77, 121, 154 y 194); y mutaciones que rompen la constancia, T1, la concordancia A–B y la regla de las huellas espurias.

== Resultado

#figure(
  table(
    columns: (auto, 1fr, auto, 1fr),
    align: (left, left, left, left),
    table.header([Cláusula], [Lectura literal], [Veredicto], [Controles]),
    [`C1_dist`], [valores distintos $= sigma(m)$ (partición exacta de la vía A)], [*FALLA* en 1183], [25, 55 y 98 FALLAN; 49, 77, 121, 154 y 194 CUMPLEN],
    [`C1_cero`], [ninguna clase vale exactamente 0], [CUMPLE (390)], [21 FALLA con $[1, 14]$ y $[7, 2]$],
    [C1], [`C1_dist` y `C1_cero`], [*FALLA*], [la mutación de huellas no refuta],
    [`T1_ctrl`], [realización, constancia en los $m^2$ pares, A2 = A1, homomorfismo], [CUMPLE (390)], [dos mutaciones en 77 lo rompen],
    [`TEO_p2`], [SA-v (d), (e) en $m = p^2$], [CUMPLE (6)], [25 FALLA; 49 CUMPLE],
    [`TEO_S2`], [S2 en $m = p q$ con $q >= q_min (p)$], [CUMPLE (138)], [32 FALLA; 77 CUMPLE],
    [`TEO_S3`], [S3 en $m = 2p$], [CUMPLE (119)], [32 FALLA; 194 CUMPLE],
    [AB], [sin discrepancias entre las vías A y B], [CUMPLE], [una mutación en 25 la detecta],
  ),
  caption: [Veredictos de H24 por cláusula. Entre paréntesis, el número de módulos evaluados. Todos los veredictos y los 34 controles están #verificado (`informes/2026-12-13-verificacion-h24.md`). Fuente: `datos/p19_h24_c1_nuevo_veredictos.csv`.],
) <tab-h24>

La @tab-h24 da los veredictos y la @fig-h24 los recuentos. Los teoremas que actúan como control (T1, S2, S3 y SA-v) se cumplen en todos sus módulos. El verificador comprobó los otros 389 módulos de forma exhaustiva, no por muestra, con huellas propias y particiones exactas en cinco de ellos. Como información, no como confirmación: en $m = 1727$ la vía B separa las clases con un margen de solo 1,6 veces su tolerancia; manda la vía A.

#figure(
  image("/informes/figuras/dft_cv_h24.svg", width: 100%),
  caption: [H24: los 390 módulos nuevos cumplen la genericidad salvo $m = 1183$, al que le faltan 5 valores. (a) Valores distintos observados frente a $sigma(m)$; línea discontinua: la predicción de C1. (b) Déficit $sigma(m) - $ valores: 0 en 389 módulos y 5 en 1183. Datos: `datos/p19_h24_c1_nuevo.csv` (`prereg/h24`, `444db95`). Script: `scripts/figuras_dft_cuadrado_vedico.py`.],
) <fig-h24>

*Clasificación del fallo.* Según el verificador, es un fallo real de la teoría: la cláusula tiene una sola lectura, y no es una excepción aislada sino una familia infinita que se deduce de T1, LD y R, ya verificados. $m = 1183$ es el único impar con $op("mcd")(m, 30) = 1$ y $m <= 2047$ que tiene $p^2 divides m$, $q divides m$ y $p equiv -1 med (mod q)$; no había ninguno en los datos de H23 ni en $m <= 60$. Los datos de H23 y todos los teoremas siguen siendo válidos; lo falso es C1 como enunciado general.

= Explicación del fallo <sec-explicacion>

Todo lo de esta sección está #verificado (`informes/2026-12-13-verificacion-hr.md`) salvo la conjetura C1″, que se señala como tal. Las comprobaciones usan solo módulos ya usados y $H_n$ con $n <= 60$.

== Familias de clases y teorema HR

En una clase $[g, t]$ sean $h = op("mcd")(t, n_0)$ ($h = n_0$ si $t equiv 0$), $L_0 = n_0\/h$ (el *nivel superior*) y $x_0 = t\/h mod L_0 in U_(L_0)$. La *familia* $(g, h)$ es el conjunto de las $phi(L_0)$ clases $[g, h x]$, $x in U_(L_0)$; las familias parten las $sigma(m)$ clases. Para cada primo $p divides m$, $alpha_p = v_p (n_0)$ y $gamma_p = v_p (g)$.

#teorema(nombre: [HR, herencia de la reflexión])[
  Sea $[g, t]$ una clase con $L_0 >= 3$. Sea $S$ el conjunto de los primos $p divides m$ con $p divides.not L_0$, $alpha_p >= 1$, $r_p = op("ord")_(L_0)(p) >= 2$ y $gamma_p equiv -1 med (mod r_p)$, y sea $K$ el subgrupo de $U_(L_0)$ generado por $S$.
  + $F[g, h x] = F[g, h x k]$ para todo $x in U_(L_0)$ y todo $k in K$.
  + Si $-1 in K$, las $phi(L_0)$ clases de la familia valen lo mismo, y ese valor es un racional explícito: $F = m^2 sum_(d divides g) T_d^QQ + [g = m] m^2 (m - 1)\/2$, con $T_d^QQ = -(mu(L_d)\/(2 L_d)) product_(ell divides e_d, thin ell divides.not L_d) (1 - 1\/ell)$ si $L_d >= 2$ y $T_d^QQ = -phi(n_0 d)\/(2 n_0 d)$ si $L_d = 1$.
] <teo-hr>

_Idea._ Con LD generalizada (LDg), T1 se reescribe por niveles: cada nivel $L divides L_0$ aporta una combinación de valores $H_L$ con coeficientes en el álgebra de grupo $QQ[U_L]$. La suma sobre las potencias de un primo $p divides.not L_0$ actúa como un factor local $P_p$, y si $gamma_p equiv -1 med (mod op("ord")(p))$ ese factor es un múltiplo de la norma del subgrupo $chevron.l p chevron.r$ (lema N). Por tanto el coeficiente es invariante al trasladar por $K$, lo que da (a). Si además $-1 in K$, el coeficiente es par y R ($H_L (x) + H_L (-x) = -mu(L)$) reduce la suma a un racional, lo que da (b). _Estado:_ #verificado; HR (a) y (b) se comprobaron por la definición en PARI en todos los $m <= 60$, en 75, 392 (3992 clases) y en las familias de 1183, con 0 fallos.

*Aplicación a 1183.* Con $g = 13$, $h = 13$, $L_0 = 7$ y $S = {13}$, se tiene $13 equiv -1 med (mod 7)$, así que $K = {plus.minus 1}$ y la familia entera colapsa:
$ F[13, 13 j] = m p (p - 1) = 1183 dot 13 dot 12 = 184 thin 548, quad j = 1, ..., 6. $
El valor coincide con el observado en H24 y es exacto en $ZZ[zeta_(1183)]$.

#corolario(nombre: [fórmula de la familia])[
  Si $m = n' p^2$ con $p divides.not n'$, $n' >= 3$ y $p equiv -1 med (mod n')$, entonces $F[p, p j] = -m p (p - 1) c_(n')(j)$ para todo $j mod n'$. Si $n' = q$ es primo, la familia pierde exactamente $q - 2$ valores (en 1183, $1464 - 5 = 1459$).
] <cor-familia>

_Estado:_ #verificado (exacto en $m = 36$, 75, 392 y 1183; huellas en #num(11767) y #num(20339)). Si $-1 in.not K$, el colapso es parcial: los valores solo dependen de la coclase $x K$. En $m = 56$, con $K = {1, 2, 4} subset U_7$, 6 clases dan 2 valores (exacto).

== La familia de 1183 y la proposición $frak(q)$

#proposicion(nombre: [$frak(q)$])[
  Sean $q >= 7$ y $p != q$ primos, y $m = q p^2$. Las $q - 1$ clases $[p, p j]$, $j in U_q$, tienen valores distintos dos a dos si y solo si $p equiv.not -1 med (mod q)$. Si $p equiv -1$, todas valen lo mismo.
] <prop-q>

_Idea._ Por T1 por niveles, $F[p, p j] = p^3 q thin E(j)$ con $E(j) = (p - 1) H_q (j) - H_q (overline(p) j) + p thin H_q (p j)$. C2′ escrito para $H_q$ da $E(j) equiv (p - 1) - (j kappa\/12) pi_q^2 med (mod frak(q)^3)$ con $kappa equiv (p - 1)(p + 1)^2\/p med (mod q)$. Si $p equiv.not plus.minus 1$, la diferencia de dos valores tiene valoración 2; si $p equiv 1$, $E = 2(p - 1) H_q (j)$ y C2′ los separa; si $p equiv -1$, $E$ es constante. _Estado:_ #verificado. Es la versión demostrada del esbozo que el verificador de H24 dejó como #dudoso.

#figure(
  image("/informes/figuras/dft_cv_familia.svg", width: 100%),
  caption: [La familia $[p, p j]$ de $m = q p^2$ colapsa a un solo valor solo cuando $p equiv -1 med (mod q)$, como predice la proposición $frak(q)$. (a) $q = 7$: un primo $p$ por cada resto; el resto 6 es $p = 13$, es decir, $m = 1183$. (b) Los 416 pares $(q, p mod q)$ con $7 <= q <= 59$: 402 dan $q - 1$ valores (línea discontinua) y los 14 con $p equiv -1$ dan 1. Calculado con $H_q$, $q <= 59$, sin evaluar $F$ en $q p^2$. Datos: `datos/p19_fallo_1183_qadico.csv`. Script: `scripts/figuras_dft_cuadrado_vedico.py`.],
) <fig-familia>

La @fig-familia muestra el criterio. El cálculo de cada par es exacto: el resto de la congruencia tiene valoración $>= 3$ en todos los $j$, y el control con $kappa + 1$ baja a valoración 2.

== Mecanismo B: coincidencias entre clases racionales

Hay un segundo mecanismo, independiente de HR. Las clases con $L_0 <= 2$ y las familias con $-1 in K$ tienen un valor racional explícito, así que dos de ellas coinciden si y solo si coinciden esos racionales. Para $t equiv 0$ y $g != m$:
$ F[g, 0] = -(m^2 psi(m))/2 product_(ell divides m) A_ell (gamma_ell), quad A_ell (gamma) = cases(gamma + 1 & "si" gamma < v_ell (m), v_ell (m) + ell\/(ell - 1) & "si" gamma = v_ell (m)) $
con $psi(m) = phi(m)\/m$. En particular, si $p^2 divides m$ y $q^2 divides m$ con $p != q$, entonces $F[p, 0] = F[q, 0]$ (caso B₀). En $m = 8281 = 7^2 dot 13^2$ se cumple $[7, 0] = [13, 0]$, además de dos familias HR, y hay #num(10420) valores, $sigma - 11$. _Estado:_ #verificado.

B no se reduce a B₀. En $m = 4459 = 7^3 dot 13$ se cumple $A_7 (3) = 25\/6 = A_7 (1) A_13 (1)$, así que $F[343, 0] = F[91, 0]$: es el primer caso B del dominio $D''$, y lo encontró el verificador por aritmética, sin calcular $F$. Una afirmación anterior de que B exigía $m >= 5929$ era errónea (@sec-limitaciones).

== Conjetura corregida C1″

El *modelo libre* escribe cada $F[g, t]$ como combinación racional de 1 y de símbolos $H_L (x)$, usando solo identidades demostradas (T1, LDg, R, $H_n (0)$ y la antiperiodicidad); dos clases con la misma expresión valen lo mismo. La *fórmula cerrada* es
$ N_"HR" (m) = sum_("familias con" -1 in.not K, thin L_0 >= 3) [U_(L_0) : K] + |{"valores racionales distintos"}|. $
Como HR y B son teoremas, $F$ toma como mucho $N_"HR" (m)$ valores.

#conjetura(nombre: [C1″, sustituye a C1])[
  Sea $D'' = {m > 1 : op("mcd")(m, 30) = 1} union {m = 2k : k "impar, libre de cuadrados", op("mcd")(k, 15) = 1, k >= 7}$. Para todo $m in D''$, $F$ toma exactamente $N_"HR" (m)$ valores distintos y ninguna clase vale 0. Es decir, las únicas coincidencias son las que fuerzan HR y B; si no actúa ninguna, $m$ es genérico.
] <conj-c1pp>

#nota[
  *Estado de C1″: #conjetura-tag, sin confirmar.* En los 440 módulos usados de $D''$ (390 de H24, 28 de H23 y 22 con $m <= 60$), $N_"HR" (m)$ coincide con el número observado sin excepción: 1183 da 1459 y los demás, $sigma(m)$. Pero esa coincidencia es una *retrodicción*: la fórmula se escribió después de ver 1183, con esos mismos datos a la vista. No cuenta como confirmación (regla 2 del método); solo la contará un acierto en módulos nuevos con la predicción fijada antes (H25). Fuera de $D''$ el modelo libre no ve relaciones de nivel pequeño (valores racionales de $H_3$, $H_4$, $H_8$..., $H_5 (1) = H_5 (2)$ y relaciones a través de 3 y $2^a$), y por eso C1″ se limita a $D''$. Fuente: `datos/p19_fallo_1183_modulos.csv`.
]

*Comparación con la C1′ del verificador.* La versión que propuso el verificador tras H24 («C1 si y solo si no hay $d divides m$ impar con $p^2 equiv 1$ y $p equiv.not 1 med (mod d)$, con $p^2 divides m$») coincide con HR cuando $r = 2$, pero no es un «si y solo si»: le faltan los casos $r >= 3$ (por ejemplo $6517 = 7^3 dot 19$ y $9317 = 7 dot 11^3$, que colapsan por HR) y el mecanismo B (5929 y 4459). Estas afirmaciones son consecuencias de HR y B; no se ha calculado $F$ en esos módulos.

= Novedad <sec-novedad>

*No se encontró precedente publicado* para la fórmula T1, las sumas $H_n (r)$ con nombre propio, la relación LD, los resultados de P19 (LK, G1–G4, RC1, RC3, RC4, M2, E$frak(P)$, LJ, LJ4, SA-v, S2 y S3) ni para HR. La búsqueda tuvo seis rondas: unas 80 consultas en arXiv, la web, Unpaywall, Semantic Scholar y la API de zbMATH, y la lectura completa de los tres artículos de Berndt más próximos (`fuentes/busquedas-p19-reciprocidad-multiplicatividad-independencia.md`, §3f). Lo más próximo que se leyó (entero o en sus partes relevantes) son las reciprocidades de sumas de cotangentes de la escuela de Berndt @berndt-1977-reciprocity-theorems-dedekind-sums @berndt-yeap-2002-explicit-evaluations-reciprocity @berndt-zaharescu-2004-finite-trigonometric-sums-class-numbers @berndt-kim-zaharescu-2022-exact-evaluations-reciprocity-finite-trig-sums @berndt-kim-zaharescu-2024-evaluations-relations-finite-trig-sums @beck-berndt-chan-zaharescu-2005-analogues-gauss-sums-trig-sums, el capítulo 8 de Beck y Robins @beck-robins-2007-computing-the-continuous-discretely, Lewis y Zagier @lewis-zagier-2019-cotangent-sums-quantum-modular-forms-grh (en parte) y Girstmair @girstmair-2025-hecke-inverse-cotangent-numbers. En ninguno aparece una suma con el inverso modular en la fase y la suma sobre unidades, como en $H_n (r)$.

*Los tres artículos de Berndt, leídos completos.* Ninguno contiene $H_n (r)$, ni algo equivalente o que lo implique, ni anticipa los resultados de §15.
- Berndt (1977) @berndt-1977-reciprocity-theorems-dedekind-sums prueba reciprocidades de sumas de Dedekind generalizadas, también con coeficientes periódicos arbitrarios (§7). Su suma $s_(alpha, beta)(h, k)$ (§6, p. 303) lleva el inverso $h^(-1)$ dentro del diente de sierra, no en la fase, y su Lema 6.1 lo elimina; no equivale a $H_n$ ni lo implica.
- Berndt y Yeap (2002) @berndt-yeap-2002-explicit-evaluations-reciprocity dan una reciprocidad general de sumas de cotangentes (Teor. 2.1) y evaluaciones con números de Bernoulli; sus sumas recorren todos los restos, con $h$ como multiplicador de la frecuencia y sin inversos modulares.
- Berndt y Zaharescu (2004) @berndt-zaharescu-2004-finite-trigonometric-sums-class-numbers evalúan sumas $sum chi(n) f(pi_0 n\/k)$, con $chi$ real, primitivo e impar de módulo impar $k >= 7$, mediante el número de clases $h(-k)$; el carácter y la función trigonométrica comparten índice, sin inverso modular ni sumas de Kloosterman.

*Una coincidencia parcial: un ingrediente clásico de RC3.* Berndt y Zaharescu recogen como Cor. 2.3, ec. (2.26), p. 557, la fórmula $sum_(n=1)^(k-1) chi(n) cot(pi_0 n\/k) = 2 sqrt(k) thin h(-k)$, que atribuyen a Dirichlet. Es el valor clásico que usa el paso 5 de la prueba de RC3 cuando $chi$ es real, primitivo e impar de módulo impar $k >= 7$, y se cita como tal. El enunciado de RC3 (la traza sobre $QQ(eta_n)$ de una suma con $overline(u)$ en la fase, obtenida con Fourier en $U_n$ y G1) no está en el artículo, y RC4 no aparece en ninguno de los tres.

#nota[
  *Fiabilidad de la ausencia de precedente: media* (era baja mientras los tres artículos de Berndt seguían sin leer). No es alta porque la búsqueda no es exhaustiva: no hubo acceso a MathSciNet, y de los 67 trabajos que citan Berndt (1977) según OpenAlex (consulta del 13-12-2026) solo se han mirado unos pocos, por título o en parte. Que nada de esto aparezca en lo leído es un indicio, no una prueba.
]

*Lo que es conocido o se sigue de lo conocido.* La multiplicatividad torcida de Kloosterman (M1) y el método de Salié (en el que se apoya SA) son clásicos @kloosterman-wikipedia-multiplicatividad-torcida-y-salie. RC3 usa propiedades estándar de las sumas de Gauss y el valor de Dirichlet (2.26) @berndt-zaharescu-2004-finite-trigonometric-sums-class-numbers. La descomposición del espectro por caracteres y su relación con el número de clases son conocidas (Carlitz–Olson, Hur–Lubberts; §13). C1′ es una especialización del determinante de semigrupo @steinberg-2021-determinante-dedekind-frobenius-semigrupo, y la fórmula del rango usa un preprint @shi-2026-rango-matriz-multiplicacion-modular. C2′ usa la técnica de los resultados de distinción de sumas de Kloosterman @wan-1995-polinomios-minimos-distincion-kloosterman-via-secundarias @lin-2026-distincion-sumas-kloosterman-generalizadas, pero no es un corolario suyo, porque $F(t)$ es una combinación ponderada de esas sumas.

= Utilidad: resultado negativo <sec-utilidad>

*Ninguna fórmula de P18 ni de P19 mejora el método de referencia.* Todos los $H_n (r)$, $r in ZZ\/n$, son la DFT de longitud $n$ de una sucesión soportada en $U_n$, así que la FFT los da en $O(n log n)$ operaciones; para un valor suelto, la definición cuesta $O(phi(n))$. Medido en $n = 59$ (`datos/p19_exploracion_tiempos.csv`): FFT 28 µs, suma directa 113 µs y vía LD 118 µs, con un error de la FFT de $5 dot 10^(-14)$. Ninguna de las fórmulas (T1 con LD, el triángulo M2, Salié o Kloosterman) baja de ahí. Los métodos que ya explotan la estructura multiplicativa de la DFT son Rader y Good–Thomas @rader-good-thomas-fft-estructura-ij-mod-p; este trabajo no los mejora. Es un resultado negativo y se documenta como tal.

= Próximo paso: propuesta de H25 <sec-h25>

Lo que sigue es una *propuesta*, no un preregistro. Los módulos y las predicciones de la @tab-h25 salen de la aritmética de $N_"HR"$, que el verificador rehízo por su cuenta (#verificado como aritmética); no se ha calculado $F$ ni $H_n$ en ninguno de ellos. La decisión de lanzar H25, y con qué dominio, la toma el usuario.

#figure(
  table(
    columns: (auto, auto, auto, 1fr, auto),
    align: (left, right, left, left, left),
    table.header([Estrato], [$m$], [Factorización], [Mecanismo que actúa], [Predicción]),
    [E], [4459], [$7^3 dot 13$], [B (no B₀): $F[343, 0] = F[91, 0]$], [$sigma - 1$],
    [E], [5929], [$7^2 dot 11^2$], [B₀: $F[7, 0] = F[11, 0]$], [$sigma - 1$],
    [E], [#num(14161)], [$7^2 dot 17^2$], [B₀], [$sigma - 1$],
    [E], [6517], [$7^3 dot 19$], [HR con $r = 3$ (colapso parcial)], [$sigma - 12$],
    [E], [9317], [$7 dot 11^3$], [HR con $r = 3$ (colapso parcial)], [$sigma - 4$],
    [E], [#num(20111)], [$7 dot 13^2 dot 17$], [HR ($13 equiv -1 med (mod 7)$, como en 1183), sin B], [$sigma - 10$],
    [E], [#num(22477)], [$7 dot 13^2 dot 19$], [HR ($13 equiv -1 med (mod 7)$), sin B], [$sigma - 10$],
  ),
  caption: [Estrato E de la propuesta de H25. Predicción: número de valores distintos de $F$ según $N_"HR"$, con $sigma = sigma(m)$, y ningún cero. Fuentes: `informes/2026-12-13-verificacion-hr.md` (tabla y recomendaciones) y §15.9.],
) <tab-h25>

*Estrato G.* Todos los módulos de $D'' inter [2049, 3000]$ (o de $D'' inter [2049, 4000]$), con la predicción $sigma(m)$ valores y ningún cero: en ese rango no actúan ni HR ni B (#verificado como aritmética).

*Qué pone a prueba cada estrato.* El estrato E comprueba que HR y B son las *únicas* coincidencias en módulos donde actúan: como son teoremas, un recuento mayor que $N_"HR"$ indicaría un error de cálculo, no una refutación, y uno menor refutaría C1″. El estrato G solo pone a prueba la genericidad, porque en ese rango $N_"HR"$ predice $sigma(m)$ en todos los módulos.

*Requisitos que recomiendan las verificaciones.*
+ Predecir con `n_formula` ($N_"HR"$) y no con la lista de condiciones, y fijar por escrito la predicción de cada módulo de E (con «sin B» en #num(20111) y #num(22477)).
+ Un método de cálculo válido para $m >= 2048$: el de H24 está limitado a $m < 2^11$ por la exactitud del producto de matrices. Su diseño y su coste los debe estimar el `ingeniero-python-rust`; los módulos del estrato E llegan a #num(22477).
+ Excluir los módulos ya usados (los de H23 y H24, 539, 1001, 1309, 2002 y los del verificador: 36, 75, 392, 5819, 5887, 8281, #num(11767), #num(13013), #num(15379), #num(20339), #num(137917) y #num(142373)) y mantener la guarda que impide calcular en el dominio antes del preregistro.
+ Recordar en el texto que $F[p, p j]$ es una clase, no el par $(p, p j)$.

*Decisiones del usuario.* (1) El tope del estrato G: 3000 o 4000. (2) Si el coste lo permite, incluir los siete módulos de E o empezar por los menores (4459, 5929, 6517 y 9317).

= Limitaciones <sec-limitaciones>

#block(breakable: false)[
*Errores detectados y corregidos* (ninguno afecta a los teoremas):
- «B exige $m >= 5929$» era #erroneo: el primer caso B de $D''$ es $4459 = 7^3 dot 13$. Lo correcto es que B₀ (dos primos al cuadrado) exige $m >= 5929$. Corregido en §15.9.
- La conjetura C1 de H23 es falsa en general; H24 la refutó en 1183. Sus datos siguen siendo válidos.
- H17-C2 («valores distintos para $p >= 5$») se refutó en $p = 5$, y C2′ se planteó con $p >= 7$ como hipótesis nueva (H20).
- Redacción y alcance en P18 y P19: la notación $F[g, t]$ sustituyó a «$F(p, 2)$», que se leía como el par; el control de E$frak(P)$ decía que «baja a $v = 2$ en las unidades», lo que no siempre ocurre; y la guarda de dominio de `p19_exploracion.py` no cubría todas las vías (cerrada en la tercera ronda; `scripts/p18_nucleo.py` sigue sin guarda y así se declara).
]

*Lo que sigue siendo #dudoso o solo observado.*
- La explicación general de la optimalidad de P6 (valoración exacta $p + 3$, salvo $p = 11$) es un esbozo del verificador; los datos con $p = 7, ..., 31$ y $53, ..., 113$ están verificados.
- RC3 y RC4 dependen de dos hechos clásicos citados y no reproducidos (sumas de Gauss de caracteres primitivos y $B_(1, chi) < 0$). El valor que usa el paso 5 de RC3 tiene ya fuente publicada para $chi$ real, primitivo e impar de módulo impar $k >= 7$ (Dirichlet, en @berndt-zaharescu-2004-finite-trigonometric-sums-class-numbers[ec. (2.26)]), no en general.
- *Pendiente de verificar* (#dudoso; no son hallazgos). (i) La hipótesis C-H: el Teor. 7.3 de Berndt (1977) vale para sucesiones periódicas arbitrarias, y aplicado a $A = K(dot, r; n)$ daría una relación a $n$ fijo entre sumas de tipo Dedekind con $H_n (r)^2$ como término de borde; no sería una evaluación de $H_n$ ni una reciprocidad entre niveles. Es una cuenta a mano, sin comprobar. (ii) Dos posibles erratas internas de Berndt y Zaharescu (2004), en (5.29) y (6.3), halladas a mano; no afectan a (2.26). Las dos cosas las debe comprobar el `verificador`.
- G5, OJ3, CO y S1 solo están comprobados con $n <= 60$.
- La relación $"Tr"_"QR" - "Tr"_"NQR" = p^2 h(-p)$ con $p equiv 3 med (mod 4)$ se observó con $p <= 47$ y no se ha verificado por otra vía.

*Supuestos y dominio.* C1″ solo se enuncia en $D''$; fuera de él hay relaciones de nivel pequeño que el modelo libre no captura. Fuera de las clases $[1, t]$ (C2′, S2, S3 y SA-v), la genericidad no está demostrada: no hay resultados sobre las clases con $g > 1$ ni sobre la comparación entre clases de $g$ distintos.

*Fuentes débiles.* La búsqueda de novedad tiene una fiabilidad media como prueba de ausencia (@sec-novedad). Queda abierto revisar los 67 trabajos que citan Berndt (1977) según OpenAlex: solo se han mirado unos pocos, por título o en parte. De ese artículo, las §§3–5 se leyeron por texto extraído (OCR de calidad media) y no por imagen. El grafo de conocimiento no recoge aún P19 ni el resultado de H24 (el nodo de H24 sigue como «preregistrada»): lo debe actualizar el `curador-grafo`.

= Conclusiones <sec-conclusiones>

+ *¿De qué depende $F$?* Solo de la clase $(g, t)$; hay $sigma(m)$ clases (T1, demostrado). Confianza alta.
+ *¿Son distintas las clases?* Si $m = p >= 7$ es primo, los $p - 1$ valores fuera de los ejes lo son (C2′). En $m = p^2$ ($p >= 7$), las clases $[1, t]$ sí (SA-v). En general no: hay coincidencias forzadas por R, P3p, P5q, HR y B, todas demostradas. Confianza alta en cada teorema.
+ *¿Qué dijo H24?* C1 se cumple en 389 de 390 módulos nuevos y falla en 1183 (verificado). C1 queda refutada; ninguna clase vale 0 en el dominio. Confianza alta.
+ *¿Está explicado el fallo?* Sí: HR y la proposición $frak(q)$ lo deducen (demostrado). Confianza alta.
+ *¿Es C1″ la respuesta completa?* No se sabe. Acierta en los 440 módulos usados, pero es una retrodicción. Confianza en C1″ como conjetura: media; como teorema: ninguna, porque no hay prueba de que no existan otras coincidencias.
+ *¿Es nuevo y útil?* Sin precedente encontrado, ni siquiera en los tres artículos de Berndt más próximos, leídos completos; solo coincide un ingrediente clásico de RC3 (Dirichlet). Fiabilidad media como prueba de ausencia: sin MathSciNet y con los 67 citantes de Berndt (1977) sin revisar. Sin utilidad frente a la FFT.

La recomendación es preregistrar H25 con los estratos E y G de la @sec-h25; la decisión es del usuario.

= Reproducibilidad <sec-repro>

#reproducibilidad(
  rama: "investigacion/p19-reciprocidad-kloosterman",
  commit: "3a69aa4 (estado del que parte esta versión; la primera partía de ef7040e)",
  scripts: (
    "scripts/p18_nucleo.py",
    "scripts/p18_h23_compuestos.py (prereg/h23)",
    "scripts/p19_exploracion.py",
    "scripts/p19_h24_c1_nuevo.py (prereg/h24)",
    "scripts/p19_fallo_1183.py",
    "scripts/figuras_dft_cuadrado_vedico.py",
  ),
  datos: (
    "datos/p18_h23_resumen.csv, datos/p18_h23_coincidencias.csv",
    "datos/p19_exploracion_*.csv",
    "datos/p19_h24_c1_nuevo.csv, *_veredictos.csv, *_coincidencias.csv",
    "datos/p19_fallo_1183_{modulos,exacto,qadico}.csv",
  ),
  semillas: [H24: 24 (muestra estratificada por $g$); H23: 23. `p19_exploracion.py`, `p19_fallo_1183.py` y el script de figuras no tienen azar.],
  versiones: [Python 3.12.3, numpy 2.5.5, sympy 1.14.0, mpmath 1.3.0, PARI 2.17.2 (cypari2), python-flint 0.9.0, matplotlib 3.11.2, Typst 0.15.2 (typst-py).],
  verificacion: [`informes/2026-12-12-verificacion-h23.md`, `2026-12-12-verificacion-p6.md`, `2026-12-12-verificacion-p19.md`, `2026-12-13-verificacion-h24.md` y `2026-12-13-verificacion-hr.md`; scripts del verificador en `verificacion/`.],
  grafo: (
    "dato:p18-t1-clases",
    "dato:p18-ld-distribucion-hn",
    "dato:p18-r-reflexion",
    "dato:teorema-p6-refinamiento-c2prima",
    "hipotesis:h20-c2prima-valores-dft-distintos",
    "hipotesis:h23-conjetura-genericidad-c1-c3",
    "hipotesis:h24-c1-genericidad-dominio-nuevo",
  ),
)

#figure(
  table(
    columns: (auto, 1fr),
    align: (left, left),
    table.header([Commit], [Contenido]),
    [`f391dad`, `bda71a2`, `e1b35ab`], [H23: preregistro, resultados y verificación de §14],
    [`f807d2d`, `56058f6`, `04ec599`], [P19: exploración ($n <= 60$), cotas de S2 y demostraciones de §15],
    [`1cc3990`, `907527a`, `12a2907`], [P19: verificación en tres rondas (con `ffc233a` y `1813e1a`)],
    [`c0b5321`, `444db95`, `403aeb2`], [H24: preregistro (`prereg/h24`), resultados y verificación],
    [`5b5f546`, `ef7040e`], [§15.9: HR, $frak(q)$, B y C1″; verificación y corrección de 4459],
    [`43a95c4`, `3a69aa4`], [Lectura de Berndt (1977), Berndt y Yeap (2002) y Berndt y Zaharescu (2004); fichas en `fuentes/`],
  ),
  caption: [Commits de la línea de trabajo, en orden. Las definiciones y demostraciones están en `informes/definiciones-formales.md`, §13 a §15.],
) <tab-commits>

#bibliography("/informes/referencias.bib", title: [Referencias], style: "ieee")
