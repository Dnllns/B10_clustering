# P11: el espectro del cuadrado védico (informe de resultados)

- **Fecha:** 2026-12-11.
- **Rama:** `investigacion/p11-espectral-p16`.
- **Estado:** todo VERIFICADO, incluida H20 (`informes/2026-12-11-verificacion-h20.md`).
- **Definiciones y demostraciones:** `informes/definiciones-formales.md` §13.
- **Verificaciones:** `informes/2026-12-11-verificacion-p11-p16.md` y `informes/2026-12-11-verificacion-h17-c1-c2.md`.

## Resumen

1. El cuadrado védico (la tabla de raíces digitales de los productos, P7) se ha estudiado como una matriz sobre el toro Z_m × Z_m. Su transformada de Fourier discreta (DFT) se ha calculado **de forma exacta** en el anillo Z[ζ_m]. Su estructura queda descrita y demostrada: es real, tiene simetría multiplicativa, se descompone en bloques por caracteres de Dirichlet y su energía cae solo en dos componentes del D4 toroidal.
2. **Rango:** escribir el 0 como m (la convención de la raíz digital) suma exactamente 1 al rango. Es el teorema C1′, válido para todo m. Junto con un preprint (Shi 2026), da la fórmula rango = ⌊(m−1)/2⌋ + d(m), confirmada en 55 de 55 valores de m.
3. **Valores de la DFT:** si p ≥ 7 es primo, los p − 1 valores F(t) son todos distintos (teorema C2′). La conjetura original («p ≥ 5») **se refutó en p = 5**, donde F(1) = F(2) = 5φ. La excepción se explica por una coincidencia de valoraciones que solo ocurre en p = 5.
4. **Confirmación con datos nuevos (H20):** C2′ y un refinamiento se cumplen en los 15 primos de 53 a 113, nunca calculados antes. Lo confirma el experimento por dos vías exactas y lo verifica una tercera, independiente (PARI).
5. **Novedad:** C2′ y el soporte completo de la DFT no aparecen publicados. El resto ya se conocía o se sigue directamente de lo conocido. **Utilidad:** no se encuentra ninguna frente a los métodos de referencia.

## Pregunta

¿Qué estructura tiene el cuadrado védico como objeto matemático, más allá de sus simetrías visibles? La pregunta deriva de P7 («¿qué estructura general tienen estas representaciones?») y de la propuesta del usuario de tomar la aritmética modular y los grupos cíclicos como nodo central.

## Método

1. **Exploración**, solo con b = 10 y 12 (m = 9 y 11): DFT exacta, autovalores y energía por simetrías (`scripts/p11_exploracion_espectral.py`).
2. **Preregistro de H17** (`prereg/h17`), en bases y primos no usados:
   - C1: fórmula del rango, con m = 4..60;
   - C2: valores distintos, con p = 5..47.
3. **Demostraciones** de lo que H17 dejó abierto (`scripts/p11_demostraciones_c1_c2.py`, 593 comprobaciones exactas).
4. **Preregistro de H20** (`prereg/h20`): el teorema corregido C2′, en 15 primos nuevos (`scripts/p11_h20_c2prima.py`).
5. **Verificación independiente** de cada paso con PARI, FLINT, Wolfram y aritmética p-ádica propia.

## Resultados

