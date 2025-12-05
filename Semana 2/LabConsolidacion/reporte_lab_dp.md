# Reporte Laboratorio de Consolidación: DP Paso a Paso

## Ejercicio 1: Detección de Patrones

### Análisis de Árboles de Llamadas (n=4)

#### Función A: Tribonacci
`misterio_A(n) = misterio_A(n-1) + misterio_A(n-2) + misterio_A(n-3)`

Para `n=4`:
- `A(4)` llama a:
    - `A(3)`
        - `A(2)` (Base: 1)
        - `A(1)` (Base: 1)
        - `A(0)` (Base: 0)
    - `A(2)` (Base: 1)
    - `A(1)` (Base: 1)

**Repeticiones:**
- `A(2)` se calcula 2 veces.
- `A(1)` se calcula 2 veces.

**Conclusión:** Tiene subproblemas repetidos. **Se beneficiaría de DP.**

#### Función B: Suma acumulativa
`misterio_B(n) = misterio_B(n-1) + n`

Para `n=4`:
- `B(4)` llama a `B(3)`
    - `B(3)` llama a `B(2)`
        - `B(2)` llama a `B(1)` (Base: 1)

**Repeticiones:**
- No hay ramificaciones múltiples, es una cadena lineal.
- Cada valor se calcula una sola vez.

**Conclusión:** No tiene subproblemas repetidos. **No necesita DP** (es recursión simple o iteración).

#### Función C: Factorial
`misterio_C(n) = n * misterio_C(n-1)`

Para `n=4`:
- `C(4)` llama a `C(3)`
    - `C(3)` llama a `C(2)`
        - `C(2)` llama a `C(1)` (Base: 1)

**Repeticiones:**
- Igual que la función B, es lineal.

**Conclusión:** No tiene subproblemas repetidos. **No necesita DP.**

---

## Ejercicio 2: Transformación Guiada

### Reflexión sobre repeticiones
En la versión ingenua de `formas(n)`, para calcular `formas(4)`:
- `formas(4) = formas(3) + formas(2)`
- `formas(3) = formas(2) + formas(1)`

Aquí se ve claramente que `formas(2)` se necesita para `formas(4)` Y TAMBIÉN para `formas(3)`.
Sin memoización, el árbol crece exponencialmente. Con memoización o tabla, se vuelve lineal `O(n)`.

---

## Ejercicio 3: El Cambio de Monedas Simplificado

### Tabla Manual

| n | Combinación óptima | Número de monedas |
|---|---|---|
| 1 | 1 | 1 |
| 2 | 1+1 | 2 |
| 3 | 3 | 1 |
| 4 | 4 | 1 |
| 5 | 4+1 (o 1+4) | 2 |
| 6 | 3+3 | 2 |

### Explicación de la Recurrencia
`min_monedas(n) = 1 + min(min_monedas(n-c) for c in coins)`

El `+1` representa la moneda que estamos eligiendo en este paso. Luego, buscamos la mejor solución para el monto restante `n-c`. Al probar todas las monedas posibles y quedarnos con el mínimo, garantizamos la optimalidad.

---

## Ejercicio 4: Debugging DP

### Análisis de Errores

1.  **Error 1 (Tamaño de array):** `dp = [0] * n`.
    -   Si queremos acceder al índice `n` (para retornar `dp[n]`), el array necesita tener tamaño `n + 1`. Con tamaño `n`, los índices van de `0` a `n-1`.
2.  **Error 2 (Rango del bucle):** `range(2, n)`.
    -   En Python, `range(a, b)` va hasta `b-1`. Si queremos llenar hasta `dp[n]`, necesitamos `range(2, n + 1)`.
3.  **Error 3 (Acceso fuera de límites):** `return dp[n]`.
    -   Consecuencia del Error 1. Además, si `n=0`, `dp[1] = 1` daría error de índice si no se maneja el caso base `n=0` o `n=1` antes de crear el array o asignar valores fijos.

---

## Ejercicio 5: Mini-Proyecto (Suma Máxima Sin Adyacentes)

### Enfoque Elegido
He implementado ambas soluciones: **Memoización (Top-Down)** y **Tabulación (Bottom-Up)**.

### Comparación
-   **Memoización:** Es más intuitiva si vienes de pensar en la recurrencia recursiva (`max(incluir, excluir)`). Solo calcula los estados necesarios (aunque en este problema lineal se calculan todos de todas formas). Tiene el overhead de la recursión.
-   **Tabulación:** Es más eficiente en espacio si se optimiza (solo necesitamos guardar los últimos 2 valores, no todo el array). Es iterativa y evita el límite de recursión de Python.

**Preferencia:**
Para este problema específico, prefiero la **Tabulación** con optimización de espacio (aunque en el código entregado usé un array completo para claridad). Es muy limpia: `dp[i] = max(dp[i-1], arr[i] + dp[i-2])`.
