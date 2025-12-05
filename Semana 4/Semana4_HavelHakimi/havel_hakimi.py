"""
Semana 4 - Validación de Propiedades de Grafos
Algoritmo de Havel-Hakimi en Python

Este módulo implementa funciones para validar secuencias gráficas y consistencia de grafos.
Complejidad: O(n² log n) debido a reordenamientos en cada iteración.

Autor: Generado para curso de Estructuras de Datos Avanzadas
Fecha: 2025
"""

from typing import List, Dict, Tuple, Optional


def is_graphical_sequence(degrees: List[int]) -> bool:
    """
    Valida si una secuencia de grados es gráfica usando el Algoritmo de Havel-Hakimi.
    
    Una secuencia gráfica puede representar los grados de un grafo simple no dirigido.
    
    Args:
        degrees: Lista de grados (enteros no negativos)
    
    Returns:
        True si la secuencia es gráfica, False en caso contrario
    
    Complejidad: O(n² log n)
    
    Ejemplo:
        >>> is_graphical_sequence([4, 3, 3, 2, 2, 2, 1, 1])
        True
        >>> is_graphical_sequence([3, 3, 3, 1])
        False
    """
    # Caso base: secuencia vacía es gráfica
    if not degrees:
        return True
    
    # Crear copia para no modificar la lista original
    seq = sorted(degrees, reverse=True)
    
    # Verificar que no hay valores negativos
    if any(d < 0 for d in seq):
        return False
    
    # Verificar suma par (condición necesaria)
    total_sum = sum(seq)
    if total_sum % 2 != 0:
        return False
    
    # Verificar que el máximo grado no exceda n-1
    if seq[0] >= len(seq):
        return False
    
    # Algoritmo de Havel-Hakimi
    while seq:
        # Eliminar el primer elemento (mayor grado)
        d1 = seq.pop(0)
        
        # Si el mayor grado es 0, todos son cero → gráfica
        if d1 == 0:
            return True
        
        # Verificar suficientes vértices
        if d1 > len(seq):
            return False
        
        # Restar 1 de los siguientes d1 elementos
        for i in range(d1):
            seq[i] -= 1
            if seq[i] < 0:
                return False
        
        # CRÍTICO: Reordenar después de modificar
        seq.sort(reverse=True)
    
    return True


def is_graphical_sequence_with_trace(degrees: List[int]) -> bool:
    """
    Valida secuencia gráfica mostrando la traza paso a paso.
    Útil para propósitos educativos y depuración.
    
    Args:
        degrees: Lista de grados
    
    Returns:
        True si es gráfica, False en caso contrario
    """
    print(f"\n{'='*50}")
    print(f"🔍 Traza de Havel-Hakimi para: {degrees}")
    print(f"{'='*50}")
    
    if not degrees:
        print("✓ Secuencia vacía → Gráfica (grafo vacío)")
        return True
    
    seq = sorted(degrees, reverse=True)
    
    total_sum = sum(seq)
    print(f"📊 Suma de grados: {total_sum} ({'par ✓' if total_sum % 2 == 0 else 'impar ✗'})")
    print(f"📊 Máximo grado: {seq[0]}, n-1 = {len(seq) - 1}")
    
    if total_sum % 2 != 0:
        print("✗ Suma impar → No es gráfica")
        return False
    
    if seq[0] >= len(seq):
        print(f"✗ Máximo grado ({seq[0]}) >= n ({len(seq)}) → No es gráfica")
        return False
    
    paso = 1
    while seq:
        print(f"\n--- Paso {paso} ---")
        print(f"Secuencia actual: {seq}")
        
        d1 = seq.pop(0)
        
        if d1 == 0:
            print("✓ Todos los grados son cero → ¡Es Gráfica!")
            return True
        
        if d1 > len(seq):
            print(f"✗ d1={d1} > elementos restantes ({len(seq)}) → No es gráfica")
            return False
        
        print(f"Eliminar d1={d1}, restar 1 de los siguientes {d1} elementos")
        
        for i in range(d1):
            seq[i] -= 1
            if seq[i] < 0:
                print(f"✗ Grado negativo detectado → No es gráfica")
                return False
        
        seq.sort(reverse=True)
        print(f"Después de restar y reordenar: {seq}")
        paso += 1
    
    print("\n✓ Secuencia reducida completamente → ¡Es Gráfica!")
    return True


def validate_consistency(graph: Dict[str, List[Tuple[str, float]]]) -> bool:
    """
    Verifica la consistencia de un grafo: suma de grados debe ser par.
    
    Para grafos no dirigidos, cada arista contribuye 2 al total de grados.
    
    Args:
        graph: Diccionario de listas de adyacencia
    
    Returns:
        True si el grafo es consistente
    """
    if not graph:
        return True
    
    total_degree = sum(len(neighbors) for neighbors in graph.values())
    return total_degree % 2 == 0


def extract_degree_sequence(graph: Dict[str, List[Tuple[str, float]]]) -> List[int]:
    """
    Extrae la secuencia de grados de un grafo (ordenada descendentemente).
    
    Args:
        graph: Diccionario de listas de adyacencia
    
    Returns:
        Lista de grados ordenados de mayor a menor
    """
    if not graph:
        return []
    
    degrees = sorted(
        [len(neighbors) for neighbors in graph.values()],
        reverse=True
    )
    return degrees


