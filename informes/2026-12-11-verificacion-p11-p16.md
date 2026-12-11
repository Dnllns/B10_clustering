# Verificación de la exploración de P11 (espectro del cuadrado védico) y de P16 (filtro de potencias)

- **Fecha:** 2026-12-11.
- **Agente:** `verificador`.
- **Commits:** exploración de P11 96f9e1d (solo b = 10 y 12) y P16 6b74039.
- **Scripts:** `verificacion/2026-12-11-p11-p16/`.
- **Vías independientes:** PARI, FLINT, Wolfram, mpmath a 50 dígitos y proyectores isotípicos.

## Objetos
Sobre Z_m, con índices 0..m−1:
- V0[i][j] = i·j mod m (la matriz de Shi);
- Vm[i][j] = g(i·j mod m), con g(0) = m: el cuadrado védico de raíces digitales.

## P11: resultados

| Resultado | Etiqueta |
|---|---|
| Solo usa b = 10 y 12 | VERIFICADO |
| Los cuatro polinomios característicos (V0 y Vm, m = 9 y 11) y los rangos 6 y 7 | VERIFICADO (PARI, FLINT y Wolfram) |
| m = 11: soporte 121/121; F(1) = 31,6687890308…; polinomio mínimo de grado 5; F(t) + F(−t) = 11 | VERIFICADO |
| m = 11: F depende solo de a·c **fuera del origen** | VERIFICADO con matiz |
| m = 9: soporte 67/81; F no depende solo de a·c | VERIFICADO |
| (i) F es real y F(ua, u⁻¹c) = F(a,c), para todo m | VERIFICADO (demostración) |
| (ii) F(a,c) + F(a,−c) = ∓m·c_m(a), con c unidad; más general que lo enunciado | VERIFICADO (demostración y m = 3..25) |
| (iii) Soporte completo para p primo ≥ 5 | VERIFICADO; hay que redactar los casos (0,0) y (a,0) y el paso de Parseval para Vm. Con p = 3 hay ceros, así que el dominio p ≥ 5 es necesario |
| (iv) Espectro por bloques de caracteres de Dirichlet: pares ±σ y bloques nulos para los caracteres pares no principales | VERIFICADO (demostración y m = 3..25) |
| (v) Energía D4 solo en A1 ⊕ B_diag, con fórmula cerrada de Pillai | VERIFICADO **solo para el D4 toroidal** (centro 0); es falso con el D4 «visual» |
| C2 «equivale» a que el polinomio mínimo tenga grado (p−1)/2 | **ERRÓNEO** en general. Solo es cierto con p ≡ 3 (mod 4). Con p ≡ 1 (mod 4) hace falta además P_QR ≠ P_NQR, y las dos clases tienen la misma traza. Esto explica la refutación de C2 en p = 5 (H17) |
| C1 | No contradice nada. Si se acepta Shi, C1 ⇔ det(Vm sobre el bloque del carácter principal) ≠ 0. Con m primo ya está demostrada |
| Carlitz–Olson 1955 | DUDOSO: la cita es de segunda mano. Con p = 11 no discrimina frente a la conjetura de Malo |
| Título de la figura («Vm constante en a·c») | ERRÓNEO (menor), porque es falso con m = 9. **Corregido**: «con m = 11 (primo)… fuera del origen» |
| Reproducibilidad | VERIFICADO: los CSV y el PNG son idénticos byte a byte al reejecutar |

## P16: resultados

| Resultado | Etiqueta |
|---|---|
| Raíces digitales posibles de cuadrados y cubos, bases 3..36 (base 10: {1,4,7,9} y {1,8,9}) | VERIFICADO (68/68 filas) |
| Fracciones rechazadas: mod 9 = 5/9; mod 256 = 212/256; mod 2²⁴−1 = 0,978190 (365 904 cuadrados); combinado = 0,996251 | VERIFICADO (exacto; TCR y fuerza bruta) |
| Cifras de GMP: 99,25 % (32 bits) y 99,62 % (64 bits) | VERIFICADO: el script corregido las reproduce, 0,9925 y 0,9962 |
| «mod 2²⁴−1, 97,8 % (lo que usa GMP)» (mensaje de 6b74039) | **ERRÓNEO (menor)**. En 32 bits GMP no usa el factor 241, sino solo 9·5·7·13·17, que rechazan por sí solos el 95,66 %. **Corregido** en el script y en `datos/p16_filtro_potencias_fracciones.csv` |

## Correcciones aplicadas
- Título de la figura `informes/figuras/p11_huella_dft.png`.
- P16 guarda las fracciones en CSV e incluye los filtros reales de GMP.
- Tests nuevos `scripts/test_p11.py` (polinomios característicos y rangos) y `scripts/test_p16.py` (raíces digitales posibles y fracciones exactas).

## Novedad y utilidad (regla 9)
- **P11.** El espectro por caracteres impares y su relación con h⁻ ya están publicados (Carlitz–Olson, Wang, Hur–Lubberts), y el rango de V0 es de Shi 2026. No se ha encontrado publicado:
  - el rango y el espectro con 0 escrito como m (C1);
  - el soporte completo de la DFT;
  - la distinción de los valores F(t) (C2).

  Utilidad: no se encuentra ninguna.
- **P16.** Tiene utilidad real, pero conocida. La raíz digital en una base potencia de 2 (mod 2²⁴−1 o 2⁴⁸−1) es el segundo filtro de `mpz_perfect_square_p` de GMP.
