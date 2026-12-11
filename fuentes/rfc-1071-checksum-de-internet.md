# RFC 1071: Computing the Internet Checksum

- Autores: R. Braden, D. Borman, C. Partridge (IETF). Año: 1988.
- URL: https://www.rfc-editor.org/rfc/rfc1071
- Fecha de consulta: 2026-12-11
- Estado de lectura: leída (a través de WebFetch con prompt dirigido; no es una lectura página a página).

## Resumen
El checksum de Internet es el complemento a uno de la suma en complemento a uno de palabras de 16 bits (pares de octetos). El RFC lo describe como suma con acarreo cíclico (end-around carry) y, en el apéndice heredado de IEN-45, lo interpreta como un código producto con factor de comprobación 2^16 − 1. Es decir, el valor es el resto del mensaje módulo 2^16 − 1, que es la raíz digital RB⁺ en base 2^16.

## Hechos
- La suma es conmutativa y asociativa: se puede calcular en cualquier orden o por grupos, mientras cada octeto conserve su paridad de posición (par o impar).
- Es independiente del orden de bytes (endianness): sumar en little-endian da el resultado con los bytes intercambiados.
- El resto del mensaje dividido entre 2^16 − 1 es la suma con acarreo cíclico de sus palabras de 16 bits (IEN-45, apéndice del RFC).
- Un mensaje de ceros parece tener checksum válido con esta función (nota de IEN-45).
- La suma XOR admite un número par de pérdidas o ganancias de bits en cualquier canal; el complemento a dos admite un número par de errores en el bit más significativo. El complemento a uno no tiene esa debilidad en el MSB.

## Cifras
- Módulo: 2^16 − 1 = 65535 (palabras de 16 bits).

## Opiniones o interpretaciones
- El RFC no enumera de forma explícita la reordenación de palabras como debilidad: es deducción mía a partir de la conmutatividad (marcada como inferencia, no cita).

## Fiabilidad: alto (estándar primario de la IETF; es la definición normativa de la técnica).
