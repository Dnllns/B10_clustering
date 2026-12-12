---
name: calculo-python-rust-experto
description: Método para escribir código de cálculo numérico y simbólico correcto y rápido en Python y Rust (ndarray, nalgebra, faer, rayon, pyo3+maturin). Úsala al implementar cualquier cálculo, algoritmo numérico, optimización de rendimiento o extensión Rust para Python.
---

# Cálculo experto en Python y Rust

## 1. Formulación antes que código
Escribe primero, en el script o en el informe:
- Variables, dimensiones y unidades. Ejemplo: `A ∈ ℝ^{n×n}`, `x ∈ ℝ^n`.
- Ecuaciones, supuestos (simetría, definida positiva, dispersa…) y dominio de validez.
- Coste esperado en notación O(·) y tamaños reales del problema.
- Cómo se va a verificar el resultado (punto 4).

## 2. Elección de lenguaje
- **Python por defecto**, con numpy, scipy y sympy. Vectoriza; nada de bucles Python sobre elementos.
- **Rust** solo para lo que se haya **medido** como cuello de botella y no se pueda vectorizar: bucles con dependencias, simulaciones o recorridos de grafos grandes.
  - `ndarray` para arrays de N dimensiones, `nalgebra` para álgebra de tamaño fijo o pequeño, `faer` para álgebra densa grande, `rayon` para paralelismo de datos.
  - Integración con Python: `pyo3` + `numpy` (crate) + `maturin develop --release` dentro de `./.venv`. Crea los crates en `./rust/<nombre>`.
  - Al cruzar la frontera Python↔Rust, pasa arrays enteros (vistas sin copia) y no elemento a elemento.

## 3. Reglas numéricas
- **Nunca inviertas matrices para resolver sistemas**: `np.linalg.solve`, `scipy.linalg.cho_solve`/`lu_solve` y, en Rust, `a.lu().solve(&b)`. Usa `lstsq` para problemas sobredeterminados.
- Da el número de condición (`np.linalg.cond`). La pérdida de dígitos es aproximadamente log10(cond).
- Usa float64 por defecto. Compara con `np.allclose`/`math.isclose` y tolerancias justificadas, nunca con `==`.
- Evita la cancelación catastrófica: `np.log1p`, `np.expm1`, `np.hypot`, suma de Kahan o `math.fsum`.
- Fija las semillas aleatorias (`np.random.default_rng(seed)`).

## 4. Verificación (obligatoria, al menos una vía independiente)
1. **Solución analítica con sympy** (`sp.Matrix(...).LUsolve`, `sp.integrate`, `sp.diff`, `sp.solve`), comparada con el resultado numérico.
2. **Un caso conocido**: un valor de la literatura, la matriz identidad o un caso trivial.
3. **Una implementación alternativa**: otro algoritmo, otra librería o Python frente a Rust.
4. **Propiedades**: invariantes, simetrías, conservación o ida y vuelta.
Ejemplo de referencia: `scripts/verificar_entorno.py` y `rust/calc/src/lib.rs`.

## 5. Tests
- Python: `pytest` en `scripts/test_*.py`. `hypothesis` para propiedades, p. ej. `solve(A, A@x) ≈ x` con A bien condicionada.
- Rust: `#[cfg(test)]` con `cargo test`. En Rust, los tests de propiedades se pueden hacer con `proptest` si hacen falta.
- Ejecuta: `.venv/bin/pytest -q` y `cargo test` dentro del crate.
- Un test o una comprobación que no puede fallar no verifica nada: añade un control negativo (un dato alterado debe hacerla fallar) y, si muestreas, estratifica por la variable que agrupa los casos.

## 6. Calidad (debe quedar limpia)
- `.venv/bin/ruff check . && .venv/bin/ruff format --check .`
- `.venv/bin/pyright` (configurado en `pyproject.toml`)
- `cargo clippy -- -D warnings && cargo fmt --check`

## 7. Medir antes de optimizar
- Python: `timeit`, `cProfile`, `python -X importtime`. Rust: `cargo build --release` y `std::time::Instant`, o `criterion` para benchmarks serios.
- Registra el tiempo antes y después, en la misma máquina y con los mismos datos, y verifica que el resultado no ha cambiado.
- Optimiza en este orden: algoritmo → vectorización → caché/memoria → Rust → paralelismo.

## 8. Didáctica
El usuario quiere llegar a ser experto. Explica brevemente por qué eliges cada método, qué alternativa descartas y qué error típico se evita.
