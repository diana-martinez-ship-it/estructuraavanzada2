"""
Semana 8 - Sistema de Indexación y Compresión
Módulo main.py

Integra BST/AVL (indexación) + Huffman (compresión).
Usa milpalabras.txt como texto fuente.

Autor: Curso de Estructuras de Datos Avanzadas
Fecha: 2025
"""

import os
import sys
from typing import Dict, List, Tuple
from collections import defaultdict

from bst import BST
from avl import AVL
from huffman import Huffman


class IndiceTexto:
    """
    Sistema de indexación de texto.
    Almacena palabras con sus posiciones (línea, columna).
    """
    
    def __init__(self, usar_avl: bool = True):
        """
        Args:
            usar_avl: True para AVL, False para BST
        """
        self.arbol = AVL() if usar_avl else BST()
        self.tipo = "AVL" if usar_avl else "BST"
        # Diccionario: palabra -> [(linea, columna), ...]
        self.posiciones: Dict[str, List[Tuple[int, int]]] = defaultdict(list)
        self.lineas: List[str] = []
    
    def indexar_texto(self, texto: str):
        """Indexa un texto completo."""
        self.lineas = texto.split('\n')
        
        for num_linea, linea in enumerate(self.lineas, 1):
            palabras = self._extraer_palabras(linea)
            for palabra, columna in palabras:
                palabra_lower = palabra.lower()
                self.arbol.insertar(palabra_lower)
                self.posiciones[palabra_lower].append((num_linea, columna))
    
    def _extraer_palabras(self, linea: str) -> List[Tuple[str, int]]:
        """Extrae palabras con sus posiciones de columna."""
        palabras = []
        palabra_actual = ""
        inicio_columna = 0
        
        for i, char in enumerate(linea):
            if char.isalnum():
                if not palabra_actual:
                    inicio_columna = i + 1
                palabra_actual += char
            else:
                if palabra_actual:
                    palabras.append((palabra_actual, inicio_columna))
                    palabra_actual = ""
        
        if palabra_actual:
            palabras.append((palabra_actual, inicio_columna))
        
        return palabras
    
    def buscar(self, palabra: str) -> List[Tuple[int, int]]:
        """Busca una palabra y retorna sus posiciones."""
        return self.posiciones.get(palabra.lower(), [])
    
    def mostrar_contexto(self, palabra: str, palabras_contexto: int = 5):
        """Muestra las líneas donde aparece la palabra."""
        posiciones = self.buscar(palabra)
        
        if not posiciones:
            print(f"  '{palabra}' no encontrada")
            return
        
        print(f"  '{palabra}' encontrada en {len(posiciones)} posiciones:")
        lineas_mostradas = set()
        
        for linea, columna in posiciones[:5]:  # Limitar a 5
            if linea not in lineas_mostradas:
                contenido = self.lineas[linea - 1][:60]
                print(f"    Línea {linea}: ...{contenido}...")
                lineas_mostradas.add(linea)
    
    def estadisticas(self) -> Dict:
        return {
            "tipo_arbol": self.tipo,
            "palabras_unicas": len(self.arbol),
            "altura_arbol": self.arbol.altura(),
            "total_ocurrencias": sum(len(p) for p in self.posiciones.values())
        }


