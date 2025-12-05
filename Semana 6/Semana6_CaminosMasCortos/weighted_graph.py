"""
Semana 6 - Algoritmos de Optimización en Grafos Ponderados
Módulo weighted_graph.py

Implementa Dijkstra y Floyd-Warshall para caminos más cortos.

Autor: Curso de Estructuras de Datos Avanzadas
Fecha: 2025
"""

import heapq
import math
from typing import Dict, List, Tuple, Optional
from collections import defaultdict


class WeightedGraph:
    """
    Grafo ponderado con implementaciones de Dijkstra y Floyd-Warshall.
    
    Soporta grafos dirigidos y no dirigidos.
    Complejidad:
        - Dijkstra: O((V + E) log V) con heap
        - Floyd-Warshall: O(V³)
    """
    
    def __init__(self, directed: bool = False):
        """
        Inicializa el grafo ponderado.
        
        Args:
            directed: True si el grafo es dirigido
        """
        self.adjacency_list: Dict[str, List[Tuple[str, float]]] = defaultdict(list)
        self.directed = directed
        self.vertices: set = set()
    
    def add_edge(self, u: str, v: str, weight: float) -> None:
        """
        Agrega una arista ponderada al grafo.
        
        Args:
            u: Nodo origen
            v: Nodo destino
            weight: Peso de la arista
        """
        self.adjacency_list[u].append((v, weight))
        self.vertices.add(u)
        self.vertices.add(v)
        
        if not self.directed:
            self.adjacency_list[v].append((u, weight))
        else:
            # Asegurar que v existe en la lista de adyacencia
            if v not in self.adjacency_list:
                self.adjacency_list[v] = []
    
    def get_vertices(self) -> List[str]:
        """Retorna lista de vértices ordenados."""
        return sorted(self.vertices)
    
    def vertex_count(self) -> int:
        """Retorna número de vértices."""
        return len(self.vertices)
    
    # ========================================
    # ALGORITMO DE DIJKSTRA
    # ========================================
    
    def dijkstra(self, source: str) -> Tuple[Dict[str, float], Dict[str, Optional[str]]]:
        """
        Algoritmo de Dijkstra para caminos más cortos desde un origen.
        
        Usa heap binario para eficiencia O((V + E) log V).
        
        Args:
            source: Nodo origen
            
        Returns:
            Tupla (distancias, padres) donde:
                - distancias: {nodo: distancia mínima desde source}
                - padres: {nodo: nodo padre en camino óptimo}
        
        Raises:
            ValueError: Si el nodo origen no existe
        """
        if source not in self.vertices:
            raise ValueError(f"El nodo '{source}' no existe en el grafo")
        
        # Inicialización
        distances: Dict[str, float] = {v: math.inf for v in self.vertices}
        parents: Dict[str, Optional[str]] = {v: None for v in self.vertices}
        distances[source] = 0
        
        # Cola de prioridad: (distancia, nodo)
        heap: List[Tuple[float, str]] = [(0, source)]
        visited: set = set()
        
        while heap:
            current_dist, u = heapq.heappop(heap)
            
            # Si ya visitado, saltar (puede haber entradas obsoletas)
            if u in visited:
                continue
            
            visited.add(u)
            
            # Relajar aristas
            for v, weight in self.adjacency_list[u]:
                if v not in visited:
                    new_dist = current_dist + weight
                    if new_dist < distances[v]:
                        distances[v] = new_dist
                        parents[v] = u
                        heapq.heappush(heap, (new_dist, v))
        
        return distances, parents
    
    def dijkstra_path(self, source: str, target: str) -> Tuple[Optional[List[str]], float]:
        """
        Encuentra el camino más corto entre dos nodos usando Dijkstra.
        
        Args:
            source: Nodo origen
            target: Nodo destino
            
        Returns:
            Tupla (camino, distancia) donde:
                - camino: Lista de nodos del camino, o None si no existe
                - distancia: Distancia total del camino
        """
        if target not in self.vertices:
            return None, math.inf
        
        distances, parents = self.dijkstra(source)
        
        if math.isinf(distances[target]):
            return None, math.inf
        
        # Reconstruir camino
        path = []
        current = target
        while current is not None:
            path.append(current)
            current = parents[current]
        
        path.reverse()
        return path, distances[target]
    
    # ========================================
    # ALGORITMO DE FLOYD-WARSHALL
    # ========================================
    
    def floyd_warshall(self) -> Tuple[Dict[str, Dict[str, float]], Dict[str, Dict[str, Optional[str]]]]:
        """
        Algoritmo de Floyd-Warshall para caminos más cortos entre todos los pares.
        
        Complejidad O(V³). Detecta ciclos negativos.
        
        Returns:
            Tupla (dist, next_node) donde:
                - dist: Matriz de distancias mínimas
                - next_node: Matriz para reconstruir caminos
        
        Raises:
            ValueError: Si el grafo tiene ciclos negativos
        """
        if not self.vertices:
            raise ValueError("El grafo está vacío")
        
        vertices = self.get_vertices()
        n = len(vertices)
        
        # Inicializar matrices
        dist: Dict[str, Dict[str, float]] = {u: {v: math.inf for v in vertices} for u in vertices}
        next_node: Dict[str, Dict[str, Optional[str]]] = {u: {v: None for v in vertices} for u in vertices}
        
        # Diagonal = 0
        for v in vertices:
            dist[v][v] = 0
        
        # Aristas directas
        for u in self.adjacency_list:
            for v, weight in self.adjacency_list[u]:
                if weight < dist[u][v]:  # Tomar la arista más corta si hay múltiples
                    dist[u][v] = weight
                    next_node[u][v] = v
        
        # Algoritmo Floyd-Warshall: k como intermediario
        for k in vertices:
            for i in vertices:
                for j in vertices:
                    if dist[i][k] + dist[k][j] < dist[i][j]:
                        dist[i][j] = dist[i][k] + dist[k][j]
                        next_node[i][j] = next_node[i][k]
        
        # Detectar ciclos negativos
        for v in vertices:
            if dist[v][v] < 0:
                raise ValueError(f"Ciclo negativo detectado que incluye el nodo '{v}'")
        
        return dist, next_node
    
    def floyd_warshall_path(self, source: str, target: str, 
                           dist: Dict[str, Dict[str, float]], 
                           next_node: Dict[str, Dict[str, Optional[str]]]) -> Optional[List[str]]:
        """
        Reconstruye el camino más corto usando la matriz next_node de Floyd-Warshall.
        
        Args:
            source: Nodo origen
            target: Nodo destino
            dist: Matriz de distancias de FW
            next_node: Matriz next de FW
            
        Returns:
            Lista de nodos del camino, o None si no existe
        """
        if next_node[source][target] is None:
            return None
        
        path = [source]
        current = source
        while current != target:
            current = next_node[current][target]
            if current is None:
                return None
            path.append(current)
        
        return path
    
    # ========================================
    # ANÁLISIS Y UTILIDADES
    # ========================================
    
    def calculate_centrality(self) -> Dict[str, float]:
        """
        Calcula centralidad basada en suma de distancias ponderadas.
        Menor suma = más central.
        
        Uses Floyd-Warshall para obtener todas las distancias.
        """
        try:
            dist, _ = self.floyd_warshall()
        except ValueError:
            return {}
        
        centrality: Dict[str, float] = {}
        for v in self.get_vertices():
            total = sum(d for d in dist[v].values() if not math.isinf(d))
            centrality[v] = total
        
        return centrality
    
    def find_most_central(self) -> Optional[str]:
        """Encuentra el nodo más central (menor suma de distancias)."""
        centrality = self.calculate_centrality()
        if not centrality:
            return None
        return min(centrality, key=centrality.get)
    
    def average_distance(self) -> float:
        """Calcula la distancia promedio entre todos los pares alcanzables."""
        try:
            dist, _ = self.floyd_warshall()
        except ValueError:
            return math.inf
        
        total = 0
        count = 0
        vertices = self.get_vertices()
        
        for i in vertices:
            for j in vertices:
                if i != j and not math.isinf(dist[i][j]):
                    total += dist[i][j]
                    count += 1
        
        return total / count if count > 0 else 0
    
    def diameter(self) -> float:
        """Calcula el diámetro del grafo (máxima distancia entre cualquier par)."""
        try:
            dist, _ = self.floyd_warshall()
        except ValueError:
            return math.inf
        
        max_dist = 0
        for row in dist.values():
            for d in row.values():
                if not math.isinf(d) and d > max_dist:
                    max_dist = d
        
        return max_dist
    
    def analyze_closure_impact(self, node: str) -> Dict[str, float]:
        """
        Analiza el impacto de cerrar un nodo en las distancias.
        
        Args:
            node: Nodo a remover temporalmente
            
        Returns:
            Diccionario con métricas de impacto
        """
        if node not in self.vertices:
            raise ValueError(f"Nodo '{node}' no existe")
        
        # Métricas antes
        avg_before = self.average_distance()
        diam_before = self.diameter()
        
        # Crear grafo sin el nodo
        temp_graph = WeightedGraph(self.directed)
        for u in self.adjacency_list:
            if u == node:
                continue
            for v, w in self.adjacency_list[u]:
                if v != node:
                    temp_graph.add_edge(u, v, w)
        
        # Métricas después
        avg_after = temp_graph.average_distance() if temp_graph.vertices else math.inf
        diam_after = temp_graph.diameter() if temp_graph.vertices else math.inf
        
        return {
            "avg_distance_before": avg_before,
            "avg_distance_after": avg_after,
            "avg_increase_percent": ((avg_after - avg_before) / avg_before * 100) if avg_before > 0 else 0,
            "diameter_before": diam_before,
            "diameter_after": diam_after,
        }


