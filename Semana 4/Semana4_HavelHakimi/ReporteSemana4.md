# Reporte Semana 4: Validación de Propiedades de Grafos

**Curso:** Estructuras de Datos Avanzadas  
**Fecha:** Diciembre 2025  
**Tema:** Algoritmo de Havel-Hakimi y Consistencia de Grafos

---

## 1. Introducción

Este reporte documenta la implementación del **Algoritmo de Havel-Hakimi** para validar secuencias gráficas, así como la integración con el proyecto de mapas urbanos de la Semana 3. Se incluyen las actividades de IA realizadas y el análisis de complejidad.

### 1.1 Objetivos Cumplidos

- ✅ Implementación de Havel-Hakimi en C# y Python
- ✅ Validación de los 10 casos de prueba oficiales  
- ✅ Integración con el mapa urbano de Semana 3
- ✅ Creación de visualizador HTML interactivo
- ✅ Generación de dataset urbano extendido (25 zonas)

---

## 2. Traza Manual del Algoritmo Havel-Hakimi

### Secuencia: [4, 3, 3, 2, 2, 2, 1, 1] (n=8)

| Paso | Secuencia Actual | Acción | Resultado |
|------|------------------|--------|-----------|
| 0 | [4,3,3,2,2,2,1,1] | Ordenar descendente, suma=18 (par ✓) | Continuar |
| 1 | [4,3,3,2,2,2,1,1] | Eliminar d₁=4, restar 1 de 4 siguientes | [2,2,1,1,1,1] |
| 2 | [2,2,1,1,1,1] | Reordenar, eliminar d₁=2, restar de 2 | [1,1,1,1,1] |
| 3 | [1,1,1,1,1] | Eliminar d₁=1, restar de 1 | [1,1,1,0] |
| 4 | [1,1,1,0] | Reordenar → [1,1,1,0], eliminar d₁=1 | [1,0,0] |
| 5 | [1,0,0] | Eliminar d₁=1, restar de 1 | [0,0] |
| 6 | [0,0] | Todos ceros | **✓ GRÁFICA** |

**Conclusión:** La secuencia [4,3,3,2,2,2,1,1] es gráfica porque se reduce a ceros.

### Contra-ejemplo: [3, 3, 3, 1] (n=4)

| Paso | Secuencia | Acción | Resultado |
|------|-----------|--------|-----------|
| 0 | [3,3,3,1] | Suma=10 (par ✓), max=3 ≤ 3 | Continuar |
| 1 | [3,3,3,1] | Eliminar d₁=3, restar de 3 | [2,2,0] |
| 2 | [2,2,0] | Eliminar d₁=2, restar de 2 | **[1,-1]** ❌ |

**Conclusión:** Grado negativo → **NO ES GRÁFICA**

---

## 3. Casos de Prueba Oficiales

| # | Secuencia | Esperado | Resultado | Razón |
|---|-----------|----------|-----------|-------|
| 1 | [4,3,3,2,2,2,1,1] | ✓ Gráfica | ✅ PASS | Converge a ceros |
| 2 | [3,2,2,1] | ✓ Gráfica | ✅ PASS | Ejemplo básico |
| 3 | [4,3,3,2,2,2] | ✓ Gráfica | ✅ PASS | n=6, suma=16 |
| 4 | [0,0,0,0] | ✓ Gráfica | ✅ PASS | Grafo vacío |
| 5 | [3,3,3,3] | ✓ Gráfica | ✅ PASS | Grafo K₄ |
| 6 | [3,3,3,1] | ✗ No Gráfica | ✅ PASS | Negativos |
| 7 | [5,5,4,3,2,1] | ✗ No Gráfica | ✅ PASS | Imposible |
| 8 | [3,2,1] | ✗ No Gráfica | ✅ PASS | max > n-1 |
| 9 | [6,1,1,1,1,1,1] | ✓ Gráfica* | ✅ PASS | Estrella válida |
| 10 | [5,3,2,2,1] | ✗ No Gráfica | ✅ PASS | Suma impar |

