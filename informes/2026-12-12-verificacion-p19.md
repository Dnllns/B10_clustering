# Verificación de las demostraciones de P19 (2026-12-12)

- **Qué se verifica:** las demostraciones de `informes/definiciones-formales.md` §15 (commit 04ec599). La exploración de P19 en n ≤ 60 se hizo con `scripts/p19_exploracion.py` (commits f807d2d y 56058f6).
- **Verificador:** el agente `verificador`, sin escribir en el proyecto. Sus scripts están en `verificacion/2026-12-12-p19/`.
- **Límite respetado:** no se calculó ningún H_n ni J_n con n > 60, porque ese dominio está reservado para la confirmación.

## Veredicto

- **No hay ningún error matemático.** Pasan a VERIFICADOS:
  - E𝔓, el lema J (LJ), S_pq (S2), S(n′) (S3) y los corolarios 2p y 3p;
  - LK, G1–G4, RC1, RC3, RC4, M1, M2, LJ1, LD₂ y SA.
- **Dependencias citadas y no reproducidas:**
  - en RC3, las sumas de Gauss de caracteres primitivos (τ(χ)τ(χ̄) = χ(−1)n, Washington, cap. 4; sin ficha en `fuentes/`);
  - en RC4, B_{1,χ} < 0 (fórmula del número de clases).
- **Errores de redacción y de alcance** (se corrigen en §15):
  - el control de E𝔓 decía que «baja a v = 2 en las unidades»; no siempre es así (con n′ = 4 no baja en ninguna);
  - SA-v usaba v_𝔮 donde corresponde v_𝔓, con 𝔓 = (η_{p²} − 1) y v_𝔓(p) = p(p−1);
  - la guarda `_dominio` solo protegía `nh` y `nj`; `h_fft`, `h_directa`, `h_ld` y `hdir` no tenían guarda.
  Además: notación (π₀ en las exponenciales, J3/J5 frente a J_3/J_5, (F1)–(F5) frente a F(1)), una afirmación falsa sobre el cambio de representante de r (L684), y precisiones en S2 (C_p > p, así que q > p; LJ solo hace falta en el caso B).
- **Dato nuevo, pendiente de demostración:** J_p(s) − J_p(0) ≡ −(s²/480)·π_p⁴ (mod 𝔮⁵) para p ≥ 11. Coincide numéricamente en p = 11..59, para todo s, y el desarrollo formal da ese coeficiente. OJ5 (v = 4) vale para **todo** s ∈ U_p, no solo en el mínimo.

## Tabla

| resultado | etiqueta | método | motivo o discrepancia |
|---|---|---|---|
| E𝔓 | VERIFICADO | Revisión paso a paso; FLINT en F_p[x]/(Φ_{n′}³) (28/28 casos, todo r); PARI con p-integralidad (12 casos) | Con p = 3 falla mod 𝔓³: p ≥ 5 hace falta |
| Control de E𝔓 (L713) | ERRÓNEO como redacción | Las dos vías, quitando el término π² | Los datos del CSV están bien; la frase no |
| Certificados A/B y S1 | VERIFICADO (n ≤ 60) | Recálculo propio en 12 módulos | Los pares sin certificar solo aparecen con 4 ∣ n |
| LJ (p ≥ 7) | VERIFICADO | Prueba revisada; dos vías, p = 7..59 | En p = 5: J_5 = −2, 0, 1, 1, 0 (s = 0..4) |
| OJ5 (v = 4) | VERIFICADO (n ≤ 60); más fuerte que lo enunciado | Dos vías | Vale para todo s ∈ U_p con p ≥ 11; con p = 7, v = 2 |
| Congruencia −(s²/480)·π_p⁴ | DUDOSO como teorema; VERIFICADO numéricamente | Desarrollo formal (sympy, Wolfram) y comparación en p = 11..59 | Falta la prueba escrita |
| Integralidad de H_p, lema N y cotas de conjugados | VERIFICADO | Lógica, PARI y mpmath (p = 5..59) | — |
| Tabla de C_p y q mínimo | VERIFICADO | mpmath, gmpy2 (200 bits), Wolfram, sympy y gmpy2 next_prime | — |
| S2 | VERIFICADO (la prueba; no hay datos con pq ≤ 60) | Revisión de los casos A y B | «p < q» y «distintos» se deducen |
| S3 y los corolarios 2p (p = 5..29) y 3p (p = 5..19) | VERIFICADO | Lógica; huellas exactas mod ℓ y mpmath en los 14 módulos | Control: n = 20 y 28 sí tienen coincidencias |
| LK, G1–G4, RC1, M1, M2, LJ1, LD₂ y SA | VERIFICADO | Pruebas revisadas; muestras estratificadas | SA falla con p = 2, como debe |
| RC3 y RC4 | VERIFICADO, con dependencias citadas | Prueba revisada; 21 caracteres y 240 pares; h(−p) con PARI | Con p = 3, el peso es 1/3, no h(−3) |
| SA-v: datos (p = 3, 5 y 7) | VERIFICADO | Valoraciones por normas | Notación v_𝔮 → v_𝔓 |
| CO, separación y muestra de los CSV | VERIFICADO | Dos huellas exactas, PARI y mpmath | — |
| `test_p19.py` | VERIFICADO | 79 pasados; 9 mutaciones, todas detectadas | `test_ld2` y `test_fft_directa_ld` no llevan control negativo, aunque el docstring dice que todos lo llevan |
| Guarda `_dominio` | ERRÓNEO (alcance) | Inspección | Ver arriba |
| «Dominio n > 60 no usado» | DUDOSO | Solapamiento por índices | H23 ya calculó F[1, t] = m·H_m(t) en los compuestos con mcd(m, 30) = 1 de 61..200 |

