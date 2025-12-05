using System;
using System.Collections.Generic;
using System.Linq;

namespace Semana5_ExploracionGrafos
{
    /// <summary>
    /// Estados de nodo para detección de ciclos en grafos dirigidos.
    /// </summary>
    public enum NodeState
    {
        NotVisited,   // Nodo no explorado
        InProgress,   // Nodo en proceso (en pila de recursión)
        Completed     // Nodo completamente procesado
    }

    /// <summary>
    /// Clase que implementa algoritmos de exploración y búsqueda en grafos.
    /// Incluye BFS, DFS (recursivo e iterativo), y aplicaciones prácticas.
    /// Complejidad temporal: O(V + E) para ambos algoritmos.
    /// </summary>
    public class GraphTraversal
    {
        private Dictionary<string, List<(string neighbor, double weight)>> adjacencyList;
        private bool isDirected;

        /// <summary>
        /// Constructor: inicializa el grafo.
        /// </summary>
        public GraphTraversal(bool directed = false)
        {
            adjacencyList = new Dictionary<string, List<(string, double)>>();
            isDirected = directed;
        }

        /// <summary>
        /// Agrega una arista al grafo.
        /// </summary>
        public void AddEdge(string u, string v, double weight = 1.0)
        {
            if (!adjacencyList.ContainsKey(u))
                adjacencyList[u] = new List<(string, double)>();
            if (!adjacencyList.ContainsKey(v))
                adjacencyList[v] = new List<(string, double)>();

            adjacencyList[u].Add((v, weight));

            if (!isDirected)
            {
                adjacencyList[v].Add((u, weight));
            }
        }

        /// <summary>
        /// Obtiene todos los vértices del grafo.
        /// </summary>
        public IEnumerable<string> GetVertices() => adjacencyList.Keys;

        /// <summary>
        /// Obtiene los vecinos de un nodo.
        /// </summary>
        public IEnumerable<(string neighbor, double weight)> GetNeighbors(string node)
        {
            return adjacencyList.TryGetValue(node, out var neighbors) 
                ? neighbors 
                : Enumerable.Empty<(string, double)>();
        }

        // ========================================
        // BÚSQUEDA EN AMPLITUD (BFS)
        // ========================================

        /// <summary>
        /// Realiza BFS desde un nodo inicial y retorna el orden de visita.
        /// Complejidad: O(V + E)
        /// </summary>
        public List<string> BFS(string start)
        {
            if (!adjacencyList.ContainsKey(start))
                throw new ArgumentException($"El nodo '{start}' no existe en el grafo");

            var visited = new HashSet<string>();
            var result = new List<string>();
            var queue = new Queue<string>();

            queue.Enqueue(start);
            visited.Add(start);

            while (queue.Count > 0)
            {
                string current = queue.Dequeue();
                result.Add(current);

                foreach (var (neighbor, _) in adjacencyList[current].OrderBy(n => n.neighbor))
                {
                    if (!visited.Contains(neighbor))
                    {
                        visited.Add(neighbor);
                        queue.Enqueue(neighbor);
                    }
                }
            }

            return result;
        }

        /// <summary>
        /// BFS que retorna distancias desde el nodo inicial.
        /// </summary>
        public Dictionary<string, int> BFSDistances(string start)
        {
            if (!adjacencyList.ContainsKey(start))
                throw new ArgumentException($"El nodo '{start}' no existe en el grafo");

            var distances = new Dictionary<string, int>();
            var queue = new Queue<string>();

            queue.Enqueue(start);
            distances[start] = 0;

            while (queue.Count > 0)
            {
                string current = queue.Dequeue();

                foreach (var (neighbor, _) in adjacencyList[current])
                {
                    if (!distances.ContainsKey(neighbor))
                    {
                        distances[neighbor] = distances[current] + 1;
                        queue.Enqueue(neighbor);
                    }
                }
            }

            return distances;
        }