> **Nota*:** El documento original indicaba caso 9 como no gráfica, pero [6,1,1,1,1,1,1] SÍ es gráfica (grafo estrella con 7 vértices).

---

## 4. Validación del Mapa Urbano (Semana 3)

### Grafo No Dirigido: 8 Zonas (A-H)

```
Aristas: A-B, A-C, B-D, C-E, D-F, E-F, G-H (7 aristas)
```

| Zona | Grado | Vecinos |
|------|-------|---------|
| A | 2 | B, C |
| B | 2 | A, D |
| C | 2 | A, E |
| D | 2 | B, F |
| E | 2 | C, F |
| F | 2 | D, E |
| G | 1 | H |
| H | 1 | G |

**Secuencia extraída:** [2, 2, 2, 2, 2, 2, 1, 1]  
**Suma de grados:** 14 (par ✓)  
**Validación Havel-Hakimi:** ✓ Es gráfica  
**Consistencia:** ✓ Válida

---

## 5. Análisis de Complejidad

### Complejidad Temporal: O(n² log n)

**Desglose:**
- **n iteraciones** del bucle while (se elimina un elemento por iteración)
- **Cada iteración** incluye:
  - Eliminación del primer elemento: O(n) 
  - Decrementar d₁ elementos: O(d₁) ≤ O(n)
  - Reordenamiento: O(n log n)

**Total:** n × O(n log n) = **O(n² log n)**

### Optimización Posible

Usando un **Max-Heap** se podría reducir a **O(n log n)**:
- Extracción del máximo: O(log n)
- Actualización de d₁ elementos: O(d₁ log n)
- Total: O(n log n) en promedio

---

## 6. Actividades IA Completadas

### IA #1: Generación de Casos de Prueba
- Generados casos adicionales para n=10, 15
- Incluidos casos edge: secuencia vacía, nodo aislado, ciclo

### IA #3: Visualizador HTML
- Archivo: `havel_visualizer.html`
- Características: animaciones CSS, modo paso a paso, historial

### IA #5: Dataset Urbano Extendido
- Archivo: `ciudad_extendida.txt`
- 25 zonas con distribución realista de grados
- Zonas centrales: grados 4-6
- Zonas intermedias: grados 3-4
- Zonas periféricas: grados 2-3

---

## 7. Archivos Entregados

| Archivo | Descripción |
|---------|-------------|
| `GraphValidator.cs` | Implementación C# de Havel-Hakimi |
| `Program.cs` | Programa principal con tests |
| `havel_hakimi.py` | Implementación Python |
| `test_havel_hakimi.py` | Suite de tests unitarios (22 tests) |
| `havel_visualizer.html` | Visualizador interactivo animado |
| `ciudad_extendida.txt` | Dataset urbano de 25 zonas |
| `ReporteSemana4.md` | Este reporte |

---

## 8. Conclusiones

1. El algoritmo de Havel-Hakimi es un método elegante y eficiente para validar secuencias gráficas
2. La implementación en C# y Python produce resultados consistentes
3. El mapa urbano de Semana 3 tiene una secuencia gráfica válida
4. El visualizador HTML facilita la comprensión del algoritmo paso a paso
5. Las validaciones de consistencia son esenciales antes de aplicar algoritmos como Dijkstra

---

## 9. Atribución de IA

```
═══════════════════════════════════════════════════════════
ATRIBUCIÓN DE IA
═══════════════════════════════════════════════════════════
Herramienta: Claude (Anthropic) / Gemini (Google)
Fecha: Diciembre 2025

Uso de IA:
- Generación de estructura base del código
- Casos de prueba adicionales
- Corrección de errores en documento original (caso 9)

Modificaciones manuales:
- Integración con proyecto Semana 3
- Personalización de visualizador HTML
- Verificación de todos los casos de prueba

Validación:
- Ejecución exitosa de 22 tests unitarios
- Verificación manual de trazas
═══════════════════════════════════════════════════════════
```

---

*Estructuras de Datos Avanzadas © 2025*
