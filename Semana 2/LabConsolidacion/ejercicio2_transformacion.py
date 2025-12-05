def formas_ingenuo(n):
    """
    Calcula de cuántas formas se puede formar n usando sumas de 1 y 2.
    Versión recursiva ingenua.
    """
    # Casos base
    if n <= 0: return 1 # Asumimos que hay 1 forma de formar 0 (no hacer nada) o manejamos negativos como 0 si fuera estricto, pero para n=0 es 1.
                        # Nota: El enunciado dice "n=3 -> 1+1+1, 1+2, 2+1".
                        # Si n=1 -> 1 (1 forma)
                        # Si n=2 -> 1+1, 2 (2 formas)
                        # Si n=0 -> 1 (convención usual)
    if n == 1: return 1
    
    # Relación: formas(n) = formas(n-1) + formas(n-2)
    # Es equivalente a Fibonacci
    return formas_ingenuo(n-1) + formas_ingenuo(n-2)

def formas_memo(n, memo=None):
    """
    Versión con memoización.
    """
    if memo is None:
        memo = {}
        
    # Casos base
    if n <= 0: return 1
    if n == 1: return 1
    
    # ¿Ya lo calculé antes?
    if n in memo:
        return memo[n]
    
    # Calcularlo y guardarlo
    resultado = formas_memo(n-1, memo) + formas_memo(n-2, memo)
    memo[n] = resultado
    return resultado

def formas_tabla(n):
    """
    Versión bottom-up (tabulación).
    """
    if n <= 1: return 1
    
    # Crear tabla
    # dp[i] almacenará formas(i)
    dp = [0] * (n + 1)
    
    # Casos base
    dp[0] = 1
    dp[1] = 1
    
    # Llenar tabla iterativamente
    for i in range(2, n + 1):
        dp[i] = dp[i-1] + dp[i-2]
    
    return dp[n]

if __name__ == "__main__":
    print("--- Test Ejercicio 2 ---")
    n = 4
    print(f"n={n}")
    print(f"Ingenuo: {formas_ingenuo(n)}")
    print(f"Memo:    {formas_memo(n)}")
    print(f"Tabla:   {formas_tabla(n)}")
    
    assert formas_ingenuo(n) == 5
    assert formas_memo(n) == 5
    assert formas_tabla(n) == 5
    print("Tests pasados!")
