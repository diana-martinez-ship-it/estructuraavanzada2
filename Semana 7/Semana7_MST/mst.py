"""
Semana 7 - Árboles Generadores Mínimos (MST)
Módulo mst.py

Implementa Prim y Kruskal con Union-Find optimizado.

Autor: Curso de Estructuras de Datos Avanzadas
Fecha: 2025
"""

import heapq
from typing import List, Tuple, Dict, Optional
from collections import defaultdict


class DSU:
    """
    Disjoint Set Union (Union-Find) con optimizaciones:
    - Path compression: acelera find() aplanando el árbol
    - Union by rank: mantiene árboles balanceados
    
    Complejidad amortizada: O(α(n)) ≈ O(1) por operación
    """
    
    def __init__(self, n: int):
        """Inicializa n conjuntos disjuntos."""
        self.parent = list(range(n))
        self.rank = [0] * n
    
    def find(self, i: int) -> int:
        """
        Encuentra el representante (raíz) del conjunto de i.
        Usa path compression para optimizar futuras búsquedas.
        """
        if self.parent[i] != i:
            self.parent[i] = self.find(self.parent[i])  # Path compression
        return self.parent[i]
    
    def union(self, i: int, j: int) -> bool:
        """
        Une los conjuntos de i y j.
        Retorna True si se unieron, False si ya estaban unidos.
        """
        root_i = self.find(i)
        root_j = self.find(j)
        
        if root_i == root_j:
            return False  # Ya en el mismo conjunto (agregaría ciclo)
        
        # Union by rank
        if self.rank[root_i] < self.rank[root_j]:
            self.parent[root_i] = root_j
        elif self.rank[root_i] > self.rank[root_j]:
            self.parent[root_j] = root_i
        else:
            self.parent[root_j] = root_i
            self.rank[root_i] += 1
        
        return True
    
    def same_set(self, i: int, j: int) -> bool:
        """Verifica si i y j están en el mismo conjunto."""
        return self.find(i) == self.find(j)


