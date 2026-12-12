---
name: analisis-matrices-color
description: Análisis de imágenes y matrices de color con colour-science. Úsala al cargar imágenes o matrices RGB, convertir entre sRGB/XYZ/Lab/Oklab, calcular ΔE2000, extraer paletas con k-means, estudiar matrices de transformación 3x3 o validar resultados colorimétricos.
---

# Análisis de matrices de color

Entorno: siempre `./.venv/bin/python`. Todo el cálculo va en un script de `./scripts/`; las figuras van en `./informes/figuras/`.

## 1. Carga
- Imágenes: `skimage.io.imread` → `np.float64` en [0, 1] (divide entre 255 o 65535 según el dtype). Quita el canal alfa, si lo hay, y anótalo.
- Matrices: `np.load` / `np.loadtxt` / `pandas`. Comprueba la forma `(..., 3)`, el rango y los NaN antes de seguir.
- Anota el espacio de origen (sRGB, Display P3, RGB lineal…) y el perfil ICC si existe. No supongas sRGB sin decirlo.

## 2. Linealizar SIEMPRE antes de calcular
- Los valores sRGB están codificados con gamma. Ninguna media, interpolación, matriz ni distancia se aplica sobre ellos.
- `lin = colour.models.eotf_sRGB(rgb)` (inversa: `colour.models.eotf_inverse_sRGB`).
- Media de colores, mezcla y desenfoque: siempre en RGB lineal o en XYZ.

## 3. Conversiones (colour-science)
- La matriz sRGB→XYZ por defecto de colour es la publicada en IEC 61966-2-1, con 4 decimales. Con ella el blanco da a* ≈ 7.7e-3. Para validar con precisión de máquina, usa la matriz derivada:
  ```python
  cs = colour.RGB_COLOURSPACES["sRGB"].copy()
  cs.use_derived_matrix_RGB_to_XYZ = True
  XYZ = colour.RGB_to_XYZ(lin, cs)
  ```
  Indica en el informe qué matriz se ha usado.
- `D65 = colour.CCS_ILLUMINANTS["CIE 1931 2 Degree Standard Observer"]["D65"]`
- Lab: `colour.XYZ_to_Lab(XYZ, D65)`. Oklab: `colour.XYZ_to_Oklab(XYZ)`, que espera un XYZ relativo a D65.
- Escala: colour trabaja con Y en [0, 1]. No mezcles con Y en [0, 100].

## 4. Distancias: ΔE2000
- `colour.delta_E(Lab1, Lab2, method="CIE 2000")`.
- Referencias orientativas: ΔE00 < 1 no se percibe; de 1 a 2, apenas; más de 5, se ve claramente. Cita la fuente si usas umbrales.
- La distancia euclídea en Oklab es una buena aproximación para el clustering. ΔE2000 no es una métrica (no cumple la desigualdad triangular), así que no la uses como métrica en algoritmos que la exijan.

## 5. Paletas con k-means
- Agrupa en Lab u Oklab, nunca en sRGB codificado. Usa `sklearn.cluster.KMeans(n_clusters=k, n_init=10, random_state=0)`.
- En imágenes grandes, submuestrea con una semilla fija y documenta el tamaño de la muestra.
- Elige k con el codo o la silueta, y comprueba la estabilidad con varias semillas.
- Entrega cada centro en Lab, Oklab y sRGB hex, con su proporción de píxeles y el ΔE00 mínimo entre centros.
- Al volver a sRGB, comprueba si el color queda fuera de gama (valores lineales < 0 o > 1). Avisa y recorta explícitamente.

## 6. Matrices 3x3 (transformaciones, adaptación cromática)
- Calcula `np.linalg.cond(M)`. Si es mayor que 1e3, avisa: la transformación amplifica el ruido y los errores de redondeo.
- Resuelve con `np.linalg.solve` y no con `inv(M) @ v`.
- Comprueba `M @ blanco_origen ≈ blanco_destino` y que el determinante no se acerque a 0.
- Para aproximar una matriz a partir de pares de colores, usa `np.linalg.lstsq` y da el residuo y el rango.

## 7. Validación obligatoria
- Blanco sRGB (1, 1, 1) → con la matriz derivada → Lab = (100, 0, 0) con tolerancia de 1e-9.
- Negro → Lab (0, 0, 0). Gris medio: Lab con a* = b* ≈ 0.
- Ida y vuelta: sRGB → Lab → sRGB con error < 1e-10.
- Ejemplo de referencia: `scripts/verificar_entorno.py`.

## 8. Entregables
1. Tablas: pandas → Markdown en el informe, y CSV en `./datos/` si son resultados.
2. Gráficos (`./informes/figuras/`): muestras de la paleta, histogramas por canal, dispersión a*–b*, mapa de ΔE. Pon unidades y etiquetas en los ejes y usa el estilo común `scripts/informes_estilo.py` (skill `informes-calidad`); los colores analizados son datos y se pintan tal cual.
3. Un script reproducible en `./scripts/` con semilla fija, rutas relativas y las versiones de colour y numpy impresas al inicio.
4. Pasa el resultado al agente `verificador` y anota los hallazgos en el grafo.
