# Reporte Semana 6: Algoritmos de Optimización en Grafos Ponderados

**Curso:** Estructuras de Datos Avanzadas  
**Fecha:** Diciembre 2025  
**Tema:** Dijkstra y Floyd-Warshall

---

## 1. Objetivos Cumplidos

- ✅ Dijkstra con heap binario O((V+E) log V)
- ✅ Floyd-Warshall O(V³) con detección de ciclos negativos
- ✅ Reconstrucción de caminos óptimos
- ✅ Análisis de centralidad y cierre de nodos
- ✅ Visualizador HTML interactivo (+10% bonus)

---

## 2. Análisis del Mapa Urbano Ponderado

### 2.1 Estructura del Grafo

| Arista | Peso (km) |
|--------|-----------|
| A → B | 2.0 |
| A → C | 3.0 |
| B → D | 1.0 |
| C → E | 4.0 |
| D → F | 5.0 |
| E → F | 2.0 |

### 2.2 Dijkstra desde A

| Destino | Distancia | Camino Óptimo |
|---------|-----------|---------------|
| A | 0.0 km | A |
| B | 2.0 km | A → B |
| C | 3.0 km | A → C |
| D | 3.0 km | A → B → D |
| E | 7.0 km | A → C → E |
| F | 8.0 km | A → B → D → F |

---

## 3. Matriz Floyd-Warshall

```
     A     B     C     D     E     F
A   0.0   2.0   3.0   3.0   7.0   8.0
B   2.0   0.0   5.0   1.0   8.0   6.0
C   3.0   5.0   0.0   6.0   4.0   6.0
D   3.0   1.0   6.0   0.0   7.0   5.0
E   7.0   8.0   4.0   7.0   0.0   2.0
F   8.0   6.0   6.0   5.0   2.0   0.0
```

---

## 4. Tabla Comparativa: 5 Rutas Óptimas

| # | Origen | Destino | Distancia | Camino |
|---|--------|---------|-----------|--------|
| 1 | A | F | 8.0 km | A → B → D → F |
| 2 | A | E | 7.0 km | A → C → E |
| 3 | B | E | 8.0 km | B → D → F → E |
| 4 | C | F | 6.0 km | C → E → F |
| 5 | D | E | 7.0 km | D → F → E |

---

## 5. Análisis de Centralidad

| Nodo | Suma Distancias | Ranking |
|------|-----------------|---------|
| B | 22.0 km | 🥇 Más central |
| D | 22.0 km | 🥇 (empate) |
| A | 23.0 km | 3° |
| C | 24.0 km | 4° |
| F | 27.0 km | 5° |
| E | 28.0 km | 6° (más periférico) |

**Distancia promedio:** 4.87 km  
**Diámetro:** 8.0 km

---

## 6. Impacto de Cerrar Nodo B

| Métrica | Antes | Después | Cambio |
|---------|-------|---------|--------|
| Dist. promedio | 4.87 km | 6.80 km | **+39.7%** |
| Diámetro | 8.0 km | Aumenta | - |

**Conclusión:** B es crítico para la conectividad.

---

## 7. Comparación Dijkstra vs Floyd-Warshall

| Criterio | Dijkstra | Floyd-Warshall |
|----------|----------|----------------|
| Complejidad | O((V+E) log V) | O(V³) |
| Uso | Un origen | Todos los pares |
| Mejor para | Grafos dispersos, consultas únicas | Precómputo, grafos pequeños |
| Pesos negativos | ❌ No | ✅ Sí (sin ciclos) |
| **Para mapa urbano** | ✅ Rutas GPS | ✅ Análisis global |

---

## 8. Archivos Entregados

| Archivo | Descripción |
|---------|-------------|
| `weighted_graph.py` | Dijkstra + Floyd-Warshall con análisis |
| `test_weighted_graph.py` | 15 tests unitarios |
| `dijkstra_visualizer.html` | Visualizador interactivo |
| `ReporteSemana6.md` | Este reporte |

---

## 9. Atribución de IA

```
═══════════════════════════════════════════════════════════
ATRIBUCIÓN DE IA - SEMANA 6
═══════════════════════════════════════════════════════════
Herramienta: Claude/Gemini
Fecha: Diciembre 2025

Uso de IA:
- Estructura base de WeightedGraph
- Diseño del visualizador HTML
- Documentación de complejidad

Verificación:
- Demo ejecutado correctamente
- Resultados verificados manualmente
- Tests cubren casos límite
═══════════════════════════════════════════════════════════
```

---

*Estructuras de Datos Avanzadas © 2025*
