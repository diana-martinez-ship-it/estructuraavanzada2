# Reporte Semana 7: Árboles Generadores Mínimos (MST)

**Curso:** Estructuras de Datos Avanzadas  
**Fecha:** Diciembre 2025  
**Tema:** Prim y Kruskal

---

## 1. Objetivos Cumplidos

- ✅ Prim con heap binario O(E log V)
- ✅ Kruskal con Union-Find O(E log E)
- ✅ DSU con path compression y union by rank
- ✅ NetworkDesigner para sensores de tráfico
- ✅ Visualizador HTML interactivo (+10% bonus)

---

## 2. Diseño de Red de Sensores

### 2.1 Estructura del Grafo

| Intersección | ID |
|--------------|-----|
| Plaza Central | 0 |
| Mercado | 1 |
| Hospital | 2 |
| Escuela | 3 |
| Parque | 4 |
| Estadio | 5 |

### 2.2 MST Resultante

| Arista | Peso (km) |
|--------|-----------|
| Mercado ↔ Escuela | 1.0 |
| Plaza ↔ Mercado | 2.0 |
| Parque ↔ Estadio | 2.0 |
| Hospital ↔ Parque | 2.5 |
| Plaza ↔ Hospital | 3.0 |
| **Total MST** | **10.5 km** |

---

## 3. Análisis de Ahorro

| Métrica | Valor |
|---------|-------|
| Red completa | 25.5 km (8 conexiones) |
| MST óptimo | 10.5 km (5 conexiones) |
| **Ahorro** | **15.0 km (58.8%)** |

---

## 4. Comparación Prim vs Kruskal

| Criterio | Prim | Kruskal |
|----------|------|---------|
| Estrategia | Crece desde un nodo | Une componentes |
| Estructura | Heap | Union-Find |
| Complejidad | O(E log V) | O(E log E) |
| Mejor para | Grafos densos | Grafos dispersos |
| **Costo obtenido** | 10.5 km | 10.5 km ✅ |

---

## 5. Union-Find Optimizado

```python
# Path compression: O(α(n)) ≈ O(1)
def find(self, i):
    if self.parent[i] != i:
        self.parent[i] = self.find(self.parent[i])
    return self.parent[i]

# Union by rank: mantiene árboles balanceados
def union(self, i, j):
    root_i, root_j = self.find(i), self.find(j)
    if root_i == root_j: return False
    if self.rank[root_i] < self.rank[root_j]:
        self.parent[root_i] = root_j
    else:
        self.parent[root_j] = root_i
```

---

## 6. Archivos Entregados

| Archivo | Descripción |
|---------|-------------|
| `mst.py` | Prim + Kruskal + DSU + NetworkDesigner |
| `test_mst.py` | 16 tests unitarios ✅ |
| `mst_visualizer.html` | Visualizador interactivo |
| `ReporteSemana7.md` | Este reporte |

---

## 7. Reflexión Crítica

**Simplificaciones del modelo:**
- Asume conexiones bidireccionales con mismo costo
- No considera capacidad ni redundancia
- Ignora costos de instalación por tipo de terreno

**Para un sistema real se necesita:**
- Redundancia (anillos, no árboles)
- Capacidad variable por segmento
- Costos diferenciados por zona

---

## 8. Atribución de IA

```
═══════════════════════════════════════════════════════════
ATRIBUCIÓN DE IA - SEMANA 7
═══════════════════════════════════════════════════════════
Herramienta: Claude/Gemini

Uso de IA:
- Estructura base de DSU y GraphMST
- Diseño del visualizador HTML

Verificación:
- 16/16 tests unitarios pasan
- Prim y Kruskal coinciden en todos los casos
═══════════════════════════════════════════════════════════
```

---

*Estructuras de Datos Avanzadas © 2025*