class SistemaTexto:
    """Sistema integrado de indexación y compresión."""
    
    def __init__(self):
        self.texto_original = ""
        self.indice_bst = None
        self.indice_avl = None
        self.huffman = None
    
    def cargar_archivo(self, ruta: str):
        """Carga un archivo de texto."""
        with open(ruta, 'r', encoding='utf-8') as f:
            self.texto_original = f.read()
        print(f"Archivo cargado: {len(self.texto_original)} caracteres")
    
    def indexar(self):
        """Indexa el texto con BST y AVL."""
        print("\nIndexando con BST...")
        self.indice_bst = IndiceTexto(usar_avl=False)
        self.indice_bst.indexar_texto(self.texto_original)
        
        print("Indexando con AVL...")
        self.indice_avl = IndiceTexto(usar_avl=True)
        self.indice_avl.indexar_texto(self.texto_original)
    
    def comprimir(self):
        """Comprime el texto con Huffman."""
        print("\nComprimiendo con Huffman...")
        self.huffman = Huffman()
        self.huffman.construir_arbol(self.texto_original)
    
    def buscar_palabra(self, palabra: str):
        """Busca una palabra usando el índice AVL."""
        if self.indice_avl is None:
            print("Error: primero indexar el texto")
            return
        
        print(f"\nBuscando '{palabra}':")
        self.indice_avl.mostrar_contexto(palabra)
    
    def mostrar_comparacion(self):
        """Compara BST vs AVL."""
        if self.indice_bst is None or self.indice_avl is None:
            return
        
        stats_bst = self.indice_bst.estadisticas()
        stats_avl = self.indice_avl.estadisticas()
        
        print("\n" + "=" * 50)
        print("COMPARACIÓN BST vs AVL")
        print("=" * 50)
        print(f"{'Métrica':<25} {'BST':>10} {'AVL':>10}")
        print("-" * 50)
        print(f"{'Palabras únicas':<25} {stats_bst['palabras_unicas']:>10} {stats_avl['palabras_unicas']:>10}")
        print(f"{'Altura del árbol':<25} {stats_bst['altura_arbol']:>10} {stats_avl['altura_arbol']:>10}")
        print(f"{'Total ocurrencias':<25} {stats_bst['total_ocurrencias']:>10} {stats_avl['total_ocurrencias']:>10}")
    
    def mostrar_compresion(self):
        """Muestra estadísticas de compresión."""
        if self.huffman is None:
            return
        
        stats = self.huffman.calcular_compresion(self.texto_original)
        
        print("\n" + "=" * 50)
        print("ESTADÍSTICAS DE COMPRESIÓN HUFFMAN")
        print("=" * 50)
        print(f"Caracteres originales: {stats['caracteres']:,}")
        print(f"Caracteres únicos: {stats['caracteres_unicos']}")
        print(f"Bits ASCII (8 bits/char): {stats['bits_ascii']:,}")
        print(f"Bits Huffman: {stats['bits_huffman']:,}")
        print(f"Ratio de compresión: {stats['ratio']:.3f}")
        print(f"Ahorro: {stats['ahorro_porcentaje']:.1f}%")
    
    def guardar_comprimido(self, ruta: str):
        """Guarda el texto comprimido (simulado como texto binario)."""
        if self.huffman is None:
            print("Error: primero comprimir")
            return
        
        bits = self.huffman.codificar(self.texto_original)
        
        # Guardar como texto para demostración
        with open(ruta, 'w') as f:
            f.write(bits)
        
        print(f"\nArchivo comprimido guardado: {ruta}")
        print(f"  Tamaño original: {len(self.texto_original)} chars")
        print(f"  Bits guardados: {len(bits)}")


# ═══════════════════════════════════════════════════════════
# DEMO PRINCIPAL
# ═══════════════════════════════════════════════════════════

if __name__ == "__main__":
    print("=" * 60)
    print("SEMANA 8 - Sistema de Indexación y Compresión")
    print("=" * 60)
    
    # Ruta al archivo milpalabras.txt (dos niveles arriba)
    ruta_texto = os.path.join(os.path.dirname(__file__), "..", "..", "milpalabras.txt")
    
    sistema = SistemaTexto()
    
    # Cargar archivo
    try:
        sistema.cargar_archivo(ruta_texto)
    except FileNotFoundError:
        print(f"Archivo no encontrado: {ruta_texto}")
        print("Usando texto de prueba...")
        sistema.texto_original = """Lorem ipsum dolor sit amet, consectetur adipiscing elit.
Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.
Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris.
Duis aute irure dolor in reprehenderit in voluptate velit esse cillum.
Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia."""
    
    # Indexar
    sistema.indexar()
    
    # Comprimir
    sistema.comprimir()
    
    # Mostrar comparación BST vs AVL
    sistema.mostrar_comparacion()
    
    # Mostrar estadísticas de compresión
    sistema.mostrar_compresion()
    
    # Buscar algunas palabras
    print("\n" + "=" * 50)
    print("BÚSQUEDA DE PALABRAS")
    print("=" * 50)
    
    palabras_buscar = ["lorem", "ipsum", "dolor", "amet"]
    for palabra in palabras_buscar:
        sistema.buscar_palabra(palabra)
    
    # Guardar comprimido
    ruta_comprimido = os.path.join(os.path.dirname(__file__), "texto_comprimido.huff")
    sistema.guardar_comprimido(ruta_comprimido)
    
    print("\n" + "=" * 60)
    print("✅ Sistema completado!")
