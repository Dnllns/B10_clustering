# Rosas Soto y Castellano (2024): espiral de multiplicación de Tesla y secuencias de raíz digital

- **Referencia:** T. Rosas Soto (Univ. del Zulia) y Z. I. Castellano (UNEFA), «Espiral de multiplicación de Tesla, secuencia de raíz digital Tesla-Zollner, y su relación con los números primos y compuestos». *Revista Bases de la Ciencia* 9(2), 14–24 (mayo–agosto de 2024), Universidad Técnica de Manabí (Ecuador).
- **DOI:** 10.33936/revbasdelaciencia.v9i2.6693. URL: https://revistas.utm.edu.ec/index.php/Basedelaciencia
- **Aportada por el usuario** el 2026-12-12. Archivo local: `fuentes/ESPIRAL_DE_MULTIPLICACION_DE_TESLA_SECUENCIA_DE_RA.pdf`, que queda fuera de git.
- **Fecha de consulta:** 2026-12-12. Leída completa (11 páginas, texto extraído con `pdftotext`).
- **Comprobación:** `scripts/fuente_espiral_tesla_comprobacion.py` → `datos/fuente_espiral_tesla_comprobacion.csv`. Pendiente del verificador.

## Resumen
El artículo demuestra que la raíz digital es Rd(n) = n mod 9, con 9 si 9 | n, y saca de ahí propiedades elementales:
- periodo 9;
- raíces digitales de los primos;
- compatibilidad con la suma y el producto;
- raíces digitales de cuadrados y cubos.
Reordena la «espiral de multiplicación de Tesla» (12 posiciones) en una espiral de 6 posiciones (n = 6k + r). Llama «Franja Real de Números Primos» (FRNP) a las progresiones 6k ± 1 y renombra las secuencias de raíz digital de periodo 3 como «secuencias Tesla-Zollner» (741 − 528 − 396). Como aplicación, descarta las soluciones de x³ + y³ + z³ = 114 con una coordenada nula.

## Afirmaciones comprobadas (n ≤ 10⁶ salvo indicación)
| # | Afirmación del artículo | Resultado | Relación con el proyecto |
|---|---|---|---|
| A1 | Teorema 3.1: Rd(n) = 9 si 9 \| n; si no, n mod 9 | CIERTO | Es R1 (VERIFICADO), para cualquier base. Es clásico: prueba del nueve (ficha `prueba-del-nueve-casting-out-nines-y-beejank.md`) y Wikipedia «Digital root» (ficha `raiz-digital-congruencia-y-divisibilidad-b-1-b-mas-1.md`) |
| A2 | Corolario 3.1: Rd(n + 9) = Rd(n) | CIERTO | R1 |
| A3 | Teorema 3.2: si p ≥ 5 es primo, Rd(p) ∈ {1, 2, 4, 5, 7, 8} | CIERTO. Frecuencias entre 0,1665 y 0,1668 hasta 10⁷ | La uniformidad (1/6) es el teorema de Dirichlet y de la Vallée Poussin, no un resultado «probabilístico» como dice el artículo citando a Hernández 2009 |
| A4 | Lema 3.2 (ii) y (iii) con n, m ∈ N | CIERTO | Homomorfismo Z → Z/9 (R3) |
| A4b | El mismo lema aplicado a Z con Rd(−n) = −Rd(n), como en el §4 | FALSO como igualdad (98 208 fallos en \|n\|, \|m\| ≤ 300; por ejemplo n = −300, m = 3); cierto mod 9 | El razonamiento del §4 vale solo como congruencia |
| A5 | Ciclos de Rd en 6k + r: (6,3,9), (1,7,4), (2,8,5), (3,9,6), (4,1,7), (5,2,8) | CIERTO como ciclos. La tabla del caso r = 0 está desplazada: el artículo da (6, 3, 9) para p = 0, 1, 2 y lo correcto es (9, 6, 3). La línea 528 escribe (2 − 5 − 8) donde debe ir (2 − 8 − 5) | El periodo 3 sale de que 6 tiene orden aditivo 3 en Z/9 |
| A6 | FRNP = {6k ± 1} contiene a los primos ≥ 5 | CIERTO: es la **rueda mod 6** (rueda mod 18 = rueda mod 6) | Fracción de candidatos: 0,333 frente a 0,267 (rueda 30) y 0,229 (rueda 210). **No mejora la referencia.** Es otro caso de H7, H7b y H22: las cifras solo aportan congruencias módulo b − 1, b y b + 1 |
| A7 | Corolario 3.2: Rd(n) = Rd(n − 1) + 1 | **FALSO**. Falla exactamente si n ≡ 1 (mod 9) y n ≥ 10 (111 111 casos hasta 10⁶). Primer contraejemplo: n = 10. La demostración aplica «Rd(n) = r» también con r = 0, lo que contradice su propio Teorema 3.1 | La forma correcta es Rd(n) = Rd(Rd(n − 1) + 1) |
| A8 | Corolario 3.3: Rd(nᵏ) = Rd(Rd(n)ᵏ) | CIERTO | R3 |
| A9 | Lemas 3.3 y 3.4: Rd(n²) ∈ {1, 4, 7, 9} y Rd(n³) ∈ {1, 8, 9}, con su asignación por clases | CIERTO | Es H16 (VERIFICADO), generalizado a todo k y toda base |
| A10 | §4: x³ + y³ + z³ = 114 no tiene soluciones con una coordenada nula | CIERTO, pero no decide el caso: tres cubos sí pueden ser ≡ 6 (mod 9), por ejemplo (−1) + (−1) + (−1). La prueba mod 9 solo excluye n ≡ ±4 | — |
| A11 | Espiral de 12: las posiciones 3, 6, 9 y 12 tienen Rd ∈ {3, 6, 9} | CIERTO | Generalización propia, comprobada en b = 3..16 y P = 2..30: en una espiral de anchura P, la columna i recorre el coset i + mcd(P, b − 1)·Z_{b−1} con periodo (b − 1)/mcd(P, b − 1). El «3-6-9» aparece porque mcd(12, 9) = 3 |

