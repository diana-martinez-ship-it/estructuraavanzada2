# Reporte: Torres de Hanoi

## Actividad 1: Casos Base

**n = 1 disco:**
- Movimientos: A → C
- Total: **1 movimiento**

**n = 2 discos:**
- Movimientos: A → B, A → C, B → C
- Total: **3 movimientos**

**n = 3 discos:**
- Movimientos:
  1. A → C
  2. A → B
  3. C → B
  4. A → C
  5. B → A
  6. B → C
  7. A → C
- Total: **7 movimientos**

## Pregunta Inicial

**¿Cuántos movimientos mínimos necesitas para n=3 discos?**
7 movimientos.

**¿Y para n=4 discos?**
15 movimientos.

**¿Existe un patrón?**
Sí, el número de movimientos es $2^n - 1$.
- n=1: $2^1 - 1 = 1$
- n=2: $2^2 - 1 = 3$
- n=3: $2^3 - 1 = 7$
- n=4: $2^4 - 1 = 15$

## Reflexión: Recursividad vs Iteración

La solución **recursiva** es mucho más intuitiva y elegante para este problema. Se basa directamente en la definición inductiva de la solución: "para mover n discos, mueve n-1 al auxiliar, mueve el grande al destino, y luego mueve los n-1 del auxiliar al destino". El código es conciso y fácil de verificar.

La solución **iterativa**, en cambio, requiere simular la pila de llamadas o descubrir patrones matemáticos no obvios (como el movimiento cíclico del disco más pequeño dependiendo de la paridad de n, y el movimiento forzado de los otros discos). Es más compleja de implementar y más propensa a errores ("bug-prone"), aunque tiene la ventaja de no usar espacio de pila del sistema (evitando StackOverflowException para n muy grandes, aunque el tiempo de ejecución $O(2^n)$ sigue siendo el limitante principal).

En términos de rendimiento, ambas tienen complejidad temporal $O(2^n)$, pero la recursiva suele ser ligeramente más rápida en C# debido a optimizaciones del compilador y menor overhead de gestión de estructuras de datos auxiliares (como el diccionario y listas usadas en mi implementación iterativa para claridad).
