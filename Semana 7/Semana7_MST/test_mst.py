"""
Tests unitarios para MST
Semana 7 - Estructuras de Datos Avanzadas
"""

import unittest
from mst import DSU, GraphMST, NetworkDesigner


class TestDSU(unittest.TestCase):
    """Tests para Union-Find."""
    
    def test_initial_disjoint(self):
        """Inicialmente cada elemento es su propio conjunto."""
        dsu = DSU(5)
        for i in range(5):
            self.assertEqual(dsu.find(i), i)
    
    def test_union(self):
        """Union une dos conjuntos correctamente."""
        dsu = DSU(5)
        
        self.assertTrue(dsu.union(0, 1))
        self.assertEqual(dsu.find(0), dsu.find(1))
    
    def test_union_same_set(self):
        """Union de elementos ya unidos retorna False."""
        dsu = DSU(5)
        
        dsu.union(0, 1)
        self.assertFalse(dsu.union(0, 1))
    
    def test_same_set(self):
        """same_set detecta si están en el mismo conjunto."""
        dsu = DSU(5)
        
        self.assertFalse(dsu.same_set(0, 1))
        dsu.union(0, 1)
        self.assertTrue(dsu.same_set(0, 1))
    
    def test_transitive_union(self):
        """Uniones transitivas funcionan correctamente."""
        dsu = DSU(5)
        
        dsu.union(0, 1)
        dsu.union(1, 2)
        
        self.assertTrue(dsu.same_set(0, 2))


class TestPrim(unittest.TestCase):
    """Tests para algoritmo de Prim."""
    
    def test_prim_simple(self):
        """Prim encuentra MST en grafo simple."""
        g = GraphMST(4)
        g.add_edge(0, 1, 10)
        g.add_edge(0, 2, 6)
        g.add_edge(0, 3, 5)
        g.add_edge(1, 3, 15)
        g.add_edge(2, 3, 4)
        
        edges, cost = g.prim_mst()
        
        self.assertEqual(cost, 19)  # 5 + 4 + 10
        self.assertEqual(len(edges), 3)  # V-1 aristas
    
    def test_prim_triangle(self):
        """Prim en triángulo elige dos aristas más baratas."""
        g = GraphMST(3)
        g.add_edge(0, 1, 1)
        g.add_edge(1, 2, 2)
        g.add_edge(0, 2, 10)
        
        _, cost = g.prim_mst()
        
        self.assertEqual(cost, 3)  # 1 + 2
    
    def test_prim_empty(self):
        """Prim con grafo vacío retorna lista vacía."""
        g = GraphMST(0)
        
        edges, cost = g.prim_mst()
        
        self.assertEqual(edges, [])
        self.assertEqual(cost, 0)
    
    def test_prim_single_node(self):
        """Prim con un solo nodo."""
        g = GraphMST(1)
        
        edges, cost = g.prim_mst()
        
        self.assertEqual(edges, [])
        self.assertEqual(cost, 0)


class TestKruskal(unittest.TestCase):
    """Tests para algoritmo de Kruskal."""
    
    def test_kruskal_simple(self):
        """Kruskal encuentra MST en grafo simple."""
        g = GraphMST(4)
        g.add_edge(0, 1, 10)
        g.add_edge(0, 2, 6)
        g.add_edge(0, 3, 5)
        g.add_edge(1, 3, 15)
        g.add_edge(2, 3, 4)
        
        edges, cost = g.kruskal_mst()
        
        self.assertEqual(cost, 19)
        self.assertEqual(len(edges), 3)
    
    def test_kruskal_cycle_detection(self):
        """Kruskal evita crear ciclos."""
        g = GraphMST(3)
        g.add_edge(0, 1, 1)
        g.add_edge(1, 2, 1)
        g.add_edge(0, 2, 1)  # Esta crearía ciclo
        
        edges, cost = g.kruskal_mst()
        
        self.assertEqual(len(edges), 2)  # Solo 2 aristas
        self.assertEqual(cost, 2)
    
    def test_kruskal_disconnected(self):
        """Kruskal con grafo desconectado genera bosque."""
        g = GraphMST(4)
        g.add_edge(0, 1, 5)
        g.add_edge(2, 3, 3)
        # No hay conexión entre {0,1} y {2,3}
        
        edges, cost = g.kruskal_mst()
        
        self.assertEqual(len(edges), 2)  # Dos componentes
        self.assertEqual(cost, 8)


class TestPrimVsKruskal(unittest.TestCase):
    """Tests que verifican que Prim y Kruskal dan mismo costo."""
    
    def test_same_cost_simple(self):
        """Prim y Kruskal dan mismo costo."""
        g = GraphMST(5)
        g.add_edge(0, 1, 2)
        g.add_edge(0, 3, 6)
        g.add_edge(1, 2, 3)
        g.add_edge(1, 3, 8)
        g.add_edge(1, 4, 5)
        g.add_edge(2, 4, 7)
        g.add_edge(3, 4, 9)
        
        _, prim_cost = g.prim_mst()
        _, kruskal_cost = g.kruskal_mst()
        
        self.assertEqual(prim_cost, kruskal_cost)
    
    def test_same_cost_urban(self):
        """Prim y Kruskal coinciden en mapa urbano."""
        g = GraphMST(6)
        g.add_edge(0, 1, 2)
        g.add_edge(0, 2, 3)
        g.add_edge(1, 3, 1)
        g.add_edge(1, 4, 4)
        g.add_edge(2, 4, 2.5)
        g.add_edge(3, 5, 5)
        g.add_edge(4, 5, 2)
        g.add_edge(2, 5, 6)
        
        _, prim_cost = g.prim_mst()
        _, kruskal_cost = g.kruskal_mst()
        
        self.assertEqual(prim_cost, kruskal_cost)


class TestNetworkDesigner(unittest.TestCase):
    """Tests para diseñador de redes."""
    
    def test_design_network(self):
        """NetworkDesigner diseña red correctamente."""
        net = NetworkDesigner()
        net.add_connection("A", "B", 5)
        net.add_connection("B", "C", 3)
        net.add_connection("A", "C", 10)
        
        result = net.design_sensor_network()
        
        self.assertTrue(result["costs_match"])
        self.assertEqual(result["prim_cost"], 8)
    
    def test_savings_analysis(self):
        """Análisis de ahorro es correcto."""
        net = NetworkDesigner()
        net.add_connection("A", "B", 10)
        net.add_connection("B", "C", 10)
        net.add_connection("A", "C", 10)
        
        result = net.design_sensor_network()
        
        self.assertEqual(result["savings"]["total_edges_weight"], 30)
        self.assertEqual(result["savings"]["mst_cost"], 20)


if __name__ == "__main__":
    print("=" * 60)
    print("TESTS UNITARIOS - MST")
    print("=" * 60)
    unittest.main(verbosity=2)