# ═══════════════════════════════════════════════════════════
# Demostración con mapa urbano
# ═══════════════════════════════════════════════════════════

if __name__ == "__main__":
    print("=" * 60)
    print("SEMANA 6 - Dijkstra y Floyd-Warshall")
    print("Análisis del Mapa Urbano Ponderado")
    print("=" * 60)
    
    # Crear grafo del mapa urbano con pesos (distancias en km)
    urban = WeightedGraph(directed=False)
    urban.add_edge("A", "B", 2.0)  # Plaza Central → Mercado
    urban.add_edge("A", "C", 3.0)  # Plaza Central → Hospital
    urban.add_edge("B", "D", 1.0)  # Mercado → Escuela
    urban.add_edge("C", "E", 4.0)  # Hospital → Parque
    urban.add_edge("D", "F", 5.0)  # Escuela → Estadio
    urban.add_edge("E", "F", 2.0)  # Parque → Estadio
    
    print(f"\nMapa urbano: {urban.vertex_count()} zonas (A-F)")
    print("Pesos representan distancias en km")
    print("-" * 40)
    
    # Dijkstra desde A
    print("\n📍 DIJKSTRA desde A:")
    distances, parents = urban.dijkstra("A")
    print("Distancias óptimas:")
    for node in sorted(distances.keys()):
        print(f"   A → {node}: {distances[node]:.1f} km")
    
    # Caminos específicos
    print("\n🛤️ Caminos más cortos desde A:")
    for target in ["D", "E", "F"]:
        path, dist = urban.dijkstra_path("A", target)
        print(f"   A → {target}: {' → '.join(path)} ({dist:.1f} km)")
    
    # Floyd-Warshall
    print("\n🔗 FLOYD-WARSHALL (todos los pares):")
    dist_matrix, next_matrix = urban.floyd_warshall()
    
    # Mostrar matriz
    vertices = urban.get_vertices()
    print("\nMatriz de distancias:")
    header = "     " + "  ".join(f"{v:>5}" for v in vertices)
    print(header)
    for u in vertices:
        row = f"{u:>3}  " + "  ".join(f"{dist_matrix[u][v]:>5.1f}" for v in vertices)
        print(row)
    
    # Centralidad
    print("\n🎯 Análisis de centralidad:")
    centrality = urban.calculate_centrality()
    for node, c in sorted(centrality.items(), key=lambda x: x[1]):
        print(f"   {node}: suma distancias = {c:.1f} km")
    
    central = urban.find_most_central()
    print(f"\n   Nodo más central: {central}")
    print(f"   Distancia promedio: {urban.average_distance():.2f} km")
    print(f"   Diámetro: {urban.diameter():.1f} km")
    
    # Impacto de cerrar nodo
    print("\n💥 Impacto de cerrar nodo B (Mercado):")
    impact = urban.analyze_closure_impact("B")
    print(f"   Distancia promedio antes: {impact['avg_distance_before']:.2f} km")
    print(f"   Distancia promedio después: {impact['avg_distance_after']:.2f} km")
    print(f"   Aumento: {impact['avg_increase_percent']:.1f}%")
    
    print("\n" + "=" * 60)
    print("✅ Análisis completado!")
