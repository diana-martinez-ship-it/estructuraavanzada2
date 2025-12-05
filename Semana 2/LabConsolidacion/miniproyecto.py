def max_suma_memo(arr, n, memo=None):
    """
    Encuentra la suma máxima sin elementos adyacentes.
    Enfoque: Memoización (Top-Down).
    """
    if memo is None:
        memo = {}
        
    if n < 0:
        return 0
    if n == 0:
        return arr[0]
        
    if n in memo:
        return memo[n]
        
    # Opción 1: Incluir el elemento actual (y saltar el anterior)
    incluir = arr[n] + max_suma_memo(arr, n-2, memo)
    
    # Opción 2: Excluir el elemento actual (y tomar el mejor del anterior)
    excluir = max_suma_memo(arr, n-1, memo)
    
    res = max(incluir, excluir)
    memo[n] = res
    return res

def max_suma_tabla(arr):
    """
    Enfoque: Tabulación (Bottom-Up).
    """
    n = len(arr)
    if n == 0: return 0
    if n == 1: return arr[0]
    
    dp = [0] * n
    
    dp[0] = arr[0]
    dp[1] = max(arr[0], arr[1])
    
    for i in range(2, n):
        # max(incluir actual + anterior-anterior, excluir actual (tomar anterior))
        dp[i] = max(arr[i] + dp[i-2], dp[i-1])
        
    return dp[n-1]

if __name__ == "__main__":
    print("--- Test Mini-Proyecto ---")
    arr = [3, 2, 7, 10]
    # Opciones:
    # 3 + 7 = 10
    # 3 + 10 = 13 (Ganador)
    # 2 + 10 = 12
    
    print(f"Array: {arr}")
    
    res_memo = max_suma_memo(arr, len(arr)-1)
    print(f"Memo: {res_memo}")
    
    res_tabla = max_suma_tabla(arr)
    print(f"Tabla: {res_tabla}")
    
    assert res_memo == 13
    assert res_tabla == 13
    
    arr2 = [3, 2, 5, 10, 7]
    # 3 + 5 + 7 = 15
    # 3 + 10 = 13
    # 2 + 10 = 12
    # 2 + 7 = 9
    print(f"Array: {arr2}")
    print(f"Memo: {max_suma_memo(arr2, len(arr2)-1)}")
    print(f"Tabla: {max_suma_tabla(arr2)}")
    assert max_suma_tabla(arr2) == 15
    
    print("Tests pasados!")