        /// <summary>
        /// BFS que reconstruye el camino más corto de start a end.
        /// Retorna null si no hay camino.
        /// </summary>
        public List<string> BFSShortestPath(string start, string end)
        {
            if (!adjacencyList.ContainsKey(start) || !adjacencyList.ContainsKey(end))
                return null;

            var parent = new Dictionary<string, string>();
            var visited = new HashSet<string>();
            var queue = new Queue<string>();

            queue.Enqueue(start);
            visited.Add(start);
            parent[start] = null;

            bool found = false;

            while (queue.Count > 0 && !found)
            {
                string current = queue.Dequeue();

                if (current == end)
                {
                    found = true;
                    break;
                }

                foreach (var (neighbor, _) in adjacencyList[current])
                {
                    if (!visited.Contains(neighbor))
                    {
                        visited.Add(neighbor);
                        parent[neighbor] = current;
                        queue.Enqueue(neighbor);
                    }
                }
            }

            if (!found) return null;

            // Reconstruir camino desde end hasta start
            var path = new List<string>();
            string node = end;
            while (node != null)
            {
                path.Add(node);
                node = parent[node];
            }

            path.Reverse();
            return path;
        }

        /// <summary>
        /// Agrupa nodos por nivel de distancia desde el inicio.
        /// Útil para análisis de redes sociales (grados de separación).
        /// </summary>
        public Dictionary<int, List<string>> BFSLevels(string start)
        {
            var levels = new Dictionary<int, List<string>>();
            var distances = BFSDistances(start);

            foreach (var kvp in distances)
            {
                if (!levels.ContainsKey(kvp.Value))
                    levels[kvp.Value] = new List<string>();
                levels[kvp.Value].Add(kvp.Key);
            }

            return levels;
        }

        // ========================================
        // BÚSQUEDA EN PROFUNDIDAD (DFS)
        // ========================================

        /// <summary>
        /// DFS recursivo desde un nodo inicial.
        /// </summary>
        public List<string> DFSRecursive(string start)
        {
            if (!adjacencyList.ContainsKey(start))
                throw new ArgumentException($"El nodo '{start}' no existe en el grafo");

            var visited = new HashSet<string>();
            var result = new List<string>();

            DFSRecursiveHelper(start, visited, result);

            return result;
        }

        private void DFSRecursiveHelper(string node, HashSet<string> visited, List<string> result)
        {
            visited.Add(node);
            result.Add(node);

            foreach (var (neighbor, _) in adjacencyList[node].OrderBy(n => n.neighbor))
            {
                if (!visited.Contains(neighbor))
                {
                    DFSRecursiveHelper(neighbor, visited, result);
                }
            }
        }

        /// <summary>
        /// DFS iterativo usando pila explícita.
        /// Más seguro para grafos muy profundos (evita stack overflow).
        /// </summary>
        public List<string> DFSIterative(string start)
        {
            if (!adjacencyList.ContainsKey(start))
                throw new ArgumentException($"El nodo '{start}' no existe en el grafo");

            var visited = new HashSet<string>();
            var result = new List<string>();
            var stack = new Stack<string>();

            stack.Push(start);

            while (stack.Count > 0)
            {
                string current = stack.Pop();

                if (visited.Contains(current))
                    continue;

                visited.Add(current);
                result.Add(current);

                // Apilar vecinos en orden inverso para mantener orden alfabético
                var neighbors = adjacencyList[current].OrderByDescending(n => n.neighbor).ToList();

                foreach (var (neighbor, _) in neighbors)
                {
                    if (!visited.Contains(neighbor))
                    {
                        stack.Push(neighbor);
                    }
                }
            }

            return result;
        }

        // ========================================
        // APLICACIONES AVANZADAS
        // ========================================

        /// <summary>
        /// Detecta si existe un ciclo en un grafo DIRIGIDO usando DFS.
        /// </summary>
        public bool HasCycleDirected()
        {
            var state = new Dictionary<string, NodeState>();

            foreach (var node in adjacencyList.Keys)
            {
                state[node] = NodeState.NotVisited;
            }

            foreach (var node in adjacencyList.Keys)
            {
                if (state[node] == NodeState.NotVisited)
                {
                    if (HasCycleDirectedDFS(node, state))
                        return true;
                }
            }

            return false;
        }

