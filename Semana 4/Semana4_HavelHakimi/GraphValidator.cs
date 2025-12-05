using System;
using System.Collections.Generic;
using System.Linq;

/// <summary>
/// Clase para validar propiedades de grafos.
/// Implementa el algoritmo de Havel-Hakimi para verificar secuencias gráficas.
/// Complejidad: O(n² log n) debido a reordenamientos en cada iteración.
/// </summary>
public static class GraphValidator
{
    /// <summary>
    /// Valida si una secuencia de grados es gráfica usando el Algoritmo de Havel-Hakimi.
    /// Una secuencia gráfica puede representar los grados de un grafo simple no dirigido.
    /// </summary>
    /// <param name="degrees">Lista de grados (enteros no negativos)</param>
    /// <returns>True si la secuencia es gráfica, False en caso contrario</returns>
    public static bool IsGraphicalSequence(List<int> degrees)
    {
        // Caso base: secuencia vacía es gráfica (grafo sin vértices)
        if (degrees == null || degrees.Count == 0)
            return true;

        // Crear copia para no modificar la lista original
        var seq = new List<int>(degrees);

        // Paso 1: Ordenar en orden no creciente (descendente)
        seq.Sort((a, b) => b.CompareTo(a));

        // Verificar que no hay valores negativos
        if (seq.Any(d => d < 0))
            return false;

        // Verificar suma par (condición necesaria para grafos no dirigidos)
        int sum = seq.Sum();
        if (sum % 2 != 0)
            return false;

        // Verificar que el máximo grado no exceda n-1
        if (seq[0] >= seq.Count)
            return false;

        // Algoritmo de Havel-Hakimi
        while (seq.Count > 0)
        {
            // Eliminar el primer elemento (mayor grado)
            int d1 = seq[0];
            seq.RemoveAt(0);

            // Si el mayor grado es 0, todos son cero → gráfica
            if (d1 == 0)
                return true;

            // Verificar que hay suficientes vértices para conectar
            if (d1 > seq.Count)
                return false;

            // Restar 1 de los siguientes d1 elementos
            for (int i = 0; i < d1; i++)
            {
                seq[i]--;
                // Si algún grado se vuelve negativo → no gráfica
                if (seq[i] < 0)
                    return false;
            }

            // CRÍTICO: Reordenar después de modificar
            seq.Sort((a, b) => b.CompareTo(a));
        }

        return true;
    }

    /// <summary>
    /// Muestra la traza paso a paso del algoritmo de Havel-Hakimi.
    /// Útil para propósitos educativos y depuración.
    /// </summary>
    public static bool IsGraphicalSequenceWithTrace(List<int> degrees)
    {
        Console.WriteLine($"\n{'='*50}");
        Console.WriteLine($"🔍 Traza de Havel-Hakimi para: [{string.Join(", ", degrees)}]");
        Console.WriteLine($"{'='*50}");

        if (degrees == null || degrees.Count == 0)
        {
            Console.WriteLine("✓ Secuencia vacía → Gráfica (grafo vacío)");
            return true;
        }

        var seq = new List<int>(degrees);
        seq.Sort((a, b) => b.CompareTo(a));

        int sum = seq.Sum();
        Console.WriteLine($"📊 Suma de grados: {sum} ({(sum % 2 == 0 ? "par ✓" : "impar ✗")})");
        Console.WriteLine($"📊 Máximo grado: {seq[0]}, n-1 = {seq.Count - 1}");

        if (sum % 2 != 0)
        {
            Console.WriteLine("✗ Suma impar → No es gráfica");
            return false;
        }

        if (seq[0] >= seq.Count)
        {
            Console.WriteLine($"✗ Máximo grado ({seq[0]}) >= n ({seq.Count}) → No es gráfica");
            return false;
        }

        int paso = 1;
        while (seq.Count > 0)
        {
            Console.WriteLine($"\n--- Paso {paso} ---");
            Console.WriteLine($"Secuencia actual: [{string.Join(", ", seq)}]");

            int d1 = seq[0];
            seq.RemoveAt(0);

            if (d1 == 0)
            {
                Console.WriteLine("✓ Todos los grados son cero → ¡Es Gráfica!");
                return true;
            }

            if (d1 > seq.Count)
            {
                Console.WriteLine($"✗ d1={d1} > elementos restantes ({seq.Count}) → No es gráfica");
                return false;
            }

            Console.WriteLine($"Eliminar d1={d1}, restar 1 de los siguientes {d1} elementos");

            for (int i = 0; i < d1; i++)
            {
                seq[i]--;
                if (seq[i] < 0)
                {
                    Console.WriteLine($"✗ Grado negativo detectado → No es gráfica");
                    return false;
                }
            }

            seq.Sort((a, b) => b.CompareTo(a));
            Console.WriteLine($"Después de restar y reordenar: [{string.Join(", ", seq)}]");
            paso++;
        }

        Console.WriteLine("\n✓ Secuencia reducida completamente → ¡Es Gráfica!");
        return true;
    }

    /// <summary>
    /// Verifica la consistencia de un grafo: suma de grados debe ser par.
    /// Para grafos no dirigidos, cada arista contribuye 2 al total de grados.
    /// </summary>
    public static bool ValidateConsistency(Dictionary<string, List<(string to, double weight)>> graph)
    {
        if (graph == null || graph.Count == 0)
            return true;

        int totalDegree = graph.Values.Sum(neighbors => neighbors.Count);
        
        // En grafo no dirigido: suma de grados = 2 * |aristas|, siempre par
        return totalDegree % 2 == 0;
    }

    /// <summary>
    /// Extrae la secuencia de grados de un grafo (ordenada descendentemente).
    /// Útil para validar el grafo del mapa urbano de Semana 3.
    /// </summary>
    public static List<int> ExtractDegreeSequence(Dictionary<string, List<(string to, double weight)>> graph)
    {
        if (graph == null || graph.Count == 0)
            return new List<int>();

        var degrees = graph.Keys
            .Select(v => graph[v].Count)
            .OrderByDescending(d => d)
            .ToList();

        return degrees;
    }
}
