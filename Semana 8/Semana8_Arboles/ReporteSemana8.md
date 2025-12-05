# Reporte Semana 8: Estructuras de Datos Arbóreas Especializadas

**Curso:** Estructuras de Datos Avanzadas  
**Fecha:** Diciembre 2025  
**Tema:** BST, AVL y Huffman

---

## 1. Objetivos Cumplidos

- ✅ BST con inserción, búsqueda, eliminación (3 casos)
- ✅ AVL con rotaciones LL, RR, LR, RL
- ✅ Huffman con codificación y decodificación
- ✅ Sistema integrado con `milpalabras.txt`

---

## 2. Comparación BST vs AVL

| Métrica | BST | AVL |
|---------|-----|-----|
| Palabras únicas | 171 | 171 |
| **Altura del árbol** | **13** | **8** |
| Total ocurrencias | 1001 | 1001 |

**Conclusión:** AVL reduce altura 38% mejorando búsquedas.

---

## 3. Estadísticas de Compresión Huffman

| Métrica | Valor |
|---------|-------|
| Caracteres originales | 6,842 |
| Caracteres únicos | 40 |
| Bits ASCII (8 bits/char) | 54,736 |
| Bits Huffman | 29,294 |
| **Ratio de compresión** | **0.535** |
| **Ahorro** | **46.5%** |

---

## 4. Archivos Entregados

| Archivo | Descripción |
|---------|-------------|
| `bst.py` | BST completo con 3 casos de eliminación |
| `avl.py` | AVL con 4 rotaciones |
| `huffman.py` | Codificación Huffman |
| `main.py` | Sistema integrado |
| `test_arboles.py` | Tests unitarios |
| `texto_comprimido.huff` | Archivo comprimido |

---

## 5. Texto Fuente

Se utilizó `milpalabras.txt` (provisto por el usuario):
- 6,842 caracteres
- 1,001 palabras
- 171 palabras únicas

---

## 6. Atribución de IA

```
═══════════════════════════════════════════════════════════
ATRIBUCIÓN DE IA - SEMANA 8
═══════════════════════════════════════════════════════════
Herramienta: Claude/Gemini

Uso de IA:
- Estructura base de BST, AVL y Huffman
- Diseño del sistema integrado

Verificación:
- Tests unitarios pasan
- Compresión verificada manualmente
═══════════════════════════════════════════════════════════
```

---

*Estructuras de Datos Avanzadas © 2025*
