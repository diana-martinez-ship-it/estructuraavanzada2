"""
Test Suite para Havel-Hakimi
Semana 4 - Estructuras de Datos Avanzadas

Este archivo contiene pruebas unitarias para validar la implementación
del algoritmo de Havel-Hakimi.
"""

import unittest
from havel_hakimi import (
    is_graphical_sequence,
    validate_consistency,
    extract_degree_sequence
)


class TestHavelHakimi(unittest.TestCase):
    """Pruebas para el algoritmo de Havel-Hakimi."""
    
    # ═══════════════════════════════════════════════════════════
    # CASOS OFICIALES DEL DOCUMENTO (10 casos)
    # ═══════════════════════════════════════════════════════════
    
    def test_01_caso_principal(self):
        """Caso 1: [4,3,3,2,2,2,1,1] - Suma=18, converge a ceros"""
        self.assertTrue(is_graphical_sequence([4, 3, 3, 2, 2, 2, 1, 1]))
    
    def test_02_ejemplo_basico(self):
        """Caso 2: [3,2,2,1] - Ejemplo del documento"""
        self.assertTrue(is_graphical_sequence([3, 2, 2, 1]))
    
    def test_03_n_seis(self):
        """Caso 3: [4,3,3,2,2,2] - n=6, suma=16"""
        self.assertTrue(is_graphical_sequence([4, 3, 3, 2, 2, 2]))
    
    def test_04_grafo_vacio(self):
        """Caso 4: [0,0,0,0] - Grafo sin aristas"""
        self.assertTrue(is_graphical_sequence([0, 0, 0, 0]))
    
    def test_05_k4_completo(self):
        """Caso 5: [3,3,3,3] - Grafo completo K₄"""
        self.assertTrue(is_graphical_sequence([3, 3, 3, 3]))
    
    def test_06_negativo_en_reduccion(self):
        """Caso 6: [3,3,3,1] - Reduce a [1,-1], negativo"""
        self.assertFalse(is_graphical_sequence([3, 3, 3, 1]))
    
    def test_07_estructura_imposible(self):
        """Caso 7: [5,5,4,3,2,1] - Estructura imposible"""
        self.assertFalse(is_graphical_sequence([5, 5, 4, 3, 2, 1]))
    
    def test_08_max_excede_n_menos_1(self):
        """Caso 8: [3,2,1] - max=3 > n-1=2"""
        self.assertFalse(is_graphical_sequence([3, 2, 1]))
    
    def test_09_estrella_valida_n7(self):
        """Caso 9: [6,1,1,1,1,1,1] - Estrella válida con 7 vértices (centro grado 6)"""
        # NOTA: El documento original indicaba esto como no gráfica, pero ES gráfica
        # Es un grafo estrella donde un nodo central se conecta con 6 hojas
        self.assertTrue(is_graphical_sequence([6, 1, 1, 1, 1, 1, 1]))
    
    def test_10_suma_impar(self):
        """Caso 10: [5,3,2,2,1] - Suma=13 impar"""
        self.assertFalse(is_graphical_sequence([5, 3, 2, 2, 1]))
    
    # ═══════════════════════════════════════════════════════════
    # CASOS ADICIONALES (EDGE CASES)
    # ═══════════════════════════════════════════════════════════
    
    def test_secuencia_vacia(self):
        """Secuencia vacía es gráfica (grafo sin vértices)"""
        self.assertTrue(is_graphical_sequence([]))
    
    def test_nodo_aislado(self):
        """Un solo nodo con grado 0"""
        self.assertTrue(is_graphical_sequence([0]))
    
    def test_arista_simple(self):
        """Dos nodos conectados: [1,1]"""
        self.assertTrue(is_graphical_sequence([1, 1]))
    
    def test_ciclo_hexagono(self):
        """Ciclo de 6 nodos (hexágono): [2,2,2,2,2,2]"""
        self.assertTrue(is_graphical_sequence([2, 2, 2, 2, 2, 2]))
    
    def test_estrella_valida(self):
        """Estrella válida: centro con 4 hojas [4,1,1,1,1]"""
        self.assertTrue(is_graphical_sequence([4, 1, 1, 1, 1]))
    
    def test_inmutabilidad(self):
        """Verificar que la lista original no se modifica"""
        original = [4, 3, 3, 2, 2, 2, 1, 1]
        copia = original.copy()
        is_graphical_sequence(original)
        self.assertEqual(original, copia)


class TestValidateConsistency(unittest.TestCase):
    """Pruebas para validación de consistencia."""
    
    def test_grafo_vacio(self):
        """Grafo vacío es consistente"""
        self.assertTrue(validate_consistency({}))
    
    def test_grafo_simple(self):
        """Grafo no dirigido simple es consistente"""
        graph = {
            "A": [("B", 1.0)],
            "B": [("A", 1.0)]
        }
        self.assertTrue(validate_consistency(graph))
    
    def test_mapa_urbano_semana3(self):
        """Mapa urbano de Semana 3 es consistente"""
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
        self.assertTrue(validate_consistency(urban_graph))


class TestExtractDegreeSequence(unittest.TestCase):
    """Pruebas para extracción de secuencia de grados."""
    
    def test_grafo_vacio(self):
        """Grafo vacío retorna secuencia vacía"""
        self.assertEqual(extract_degree_sequence({}), [])
    
    def test_orden_descendente(self):
        """Secuencia debe estar ordenada descendentemente"""
        graph = {
            "A": [("B", 1.0)],
            "B": [("A", 1.0), ("C", 1.0)],
            "C": [("B", 1.0)]
        }
        seq = extract_degree_sequence(graph)
        self.assertEqual(seq, sorted(seq, reverse=True))
    
    def test_mapa_urbano_semana3(self):
        """Secuencia correcta para mapa de Semana 3"""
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
        seq = extract_degree_sequence(urban_graph)
        self.assertEqual(seq, [2, 2, 2, 2, 2, 2, 1, 1])


if __name__ == "__main__":
    print("🧪 ══════════════════════════════════════════════════════════")
    print("   PRUEBAS UNITARIAS - HAVEL-HAKIMI")
    print("══════════════════════════════════════════════════════════ 🧪\n")
    
    # Ejecutar tests con verbosidad
    unittest.main(verbosity=2)
