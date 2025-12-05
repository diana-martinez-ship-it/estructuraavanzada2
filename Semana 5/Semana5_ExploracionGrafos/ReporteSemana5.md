# Reporte Semana 5: Algoritmos de Exploración y Búsqueda

**Curso:** Estructuras de Datos Avanzadas  
**Fecha:** Diciembre 2025  
**Tema:** BFS y DFS - Análisis del Mapa Urbano

---

## 1. Objetivos Cumplidos

- ✅ Implementación BFS (niveles, distancias, camino más corto)
- ✅ Implementación DFS (recursivo, iterativo, ciclos, componentes)
- ✅ Integración con mapa urbano Semana 3 (8 zonas)
- ✅ Visualizador HTML interactivo animado (+10% bonus)
- ✅ Tests unitarios: C# y Python (19 tests)

---

## 2. Análisis del Mapa Urbano (Semana 3)

### 2.1 Estructura del Grafo

| Propiedad | Valor |
|-----------|-------|
| Vértices | 8 zonas (A-H) |
| Aristas | 7 |
| Componentes conectadas | 2 |
| Diámetro (componente principal) | 3 aristas |

**Componentes:**
- Componente 1: {A, B, C, D, E, F} - Red urbana principal
- Componente 2: {G, H} - Zona aislada

### 2.2 Exploraciones desde Zona A

| Algoritmo | Orden de Visita |
|-----------|-----------------|
| **BFS** | A → B → C → D → E → F |
| **DFS Recursivo** | A → B → D → F → E → C |
| **DFS Iterativo** | A → B → D → F → E → C |

**Observación:** BFS explora por niveles (vecinos primero), DFS explora en profundidad (ramas completas primero).

### 2.3 Niveles BFS desde A

| Nivel | Zonas | Descripción |
|-------|-------|-------------|
| 0 | A | Origen |
| 1 | B, C | Vecinos directos |
| 2 | D, E | A 2 aristas |
| 3 | F | Punto más lejano |

---

## 3. Tabla Comparativa: Caminos Más Cortos

| Origen | Destino | Camino BFS | Aristas |
|--------|---------|------------|---------|
| A | D | A → B → D | 2 |
| A | E | A → C → E | 2 |
| A | F | A → B → D → F | 3 |
| B | F | B → D → F | 2 |
| C | D | C → A → B → D | 3 |

---

## 4. Análisis de Centralidad

**Nodo más central:** A, B, C, D, E, F (empate con suma=9)

El grafo tiene una estructura simétrica que distribuye equitativamente la centralidad.

---

## 5. Detección de Ciclos

### Grafo con Ciclo (1→2→3→1)
```
Resultado: ✓ CICLO DETECTADO
```

### DAG (1→2, 1→3, 2→4, 3→4)
```
Resultado: ✓ NO HAY CICLO
Orden topológico: 1 → 3 → 2 → 4
```

---

## 6. Aplicación: Análisis de Accesibilidad

**Escenario:** Hospital ubicado en el Centro de una red de 9 intersecciones.

| Distancia | Cobertura | Zonas |
|-----------|-----------|-------|
| ≤1 intersección | 55% | Centro, N, S, E, O |
| ≤2 intersecciones | 100% | +NE, NO, SE, SO |

**Conclusión:** BFS permite calcular eficientemente la accesibilidad desde servicios esenciales.

---

## 7. Comparación BFS vs DFS

| Criterio | BFS | DFS |
|----------|-----|-----|
| Estructura de datos | Cola (FIFO) | Pila (LIFO) |
| Garantía de camino corto | ✅ Sí | ❌ No |
| Detección de ciclos | Posible | ✅ Ideal |
| Uso de memoria | O(ancho) | O(profundidad) |
| **Mejor para mapa urbano** | ✅ Caminos | ✅ Conectividad |

---

## 8. Archivos Entregados

| Archivo | Descripción |
|---------|-------------|
| `GraphTraversal.cs` | Implementación C# completa |
| `Program.cs` | Análisis del mapa urbano |
| `graph_traversal.py` | Implementación Python |
| `test_graph_traversal.py` | 19 tests unitarios |
| `bfs_dfs_visualizer.html` | Visualizador interactivo |
| `ReporteSemana5.md` | Este reporte |

---

## 9. Reflexión: Cuándo Usar Cada Algoritmo

Para el **mapa urbano**:
- **Usar BFS** para encontrar rutas más cortas entre zonas
- **Usar DFS** para verificar conectividad y detectar componentes aisladas

**Insight clave:** BFS y DFS tienen la misma complejidad O(V+E), pero sus propiedades son complementarias.

---

## 10. Atribución de IA

```
═══════════════════════════════════════════════════════════
ATRIBUCIÓN DE IA - SEMANA 5
═══════════════════════════════════════════════════════════
Herramienta: Claude/Gemini
Fecha: Diciembre 2025

Uso de IA:
- Generación de estructura base de GraphTraversal
- Diseño del visualizador HTML
- Casos de prueba adicionales

Modificaciones manuales:
- Integración con mapa Semana 3
- Personalización de análisis de accesibilidad
- Verificación de todos los tests

Validación:
- C#: Ejecución exitosa con todos los análisis
- Python: 19/19 tests unitarios pasando
═══════════════════════════════════════════════════════════
```

---

*Estructuras de Datos Avanzadas © 2025*
