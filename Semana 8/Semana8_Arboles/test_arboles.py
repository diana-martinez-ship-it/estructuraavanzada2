"""
Tests unitarios para Semana 8
BST, AVL, Huffman
"""

import unittest
from bst import BST
from avl import AVL
from huffman import Huffman


class TestBST(unittest.TestCase):
    """Tests para BST."""
    
    def test_insercion_y_busqueda(self):
        bst = BST()
        bst.insertar(50)
        bst.insertar(30)
        bst.insertar(70)
        
        self.assertTrue(bst.buscar(50))
        self.assertTrue(bst.buscar(30))
        self.assertFalse(bst.buscar(100))
    
    def test_inorden_ordenado(self):
        bst = BST()
        for v in [50, 30, 70, 20, 40]:
            bst.insertar(v)
        
        self.assertEqual(bst.inorden(), [20, 30, 40, 50, 70])
    
    def test_eliminar_hoja(self):
        bst = BST()
        for v in [50, 30, 70]:
            bst.insertar(v)
        
        bst.eliminar(30)
        self.assertEqual(bst.inorden(), [50, 70])
    
    def test_eliminar_un_hijo(self):
        bst = BST()
        for v in [50, 30, 70, 20]:
            bst.insertar(v)
        
        bst.eliminar(30)
        self.assertEqual(bst.inorden(), [20, 50, 70])
    
    def test_eliminar_dos_hijos(self):
        bst = BST()
        for v in [50, 30, 70, 20, 40, 60, 80]:
            bst.insertar(v)
        
        bst.eliminar(70)
        self.assertEqual(bst.inorden(), [20, 30, 40, 50, 60, 80])


class TestAVL(unittest.TestCase):
    """Tests para AVL."""
    
    def test_altura_balanceada(self):
        avl = AVL()
        for v in range(1, 16):  # Datos ordenados
            avl.insertar(v)
        
        # AVL debe tener altura logarítmica
        self.assertLessEqual(avl.altura(), 5)
    
    def test_rotacion_ll(self):
        avl = AVL()
        for v in [30, 20, 10]:
            avl.insertar(v)
        
        self.assertEqual(avl.altura(), 1)  # Balanceado
    
    def test_rotacion_lr(self):
        avl = AVL()
        for v in [30, 10, 20]:
            avl.insertar(v)
        
        self.assertEqual(avl.altura(), 1)
    
    def test_comparacion_bst(self):
        datos = list(range(1, 32))
        
        bst = BST()
        avl = AVL()
        
        for v in datos:
            bst.insertar(v)
            avl.insertar(v)
        
        # BST degenerado vs AVL balanceado
        self.assertGreater(bst.altura(), avl.altura())


class TestHuffman(unittest.TestCase):
    """Tests para Huffman."""
    
    def test_codificacion_decodificacion(self):
        texto = "ABRACADABRA"
        huff = Huffman()
        huff.construir_arbol(texto)
        
        codificado = huff.codificar(texto)
        decodificado = huff.decodificar(codificado)
        
        self.assertEqual(texto, decodificado)
    
    def test_compresion(self):
        texto = "AAAAABBBCC"
        huff = Huffman()
        huff.construir_arbol(texto)
        
        stats = huff.calcular_compresion(texto)
        
        # Debe haber compresión
        self.assertLess(stats['bits_huffman'], stats['bits_ascii'])
    
    def test_caracter_unico(self):
        texto = "AAAAAAA"
        huff = Huffman()
        huff.construir_arbol(texto)
        
        codificado = huff.codificar(texto)
        decodificado = huff.decodificar(codificado)
        
        self.assertEqual(texto, decodificado)
    
    def test_texto_largo(self):
        texto = "Lorem ipsum dolor sit amet, consectetur adipiscing elit."
        huff = Huffman()
        huff.construir_arbol(texto)
        
        codificado = huff.codificar(texto)
        decodificado = huff.decodificar(codificado)
        
        self.assertEqual(texto, decodificado)


if __name__ == "__main__":
    print("=" * 60)
    print("TESTS UNITARIOS - Semana 8")
    print("=" * 60)
    unittest.main(verbosity=2)
