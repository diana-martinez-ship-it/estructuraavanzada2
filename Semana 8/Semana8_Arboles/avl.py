"""
Semana 8 - Árbol AVL (Adelson-Velsky y Landis)
Módulo avl.py

BST autobalanceado con rotaciones.

Autor: Curso de Estructuras de Datos Avanzadas
Fecha: 2025
"""

from typing import Optional, List, Tuple


class NodoAVL:
    """Nodo de un árbol AVL."""
    
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo: Optional['NodoAVL'] = None
        self.derecho: Optional['NodoAVL'] = None
        self.altura: int = 0


class AVL:
    """
    Árbol AVL - BST autobalanceado.
    
    Invariante: |altura(izq) - altura(der)| <= 1 para todo nodo.
    
    Complejidad garantizada: O(log n) para búsqueda, inserción, eliminación.
    """
    
    def __init__(self):
        self.raiz: Optional[NodoAVL] = None
        self._size = 0
    
    def _altura(self, nodo: Optional[NodoAVL]) -> int:
        """Retorna la altura del nodo o -1 si es None."""
        if nodo is None:
            return -1
        return nodo.altura
    
    def _actualizar_altura(self, nodo: NodoAVL):
        """Actualiza la altura de un nodo."""
        nodo.altura = 1 + max(self._altura(nodo.izquierdo), 
                              self._altura(nodo.derecho))
    
    def _factor_balance(self, nodo: Optional[NodoAVL]) -> int:
        """Calcula el factor de balance: altura(izq) - altura(der)."""
        if nodo is None:
            return 0
        return self._altura(nodo.izquierdo) - self._altura(nodo.derecho)
    
    # ========================================
    # ROTACIONES
    # ========================================
    
    def _rotar_derecha(self, y: NodoAVL) -> NodoAVL:
        """
        Rotación LL (derecha).
        
            y                 x
           / \               / \
          x   C    →        A   y
         / \                   / \
        A   B                 B   C
        """
        x = y.izquierdo
        B = x.derecho
        
        # Rotación
        x.derecho = y
        y.izquierdo = B
        
        # Actualizar alturas
        self._actualizar_altura(y)
        self._actualizar_altura(x)
        
        return x
    
    def _rotar_izquierda(self, x: NodoAVL) -> NodoAVL:
        """
        Rotación RR (izquierda).
        
          x                   y
         / \                 / \
        A   y      →        x   C
           / \             / \
          B   C           A   B
        """
        y = x.derecho
        B = y.izquierdo
        
        # Rotación
        y.izquierdo = x
        x.derecho = B
        
        # Actualizar alturas
        self._actualizar_altura(x)
        self._actualizar_altura(y)
        
        return y
    
    def _balancear(self, nodo: NodoAVL) -> NodoAVL:
        """Balancea el nodo si es necesario."""
        self._actualizar_altura(nodo)
        fb = self._factor_balance(nodo)
        
        # Caso LL: pesado a la izquierda-izquierda
        if fb > 1 and self._factor_balance(nodo.izquierdo) >= 0:
            return self._rotar_derecha(nodo)
        
        # Caso RR: pesado a la derecha-derecha
        if fb < -1 and self._factor_balance(nodo.derecho) <= 0:
            return self._rotar_izquierda(nodo)
        
        # Caso LR: izquierda-derecha
        if fb > 1 and self._factor_balance(nodo.izquierdo) < 0:
            nodo.izquierdo = self._rotar_izquierda(nodo.izquierdo)
            return self._rotar_derecha(nodo)
        
        # Caso RL: derecha-izquierda
        if fb < -1 and self._factor_balance(nodo.derecho) > 0:
            nodo.derecho = self._rotar_derecha(nodo.derecho)
            return self._rotar_izquierda(nodo)
        
        return nodo
    
    # ========================================
    # OPERACIONES
    # ========================================
    
    def insertar(self, valor) -> bool:
        """Inserta un valor en el AVL."""
        if self.buscar(valor):
            return False
        self.raiz = self._insertar_recursivo(self.raiz, valor)
        self._size += 1
        return True
    
    def _insertar_recursivo(self, nodo: Optional[NodoAVL], valor) -> NodoAVL:
        if nodo is None:
            return NodoAVL(valor)
        
        if valor < nodo.valor:
            nodo.izquierdo = self._insertar_recursivo(nodo.izquierdo, valor)
        elif valor > nodo.valor:
            nodo.derecho = self._insertar_recursivo(nodo.derecho, valor)
        else:
            return nodo  # Duplicado
        
        return self._balancear(nodo)
    
    def buscar(self, valor) -> bool:
        """Busca un valor en el AVL."""
        return self._buscar_recursivo(self.raiz, valor) is not None
    
    def _buscar_recursivo(self, nodo: Optional[NodoAVL], valor) -> Optional[NodoAVL]:
        if nodo is None:
            return None
        
        if valor < nodo.valor:
            return self._buscar_recursivo(nodo.izquierdo, valor)
        elif valor > nodo.valor:
            return self._buscar_recursivo(nodo.derecho, valor)
        else:
            return nodo
    
    def eliminar(self, valor) -> bool:
        """Elimina un valor del AVL."""
        if not self.buscar(valor):
            return False
        self.raiz = self._eliminar_recursivo(self.raiz, valor)
        self._size -= 1
        return True
    
    def _eliminar_recursivo(self, nodo: Optional[NodoAVL], valor) -> Optional[NodoAVL]:
        if nodo is None:
            return None
        
        if valor < nodo.valor:
            nodo.izquierdo = self._eliminar_recursivo(nodo.izquierdo, valor)
        elif valor > nodo.valor:
            nodo.derecho = self._eliminar_recursivo(nodo.derecho, valor)
        else:
            # Nodo encontrado
            if nodo.izquierdo is None:
                return nodo.derecho
            if nodo.derecho is None:
                return nodo.izquierdo
            
            # Dos hijos: buscar sucesor
            sucesor = self._minimo(nodo.derecho)
            nodo.valor = sucesor.valor
            nodo.derecho = self._eliminar_recursivo(nodo.derecho, sucesor.valor)
        
        return self._balancear(nodo)
    
    def _minimo(self, nodo: NodoAVL) -> NodoAVL:
        while nodo.izquierdo is not None:
            nodo = nodo.izquierdo
        return nodo
    
    # ========================================
    # RECORRIDOS
    # ========================================
    
    def inorden(self) -> List:
        resultado = []
        self._inorden_recursivo(self.raiz, resultado)
        return resultado
    
    def _inorden_recursivo(self, nodo: Optional[NodoAVL], resultado: List):
        if nodo is not None:
            self._inorden_recursivo(nodo.izquierdo, resultado)
            resultado.append(nodo.valor)
            self._inorden_recursivo(nodo.derecho, resultado)
    
    def altura(self) -> int:
        return self._altura(self.raiz)
    
    def __len__(self) -> int:
        return self._size
    
    def __contains__(self, valor) -> bool:
        return self.buscar(valor)


