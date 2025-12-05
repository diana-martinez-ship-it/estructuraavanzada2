"""
Tests unitarios para WeightedGraph
Semana 6 - Estructuras de Datos Avanzadas
"""

import pytest
import math
from weighted_graph import WeightedGraph


class TestDijkstra:
    """Tests para algoritmo Dijkstra."""
    
    def test_dijkstra_simple(self):
        """Dijkstra encuentra distancias correctas."""
        g = WeightedGraph()
        g.add_edge("A", "B", 10)
        g.add_edge("A", "C", 5)
        g.add_edge("B", "D", 3)
        g.add_edge("C", "D", 2)
        
        distances, _ = g.dijkstra("A")
        
        assert distances["A"] == 0
        assert distances["B"] == 10
        assert distances["C"] == 5
        assert distances["D"] == 7  # A→C→D = 5+2
    
    def test_dijkstra_path(self):
        """Dijkstra reconstruye caminos."""
        g = WeightedGraph()
        g.add_edge("A", "B", 10)
        g.add_edge("A", "C", 5)
        g.add_edge("C", "D", 2)
        g.add_edge("D", "E", 4)
        
        path, dist = g.dijkstra_path("A", "E")
        
        assert path == ["A", "C", "D", "E"]
        assert dist == 11  # 5+2+4
    
    def test_dijkstra_no_path(self):
        """Dijkstra retorna infinito si no hay camino."""
        g = WeightedGraph()
        g.add_edge("A", "B", 5)
        g.add_edge("C", "D", 3)  # Desconectado
        
        path, dist = g.dijkstra_path("A", "D")
        
        assert path is None
        assert math.isinf(dist)
    
    def test_dijkstra_non_existent_source(self):
        """Dijkstra lanza error si origen no existe."""
        g = WeightedGraph()
        g.add_edge("A", "B", 5)
        
        with pytest.raises(ValueError, match="no existe"):
            g.dijkstra("X")
    
    def test_dijkstra_directed(self):
        """Dijkstra funciona con grafos dirigidos."""
        g = WeightedGraph(directed=True)
        g.add_edge("A", "B", 5)
        g.add_edge("B", "C", 3)
        
        distances, _ = g.dijkstra("A")
        
        assert distances["A"] == 0
        assert distances["B"] == 5
        assert distances["C"] == 8


class TestFloydWarshall:
    """Tests para algoritmo Floyd-Warshall."""
    
    def test_floyd_warshall_simple(self):
        """Floyd-Warshall calcula todas las distancias."""
        g = WeightedGraph()
        g.add_edge("A", "B", 4)
        g.add_edge("B", "C", 2)
        g.add_edge("A", "C", 11)
        
        dist, _ = g.floyd_warshall()
        
        assert dist["A"]["A"] == 0
        assert dist["A"]["B"] == 4
        assert dist["A"]["C"] == 6  # A→B→C = 4+2 < 11
        assert dist["B"]["C"] == 2
    
    def test_floyd_warshall_path(self):
        """Floyd-Warshall reconstruye caminos."""
        g = WeightedGraph()
        g.add_edge("A", "B", 4)
        g.add_edge("B", "C", 2)
        g.add_edge("C", "D", 7)
        
        dist, next_node = g.floyd_warshall()
        path = g.floyd_warshall_path("A", "D", dist, next_node)
        
        assert path == ["A", "B", "C", "D"]
    
    def test_floyd_warshall_negative_cycle(self):
        """Floyd-Warshall detecta ciclos negativos."""
        g = WeightedGraph(directed=True)
        g.add_edge("A", "B", 2)
        g.add_edge("B", "C", -1)
        g.add_edge("C", "A", -4)  # Ciclo negativo: 2-1-4 = -3
        
        with pytest.raises(ValueError, match="negativo"):
            g.floyd_warshall()
    
    def test_floyd_warshall_empty(self):
        """Floyd-Warshall lanza error con grafo vacío."""
        g = WeightedGraph()
        
        with pytest.raises(ValueError, match="vacío"):
            g.floyd_warshall()
    
    def test_floyd_warshall_disconnected(self):
        """Floyd-Warshall maneja componentes desconectados."""
        g = WeightedGraph()
        g.add_edge("A", "B", 5)
        g.add_edge("C", "D", 3)
        
        dist, _ = g.floyd_warshall()
        
        assert math.isinf(dist["A"]["C"])
        assert dist["A"]["B"] == 5
        assert dist["C"]["D"] == 3


class TestAnalysis:
    """Tests para funciones de análisis."""
    
    def test_centrality(self):
        """Calcula centralidad correctamente."""
        g = WeightedGraph()
        g.add_edge("A", "B", 1)
        g.add_edge("B", "C", 1)
        g.add_edge("B", "D", 1)
        
        central = g.find_most_central()
        
        assert central == "B"  # B está en el medio
    
    def test_diameter(self):
        """Calcula diámetro correctamente."""
        g = WeightedGraph()
        g.add_edge("A", "B", 3)
        g.add_edge("B", "C", 4)
        g.add_edge("C", "D", 2)
        
        diam = g.diameter()
        
        assert diam == 9  # A→B→C→D = 3+4+2
    
    def test_average_distance(self):
        """Calcula distancia promedio."""
        g = WeightedGraph()
        g.add_edge("A", "B", 2)
        g.add_edge("B", "C", 2)
        
        avg = g.average_distance()
        
        assert avg > 0
    
    def test_closure_impact(self):
        """Analiza impacto de cerrar un nodo."""
        g = WeightedGraph()
        g.add_edge("A", "B", 1)
        g.add_edge("B", "C", 1)
        g.add_edge("A", "C", 10)  # Ruta alternativa larga
        
        impact = g.analyze_closure_impact("B")
        
        assert impact["avg_distance_after"] > impact["avg_distance_before"]


class TestUrbanMap:
    """Tests para el mapa urbano de Semana 3-5."""
    
    def test_urban_map_dijkstra(self):
        """Dijkstra funciona en mapa urbano."""
        g = WeightedGraph()
        g.add_edge("A", "B", 2.0)
        g.add_edge("A", "C", 3.0)
        g.add_edge("B", "D", 1.0)
        g.add_edge("C", "E", 4.0)
        g.add_edge("D", "F", 5.0)
        g.add_edge("E", "F", 2.0)
        
        path, dist = g.dijkstra_path("A", "F")
        
        assert dist == 8.0  # A→B→D→F = 2+1+5
        assert "A" in path
        assert "F" in path
    
    def test_urban_map_floyd(self):
        """Floyd-Warshall funciona en mapa urbano."""
        g = WeightedGraph()
        g.add_edge("A", "B", 2.0)
        g.add_edge("A", "C", 3.0)
        g.add_edge("B", "D", 1.0)
        g.add_edge("C", "E", 4.0)
        g.add_edge("D", "F", 5.0)
        g.add_edge("E", "F", 2.0)
        
        dist, _ = g.floyd_warshall()
        
        assert dist["A"]["F"] == 8.0


if __name__ == "__main__":
    print("=" * 60)
    print("TESTS UNITARIOS - WeightedGraph")
    print("=" * 60)
    pytest.main([__file__, "-v"])
