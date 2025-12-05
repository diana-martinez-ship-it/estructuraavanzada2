def fibonacci_dp_correcto(n):
    """
    Versión corregida de fibonacci_dp_roto.
    """
    # Manejo de casos base para n pequeños
    if n <= 0: return 0 # O lo que se defina para F(0)
    if n == 1: return 1 # F(1) = 1
    
    # Error 1 corregido: Tamaño n + 1 para tener índice n
    dp = [0] * (n + 1)
    
    dp[0] = 0 # F(0)
    dp[1] = 1 # F(1)
    
    # Error 2 corregido: range hasta n + 1
    for i in range(2, n + 1):
        dp[i] = dp[i-1] + dp[i-2]
        
    # Error 3 corregido: Ahora dp[n] existe
    return dp[n]

if __name__ == "__main__":
    print("--- Test Ejercicio 4 ---")
    n = 5
    res = fibonacci_dp_correcto(n)
    print(f"Fib({n}) = {res}")
    # F(0)=0, F(1)=1, F(2)=1, F(3)=2, F(4)=3, F(5)=5
    assert res == 5
    print("Tests pasados!")