# Demo
if __name__ == "__main__":
    print("=" * 60)
    print("SEMANA 8 - Árbol AVL")
    print("=" * 60)
    
    # Comparar BST vs AVL con datos ordenados
    from bst import BST
    
    datos_ordenados = list(range(1, 16))
    print(f"\nInsertando datos ordenados: {datos_ordenados}")
    
    # BST
    bst = BST()
    for v in datos_ordenados:
        bst.insertar(v)
    
    # AVL
    avl = AVL()
    for v in datos_ordenados:
        avl.insertar(v)
    
    print(f"\nBST altura: {bst.altura()} (degenerado: O(n))")
    print(f"AVL altura: {avl.altura()} (balanceado: O(log n))")
    
    print(f"\nAVL inorden: {avl.inorden()}")
    
    # Test rotaciones
    print("\n--- Test de rotaciones ---")
    avl2 = AVL()
    for v in [30, 20, 25]:  # Caso LR
        avl2.insertar(v)
    print(f"LR [30,20,25] → inorden: {avl2.inorden()}, altura: {avl2.altura()}")
    
    avl3 = AVL()
    for v in [10, 20, 15]:  # Caso RL
        avl3.insertar(v)
    print(f"RL [10,20,15] → inorden: {avl3.inorden()}, altura: {avl3.altura()}")
    
    print("\n" + "=" * 60)
    print("✅ AVL funcionando correctamente!")
