# Verificación de H17 y de las demostraciones C1′ y C2′ (P11, 2026-12-11)

**Qué se verifica:**
- el preregistro `prereg/h17` (`scripts/p11_h17_rango_valores.py`) y su experimento (`datos/p11_h17_rango_valores.csv`);
- las demostraciones del matemático (`scripts/p11_demostraciones_c1_c2.py`, 593/593 comprobaciones).

**Verificador:** agente `verificador`, sin escribir en el proyecto. Sus scripts están en `verificacion/2026-12-11-h17/`. No calculó ningún p ≥ 53 ni ningún m > 60, que quedan reservados para H20.

## Veredicto

- **H17-C1 CONFIRMADA (55/55)** y VERIFICADA por otra vía: PARI `matrank`, sympy y Wolfram.
- **H17-C2 REFUTADA en p = 5.** La refutación es **literal** (gap de 3,9e-61, por debajo del umbral 1e-40) y **genuina** (igualdad exacta en Z[ζ₅]): F(1) = F(2) = 5φ y F(3) = F(4) = 5 − 5φ, con polinomio mínimo x² − 5x − 25. El dominio «p ≥ 5» era demasiado amplio.
- **C1′ VERIFICADA:** fila(Vm) = fila(V0) ⊕ ⟨𝟙⟩ para todo m ≥ 1, de donde rango(Vm) = rango(V0) + 1.
  - Para m ≥ 2, rango(V_g) = rango(V0) + 1 si y solo si g ∉ {0, m/2}; con g = m/2, rango = ⌈m/2⌉.
  - La fórmula cerrada de C1 para todo m depende de Shi 2026, que es un preprint de fiabilidad media.
- **C2′ VERIFICADA (teorema, p ≥ 7):**
  - 2F(t) − p ≡ −(p/6)·t·π² (mod 𝔮^{p+2});
  - v_𝔮(2F(t) − p) = p + 1;
  - v_𝔮(F(t) − F(t′)) = p + 1 para t ≠ t′;
  - por tanto, los p − 1 valores son distintos.
  - Comprobado con `idealval` en todos los pares de p = 7..47 y con normas.

## Tabla

