# Verificación de §15.9: HR, 𝔮, B y C1″ (2026-12-13)

Scripts del verificador, archivados sin modificar. Se ejecutaron sobre el commit 5b5f546, sin importar código del proyecto y calculando F y H solo en módulos ya usados. En 4459 y en los candidatos de H25 (5929, 14161, 6517, 9317, 20111 y 22477) solo se hizo aritmética y la fórmula N_HR.

- `nucleo.py`: F por la definición y H en PARI.
- `teoria.py`: N_HR, valor_Q y A_ℓ, implementados a partir del texto.
- `ldg.py`, `niveles.py`, `hr_exacto.py`, `qadico.py`, `corolario.py`, `mecB.py`, `huellas.py`, `recuento.py`, `aritmetica.py`, `estratoE.py`, `barrido_formula.py`, `varios.py`, `extra.py`: una comprobación cada uno.
- `mutar.py`: pruebas de mutación sobre una copia del código fuera del proyecto. De 11 mutaciones, 10 hacen fallar los tests; la que sobrevive es equivalente.

Informe: `informes/2026-12-13-verificacion-hr.md`.