## Afirmaciones sin respaldo en el texto
- El resumen dice que «se puede considerar un patrón secuencial para determinar los factores de un número compuesto». En el artículo no hay ningún método de factorización.
- Dice que no existen fórmulas de la raíz digital con demostración formal. Es falso: es la prueba del nueve, descrita desde la Mahâsiddhânta (hacia 950) y en el *Liber Abaci*, y es un ejercicio estándar de congruencias.
- Aplicaciones (§1):
  - Las tarjetas de crédito usan el algoritmo de Luhn (mod 10 con duplicación), no la raíz digital. H15 ya comprobó que la raíz digital es un dígito de control peor que Luhn.
  - Las afirmaciones sobre triángulos, intervalos musicales, bolsa y numerología no tienen respaldo, y la de los triángulos está mal impresa.
- Procedencia de Tesla:
  - los documentos de la tienda de antigüedades de Phoenix vienen de un blog (Machaca 2019, azulweb.net) y no se pueden comprobar;
  - la cita «3, 6, 9» no tiene fuente según Wikiquote (ficha `aporte-usuario-sueno-369-chladni-2026-12-10.md`);
  - el artículo dice que el mapa se publicó en 1912 sin dar fuente.

## Novedad y utilidad (regla 9)
- **Novedad:** ninguna, ni frente a la literatura (raíz digital y rueda mod 6, ambas clásicas) ni frente al proyecto, que ya tiene VERIFICADOS R1, R3, H16, H13, H7, H7b y H22. La generalización A11 es propia, pero trivial: es aritmética modular de cosets.
- **Utilidad:** nula frente a la referencia. La FRNP es la rueda mod 6, más débil que las ruedas mod 30 y mod 210.

## Fiabilidad
- **Media-baja.** Es una revista universitaria regional con revisión por pares (recibido el 12-05-2024, aceptado el 15-08-2024).
- La parte técnica es correcta en lo básico, pero tiene:
  - un corolario falso (A7);
  - una tabla desplazada (A5);
  - el uso del lema 3.2 en Z como igualdad (A4b);
  - una prueba con un paso incorrecto: «d_{n,k−1} = 9 + i» no vale en general, y la Tabla 1 omite i = 3.
- La parte histórica y de aplicaciones no es fiable.
- Para el proyecto sirve como **origen de hipótesis** (la espiral de anchura P como otra forma de matriz) y como **contraste**, no como evidencia.

## Citas textuales
- «se puede considerar un patrón secuencial para determinar los factores que conforman un número compuesto» (Resumen).
- «Rd(n) = Rd(n − 1) + 1» (Corolario 3.2, p. 21).
