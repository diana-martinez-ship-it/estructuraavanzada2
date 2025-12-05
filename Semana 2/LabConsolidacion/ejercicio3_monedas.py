def min_monedas(n, monedas=[1, 3, 4]):
    """
    Calcula el número mínimo de monedas para formar n centavos.
    Usando DP Bottom-Up.
    """
    # Casos base
    if n == 0: return 0
    if n < 0: return float('inf')
    
    # Crear tabla DP
    # dp[i] almacenará el min monedas para formar i
    # Inicializamos con infinito porque buscamos un mínimo
    dp = [float('inf')] * (n + 1)
    dp[0] = 0  # 0 monedas para formar 0
    
    # Llenar tabla
    for i in range(1, n + 1):
        for moneda in monedas:
            if i >= moneda:
                # Si puedo usar esta moneda, veo si mejora mi solución actual
                # 1 (usar esta moneda) + dp[i - moneda] (mejor solución para el resto)
                dp[i] = min(dp[i], 1 + dp[i - moneda])
    
    return dp[n] if dp[n] != float('inf') else -1

if __name__ == "__main__":
    print("--- Test Ejercicio 3 ---")
    # Casos de prueba manuales
    test_cases = [
        (1, 1),   # 1
        (2, 2),   # 1+1
        (3, 1),   # 3
        (4, 1),   # 4
        (5, 2),   # 4+1
        (6, 2),   # 3+3 (mejor que 4+1+1)
    ]
    
    for val, expected in test_cases:
        res = min_monedas(val)
        print(f"n={val}, Esperado={expected}, Obtenido={res}")
        assert res == expected
    
    print("Tests pasados!")
