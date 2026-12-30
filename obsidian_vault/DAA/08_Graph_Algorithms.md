---
tags: [daa, graphs, shortest-path, mst, semester4]
subject: DAA
semester: 4
difficulty: hard
status: draft
---

# Graph Algorithms (BFS, DFS, Dijkstra, Bellman-Ford, Kruskal & Prim)

### Concept Summary
- **BFS (Breadth-First Search):** Explores graph level-by-level using a `Queue`. Finds shortest paths in **unweighted** graphs.
- **DFS (Depth-First Search):** Explores as deep as possible using a `Stack` (or recursion). Tracks discovery/finish times and back-edges for cycle detection.
- **Dijkstra's Algorithm:** Greedy single-source shortest path for **non-negative** edge weights using a Min-Priority Queue. Fails with negative weights.
- **Bellman-Ford Algorithm:** Dynamic programming approach handling **negative edge weights** and detecting **negative cycles** via $|V|-1$ relaxations.
- **Kruskal's Algorithm:** Greedy Minimum Spanning Tree (MST) building by sorting edges and using a **Disjoint Set Union (DSU)** with path compression/union by rank.
- **Prim's Algorithm:** Greedy MST building starting from an arbitrary vertex, greedily picking the minimum weight edge crossing the cut using a Min-Heap.

---

### Visual Diagram

```mermaid
graph TD
    A[Graph Representation] --> B[Adjacency Matrix: O V^2 Space]
    A --> C[Adjacency List: O V + E Space]
    C --> D[Traversal]
    C --> E[Shortest Path]
    C --> F[Minimum Spanning Tree]
    
    D --> D1[BFS: Queue / Unweighted]
    D --> D2[DFS: Stack / Backtracking]
    
    E --> E1[Dijkstra: Non-Negative Edges]
    E --> E2[Bellman-Ford: Negative Edges allowed]
    
    F --> F1[Kruskal: Edge-based + DSU]
    F --> F2[Prim: Vertex-based + Min-Heap]
```

---

### Complexity / Comparison Table

| Algorithm | Best Time Complexity | Average Time Complexity | Worst Time Complexity | Auxiliary Space | Key Constraint / Note |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **BFS** | $O(V + E)$ | $O(V + E)$ | $O(V + E)$ | $O(V)$ | Unweighted graphs only |
| **DFS** | $O(V + E)$ | $O(V + E)$ | $O(V + E)$ | $O(V)$ | Uses recursion stack / explicit stack |
| **Dijkstra** | $O(E \log V)$ | $O(E \log V)$ | $O((V+E)\log V)$ | $O(V)$ | Fails if negative weight edges exist |
| **Bellman-Ford** | $O(V \cdot E)$ | $O(V \cdot E)$ | $O(V \cdot E)$ | $O(V)$ | Detects negative cycles in $O(VE)$ |
| **Kruskal** | $O(E \log E)$ | $O(E \log E)$ | $O(E \log E)$ | $O(V)$ | Best for sparse graphs |
| **Prim** | $O(E \log V)$ | $O(E \log V)$ | $O(E \log V)$ | $O(V)$ | Best with adjacency list + binary heap |

---

### Code Example

Below is a Python implementation of **Dijkstra's Shortest Path Algorithm** utilizing a Min-Heap (`heapq`).

```python
import heapq

def dijkstra(graph, start):
    # distances dictionary with infinity default
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    
    # Priority queue stores tuples of (current_distance, node)
    pq = [(0, start)]
    
    while pq:
        current_distance, current_node = heapq.heappop(pq)
        
        # If distance in pq is greater than recorded shortest distance, skip
        if current_distance > distances[current_node]:
            continue
            
        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight
            
            # Found a shorter path to neighbor
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))
                
    return distances
```

---

### Dry-Run Trace / Worked Example

**Input Graph:**
- Vertices: $A, B, C$
- Edges & Weights: $(A \to B, 4), (A \to C, 2), (C \to B, 1)$
- Target: Run **Dijkstra** starting from source $A$.

**Step-by-Step Execution:**
1. **Initialize:** `distances = {A: 0, B: inf, C: inf}`, `pq = [(0, A)]`
2. **Pop $(0, A)$:**
   - Neighbors of $A$: $B$ (wt 4), $C$ (wt 2).
   - Distance to $B = 0 + 4 = 4 < \text{inf}$. Update `distances[B] = 4`. Push `(4, B)` to pq.
   - Distance to $C = 0 + 2 = 2 < \text{inf}$. Update `distances[C] = 2`. Push `(2, C)` to pq.
   - `pq = [(2, C), (4, B)]`, `distances = {A:0, B:4, C:2}`
3. **Pop $(2, C)$:**
   - Neighbors of $C$: $B$ (wt 1).
   - Distance to $B$ via $C = 2 + 1 = 3$. Since $3 < 4$ (`distances[B]`), update `distances[B] = 3`. Push `(3, B)` to pq.
   - `pq = [(3, B), (4, B)]`, `distances = {A:0, B:3, C:2}`
4. **Pop $(3, B)$:**
   - No unvisited valid relaxations.
5. **Final Output:** `distances = {A: 0, B: 3, C: 2}`.

---

### 5 Viva Trap Questions

1. **Why does Dijkstra's algorithm fail when there are negative edge weights?**
   - Dijkstra is a greedy algorithm assuming that once a node is popped from the min-heap, its shortest path is finalized. A negative edge can retroactively lower the cost of an already processed node, violating this greedy choice property.
2. **How does Bellman-Ford detect a negative weight cycle?**
   - After running relaxation for all edges $V-1$ times, you run one additional ($V$-th) iteration. If any distance value can still be updated, a negative weight cycle is present.
3. **What is the primary difference between Kruskal's and Prim's algorithms?**
   - Kruskal's builds the MST by sorting all edges globally and adding them if they do not form a cycle (Edge-centric using DSU). Prim's grows the MST incrementally from an arbitrary starting vertex by greedily picking the minimum weight edge connected to the visited component (Vertex-centric using a Min-Heap).
4. **When should you prefer BFS over DFS for pathfinding?**
   - BFS guarantees finding the **shortest path** (in terms of edge count) in unweighted graphs because it explores nodes level by level. DFS does not guarantee shortest paths.
5. **What is the time complexity of Kruskal's algorithm using Disjoint Set Union with path compression and union by rank?**
   - $O(E \log E)$ due to the initial sorting of edges. The DSU operations take nearly constant time, specifically $O(E \alpha(V))$, where $\alpha$ is the extremely slow-growing inverse Ackermann function.

---

### Related Topics

- [[DAA/04_Greedy_Algorithms|Greedy Algorithms (Activity Selection, Huffman Coding & Fractional Knapsack)]]
- [[DAA/05_Dynamic_Programming|Dynamic Programming (0/1 Knapsack, LCS & Matrix Chain Multiplication)]]
- [[DAA/01_Asymptotic_Notation|Asymptotic Analysis & Notations (Big-O, Omega, Theta)]]
- [[Java/03_Multithreading_Concurrency|Multithreading & Concurrency (Lifecycle, Synchronization, Deadlock)]]
