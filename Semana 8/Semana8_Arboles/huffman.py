"""
Semana 8 - Codificación Huffman
Módulo huffman.py

Compresión de texto con árbol de Huffman.

Autor: Curso de Estructuras de Datos Avanzadas
Fecha: 2025
"""

import heapq
from collections import Counter
from typing import Dict, Optional


class NodoHuffman:
    """Nodo del árbol de Huffman."""
    
    def __init__(self, caracter: Optional[str], frecuencia: int):
        self.caracter = caracter  # None para nodos internos
        self.frecuencia = frecuencia
        self.izquierdo: Optional['NodoHuffman'] = None
        self.derecho: Optional['NodoHuffman'] = None
    
    def __lt__(self, otro):
        return self.frecuencia < otro.frecuencia
    
    def es_hoja(self) -> bool:
        return self.izquierdo is None and self.derecho is None


class Huffman:
    """
    Implementación de codificación Huffman.
    
    Asigna códigos binarios más cortos a caracteres más frecuentes.
    
    Complejidad:
        - Construcción: O(n log n) donde n = caracteres únicos
        - Codificación: O(m) donde m = longitud del texto
        - Decodificación: O(m)
    """
    
    def __init__(self):
        self.raiz: Optional[NodoHuffman] = None
        self.codigos: Dict[str, str] = {}
        self.codigos_inversos: Dict[str, str] = {}
    
    def construir_arbol(self, texto: str):
        """Construye el árbol de Huffman a partir de un texto."""
        frecuencias = Counter(texto)
        
        if len(frecuencias) == 0:
            return
        
        # Caso especial: un solo carácter
        if len(frecuencias) == 1:
            char = list(frecuencias.keys())[0]
            self.raiz = NodoHuffman(char, frecuencias[char])
            self.codigos[char] = '0'
            self.codigos_inversos['0'] = char
            return
        
        # Cola de prioridad con nodos hoja
        heap = []
        for caracter, freq in frecuencias.items():
            heapq.heappush(heap, NodoHuffman(caracter, freq))
        
        # Construir árbol combinando nodos
        while len(heap) > 1:
            izq = heapq.heappop(heap)
            der = heapq.heappop(heap)
            
            padre = NodoHuffman(None, izq.frecuencia + der.frecuencia)
            padre.izquierdo = izq
            padre.derecho = der
            
            heapq.heappush(heap, padre)
        
        self.raiz = heap[0]
        self._generar_codigos(self.raiz, "")
    
    def _generar_codigos(self, nodo: Optional[NodoHuffman], codigo: str):
        """Genera códigos binarios recorriendo el árbol."""
        if nodo is None:
            return
        
        if nodo.es_hoja():
            self.codigos[nodo.caracter] = codigo
            self.codigos_inversos[codigo] = nodo.caracter
            return
        
        self._generar_codigos(nodo.izquierdo, codigo + "0")
        self._generar_codigos(nodo.derecho, codigo + "1")
    
    def codificar(self, texto: str) -> str:
        """Codifica un texto a binario."""
        return ''.join(self.codigos[c] for c in texto)
    
    def decodificar(self, bits: str) -> str:
        """Decodifica una cadena de bits."""
        # Caso especial: un solo carácter único
        if self.raiz and self.raiz.es_hoja():
            return self.raiz.caracter * len(bits)
        
        resultado = []
        nodo = self.raiz
        
        for bit in bits:
            if bit == '0':
                nodo = nodo.izquierdo
            else:
                nodo = nodo.derecho
            
            if nodo.es_hoja():
                resultado.append(nodo.caracter)
                nodo = self.raiz
        
        return ''.join(resultado)
    
    def mostrar_codigos(self):
        """Muestra la tabla de códigos."""
        print("\nTabla de códigos Huffman:")
        print("-" * 40)
        for char, codigo in sorted(self.codigos.items(), 
                                   key=lambda x: (len(x[1]), x[1])):
            display = char if char.isprintable() and char != ' ' else repr(char)
            print(f"  {display:>6}: {codigo:<15} ({len(codigo)} bits)")
    
    def calcular_compresion(self, texto: str) -> Dict:
        """Calcula estadísticas de compresión."""
        bits_original = len(texto) * 8
        bits_huffman = len(self.codificar(texto))
        
        ratio = bits_huffman / bits_original if bits_original > 0 else 0
        ahorro = (1 - ratio) * 100
        
        return {
            "caracteres": len(texto),
            "bits_ascii": bits_original,
            "bits_huffman": bits_huffman,
            "ratio": ratio,
            "ahorro_porcentaje": ahorro,
            "caracteres_unicos": len(self.codigos)
        }


# Demo
if __name__ == "__main__":
    print("=" * 60)
    print("SEMANA 8 - Codificación Huffman")
    print("=" * 60)
    
    texto = "ABRACADABRA"
    print(f"\nTexto: '{texto}'")
    
    huff = Huffman()
    huff.construir_arbol(texto)
    huff.mostrar_codigos()
    
    codificado = huff.codificar(texto)
    print(f"\nCodificado: {codificado}")
    print(f"Longitud: {len(codificado)} bits")
    
    decodificado = huff.decodificar(codificado)
    print(f"Decodificado: {decodificado}")
    
    assert texto == decodificado, "Error en codificación"
    print("✓ Verificación exitosa")
    
    stats = huff.calcular_compresion(texto)
    print(f"\nEstadísticas:")
    print(f"  ASCII: {stats['bits_ascii']} bits")
    print(f"  Huffman: {stats['bits_huffman']} bits")
    print(f"  Ahorro: {stats['ahorro_porcentaje']:.1f}%")
    
    print("\n" + "=" * 60)
    print("✅ Huffman funcionando correctamente!")
