# Reporte: Puente a Programación Dinámica

## El Reto: Subir Escaleras (1, 2 o 3 pasos)

### Planteamiento del Problema
Modificar el problema original para permitir subir **1, 2 o 3 escalones** a la vez.

### Relación de Recurrencia
Para llegar al escalón $n$, podemos haber venido desde:
1. El escalón $n-1$ (dando un salto de 1)
2. El escalón $n-2$ (dando un salto de 2)
3. El escalón $n-3$ (dando un salto de 3)

Por lo tanto, la fórmula es:
$$f(n) = f(n-1) + f(n-2) + f(n-3)$$

### Casos Base
Para que la recursión funcione, necesitamos definir los casos base correctamente:
- **n = 0**: 1 forma (ya estamos en el suelo/meta, no hacemos nada).
- **n < 0**: 0 formas (no podemos saltar desde "bajo tierra").

Alternativamente, podemos definir los primeros valores positivos:
- **n = 1**: 1 forma (1)
- **n = 2**: 2 formas (1+1, 2)
- **n = 3**: 4 formas (1+1+1, 1+2, 2+1, 3)

### Verificación Manual (n=4)
Usando la fórmula:
$f(4) = f(3) + f(2) + f(1)$
$f(4) = 4 + 2 + 1 = 7$ formas.

Las 7 formas son:
1. 1+1+1+1
2. 1+1+2
3. 1+2+1
4. 2+1+1
5. 2+2
6. 1+3
7. 3+1

### Implementación
La solución se ha implementado en `Program.cs` usando memoización para eficiencia. La complejidad temporal es $O(n)$ ya que calculamos cada estado una sola vez, y la espacial es $O(n)$ para la tabla de memoria (o pila de recursión).
