using System;
using System.Collections.Generic;

namespace PuenteDP
{
    class Program
    {
        static void Main(string[] args)
        {
            Console.WriteLine("=== Puente a DP: Subir Escaleras ===");

            int n = 10;
            Console.WriteLine($"\nCalculando formas de subir {n} escalones (pasos de 1 o 2):");
            
            // Standard Recursive with Memo
            memoStandard.Clear();
            long waysMemo = EscalerasMemo(n);
            Console.WriteLine($"Recursivo (Memo): {waysMemo}");

            // Standard Bottom-Up
            long waysTable = EscalerasTabla(n);
            Console.WriteLine($"Iterativo (Tabla): {waysTable}");

            // Challenge
            Console.WriteLine($"\n--- RETO: Pasos de 1, 2 o 3 ---");
            Console.WriteLine($"Calculando formas de subir {n} escalones (pasos de 1, 2 o 3):");
            
            memoChallenge.Clear();
            long waysChallenge = EscalerasReto(n);
            Console.WriteLine($"Formas (Reto): {waysChallenge}");
        }

        // --- Standard: 1 or 2 steps ---
        
        static Dictionary<int, long> memoStandard = new Dictionary<int, long>();

        static long EscalerasMemo(int n)
        {
            if (n <= 1) return 1;
            if (memoStandard.ContainsKey(n)) return memoStandard[n];

            long result = EscalerasMemo(n - 1) + EscalerasMemo(n - 2);
            memoStandard[n] = result;
            return result;
        }

        static long EscalerasTabla(int n)
        {
            if (n <= 1) return 1;
            
            long[] dp = new long[n + 1];
            dp[0] = 1; // Base case: 0 steps -> 1 way (do nothing)
            dp[1] = 1; // Base case: 1 step -> 1 way

            for (int i = 2; i <= n; i++)
            {
                dp[i] = dp[i - 1] + dp[i - 2];
            }

            return dp[n];
        }

        // --- Challenge: 1, 2, or 3 steps ---

        static Dictionary<int, long> memoChallenge = new Dictionary<int, long>();

        static long EscalerasReto(int n)
        {
            // Caso base: 0 escalones = 1 forma (estar ahí)
            if (n == 0) return 1;
            // Caso base: negativos = 0 formas (imposible)
            if (n < 0) return 0;

            if (memoChallenge.ContainsKey(n)) return memoChallenge[n];

            // Recurrencia: f(n) = f(n-1) + f(n-2) + f(n-3)
            long result = EscalerasReto(n - 1) + EscalerasReto(n - 2) + EscalerasReto(n - 3);
            
            memoChallenge[n] = result;
            return result;
        }
    }
}
