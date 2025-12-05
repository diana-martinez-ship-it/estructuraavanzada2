"""
Semana 8 - Árbol Binario de Búsqueda (BST)
Módulo bst.py

Implementa BST con inserción, búsqueda y eliminación (3 casos).

Autor: Curso de Estructuras de Datos Avanzadas
Fecha: 2025
"""

from typing import Optional, List, Tuple


class NodoBST:
    """Nodo de un árbol binario de búsqueda."""
    
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo: Optional['NodoBST'] = None
        self.derecho: Optional['NodoBST'] = None


class BST:
    """
    Árbol Binario de Búsqueda.
    
    Propiedad BST: para todo nodo N, izquierdo < N < derecho.
    
    Complejidad:
        - Promedio: O(log n) para búsqueda, inserción, eliminación
        - Peor caso: O(n) si el árbol está degenerado
    """
    
    def __init__(self):
        self.raiz: Optional[NodoBST] = None
        self._size = 0
    
    def insertar(self, valor) -> bool:
        """
        Inserta un valor en el BST.
        No permite duplicados.
        
        Returns:
            True si se insertó, False si ya existía
        """
        if self.raiz is None:
            self.raiz = NodoBST(valor)
            self._size += 1
            return True
        
        return self._insertar_recursivo(self.raiz, valor)
    
    def _insertar_recursivo(self, nodo: NodoBST, valor) -> bool:
        if valor < nodo.valor:
            if nodo.izquierdo is None:
                nodo.izquierdo = NodoBST(valor)
                self._size += 1
                return True
            return self._insertar_recursivo(nodo.izquierdo, valor)
        elif valor > nodo.valor:
            if nodo.derecho is None:
                nodo.derecho = NodoBST(valor)
                self._size += 1
                return True
            return self._insertar_recursivo(nodo.derecho, valor)
        else:
            return False  # Duplicado
    
    def buscar(self, valor) -> bool:
        """Busca un valor en el BST."""
        return self._buscar_recursivo(self.raiz, valor) is not None
    
    def _buscar_recursivo(self, nodo: Optional[NodoBST], valor) -> Optional[NodoBST]:
        if nodo is None:
            return None
        
        if valor < nodo.valor:
            return self._buscar_recursivo(nodo.izquierdo, valor)
        elif valor > nodo.valor:
            return self._buscar_recursivo(nodo.derecho, valor)
        else:
            return nodo
    
    def eliminar(self, valor) -> bool:
        """
        Elimina un valor del BST.
        
        Casos:
        1. Hoja: simplemente eliminar
        2. Un hijo: reemplazar con el hijo
        3. Dos hijos: reemplazar con sucesor inorden
        """
        if self.raiz is None:
            return False
        
        self.raiz, eliminado = self._eliminar_recursivo(self.raiz, valor)
        if eliminado:
            self._size -= 1
        return eliminado
    
    def _eliminar_recursivo(self, nodo: Optional[NodoBST], valor) -> Tuple[Optional[NodoBST], bool]:
        if nodo is None:
            return None, False
        
        if valor < nodo.valor:
            nodo.izquierdo, eliminado = self._eliminar_recursivo(nodo.izquierdo, valor)
            return nodo, eliminado
        elif valor > nodo.valor:
            nodo.derecho, eliminado = self._eliminar_recursivo(nodo.derecho, valor)
            return nodo, eliminado
        else:
            # Encontramos el nodo a eliminar
            
            # Caso 1: Hoja
            if nodo.izquierdo is None and nodo.derecho is None:
                return None, True
            
            # Caso 2: Un solo hijo
            if nodo.izquierdo is None:
                return nodo.derecho, True
            if nodo.derecho is None:
                return nodo.izquierdo, True
            
            # Caso 3: Dos hijos - encontrar sucesor inorden
            sucesor = self._minimo(nodo.derecho)
            nodo.valor = sucesor.valor
            nodo.derecho, _ = self._eliminar_recursivo(nodo.derecho, sucesor.valor)
            return nodo, True
    
    def _minimo(self, nodo: NodoBST) -> NodoBST:
        """Encuentra el nodo con valor mínimo."""
        while nodo.izquierdo is not None:
            nodo = nodo.izquierdo
        return nodo
    
    # ========================================
    # RECORRIDOS
    # ========================================
    
    def inorden(self) -> List:
        """Recorrido inorden: izquierda → nodo → derecha (ordenado)."""
        resultado = []
        self._inorden_recursivo(self.raiz, resultado)
        return resultado
    
    def _inorden_recursivo(self, nodo: Optional[NodoBST], resultado: List):
        if nodo is not None:
            self._inorden_recursivo(nodo.izquierdo, resultado)
            resultado.append(nodo.valor)
            self._inorden_recursivo(nodo.derecho, resultado)
    
    def preorden(self) -> List:
        """Recorrido preorden: nodo → izquierda → derecha."""
        resultado = []
        self._preorden_recursivo(self.raiz, resultado)
        return resultado
    
    def _preorden_recursivo(self, nodo: Optional[NodoBST], resultado: List):
        if nodo is not None:
            resultado.append(nodo.valor)
            self._preorden_recursivo(nodo.izquierdo, resultado)
            self._preorden_recursivo(nodo.derecho, resultado)
    
    def postorden(self) -> List:
        """Recorrido postorden: izquierda → derecha → nodo."""
        resultado = []
        self._postorden_recursivo(self.raiz, resultado)
        return resultado
    
    def _postorden_recursivo(self, nodo: Optional[NodoBST], resultado: List):
        if nodo is not None:
            self._postorden_recursivo(nodo.izquierdo, resultado)
            self._postorden_recursivo(nodo.derecho, resultado)
            resultado.append(nodo.valor)
    
    # ========================================
    # UTILIDADES
    # ========================================
    
    def altura(self) -> int:
        """Calcula la altura del árbol."""
        return self._altura_recursivo(self.raiz)
    
    def _altura_recursivo(self, nodo: Optional[NodoBST]) -> int:
        if nodo is None:
            return -1
        return 1 + max(
            self._altura_recursivo(nodo.izquierdo),
            self._altura_recursivo(nodo.derecho)
        )
    
    def __len__(self) -> int:
        return self._size
    
    def __contains__(self, valor) -> bool:
        return self.buscar(valor)


# Demo
if __name__ == "__main__":
    print("=" * 60)
    print("SEMANA 8 - Árbol Binario de Búsqueda (BST)")
    print("=" * 60)
    
    bst = BST()
    valores = [50, 30, 70, 20, 40, 60, 80]
    
    print(f"\nInsertando: {valores}")
    for v in valores:
        bst.insertar(v)
    
    print(f"\nInorden (ordenado): {bst.inorden()}")
    print(f"Preorden: {bst.preorden()}")
    print(f"Postorden: {bst.postorden()}")
    print(f"Altura: {bst.altura()}")
    print(f"Tamaño: {len(bst)}")
    
    print(f"\nBuscar 40: {bst.buscar(40)}")
    print(f"Buscar 100: {bst.buscar(100)}")
    
    print(f"\nEliminando 70 (dos hijos)...")
    bst.eliminar(70)
    print(f"Inorden después: {bst.inorden()}")
    
    print("\n" + "=" * 60)
    print("✅ BST funcionando correctamente!")
