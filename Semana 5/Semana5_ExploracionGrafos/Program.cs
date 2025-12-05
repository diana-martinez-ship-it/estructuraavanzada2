using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;

namespace Semana5_ExploracionGrafos
{
    class Program
    {
        static void Main(string[] args)
        {
            Console.OutputEncoding = System.Text.Encoding.UTF8;

            Console.WriteLine("🔍 ══════════════════════════════════════════════════════════");
            Console.WriteLine("   SEMANA 5 - ALGORITMOS DE EXPLORACIÓN: BFS y DFS");
            Console.WriteLine("   Análisis del Mapa Urbano");
            Console.WriteLine("══════════════════════════════════════════════════════════ 🔍\n");

            // 1. Analizar grafo de Semana 3 (8 zonas)
            AnalyzeUrbanMapSemana3();

            // 2. Demo con grafo de ejemplo
            DemonstrateBFSDFS();

            // 3. Detección de ciclos
            DemonstrateCycleDetection();

            // 4. Aplicación práctica: Análisis de accesibilidad
            DemonstrateAccessibilityAnalysis();

            Console.WriteLine("\n\n🎉 ¡Análisis completado!");
        }

        static void AnalyzeUrbanMapSemana3()
        {
            Console.WriteLine("🗺️  ANÁLISIS DEL MAPA URBANO (SEMANA 3)");
            Console.WriteLine("═══════════════════════════════════════════════════════════\n");

            var urban = new GraphTraversal(directed: false);

            // Reconstruir grafo de Semana 3 (edges_undirected.txt)
            urban.AddEdge("A", "B", 2.0);
            urban.AddEdge("A", "C", 3.0);
            urban.AddEdge("B", "D", 1.0);
            urban.AddEdge("C", "E", 4.0);
            urban.AddEdge("D", "F", 5.0);
            urban.AddEdge("E", "F", 2.0);
            urban.AddEdge("G", "H", 6.0);

            Console.WriteLine("📍 Grafo cargado: 8 zonas (A-H), 7 aristas");
            Console.WriteLine();

            // Componentes conectadas
            var components = urban.FindConnectedComponents();
            Console.WriteLine($"🔗 Componentes conectadas: {components.Count}");
            for (int i = 0; i < components.Count; i++)
            {
                Console.WriteLine($"   Componente {i + 1}: [{string.Join(", ", components[i].OrderBy(x => x))}]");
            }
            Console.WriteLine();

            // BFS desde A
            Console.WriteLine("📊 BFS desde zona A:");
            var bfsOrder = urban.BFS("A");
            Console.WriteLine($"   Orden de visita: {string.Join(" → ", bfsOrder)}");

            var distances = urban.BFSDistances("A");
            Console.WriteLine("   Distancias desde A:");
            foreach (var kvp in distances.OrderBy(x => x.Key))
            {
                Console.WriteLine($"      {kvp.Key}: {kvp.Value} aristas");
            }
            Console.WriteLine();

            // DFS desde A
            Console.WriteLine("📊 DFS desde zona A:");
            var dfsRec = urban.DFSRecursive("A");
            Console.WriteLine($"   Recursivo: {string.Join(" → ", dfsRec)}");

            var dfsIter = urban.DFSIterative("A");
            Console.WriteLine($"   Iterativo: {string.Join(" → ", dfsIter)}");
            Console.WriteLine();

            // Niveles BFS
            var levels = urban.BFSLevels("A");
            Console.WriteLine("📊 Nodos por nivel (desde A):");
            foreach (var level in levels.OrderBy(l => l.Key))
            {
                Console.WriteLine($"   Nivel {level.Key}: [{string.Join(", ", level.Value.OrderBy(x => x))}]");
            }
            Console.WriteLine();

            // Caminos más cortos
            Console.WriteLine("🛤️  Caminos más cortos desde A:");
            var targets = new[] { "D", "F", "E" };
            foreach (var target in targets)
            {
                var path = urban.BFSShortestPath("A", target);
                if (path != null)
                {
                    Console.WriteLine($"   A → {target}: {string.Join(" → ", path)} ({path.Count - 1} aristas)");
                }
            }
            Console.WriteLine();

            // Nodo más central (solo componente principal A-F)
            Console.WriteLine("🎯 Análisis de centralidad:");
            var mainComponent = new GraphTraversal(directed: false);
            mainComponent.AddEdge("A", "B", 2.0);
            mainComponent.AddEdge("A", "C", 3.0);
            mainComponent.AddEdge("B", "D", 1.0);
            mainComponent.AddEdge("C", "E", 4.0);
            mainComponent.AddEdge("D", "F", 5.0);
            mainComponent.AddEdge("E", "F", 2.0);

            var centrality = mainComponent.CalculateCentrality();
            Console.WriteLine("   Suma de distancias por nodo (menor = más central):");
            foreach (var kvp in centrality.OrderBy(x => x.Value))
            {
                Console.WriteLine($"      {kvp.Key}: {kvp.Value}");
            }

            var central = mainComponent.FindMostCentralNode();
            Console.WriteLine($"   🏆 Nodo más central: {central}");

            var diameter = mainComponent.CalculateDiameter();
            Console.WriteLine($"   📏 Diámetro del grafo: {diameter} aristas");
        }

