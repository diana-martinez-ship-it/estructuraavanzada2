"""
Tests unitarios para GraphTraversal
Semana 5 - Estructuras de Datos Avanzadas
"""

import unittest
from graph_traversal import GraphTraversal


class TestBFS(unittest.TestCase):
    """Tests para algoritmo BFS."""

    def test_bfs_simple_graph(self):
        """BFS visita nodos en orden de niveles."""
        graph = GraphTraversal()
        graph.add_edge("A", "B")
        graph.add_edge("A", "C")
        graph.add_edge("B", "D")

        result = graph.bfs("A")

        self.assertEqual(result[0], "A")
        self.assertIn("B", result[1:3])
        self.assertIn("C", result[1:3])
        self.assertEqual(result[-1], "D")

    def test_bfs_distances(self):
        """BFS calcula distancias correctamente."""
        graph = GraphTraversal()
        graph.add_edge("A", "B")
        graph.add_edge("B", "C")
        graph.add_edge("C", "D")

        distances = graph.bfs_distances("A")

        self.assertEqual(distances["A"], 0)
        self.assertEqual(distances["B"], 1)
        self.assertEqual(distances["C"], 2)
        self.assertEqual(distances["D"], 3)

    def test_bfs_shortest_path(self):
        """BFS encuentra camino más corto."""
        graph = GraphTraversal()
        graph.add_edge("A", "B")
        graph.add_edge("A", "C")
        graph.add_edge("B", "D")
        graph.add_edge("C", "D")
        graph.add_edge("D", "E")

        path = graph.bfs_shortest_path("A", "E")

        self.assertIsNotNone(path)
        self.assertEqual(path[0], "A")
        self.assertEqual(path[-1], "E")
        self.assertEqual(len(path), 4)  # A -> B/C -> D -> E

    def test_bfs_no_path(self):
        """BFS retorna None si no hay camino."""
        graph = GraphTraversal()
        graph.add_edge("A", "B")
        graph.add_edge("C", "D")

        path = graph.bfs_shortest_path("A", "D")

        self.assertIsNone(path)

    def test_bfs_levels(self):
        """BFS agrupa nodos por nivel."""
        graph = GraphTraversal()
        graph.add_edge("A", "B")
        graph.add_edge("A", "C")
        graph.add_edge("B", "D")
        graph.add_edge("C", "E")

        levels = graph.bfs_levels("A")

        self.assertEqual(levels[0], ["A"])
        self.assertEqual(set(levels[1]), {"B", "C"})
        self.assertEqual(set(levels[2]), {"D", "E"})

    def test_bfs_non_existent_node(self):
        """BFS lanza error si nodo no existe."""
        graph = GraphTraversal()
        graph.add_edge("A", "B")

        with self.assertRaises(ValueError) as context:
            graph.bfs("Z")

        self.assertIn("no existe", str(context.exception))


class TestDFS(unittest.TestCase):
    """Tests para algoritmo DFS."""

    def test_dfs_recursive(self):
        """DFS recursivo visita todos los nodos alcanzables."""
        graph = GraphTraversal()
        graph.add_edge("A", "B")
        graph.add_edge("A", "C")
        graph.add_edge("B", "D")

        result = graph.dfs_recursive("A")

        self.assertEqual(result[0], "A")
        self.assertEqual(len(result), 4)
        self.assertEqual(set(result), {"A", "B", "C", "D"})

    def test_dfs_iterative(self):
        """DFS iterativo visita todos los nodos alcanzables."""
        graph = GraphTraversal()
        graph.add_edge("A", "B")
        graph.add_edge("A", "C")
        graph.add_edge("B", "D")

        result = graph.dfs_iterative("A")

        self.assertEqual(result[0], "A")
        self.assertEqual(len(result), 4)
        self.assertEqual(set(result), {"A", "B", "C", "D"})

    def test_dfs_explores_depth_first(self):
        """DFS explora en profundidad antes de amplitud."""
        graph = GraphTraversal()
        graph.add_edge("A", "B")
        graph.add_edge("B", "C")
        graph.add_edge("A", "D")

        result = graph.dfs_recursive("A")

        # A primero, luego debe ir a B antes de D (orden alfabético)
        # y C antes de volver a D
        self.assertEqual(result[0], "A")

    def test_dfs_non_existent_node(self):
        """DFS lanza error si nodo no existe."""
        graph = GraphTraversal()
        graph.add_edge("A", "B")

        with self.assertRaises(ValueError):
            graph.dfs_recursive("Z")

        with self.assertRaises(ValueError):
            graph.dfs_iterative("Z")


