# Verificación de la demostración del refinamiento P6 de C2′ (2026-12-12)

- **Qué se verifica:** la demostración de que 2F(t) − p ≡ −(p/6)·t·(π² − π³) (mod 𝔮^{p+3}) para p ≥ 7. Está en `informes/definiciones-formales.md` §13 (commit 09c547b).
- **Verificador:** el agente `verificador`, sin escribir en el proyecto. Sus scripts están en `verificacion/2026-12-12-p6/`.
- **Antecedente:** H20 confirmó numéricamente P6 en p = 53..113 (`prereg/h20`, `informes/2026-12-11-verificacion-h20.md`). Lo nuevo es la demostración.

## Veredicto

- **La demostración es correcta para p ≥ 7: P6 pasa a ser un teorema VERIFICADO.**
  - Los tres pasos se reproducen por vías independientes: PARI p-ádico con `teichmuller`, cálculo exacto en Z[ζ] con `nfeltval` y FLINT, sympy y Wolfram.
  - Se comprueban en p = 7..31 y para todo t (194 pares).
  - Esos primos no se usaron en H20, pero sí en la exploración de P6 (p ≤ 47). Aquí sirven para comprobar la prueba, no como confirmación.
- **Correcciones de redacción, sin efecto en el resultado:**
  - Dentro del ítem P6, ω era el carácter de Teichmüller, mientras que en «Objetos» de §13 es la raíz de la unidad. El choque ya existía en el ítem C2. Se ha añadido un bloque de notación.
  - El término a = 1 es G(χ)², no G(χ)·G(χ̄), y lleva el factor 1/(p−1) de c_χ. El control negativo confirma que las variantes incorrectas fallan en p = 7, 11, 13 y 17.
  - El texto no decía que el carácter trivial aporta p/2 ni que los caracteres pares no triviales tienen c_χ = 0. Se hereda de L3 y ahora consta.

## Tabla

| resultado | etiqueta | método | motivo o discrepancia |
|---|---|---|---|
| G(ω⁻¹) ≡ −π + π²/2 (mod π³) | VERIFICADO | Lógica; PARI en Z/p⁶[y]/(Φ_p(1+y)); Wolfram; forma cerrada | v = 3 exacto en p = 5..31. Además, s_j ≡ (−1)^j/j (mod p) para j ≤ p−2, es decir, G(ω⁻¹) ≡ −log(1+π) coeficiente a coeficiente. |
| G(ω⁻¹)² ≡ π² − π³ (mod π⁴) | VERIFICADO | PARI, Wolfram, sympy | v = 4 exacto, salvo en p = 11, donde v = 5 porque 11/12 ≡ 0. |
| c_{ω⁻¹} = p·u con u ≡ −1/12 (mod p) | VERIFICADO | Teichmüller de PARI, Hensel propio con gmpy2 y ruta de Bernoulli B_{1,ω} | Coincide en p = 5..31. |
| Cotas del término a = 1 mod 𝔮^{p+3} | VERIFICADO | Revisión y cálculo p-ádico | Basta con p ≥ 3 en ese paso. El texto pedía p ≥ 5, que también es suficiente. |
| a = p − 2 con v = 2p − 4 | VERIFICADO | Cálculo p-ádico | Exacto. Con p = 7 queda justo en el borde (p + 3). |
| a impares de 3 a p − 4 con v ≥ p + 5 | VERIFICADO | Cálculo p-ádico | v_p(c_a) = 1 exacto. La cota sale de Σx^{a+1} ≡ 0 (mod p). |
| No falta ningún término | VERIFICADO | L3 exacta | Carácter trivial p/2; caracteres pares con c = 0 exacto. |
| Enunciado final en p = 7..31, todo t | VERIFICADO | 4 vías (PARI p-ádico, `nfeltval`, FLINT, Wolfram si p ≤ 17) | v ≥ p + 3 en los 194 pares, con las vías coincidiendo valor a valor. |
| Convenio de signo de ζ | VERIFICADO: irrelevante | Tres convenios | La prueba es algebraica en ζ. |
| Dominio p ≥ 7 | VERIFICADO | PARI y Wolfram | En p = 5, v = 6 = p + 1 (solo falla el paso 3). En p = 3, v = 2. |
| Optimalidad (información) | Datos VERIFICADOS en p = 7..31; la explicación es un esbozo | 4 vías y comparación con la fórmula analítica | v = p + 3 exacto si p ≠ 11; en p = 11, v = p + 4. Encaja con H20 (v = p + 3 en 53..113). |
| Bordes en t | VERIFICADO | Cálculo directo | t = 0 da v = 2p − 2. Los representantes t ± p dan la misma valoración. |

## Acciones tomadas

- §13: bloque de notación (carácter de Teichmüller, G, c_χ, L3 completa) e ítem P6 reescrito como teorema VERIFICADO. Incluye la cota de Stickelberger por la vía binomial (sin cita externa), la optimalidad y los bordes p = 5 y p = 3.
- Se ha actualizado el docstring de `scripts/p11_demostraciones_c1_c2.py`. El script de preregistro `p11_h20_c2prima.py` no se toca.
- El grafo se actualiza con `curador-grafo` al cerrar la sesión: P6 pasa de hipótesis a dato, y la optimalidad queda como dato en p = 7..31 y como esbozo sin revisar.