        private bool HasCycleDirectedDFS(string node, Dictionary<string, NodeState> state)
        {
            state[node] = NodeState.InProgress;

            foreach (var (neighbor, _) in adjacencyList[node])
            {
                if (state.TryGetValue(neighbor, out var neighborState))
                {
                    if (neighborState == NodeState.InProgress)
                        return true; // ¡Ciclo detectado!

                    if (neighborState == NodeState.NotVisited)
                    {
                        if (HasCycleDirectedDFS(neighbor, state))
                            return true;
                    }
                }
            }

            state[node] = NodeState.Completed;
            return false;
        }

        /// <summary>
        /// Realiza ordenamiento topológico en un grafo dirigido acíclico (DAG).
        /// Retorna null si el grafo tiene ciclos.
        /// </summary>
        public List<string> TopologicalSort()
        {
            if (!isDirected)
                throw new InvalidOperationException("El ordenamiento topológico solo aplica a grafos dirigidos");

            if (HasCycleDirected())
                return null;

            var visited = new HashSet<string>();
            var stack = new Stack<string>();

            foreach (var node in adjacencyList.Keys)
            {
                if (!visited.Contains(node))
                {
                    TopologicalSortDFS(node, visited, stack);
                }
            }

            return stack.ToList();
        }

        private void TopologicalSortDFS(string node, HashSet<string> visited, Stack<string> stack)
        {
            visited.Add(node);

            foreach (var (neighbor, _) in adjacencyList[node])
            {
                if (!visited.Contains(neighbor))
                {
                    TopologicalSortDFS(neighbor, visited, stack);
                }
            }

            stack.Push(node);
        }

        /// <summary>
        /// Encuentra todas las componentes conectadas en un grafo no dirigido.
        /// </summary>
        public List<List<string>> FindConnectedComponents()
        {
            var visited = new HashSet<string>();
            var components = new List<List<string>>();

            foreach (var node in adjacencyList.Keys)
            {
                if (!visited.Contains(node))
                {
                    var component = new List<string>();
                    DFSForComponent(node, visited, component);
                    components.Add(component);
                }
            }

            return components;
        }

        private void DFSForComponent(string node, HashSet<string> visited, List<string> component)
        {
            visited.Add(node);
            component.Add(node);

            foreach (var (neighbor, _) in adjacencyList[node])
            {
                if (!visited.Contains(neighbor))
                {
                    DFSForComponent(neighbor, visited, component);
                }
            }
        }

        /// <summary>
        /// Calcula la centralidad de un nodo basada en suma de distancias.
        /// Menor suma = más central.
        /// </summary>
        public Dictionary<string, double> CalculateCentrality()
        {
            var centrality = new Dictionary<string, double>();

            foreach (var node in adjacencyList.Keys)
            {
                var distances = BFSDistances(node);
                double totalDistance = distances.Values.Sum();
                centrality[node] = totalDistance;
            }

            return centrality;
        }

        /// <summary>
        /// Encuentra el nodo más central (menor distancia promedio a todos).
        /// </summary>
        public string FindMostCentralNode()
        {
            var centrality = CalculateCentrality();
            return centrality.OrderBy(kvp => kvp.Value).FirstOrDefault().Key;
        }

        /// <summary>
        /// Calcula el diámetro del grafo (máxima distancia entre cualquier par de nodos).
        /// </summary>
        public int CalculateDiameter()
        {
            int maxDistance = 0;

            foreach (var node in adjacencyList.Keys)
            {
                var distances = BFSDistances(node);
                int nodeMax = distances.Values.Max();
                if (nodeMax > maxDistance)
                    maxDistance = nodeMax;
            }

            return maxDistance;
        }
    }
}