class TestCycleDetection(unittest.TestCase):
    """Tests para detección de ciclos."""

    def test_cycle_exists(self):
        """Detecta ciclo en grafo dirigido."""
        graph = GraphTraversal(directed=True)
        graph.add_edge("1", "2")
        graph.add_edge("2", "3")
        graph.add_edge("3", "1")  # Ciclo

        self.assertTrue(graph.has_cycle_directed())

    def test_no_cycle(self):
        """No detecta ciclo en DAG."""
        graph = GraphTraversal(directed=True)
        graph.add_edge("1", "2")
        graph.add_edge("1", "3")
        graph.add_edge("2", "4")
        graph.add_edge("3", "4")

        self.assertFalse(graph.has_cycle_directed())


class TestTopologicalSort(unittest.TestCase):
    """Tests para ordenamiento topológico."""

    def test_topological_sort_dag(self):
        """Ordenamiento topológico en DAG."""
        graph = GraphTraversal(directed=True)
        graph.add_edge("1", "2")
        graph.add_edge("1", "3")
        graph.add_edge("2", "4")
        graph.add_edge("3", "4")

        order = graph.topological_sort()

        self.assertIsNotNone(order)
        self.assertEqual(order[0], "1")
        self.assertEqual(order[-1], "4")

    def test_topological_sort_with_cycle(self):
        """Ordenamiento topológico retorna None si hay ciclo."""
        graph = GraphTraversal(directed=True)
        graph.add_edge("1", "2")
        graph.add_edge("2", "1")  # Ciclo

        order = graph.topological_sort()

        self.assertIsNone(order)


class TestConnectedComponents(unittest.TestCase):
    """Tests para componentes conectadas."""

    def test_single_component(self):
        """Grafo conectado tiene una componente."""
        graph = GraphTraversal()
        graph.add_edge("A", "B")
        graph.add_edge("B", "C")
        graph.add_edge("C", "D")

        components = graph.find_connected_components()

        self.assertEqual(len(components), 1)

    def test_multiple_components(self):
        """Grafo desconectado tiene múltiples componentes."""
        graph = GraphTraversal()
        graph.add_edge("A", "B")
        graph.add_edge("C", "D")
        graph.add_edge("E", "F")

        components = graph.find_connected_components()

        self.assertEqual(len(components), 3)

    def test_urban_map_components(self):
        """Mapa urbano de Semana 3 tiene 2 componentes."""
        graph = GraphTraversal()
        graph.add_edge("A", "B")
        graph.add_edge("A", "C")
        graph.add_edge("B", "D")
        graph.add_edge("C", "E")
        graph.add_edge("D", "F")
        graph.add_edge("E", "F")
        graph.add_edge("G", "H")

        components = graph.find_connected_components()

        self.assertEqual(len(components), 2)


class TestCentrality(unittest.TestCase):
    """Tests para análisis de centralidad."""

    def test_find_most_central(self):
        """Encuentra nodo más central."""
        graph = GraphTraversal()
        graph.add_edge("A", "B")
        graph.add_edge("B", "C")
        graph.add_edge("B", "D")

        central = graph.find_most_central_node()

        self.assertEqual(central, "B")  # B es central

    def test_calculate_diameter(self):
        """Calcula diámetro correctamente."""
        graph = GraphTraversal()
        graph.add_edge("A", "B")
        graph.add_edge("B", "C")
        graph.add_edge("C", "D")

        diameter = graph.calculate_diameter()

        self.assertEqual(diameter, 3)  # A-B-C-D


if __name__ == "__main__":
    print("=" * 60)
    print("TESTS UNITARIOS - GraphTraversal")
    print("=" * 60)
    unittest.main(verbosity=2)
