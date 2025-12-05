# Reporte: Proyecto de Teoría de Grafos

## Diseño del Mapa

Se modeló una pequeña ciudad con 8 intersecciones (Vértices A-H) y una mezcla de calles bidireccionales y de un solo sentido.

### Representación Elegida: Lista de Adyacencia
**Justificación:**
El mapa es un **grafo disperso**.
- Vértices ($n$): 8
- Aristas ($m$): ~20 (contando direcciones)
- Densidad: Baja. La mayoría de las intersecciones solo conectan con 2 o 3 vecinas.

Una **Matriz de Adyacencia** de $8 \times 8$ tendría 64 celdas, muchas de ellas vacías (0).
La **Lista de Adyacencia** solo almacena las conexiones reales, ahorrando memoria y haciendo más rápida la iteración sobre los vecinos de un nodo específico (operación común en algoritmos de navegación).

## Análisis de Resultados

### Grafo No Dirigido (Infraestructura Física)
Representa las calles físicas. Si existe una calle entre A y B, existe en ambos sentidos físicamente (aunque el tráfico pueda estar restringido).
- **Vértices**: 8
- **Aristas**: 7 conexiones bidireccionales (14 aristas dirigidas equivalentes).

### Grafo Dirigido (Flujo de Tráfico)
Representa cómo pueden moverse los autos legalmente.
- Incluye las calles bidireccionales (como dos aristas dirigidas opuestas).
- Incluye las calles de un solo sentido (A→G, B→H, etc.).
- **Vértice A (Centro)**:
    - Salidas: 3 (hacia B, C, G).
    - Entradas: 3 (desde B, C, H).
    - Es un punto central bien conectado.

## Reflexión
El uso de dos lenguajes permitió simular un entorno real de "microservicios" o procesamiento de datos:
1.  **C# (Backend/Core)**: Construcción robusta de la estructura de datos y generación de la topología.
2.  **Python (Data Analysis)**: Procesamiento flexible de los datos exportados para generar estadísticas.

Esta separación demuestra cómo los datos (en formato intermedio como `.txt` o JSON) pueden fluir entre sistemas heterogéneos.