class GraphMST:
    """
    Grafo ponderado no dirigido con algoritmos MST.
    
    Implementa:
    - Prim con heap: O(E log V)
    - Kruskal con Union-Find: O(E log E)
    """
    
    def __init__(self, vertices: int):
        """
        Inicializa grafo con V vértices (0 a V-1).
        
        Args:
            vertices: Número de vértices
        """
        self.V = vertices
        self.edges: List[Tuple[int, int, float]] = []  # (u, v, peso)
        self.adj: Dict[int, List[Tuple[int, float]]] = defaultdict(list)
    
    def add_edge(self, u: int, v: int, weight: float) -> None:
        """
        Agrega arista no dirigida u-v con peso.
        
        Args:
            u: Vértice origen
            v: Vértice destino
            weight: Peso de la arista
        """
        self.edges.append((u, v, weight))
        self.adj[u].append((v, weight))
        self.adj[v].append((u, weight))
    
    # ========================================
    # ALGORITMO DE PRIM
    # ========================================
    
    def prim_mst(self, start_node: int = 0) -> Tuple[List[Tuple[int, int, float]], float]:
        """
        Construye MST usando Prim con heap.
        
        Estrategia: Crece un árbol desde un nodo, siempre agregando
        la arista más barata que conecta el árbol con un nodo externo.
        
        Args:
            start_node: Nodo inicial
            
        Returns:
            Tupla (aristas_mst, costo_total)
            
        Complejidad: O(E log V)
        """
        if self.V == 0:
            return [], 0
        
        visited = [False] * self.V
        mst_edges: List[Tuple[int, int, float]] = []
        mst_cost = 0.0
        
        # Cola de prioridad: (peso, origen, destino)
        heap: List[Tuple[float, int, int]] = []
        
        # Iniciar desde start_node
        visited[start_node] = True
        for neighbor, weight in self.adj[start_node]:
            heapq.heappush(heap, (weight, start_node, neighbor))
        
        while heap and len(mst_edges) < self.V - 1:
            weight, u, v = heapq.heappop(heap)
            
            if visited[v]:
                continue  # Ya en el MST
            
            # Agregar arista al MST
            visited[v] = True
            mst_edges.append((u, v, weight))
            mst_cost += weight
            
            # Agregar aristas del nuevo nodo
            for next_node, next_weight in self.adj[v]:
                if not visited[next_node]:
                    heapq.heappush(heap, (next_weight, v, next_node))
        
        return mst_edges, mst_cost
    
    # ========================================
    # ALGORITMO DE KRUSKAL
    # ========================================
    
    def kruskal_mst(self) -> Tuple[List[Tuple[int, int, float]], float]:
        """
        Construye MST usando Kruskal con Union-Find.
        
        Estrategia: Ordena aristas por peso y agrega las que no
        crean ciclos (detectado con Union-Find).
        
        Returns:
            Tupla (aristas_mst, costo_total)
            
        Complejidad: O(E log E) ≈ O(E log V)
        """
        if self.V == 0:
            return [], 0
        
        mst_edges: List[Tuple[int, int, float]] = []
        mst_cost = 0.0
        dsu = DSU(self.V)
        
        # Ordenar aristas por peso
        sorted_edges = sorted(self.edges, key=lambda e: e[2])
        
        for u, v, weight in sorted_edges:
            if dsu.union(u, v):  # Si no crea ciclo
                mst_edges.append((u, v, weight))
                mst_cost += weight
                
                if len(mst_edges) == self.V - 1:
                    break  # MST completo
        
        return mst_edges, mst_cost
    
    # ========================================
    # ANÁLISIS Y UTILIDADES
    # ========================================
    
    def is_connected(self) -> bool:
        """Verifica si el grafo es conexo usando DFS."""
        if self.V == 0:
            return True
        
        visited = [False] * self.V
        stack = [0]
        count = 0
        
        while stack:
            node = stack.pop()
            if visited[node]:
                continue
            visited[node] = True
            count += 1
            
            for neighbor, _ in self.adj[node]:
                if not visited[neighbor]:
                    stack.append(neighbor)
        
        return count == self.V
    
    def total_edge_weight(self) -> float:
        """Calcula el peso total de todas las aristas."""
        return sum(w for _, _, w in self.edges)
    
    def savings_with_mst(self) -> Dict[str, float]:
        """
        Calcula el ahorro al usar MST vs red totalmente conectada.
        
        Returns:
            Diccionario con métricas de ahorro
        """
        total_weight = self.total_edge_weight()
        _, mst_cost = self.prim_mst()
        
        savings = total_weight - mst_cost
        savings_percent = (savings / total_weight * 100) if total_weight > 0 else 0
        
        return {
            "total_edges_weight": total_weight,
            "mst_cost": mst_cost,
            "savings": savings,
            "savings_percent": savings_percent,
            "edges_in_mst": self.V - 1,
            "edges_total": len(self.edges)
        }


class NetworkDesigner:
    """
    Aplica MST al diseño de redes de sensores de tráfico.
    Extiende GraphMST con nombres de intersecciones.
    """
    
    def __init__(self):
        self.intersections: Dict[str, int] = {}  # Nombre -> ID
        self.id_to_name: Dict[int, str] = {}     # ID -> Nombre
        self.graph: Optional[GraphMST] = None
    
    def add_intersection(self, name: str) -> int:
        """Agrega una intersección y retorna su ID."""
        if name not in self.intersections:
            idx = len(self.intersections)
            self.intersections[name] = idx
            self.id_to_name[idx] = name
        return self.intersections[name]
    
    def add_connection(self, from_name: str, to_name: str, distance: float) -> None:
        """Agrega conexión entre dos intersecciones."""
        u = self.add_intersection(from_name)
        v = self.add_intersection(to_name)
        
        if self.graph is None:
            self.graph = GraphMST(len(self.intersections))
        elif self.graph.V < len(self.intersections):
            # Reconstruir grafo con más vértices
            old_edges = self.graph.edges.copy()
            self.graph = GraphMST(len(self.intersections))
            for ou, ov, ow in old_edges:
                self.graph.add_edge(ou, ov, ow)
        
        self.graph.add_edge(u, v, distance)
    
    def design_sensor_network(self) -> Dict:
        """
        Diseña la red óptima de sensores.
        
        Returns:
            Diccionario con el diseño y análisis
        """
        if self.graph is None or self.graph.V == 0:
            return {"error": "No hay intersecciones definidas"}
        
        # Verificar conectividad
        if not self.graph.is_connected():
            return {"error": "El grafo no es conexo"}
        
        # Calcular MST con ambos algoritmos
        prim_edges, prim_cost = self.graph.prim_mst()
        kruskal_edges, kruskal_cost = self.graph.kruskal_mst()
        
        # Convertir IDs a nombres
        prim_named = [(self.id_to_name[u], self.id_to_name[v], w) for u, v, w in prim_edges]
        kruskal_named = [(self.id_to_name[u], self.id_to_name[v], w) for u, v, w in kruskal_edges]
        
        # Análisis de ahorro
        savings = self.graph.savings_with_mst()
        
        return {
            "prim_mst": prim_named,
            "prim_cost": prim_cost,
            "kruskal_mst": kruskal_named,
            "kruskal_cost": kruskal_cost,
            "costs_match": abs(prim_cost - kruskal_cost) < 1e-9,
            "savings": savings
        }