def load_graph_from_file(file_path: str, is_directed: bool = True) -> Dict[str, List[Tuple[str, float]]]:
    """
    Carga un grafo desde archivo de texto.
    
    Args:
        file_path: Ruta al archivo
        is_directed: Si es True, trata las aristas como dirigidas
    
    Returns:
        Diccionario de listas de adyacencia
    """
    from collections import defaultdict
    import os
    
    graph = defaultdict(list)
    
    if not os.path.exists(file_path):
        print(f"❌ Error: Archivo '{file_path}' no existe")
        return dict(graph)
    
    with open(file_path, 'r', encoding='utf-8') as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            
            parts = line.split()
            if len(parts) < 2:
                continue
            
            from_v, to_v = parts[0], parts[1]
            weight = float(parts[2]) if len(parts) > 2 else 1.0
            
            graph[from_v].append((to_v, weight))
            
            if not is_directed:
                graph[to_v].append((from_v, weight))
    
    return dict(graph)


# ═══════════════════════════════════════════════════════════
# Script de prueba ejecutable
# ═══════════════════════════════════════════════════════════

if __name__ == "__main__":
    print("🐍 ══════════════════════════════════════════════════════════")
    print("   SEMANA 4 - VALIDACIÓN DE PROPIEDADES DE GRAFOS (Python)")
    print("   Algoritmo de Havel-Hakimi")
    print("══════════════════════════════════════════════════════════ 🐍\n")
    
    # 1. Casos de prueba oficiales
    print("🧪 CASOS DE PRUEBA OFICIALES (10 casos)")
    print("═" * 55 + "\n")
    
    test_cases = [
        # Casos válidos
        ([4, 3, 3, 2, 2, 2, 1, 1], True, "Suma=18, converge"),
        ([3, 2, 2, 1], True, "Ejemplo básico"),
        ([4, 3, 3, 2, 2, 2], True, "n=6, suma=16"),
        ([0, 0, 0, 0], True, "Grafo vacío"),
        ([3, 3, 3, 3], True, "K₄ completo"),
        
        # Casos inválidos
        ([3, 3, 3, 1], False, "Negativos"),
        ([5, 5, 4, 3, 2, 1], False, "Imposible"),
        ([3, 2, 1], False, "max > n-1"),
        ([6, 1, 1, 1, 1, 1, 1], False, "Imposible"),
        ([5, 3, 2, 2, 1], False, "Suma impar"),
    ]
    
    passed = 0
    print(f"{'#':<3} {'Secuencia':<25} {'Esperado':<12} {'Resultado':<12} {'Estado'}")
    print("─" * 65)
    
    for i, (seq, expected, reason) in enumerate(test_cases, 1):
        result = is_graphical_sequence(seq)
        success = result == expected
        
        seq_str = str(seq)[:24]
        exp_str = "✓ Gráfica" if expected else "✗ No Gráfica"
        res_str = "✓ Gráfica" if result else "✗ No Gráfica"
        status = "✅ PASS" if success else "❌ FAIL"
        
        print(f"{i:<3} {seq_str:<25} {exp_str:<12} {res_str:<12} {status}")
        
        if success:
            passed += 1
    
    print("─" * 65)
    print(f"\n📊 Resultado: {passed}/{len(test_cases)} pruebas pasadas " + 
          ("✅" if passed == len(test_cases) else "❌"))
    
    # 2. Traza detallada
    print("\n\n📚 TRAZAS DETALLADAS")
    print("═" * 55)
    
    is_graphical_sequence_with_trace([4, 3, 3, 2, 2, 2, 1, 1])
    is_graphical_sequence_with_trace([3, 3, 3, 1])
    
    # 3. Validar mapa urbano de Semana 3
    print("\n\n🗺️  VALIDACIÓN DEL MAPA URBANO (SEMANA 3)")
    print("═" * 55 + "\n")
    
    # Representación del grafo no dirigido de Semana 3
    urban_graph = {
        "A": [("B", 2.0), ("C", 3.0)],
        "B": [("A", 2.0), ("D", 1.0)],
        "C": [("A", 3.0), ("E", 4.0)],
        "D": [("B", 1.0), ("F", 5.0)],
        "E": [("C", 4.0), ("F", 2.0)],
        "F": [("D", 5.0), ("E", 2.0)],
        "G": [("H", 6.0)],
        "H": [("G", 6.0)]
    }
    
    print("📍 Mapa Urbano: 8 zonas (A-H)")
    
    degree_seq = extract_degree_sequence(urban_graph)
    print(f"📊 Secuencia de grados: {degree_seq}")
    print(f"   Suma: {sum(degree_seq)}, Aristas: {sum(degree_seq)//2}")
    
    is_consistent = validate_consistency(urban_graph)
    print(f"🔍 Consistencia: {'✓ Válida' if is_consistent else '✗ Inválida'}")
    
    is_graphical = is_graphical_sequence(degree_seq)
    print(f"🔍 Havel-Hakimi: {'✓ Es gráfica' if is_graphical else '✗ No es gráfica'}")
    
    print("\n📋 Detalles por zona:")
    for vertex in sorted(urban_graph.keys()):
        degree = len(urban_graph[vertex])
        neighbors = ", ".join([n[0] for n in urban_graph[vertex]])
        print(f"   {vertex}: grado={degree}, vecinos=[{neighbors}]")
    
    print("\n\n🎉 ¡Pruebas completadas!")
