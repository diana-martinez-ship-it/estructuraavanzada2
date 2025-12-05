using System;
using System.Collections.Generic;
using System.Diagnostics;

namespace TorresDeHanoi
{
    class Program
    {
        static void Main(string[] args)
        {
            Console.WriteLine("=== Torres de Hanoi: Recursivo vs Iterativo ===");
            
            // Demostración con n=3
            Console.WriteLine("\n--- Demostración (n=3) ---");
            Console.WriteLine("Recursivo:");
            var movesRec = HanoiRecursivo(3, 'A', 'C', 'B');
            foreach (var move in movesRec) Console.WriteLine(move);

            Console.WriteLine("\nIterativo:");
            var movesIter = HanoiIterativo(3, 'A', 'C', 'B');
            foreach (var move in movesIter) Console.WriteLine(move);

            // Benchmark
            Console.WriteLine("\n--- Benchmark ---");
            AnalisisComparativo(20); // n=20 es un buen punto para notar diferencias sin esperar demasiado
        }

        // --- Implementación Recursiva ---
        static List<string> HanoiRecursivo(int n, char origen, char destino, char auxiliar)
        {
            var moves = new List<string>();
            
            void Solve(int k, char from, char to, char aux)
            {
                if (k == 0) return;
                
                Solve(k - 1, from, aux, to);
                moves.Add($"{from} -> {to}");
                Solve(k - 1, aux, to, from);
            }
            
            Solve(n, origen, destino, auxiliar);
            return moves;
        }

        // --- Implementación Iterativa ---
        static List<string> HanoiIterativo(int n, char origen, char destino, char auxiliar)
        {
            var moves = new List<string>();

            // Si n es impar, el disco 1 va Origen -> Destino
            // Si n es par, el disco 1 va Origen -> Auxiliar
            
            // Ciclo Origen -> Destino -> Auxiliar -> Origen
            var cicloImpar = new (char from, char to)[] { (origen, destino), (destino, auxiliar), (auxiliar, origen) };
            
            // Ciclo Origen -> Auxiliar -> Destino -> Origen
            var cicloPar   = new (char from, char to)[] { (origen, auxiliar), (auxiliar, destino), (destino, origen) };
            
            var ciclo = (n % 2 == 1) ? cicloImpar : cicloPar;

            // Rastrear posición de cada disco
            var pos = new Dictionary<int, char>();
            for (int d = 1; d <= n; d++) pos[d] = origen;

            long total = (1L << n) - 1; // 2^n - 1
            int idxCiclo = 0;

            // Función para encontrar el disco superior en una torre
            int TopDisk(char peg)
            {
                int best = int.MaxValue;
                for (int d = 1; d <= n; d++)
                    if (pos[d] == peg) { best = d; break; }
                return best;
            }

            // Función para hacer movimiento legal entre dos torres
            void MoverLegal(char p1, char p2)
            {
                int top1 = TopDisk(p1), top2 = TopDisk(p2);
                
                // Si p1 está vacía, mover de p2 a p1
                if (top1 == int.MaxValue)
                {
                    pos[top2] = p1;
                    moves.Add($"{p2} -> {p1}");
                }
                // Si p2 está vacía, mover de p1 a p2
                else if (top2 == int.MaxValue)
                {
                    pos[top1] = p2;
                    moves.Add($"{p1} -> {p2}");
                }
                // Si ambas tienen discos, mover el más pequeño sobre el más grande
                else if (top1 < top2)
                {
                    pos[top1] = p2;
                    moves.Add($"{p1} -> {p2}");
                }
                else
                {
                    pos[top2] = p1;
                    moves.Add($"{p2} -> {p1}");
                }
            }

            for (long move = 1; move <= total; move++)
            {
                if (move % 2 == 1)
                {
                    // Movimientos impares: mover disco más pequeño
                    var (from, to) = ciclo[idxCiclo];
                    idxCiclo = (idxCiclo + 1) % 3;
                    pos[1] = to;
                    moves.Add($"{from} -> {to}");
                }
                else
                {
                    // Movimientos pares: único movimiento legal sin disco pequeño
                    // Identificar las dos torres que NO tienen el disco 1
                    char pegWith1 = pos[1];
                    char pX = ' ', pY = ' ';
                    
                    if (pegWith1 == origen) { pX = auxiliar; pY = destino; }
                    else if (pegWith1 == auxiliar) { pX = origen; pY = destino; }
                    else { pX = origen; pY = auxiliar; }

                    MoverLegal(pX, pY);
                }
            }

            return moves;
        }

        // --- Benchmark ---
        static void AnalisisComparativo(int n)
        {
            const int Warmups = 1;
            const int Runs = 5;
            var sw = new Stopwatch();
            
            Console.WriteLine($"Iniciando benchmark para n={n}...");

            // Warm-up
            for (int i = 0; i < Warmups; i++)
            {
                _ = HanoiRecursivo(n, 'A', 'C', 'B');
                _ = HanoiIterativo(n, 'A', 'C', 'B');
            }
            
            long ticksRec = 0, ticksIte = 0;
            
            // Medir recursivo
            for (int r = 0; r < Runs; r++)
            {
                sw.Restart();
                _ = HanoiRecursivo(n, 'A', 'C', 'B');
                sw.Stop();
                ticksRec += sw.ElapsedTicks;
            }

            // Medir iterativo
            for (int r = 0; r < Runs; r++)
            {
                sw.Restart();
                _ = HanoiIterativo(n, 'A', 'C', 'B');
                sw.Stop();
                ticksIte += sw.ElapsedTicks;
            }

            double avgRecMs = (ticksRec / (double)Runs) / TimeSpan.TicksPerMillisecond;
            double avgIteMs = (ticksIte / (double)Runs) / TimeSpan.TicksPerMillisecond;

            Console.WriteLine($"Promedio Recursivo: {avgRecMs:F4} ms");
            Console.WriteLine($"Promedio Iterativo: {avgIteMs:F4} ms");
            Console.WriteLine($"Diferencia: {Math.Abs(avgRecMs - avgIteMs):F4} ms");
        }
    }
}