## Consecuencias para el preregistro de P19

- Las predicciones O1–O6 no se contradicen entre sí. Hay dos implicaciones: O5 implica O4 cuando mcd(n, 30) = 1, y O1 cubre las unidades de 121 y 169 en O5.
- **O5 no se puede confirmar en 61 ≤ n ≤ 200:**
  - los primos de ese rango los cubre C2′;
  - los compuestos con mcd(n, 30) = 1 son exactamente C_GEN de H23, ya CONFIRMADA;
  - S2 cubre además las unidades de 77, 91, 119, 133 y 161.
- **O2 y O1** podrían ser demostrables (con la congruencia de 1/480 y con SA más un desarrollo formal). La regla 4 da preferencia a la demostración, así que se intentan antes de preregistrarlas.
- **O3, O4 y O6:**
  - hay que excluir del dominio, o marcar como controles, los casos ya implicados por teoremas (primos por LJ y C2′, 2p y 3p por S3, pq por S2) y los usados en H23;
  - hay que fijar la lectura literal (O3: cierre de los ceros de partida (4, ±1) y (5, ±1); O6: «algún 𝔓» o «todo 𝔓»).
- **Requisitos para todo el preregistro:**
  - una guarda en todas las rutas de cálculo;
  - un CSV con la hora de inicio y el hash del commit prereg;
  - dos vías de valoración con una regla de discrepancia;
  - el dominio declarado en r, s, los pares y 𝔓;
  - controles negativos: p = 3 en E𝔓, p = 7 en O2 y n′ = 4.

## Segunda ronda (commit ffc233a, 2026-12-13)

Scripts en `verificacion/2026-12-12-p19/segunda-ronda/`.

| resultado | etiqueta | método | motivo o discrepancia |
|---|---|---|---|
| LJ4: J_p(s) − J_p(0) ≡ −(s²/480)·π_p⁴ (mod 𝔮⁵), p ≥ 11 | VERIFICADO | Prueba revisada paso a paso. Desarrollo formal rehecho con PARI por dos construcciones, sin el sympy del matemático: rango de exponentes [−8, 1], −CT = 0, 0, 0, 0, 0 y −s²/480, denominadores solo con 2, 3 y 5 | Con e = 5, −CT = s²/240 (información) |
| SA′ (fórmula cerrada de H_{p²}) | VERIFICADO | Implementación propia en PARI frente a la definición; p = 3, 5 y 7, todas las unidades | — |
| SA-v (a), (b) y (c) | VERIFICADO | Dos vías sin `nfeltval` (normas y p-integralidad de z/λ^k); recuentos de pares 9/6, 150/40 y 735/126 | — |
| SA-v (d): valores de H_{p²} distintos en las unidades, p impar | VERIFICADO | Consecuencia lógica de (b) y (c) | La parte de H23-C1 que toca a las clases [1, t] con t unidad en m = 121 y 169 pasa a ser teorema |
| Lema W (constantes de Wilson) | VERIFICADO | Revisión; enteros recalculados en p = 3..59 | — |
| Correcciones de la primera ronda | VERIFICADO (14 completas y 1 parcial) | `git diff` y búsqueda de restos | L711: basta v_𝔓(p) ≥ 3 |
| §1–§14 sin cambios | VERIFICADO | diff de las líneas 1–538 | — |
| Guarda `_dominio` | VERIFICADO en las funciones Python; DUDOSO para «todas las vías» | Auditoría del código | Sin guarda: `hdir` en PARI, `kloosterman_exps` + `plegar`, y `scripts/p18_nucleo.py` |
| Tests nuevos | VERIFICADO, con una laguna | 98 pasados; mutaciones, todas detectadas salvo r → r + p | Ningún test comprobaba SA-v (b) ni (c); el control «signo cambiado» era débil |

Acciones: cerrar la guarda en `hdir`, tests de SA-v (b) y (c), y redacción opcional (L711, especialización en LJ4 y cota exacta en SA-v). Esbozo del verificador, pendiente de demostración: SA-v (e), según el cual los p² valores de H_{p²} son distintos si p ≥ 7.

## Tercera ronda (commit 1813e1a, 2026-12-13)

Scripts en `verificacion/2026-12-12-p19/tercera-ronda/`.

| resultado | etiqueta | método | motivo o discrepancia |
|---|---|---|---|
| SA-v (e): los p² valores de H_{p²} son distintos si p = 3 o p ≥ 7 | VERIFICADO | Revisión de los pasos 1–3 (LD, C2′ con t ≡ 0 mediante 2H_p(0) − 1 = −p, y 𝔮·Z[η_{p²}] = 𝔓^p). Normas en p = 7..59. Tres vías propias con n = 9, 25 y 49: PARI exacto, huellas mod ℓ y mpmath | Con p = 5 falla (5–10 y 15–20), como dice el texto. Con p = 3, H_9(6) = 0 (coherente con que C1 excluya 3 ∣ m) |
| Afirmación sobre H23 | VERIFICADO, con una precisión | Lectura de C1 en `p18_h23_compuestos.py` y T1 con g = 1 | Para cubrir toda la parte g = 1 de C1 faltaba el «ninguna clase vale 0», que se deduce de las valoraciones finitas. Ya añadido en §15 |
| Guardas nuevas (`hdir` en PARI, `kloosterman_exps` y `plegar`) | VERIFICADO | Llamadas con n = 61 y mutaciones | Queda sin guarda `scripts/p18_nucleo.py`, y así se declara |
| `pares_sa_v` detecta la mutación r → r + p | VERIFICADO | Script w3 del verificador, p = 3, 5 y 7; 3 mutaciones nuevas de (e), todas detectadas | — |
| Tests | VERIFICADO | 108 pasados y ruff limpio | — |