# ═══════════════════════════════════════════════════════════
# Demostración con mapa urbano
# ═══════════════════════════════════════════════════════════

if __name__ == "__main__":
    print("=" * 60)
    print("SEMANA 7 - Árboles Generadores Mínimos (MST)")
    print("Diseño de Red de Sensores de Tráfico")
    print("=" * 60)
    
    # Crear red de intersecciones
    network = NetworkDesigner()
    
    # Mapa urbano con distancias (km de cable de fibra óptica)
    connections = [
        ("Plaza Central", "Mercado", 2.0),
        ("Plaza Central", "Hospital", 3.0),
        ("Mercado", "Escuela", 1.0),
        ("Mercado", "Parque", 4.0),
        ("Hospital", "Parque", 2.5),
        ("Escuela", "Estadio", 5.0),
        ("Parque", "Estadio", 2.0),
        ("Hospital", "Estadio", 6.0),
    ]
    
    for src, dst, dist in connections:
        network.add_connection(src, dst, dist)
    
    print(f"\nIntersecciones: {len(network.intersections)}")
    print(f"Conexiones posibles: {len(connections)}")
    print("-" * 40)
    
    # Diseñar red óptima
    result = network.design_sensor_network()
    
    if "error" in result:
        print(f"Error: {result['error']}")
    else:
        print("\n📡 MST con PRIM:")
        for src, dst, dist in result["prim_mst"]:
            print(f"   {src} ↔ {dst}: {dist:.1f} km")
        print(f"   Costo total: {result['prim_cost']:.1f} km")
        
        print("\n📡 MST con KRUSKAL:")
        for src, dst, dist in result["kruskal_mst"]:
            print(f"   {src} ↔ {dst}: {dist:.1f} km")
        print(f"   Costo total: {result['kruskal_cost']:.1f} km")
        
        print(f"\n✅ ¿Costos coinciden? {result['costs_match']}")
        
        savings = result["savings"]
        print("\n💰 Análisis de ahorro:")
        print(f"   Red completa: {savings['total_edges_weight']:.1f} km ({savings['edges_total']} conexiones)")
        print(f"   MST óptimo: {savings['mst_cost']:.1f} km ({savings['edges_in_mst']} conexiones)")
        print(f"   Ahorro: {savings['savings']:.1f} km ({savings['savings_percent']:.1f}%)")
    
    # Prueba básica del documento
    print("\n" + "=" * 60)
    print("Prueba básica (del documento HTML)")
    print("=" * 60)
    
    g = GraphMST(4)
    g.add_edge(0, 1, 10)
    g.add_edge(0, 2, 6)
    g.add_edge(0, 3, 5)
    g.add_edge(1, 3, 15)
    g.add_edge(2, 3, 4)
    
    edges_p, cost_p = g.prim_mst()
    print(f"MST Prim: {edges_p}")
    print(f"Costo: {cost_p}")
    
    edges_k, cost_k = g.kruskal_mst()
    print(f"MST Kruskal: {edges_k}")
    print(f"Costo: {cost_k}")
    
    print("\n" + "=" * 60)
    print("✅ Análisis completado!")