        static void DemonstrateBFSDFS()
        {
            Console.WriteLine("\n\n📚 DEMOSTRACIÓN BFS vs DFS");
            Console.WriteLine("═══════════════════════════════════════════════════════════\n");

            var graph = new GraphTraversal(directed: false);

            // Grafo del documento HTML (A-G)
            graph.AddEdge("A", "B");
            graph.AddEdge("A", "C");
            graph.AddEdge("B", "D");
            graph.AddEdge("B", "E");
            graph.AddEdge("C", "F");
            graph.AddEdge("E", "G");

            Console.WriteLine("Grafo: A-B, A-C, B-D, B-E, C-F, E-G");
            Console.WriteLine();

            var bfs = graph.BFS("A");
            Console.WriteLine($"BFS desde A: {string.Join(" → ", bfs)}");
            Console.WriteLine("             (explora nivel por nivel)");

            var dfs = graph.DFSRecursive("A");
            Console.WriteLine($"DFS desde A: {string.Join(" → ", dfs)}");
            Console.WriteLine("             (explora en profundidad)");
            Console.WriteLine();

            // Tabla comparativa
            Console.WriteLine("📊 Tabla comparativa - Caminos desde A:");
            Console.WriteLine($"{"Destino",-10} {"BFS (más corto)",-25} {"Aristas"}");
            Console.WriteLine(new string('─', 50));

            var targets = new[] { "D", "E", "F", "G" };
            foreach (var target in targets)
            {
                var path = graph.BFSShortestPath("A", target);
                if (path != null)
                {
                    Console.WriteLine($"{target,-10} {string.Join(" → ", path),-25} {path.Count - 1}");
                }
            }
        }

        static void DemonstrateCycleDetection()
        {
            Console.WriteLine("\n\n🔄 DETECCIÓN DE CICLOS");
            Console.WriteLine("═══════════════════════════════════════════════════════════\n");

            // Grafo dirigido con ciclo
            var withCycle = new GraphTraversal(directed: true);
            withCycle.AddEdge("1", "2");
            withCycle.AddEdge("2", "3");
            withCycle.AddEdge("3", "1"); // Ciclo: 1→2→3→1
            withCycle.AddEdge("3", "4");

            Console.WriteLine("Grafo 1: 1→2, 2→3, 3→1, 3→4");
            Console.WriteLine($"¿Tiene ciclo? {(withCycle.HasCycleDirected() ? "SÍ ✓" : "NO")}");
            Console.WriteLine();

            // DAG (sin ciclo)
            var dag = new GraphTraversal(directed: true);
            dag.AddEdge("1", "2");
            dag.AddEdge("1", "3");
            dag.AddEdge("2", "4");
            dag.AddEdge("3", "4");

            Console.WriteLine("Grafo 2 (DAG): 1→2, 1→3, 2→4, 3→4");
            Console.WriteLine($"¿Tiene ciclo? {(dag.HasCycleDirected() ? "SÍ" : "NO ✓")}");

            var topoSort = dag.TopologicalSort();
            if (topoSort != null)
            {
                Console.WriteLine($"Orden topológico: {string.Join(" → ", topoSort)}");
            }
        }

        static void DemonstrateAccessibilityAnalysis()
        {
            Console.WriteLine("\n\n🏥 APLICACIÓN: ANÁLISIS DE ACCESIBILIDAD");
            Console.WriteLine("═══════════════════════════════════════════════════════════\n");

            // Simular red urbana con servicios esenciales
            var city = new GraphTraversal(directed: false);

            // Crear una red más densa
            city.AddEdge("Centro", "Norte");
            city.AddEdge("Centro", "Sur");
            city.AddEdge("Centro", "Este");
            city.AddEdge("Centro", "Oeste");
            city.AddEdge("Norte", "NorEste");
            city.AddEdge("Norte", "NorOeste");
            city.AddEdge("Sur", "SurEste");
            city.AddEdge("Sur", "SurOeste");
            city.AddEdge("Este", "NorEste");
            city.AddEdge("Oeste", "NorOeste");

            Console.WriteLine("📍 Red urbana simulada: 9 intersecciones");
            Console.WriteLine("🏥 Hospital ubicado en: Centro");
            Console.WriteLine();

            // Análisis de accesibilidad desde el hospital
            var distances = city.BFSDistances("Centro");
            var levels = city.BFSLevels("Centro");

            Console.WriteLine("📊 Accesibilidad al hospital:");
            foreach (var level in levels.OrderBy(l => l.Key))
            {
                int percentage = (level.Value.Count * 100) / distances.Count;
                Console.WriteLine($"   A {level.Key} intersecciones: [{string.Join(", ", level.Value)}] ({percentage}% de la ciudad)");
            }
            Console.WriteLine();

            // Calcular cobertura acumulada
            int total = distances.Count;
            int within2 = distances.Count(d => d.Value <= 2);
            Console.WriteLine($"📈 Cobertura:");
            Console.WriteLine($"   Dentro de 1 intersección: {distances.Count(d => d.Value <= 1) * 100 / total}%");
            Console.WriteLine($"   Dentro de 2 intersecciones: {within2 * 100 / total}%");
            Console.WriteLine($"   Dentro de 3 intersecciones: {distances.Count(d => d.Value <= 3) * 100 / total}%");
        }
    }
}
