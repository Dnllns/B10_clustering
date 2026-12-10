# Notebook B10_clustering.ipynb (código experimental original)

- **Autor:** usuario
- **Ubicación:** `B10_clustering.ipynb` (raíz del repositorio; último commit bb08a18 "Añadidas nuevas sucesiones")
- **Fecha de consulta:** 2026-12-10
- **Fiabilidad:** alta como fuente de las *definiciones* (es el código ejecutable). Los resultados no están verificados.

## Contenido (202 celdas: 116 de código y 86 de markdown)
1. **Formalización**
   - Operador RB: `rb_10_addition` es la raíz digital. Para n > 0 devuelve un valor en 1..9, y con n = 0 devuelve 0.
   - `rb_10_subtraction`: primera cifra menos las demás, y suma 9 mientras el resultado sea negativo.
   - Sucesiones (`an_k`) definidas por:
     - `producto` de cifras;
     - `exp_k`: concatena las cifras elevadas a k (como cadena de texto);
     - `n_primo`, `fibonacci`, `phi_n`, `n_catalan`;
     - los conjuntos de datos de π, φ y Fibonacci.
2. **Visualización**
   - `gen_matrix`: filas de ancho w con n consecutivos, aplicando RB a cada elemento.
   - `gen_matrix_list`, `build_supermatrix`, `reduce_matrix` y la coloración.
3. **Experimentación**
   - Producto de cifras con ±RB, n^k, primos, Fibonacci, π, π·e, φ.

## Observaciones
- Solo trabaja en base 10. No contiene el código de varias bases, ni el de reflexiones y rotaciones, ni la transformación de seis cifras ni el estudio de pares primo→primo del resumen del proyecto.
- `rb_10_subtraction` calcula (2·d₀ − Σd) con un ajuste módulo 9 que solo corrige los negativos. Su resultado depende de la cifra inicial y no es función de n mod 9.