| Resultado | Estado | Dónde |
|---|---|---|
| (i) F es real y F(ua, u⁻¹c) = F(a, c), para todo m | VERIFICADO (demostración) | §13 |
| (ii) F(a, c) + F(a, −c) = ∓m·c_m(a) (suma de Ramanujan), con c unidad | VERIFICADO (demostración y m = 3..25) | §13 |
| (iii) Soporte completo (F ≠ 0 en los p² puntos) para p primo ≥ 5; con p = 3 falla para V0 y para Vm | VERIFICADO, también la prueba corta por valoración | §13 |
| (iv) Espectro por bloques de caracteres de Dirichlet | VERIFICADO (demostración y m = 3..25) | §13 |
| (v) Energía solo en A1 ⊕ B_diag, **solo con el D4 toroidal** | VERIFICADO; falso con el D4 «visual» | §13 |
| H17-C1: rango(Vm) = ⌊(m−1)/2⌋ + d(m) | CONFIRMADA, 55/55, VERIFICADA | `datos/p11_h17_rango_valores.csv` |
| Teorema C1′: rango(Vm) = rango(V0) + 1 | VERIFICADO (demostración) | §13 |
| H17-C2: valores distintos para p ≥ 5 | **REFUTADA** en p = 5 (exacto) | Informe de verificación de H17 |
| Teorema C2′: 2F(t) − p ≡ −(p/6)·t·π² (mod 𝔮^{p+2}) si p ≥ 7 | VERIFICADO (demostración) | §13 |
| H20: C2′ y refinamiento en p = 53..113 | CONFIRMADA (15/15) y VERIFICADA | `datos/p11_h20_c2prima.csv` |

### Qué significa C2′, en palabras

- La DFT del cuadrado védico solo toma, fuera del origen y de los ejes, los p − 1 valores F(t) (t = a·c).
- C2′ dice que, si se miran «con lupa p-ádica», todos esos valores son distintos ya en el primer orden. La diferencia entre dos de ellos tiene exactamente la valoración p + 1, y el coeficiente principal es proporcional a t.
- La prueba combina tres herramientas clásicas:
  - la expansión en caracteres impares;
  - la congruencia de Stickelberger para las sumas de Gauss;
  - una identidad elemental, Σ x^{p+1} ≡ p/12 (mod p²), cuya prueba sencilla aportó el verificador.
- En p = 5, dos términos que en general tienen valoraciones distintas (p + 1 y 2p − 4) empatan, y eso produce la coincidencia F(1) = F(2).

### Por qué la refutación de H17-C2 no es un fallo de método

- La refutación es literal y genuina: la igualdad es exacta en Z[ζ₅].
- El dominio preregistrado («p ≥ 5») era demasiado amplio.
- El preregistro no se tocó. La versión corregida se planteó como una hipótesis nueva (H20) y se confirmó con datos no usados.

## Novedad (regla 9)

- **Conocido:**
  - el espectro por caracteres impares y su relación con el número de clases h⁻ (Carlitz–Olson, Wang, Hur–Lubberts);
  - el rango de la matriz de multiplicación V0 (Shi 2026, preprint);
  - C1′, que es una especialización del determinante de semigrupo (Steinberg 2021).
- **No encontrado publicado:**
  - C2′, el teorema de los valores distintos;
  - el soporte completo de la DFT;
  - la excepción estructural de p = 5.

  Usan la misma técnica que los resultados de distinción de sumas de Kloosterman (Fischer 1992, Wan 1995, Lin 2026), pero no son corolarios suyos, porque F(t) = Σ x·Kl(t·x) es una combinación ponderada.

## Utilidad (regla 9)

**Ninguna** frente a los métodos de referencia:
- la estructura multiplicativa de la DFT módulo p es la que ya explota el algoritmo de Rader;
- la factorización de Good–Thomas;
- las matrices de Paley para la detección comprimida.

Las fichas están en `fuentes/`.

## Reproducibilidad

- **Scripts:**
  - `scripts/p11_exploracion_espectral.py`;
  - `scripts/p11_h17_rango_valores.py` (`prereg/h17`);
  - `scripts/p11_demostraciones_c1_c2.py`;
  - `scripts/p11_h20_c2prima.py` (`prereg/h20`).
- **Datos:** `datos/p11_*.csv`.
- **Tests:** `scripts/test_p11.py`.
- **Versiones:** PARI 2.17.2, python-flint 0.9.0, sympy 1.14.0 y mpmath 1.3.0. No hay aleatoriedad, salvo el nulo de la exploración, que tiene semilla fija.

## Pendiente

- Demostrar el refinamiento P6 para p ≥ 7. El verificador da un esbozo; hasta que se demuestre, es una hipótesis confirmada en 15 primos.
- Optativo: C1′ más Shi en m = 61..120, que daría una prueba de C1 sin el preprint si se demuestra el bloque principal.
