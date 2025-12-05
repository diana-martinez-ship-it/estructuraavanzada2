"""
Semana 5 - Algoritmos de Exploración y Búsqueda en Grafos
Módulo graph_traversal.py

Implementa BFS y DFS con aplicaciones prácticas.
Complejidad temporal: O(V + E) para ambos algoritmos.

Autor: Curso de Estructuras de Datos Avanzadas
Fecha: 2025
"""

from collections import deque, defaultdict
from enum import Enum
from typing import List, Dict, Set, Optional, Tuple


class NodeState(Enum):
    """Estados de nodo para detección de ciclos en grafos dirigidos."""
    NOT_VISITED = 0
    IN_PROGRESS = 1
    COMPLETED = 2


class GraphTraversal:
    """
    Clase que implementa algoritmos de exploración y búsqueda en grafos.
    Soporta grafos dirigidos y no dirigidos.
    """

    def __init__(self, directed: bool = False):
        """
        Inicializa el grafo.

        Args:
            directed: True si el grafo es dirigido, False en caso contrario.
        """
        self.adjacency_list: Dict[str, List[Tuple[str, float]]] = defaultdict(list)
        self.directed = directed

    def add_edge(self, u: str, v: str, weight: float = 1.0) -> None:
        """
        Agrega una arista al grafo.

        Args:
            u: Nodo origen
            v: Nodo destino
            weight: Peso de la arista
        """
        self.adjacency_list[u].append((v, weight))
        if not self.directed:
            self.adjacency_list[v].append((u, weight))
        else:
            # Asegurar que v existe en el grafo
            if v not in self.adjacency_list:
                self.adjacency_list[v] = []

    def get_vertices(self) -> List[str]:
        """Retorna lista de vértices."""
        return list(self.adjacency_list.keys())

    # ========================================
    # BÚSQUEDA EN AMPLITUD (BFS)
    # ========================================

    def bfs(self, start: str) -> List[str]:
        """
        Realiza BFS desde un nodo inicial.

        Args:
            start: Nodo inicial

        Returns:
            Lista de nodos en orden de visita BFS

        Raises:
            ValueError: Si el nodo inicial no existe

        Complejidad: O(V + E)
        """
        if start not in self.adjacency_list:
            raise ValueError(f"El nodo '{start}' no existe en el grafo")

        visited: Set[str] = set()
        result: List[str] = []
        queue = deque([start])

        visited.add(start)

        while queue:
            current = queue.popleft()
            result.append(current)

            for neighbor, _ in sorted(self.adjacency_list[current]):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return result

    def bfs_distances(self, start: str) -> Dict[str, int]:
        """
        Calcula distancias desde el nodo inicial usando BFS.

        Args:
            start: Nodo inicial

        Returns:
            Diccionario {nodo: distancia} desde start
        """
        if start not in self.adjacency_list:
            raise ValueError(f"El nodo '{start}' no existe en el grafo")

        distances: Dict[str, int] = {start: 0}
        queue = deque([start])

        while queue:
            current = queue.popleft()

            for neighbor, _ in self.adjacency_list[current]:
                if neighbor not in distances:
                    distances[neighbor] = distances[current] + 1
                    queue.append(neighbor)

        return distances

    def bfs_shortest_path(self, start: str, end: str) -> Optional[List[str]]:
        """
        Encuentra el camino más corto entre dos nodos usando BFS.

        Args:
            start: Nodo inicial
            end: Nodo destino

        Returns:
            Lista representando el camino, o None si no existe
        """
        if start not in self.adjacency_list or end not in self.adjacency_list:
            return None

        parent: Dict[str, Optional[str]] = {start: None}
        visited: Set[str] = {start}
        queue = deque([start])

        found = False

        while queue and not found:
            current = queue.popleft()

            if current == end:
                found = True
                break

            for neighbor, _ in self.adjacency_list[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    parent[neighbor] = current
                    queue.append(neighbor)

        if not found:
            return None

        # Reconstruir camino
        path: List[str] = []
        node: Optional[str] = end
        while node is not None:
            path.append(node)
            node = parent[node]

        path.reverse()
        return path

    def bfs_levels(self, start: str) -> Dict[int, List[str]]:
        """
        Agrupa nodos por nivel de distancia desde el inicio.

        Args:
            start: Nodo inicial

        Returns:
            Diccionario {nivel: [nodos en ese nivel]}
        """
        levels: Dict[int, List[str]] = defaultdict(list)
        distances = self.bfs_distances(start)

        for node, dist in distances.items():
            levels[dist].append(node)

        return dict(levels)

    # ========================================
    # BÚSQUEDA EN PROFUNDIDAD (DFS)
    # ========================================

    def dfs_recursive(self, start: str) -> List[str]:
        """
        DFS recursivo desde un nodo inicial.

        Args:
            start: Nodo inicial

        Returns:
            Lista de nodos en orden DFS

        Raises:
            ValueError: Si el nodo no existe
        """
        if start not in self.adjacency_list:
            raise ValueError(f"El nodo '{start}' no existe en el grafo")

        visited: Set[str] = set()
        result: List[str] = []

        self._dfs_recursive_helper(start, visited, result)

        return result

    def _dfs_recursive_helper(self, node: str, visited: Set[str], result: List[str]) -> None:
        visited.add(node)
        result.append(node)

        for neighbor, _ in sorted(self.adjacency_list[node]):
            if neighbor not in visited:
                self._dfs_recursive_helper(neighbor, visited, result)

    def dfs_iterative(self, start: str) -> List[str]:
        """
        DFS iterativo usando pila explícita.

        Args:
            start: Nodo inicial

        Returns:
            Lista de nodos en orden DFS

        Raises:
            ValueError: Si el nodo no existe
        """
        if start not in self.adjacency_list:
            raise ValueError(f"El nodo '{start}' no existe en el grafo")

        visited: Set[str] = set()
        result: List[str] = []
        stack: List[str] = [start]

        while stack:
            current = stack.pop()

            if current in visited:
                continue

            visited.add(current)
            result.append(current)

            # Apilar vecinos en orden inverso
            for neighbor, _ in sorted(self.adjacency_list[current], reverse=True):
                if neighbor not in visited:
                    stack.append(neighbor)

        return result

    # ========================================
    # APLICACIONES AVANZADAS
    # ========================================

    def has_cycle_directed(self) -> bool:
        """
        Detecta si existe un ciclo en un grafo DIRIGIDO usando DFS.

        Returns:
            True si hay ciclo, False en caso contrario
        """
        state: Dict[str, NodeState] = {
            node: NodeState.NOT_VISITED for node in self.adjacency_list
        }

        for node in self.adjacency_list:
            if state[node] == NodeState.NOT_VISITED:
                if self._has_cycle_dfs(node, state):
                    return True

        return False

    def _has_cycle_dfs(self, node: str, state: Dict[str, NodeState]) -> bool:
        state[node] = NodeState.IN_PROGRESS

        for neighbor, _ in self.adjacency_list[node]:
            if neighbor in state:
                if state[neighbor] == NodeState.IN_PROGRESS:
                    return True  # ¡Ciclo detectado!

                if state[neighbor] == NodeState.NOT_VISITED:
                    if self._has_cycle_dfs(neighbor, state):
                        return True

        state[node] = NodeState.COMPLETED
        return False

    def topological_sort(self) -> Optional[List[str]]:
        """
        Ordenamiento topológico en un DAG.

        Returns:
            Lista en orden topológico, o None si hay ciclos
        """
        if not self.directed:
            raise ValueError("El ordenamiento topológico solo aplica a grafos dirigidos")

        if self.has_cycle_directed():
            return None

        visited: Set[str] = set()
        stack: List[str] = []

        for node in self.adjacency_list:
            if node not in visited:
                self._topological_sort_dfs(node, visited, stack)

        return list(reversed(stack))

    def _topological_sort_dfs(self, node: str, visited: Set[str], stack: List[str]) -> None:
        visited.add(node)

        for neighbor, _ in self.adjacency_list[node]:
            if neighbor not in visited:
                self._topological_sort_dfs(neighbor, visited, stack)

        stack.append(node)

    def find_connected_components(self) -> List[List[str]]:
        """
        Encuentra todas las componentes conectadas en un grafo no dirigido.

        Returns:
            Lista de componentes (cada componente es una lista de nodos)
        """
        visited: Set[str] = set()
        components: List[List[str]] = []

        for node in self.adjacency_list:
            if node not in visited:
                component: List[str] = []
                self._dfs_for_component(node, visited, component)
                components.append(component)

        return components

    def _dfs_for_component(self, node: str, visited: Set[str], component: List[str]) -> None:
        visited.add(node)
        component.append(node)

        for neighbor, _ in self.adjacency_list[node]:
            if neighbor not in visited:
                self._dfs_for_component(neighbor, visited, component)

    def calculate_centrality(self) -> Dict[str, float]:
        """
        Calcula la centralidad de cada nodo (suma de distancias).
        Menor suma = más central.
        """
        centrality: Dict[str, float] = {}

        for node in self.adjacency_list:
            distances = self.bfs_distances(node)
            centrality[node] = sum(distances.values())

        return centrality

    def find_most_central_node(self) -> Optional[str]:
        """Encuentra el nodo más central."""
        centrality = self.calculate_centrality()
        if not centrality:
            return None
        return min(centrality, key=centrality.get)

    def calculate_diameter(self) -> int:
        """Calcula el diámetro del grafo (máxima distancia entre cualquier par)."""
        max_distance = 0

        for node in self.adjacency_list:
            distances = self.bfs_distances(node)
            if distances:
                node_max = max(distances.values())
                if node_max > max_distance:
                    max_distance = node_max

        return max_distance


# ═══════════════════════════════════════════════════════════
# Script de prueba
# ═══════════════════════════════════════════════════════════

if __name__ == "__main__":
    print("=" * 60)
    print("SEMANA 5 - BFS y DFS en Python")
    print("=" * 60)

    # Grafo de Semana 3 (8 zonas)
    urban = GraphTraversal(directed=False)
    urban.add_edge("A", "B", 2.0)
    urban.add_edge("A", "C", 3.0)
    urban.add_edge("B", "D", 1.0)
    urban.add_edge("C", "E", 4.0)
    urban.add_edge("D", "F", 5.0)
    urban.add_edge("E", "F", 2.0)
    urban.add_edge("G", "H", 6.0)

    print("\nMapa urbano: 8 zonas (A-H)")
    print("-" * 40)

    # Componentes conectadas
    components = urban.find_connected_components()
    print(f"Componentes conectadas: {len(components)}")
    for i, comp in enumerate(components):
        print(f"  Componente {i+1}: {sorted(comp)}")

    # BFS
    print(f"\nBFS desde A: {' -> '.join(urban.bfs('A'))}")

    # Distancias
    distances = urban.bfs_distances("A")
    print("Distancias desde A:", dict(sorted(distances.items())))

    # DFS
    print(f"\nDFS recursivo: {' -> '.join(urban.dfs_recursive('A'))}")
    print(f"DFS iterativo: {' -> '.join(urban.dfs_iterative('A'))}")

    # Camino más corto
    path = urban.bfs_shortest_path("A", "F")
    print(f"\nCamino más corto A->F: {' -> '.join(path)} ({len(path)-1} aristas)")

    print("\n" + "=" * 60)
    print("Pruebas completadas!")