| resultado | etiqueta | método | motivo o discrepancia |
|---|---|---|---|
| La etiqueta `prereg/h17` es anterior al experimento | VERIFICADO | `git cat-file`, `merge-base --is-ancestor` | La etiqueta apunta a bdb7a04; el commit exp 4297d0f desciende de ella y solo añade el CSV. |
| Script idéntico en la etiqueta y en HEAD | VERIFICADO | blob | El mismo blob dea22c0. |
| Nodo del grafo sin cambios | VERIFICADO | JSON en 6 versiones | No cambia ninguna clave. `estado` sigue en «preregistrada»: el resultado no estaba registrado (se registra en esta sesión). |
| Dominio y variables fijadas | VERIFICADO | Script en la etiqueta | 55 valores de m y 12 primos; DPS = 60; umbral 1e-40. La exploración solo usó m = 9 y 11. |
| Coherencia | VERIFICADO (nota de redacción) | Análisis | La frase «salvo si F(t) = p/2» describe algo imposible, porque p/2 no es entero algebraico. Se anota aquí; el script del prereg no se toca. |
| C1 (55/55) y C0 | VERIFICADO | PARI, sympy, Wolfram | — |
| C2 refutada en p = 5 | VERIFICADO: literal y genuina | PARI y Wolfram, exacto | Excepción estructural (ver C2′). |
| C2 en los otros 11 primos y C3 en los 12 | VERIFICADO | Exacto en Z[ζ] | En p = 3 (fuera del dominio), F(2) = 0, así que C3 fallaría. |
| C1′ e identidad (I) | VERIFICADO | Demostración reconstruida; PARI con m ≤ 60 | El docstring enunciaba (I) sin demostrarla; se ha añadido la prueba. |
| L1, L2 y L3 (signos y caso χ par) | VERIFICADO | Exacto en Q(ζ_{p(p−1)}), 14 primos | L3 es una identidad algebraica que no depende del encaje de ζ. |
| L4 (Stickelberger) | VERIFICADO | Exacto e `idealval`; p-ádico con `teichmuller` | Con la convención G = Σχ(x)ζ^x, sin signo menos. |
| L5 | VERIFICADO | Cuatro vías y Wolfram | Hay una prueba elemental sin Kummer, que ya está en el docstring. |
| Cita «Washington, cap. 5» | DUDOSO → retirada | — | No había ficha. Se sustituye por la prueba elemental. |
| Teorema C2′ y contabilidad de valoraciones | VERIFICADO | Revisión paso a paso; `idealval` en los 12 primos | a = 1 da p+1; a = p−2 da 2p−4 ≥ p+3; los demás a dan ≥ p+5. |
| p = 5: congruencia mod 𝔮⁷ e igualdad exacta | VERIFICADO | `idealval` ≥ 7; PARI y Wolfram | «F(1) = 5φ» depende del encaje (ζ = e^{±2πi/5}); F(1) = F(2) no depende. |
| Proposición A («todo o nada») | VERIFICADO | Galois y datos | — |
| Proposición B (p ≡ 3 mod 4) | VERIFICADO el enunciado; completitud DUDOSA → completada | Argumento del verificador | La paridad de las trazas solo separa las órbitas. Se añadió el argumento completo: Galois + reflexión + independencia de caracteres con χ = ω. |
| PARI externo (p = 7, 13, 47) | VERIFICADO | `minpoly`, `idealval` | En p = 7: P₁ = x³ − 35x² + 294x − 343 y P₃ = x³ + 14x² − 49x − 343. |
| CSV de demostraciones 593/593 | VERIFICADO | Reproducción | Idéntico byte a byte. |
| Fila `C2′,5` del CSV | ERRÓNEO (menor, de etiqueta) → corregido | `idealval` | En p = 5 se comprueba otra fórmula. La etiqueta ya depende de p. |
| Calidad | VERIFICADO | ruff, pyright, pytest | — |

## Aportaciones del verificador (solo con datos ya usados)

1. **Prueba elemental de L5.** Sea y = x^p ≡ ω(x) (mod p²) y escribamos x = y + p·e. Entonces Σy² ≡ 0, de donde Σx^{p+1} ≡ ½Σx² ≡ p/12 (mod p²).
2. **Proposición B completa.**
3. **Refinamiento de C2′:** 2F(t) − p ≡ −(p/6)·t·(π² − π³) (mod 𝔮^{p+3}) para p ≥ 7. Se ha comprobado en p = 7..47 y falla en p = 5. Entra en H20 como cláusula aparte (P6).
4. **Subproducto:** con p ≡ 3 (mod 4), Tr_QR − Tr_NQR = p²·h(−p).

## Novedad y utilidad (regla 9)

- **C1′:** es una aplicación directa de marcos conocidos. La literatura (`fuentes/steinberg-2021-determinante-dedekind-frobenius-semigrupo.md`) lo reproduce para m libre de cuadrados como especialización del determinante de semigrupo, y explica la excepción g = m/2 (se anula c_triv). Novedad baja.
- **C2′:** no aparece publicado. Es un teorema de la misma familia que la distinción de las sumas de Kloosterman (Fischer 1992, Wan 1995, Lin 2026), con la misma técnica: Stickelberger y la valoración π-ádica. No es un corolario de esos resultados, porque F(t) = Σ x·Kl(tx) es una combinación ponderada. Novedad de enunciado, no de método.
- **Utilidad:** ninguna frente a un método de referencia (ver `fuentes/rader-good-thomas-fft-estructura-ij-mod-p.md` y `fuentes/compressed-sensing-devore-paley-aplicacion-p11.md`).
