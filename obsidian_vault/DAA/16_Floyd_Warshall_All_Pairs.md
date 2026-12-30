---
tags: [daa, semester4, dp, graphs]
subject: DAA
semester: 4
difficulty: medium
status: draft
---

# All-Pairs Shortest Paths (Floyd-Warshall & Transitive Closure)

## Concept Summary
- **Problem Statement**: Find the shortest paths between *every pair* of vertices $(u, v)$ in a given edge-weighted directed graph $G = (V, E)$.
- **Negative Cycles**: Unlike Dijkstra, Floyd-Warshall can handle negative weight edges, but it **cannot** correctly compute shortest paths if the graph contains a **negative weight cycle** (detected if $dist(i, i) < 0$ for any vertex $i$).
- **Dynamic Programming Formulation**: Let $d^{(k)}[i][j]$ be the shortest path from vertex $i$ to vertex $j$ using only vertices from the set $\{1, 2, \dots, k\}$ as intermediate nodes.
  - **Recurrence Relation**: 
    $$d^{(k)}[i][j] = \min\left(d^{(k-1)}[i][j], \ d^{(k-1)}[i][k] + d^{(k-1)}[k][j]\right)$$
- **Transitive Closure (Warshall's Algorithm)**: A special case of Floyd-Warshall where edge weights are boolean. It determines the **reachability matrix** $T$ where $T[i][j] = 1$ if there is a path from $i$ to $j$, and $0$ otherwise. Replace $\min$ with logical **OR** ($\lor$) and addition ($+$) with logical **AND** ($\land$).

---

## Visual Diagram

```mermaid
flowchart TD
    subgraph Iteration k
        i((Vertex i)) -->|d^(k-1)[i,k]| k((Vertex k))
        k -->|d^(k-1)[k,j]| j((Vertex j))
        i -.->|d^(k-1)[i,j]| j
    end
    
    style i fill:#f9f,stroke:#333,stroke-width:2px
    style k fill:#bbf,stroke:#333,stroke-width:2px
    style j fill:#f9f,stroke:#333,stroke-width:2px
```

---

## Complexity / Comparison Table

| Algorithm / Variant | Best Case Time | Average Case Time | Worst Case Time | Auxiliary Space | Handles Neg. Edges? | Handles Neg. Cycles? |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Floyd-Warshall** | $\Theta(V^3)$ | $\Theta(V^3)$ | $\Theta(V^3)$ | $\Theta(V^2)$ | Yes | No (Detects them) |
| **Warshall (Transitive Closure)** | $\Theta(V^3)$ | $\Theta(V^3)$ | $\Theta(V^3)$ | $\Theta(V^2)$ | N/A (Boolean) | N/A |
| **Repeated Dijkstra (with Min-Heap)** | $\Theta(V \cdot (E \log V))$ | $\Theta(V \cdot (E \log V))$ | $\Theta(V \cdot E \log V)$ | $\Theta(V + E)$ | Yes | No |

---

## Code Example

### Pseudocode
```text
Algorithm FloydWarshall(W, V):
    let D be a V x V matrix initialized to W
    for k = 1 to V:
        for i = 1 to V:
            for j = 1 to V:
                if D[i][k] + D[k][j] < D[i][j]:
                    D[i][j] = D[i][k] + D[k][j]
    return D
```

### Python Implementation
```python
def floyd_warshall(graph):
    V = len(graph)
    # Create a deep copy of the adjacency matrix
    dist = [row[:] for row in graph]
    
    for k in range(V):
        for i in range(V):
            for j in range(V):
                # Avoid overflow if edges are infinite
                if dist[i][k] != float('inf') and dist[k][j] != float('inf'):
                    if dist[i][k] + dist[k][j] < dist[i][j]:
                        dist[i][j] = dist[i][k] + dist[k][j]
                        
    return dist
```

---

## Dry-Run Trace / Worked Example

### Input Graph (Adjacency Matrix $W$)
Let vertices be $\{1, 2, 3\}$. $\infty$ represents no direct edge.
$$\begin{pmatrix} 0 & 3 & \infty \\ 2 & 0 & \infty \\ \infty & 7 & 0 \end{pmatrix}$$

- **Initialization ($k = 0$)**: $D^{(0)} = \begin{pmatrix} 0 & 3 & \infty \\ 2 & 0 & \infty \\ \infty & 7 & 0 \end{pmatrix}$
- **Step 1 ($k = 1$, using vertex 1 as intermediate)**:
  - Check if path via vertex 1 improves anything.
  - $D^{(1)}[2][1] + D^{(1)[1][3]} = 2 + \infty = \infty$ (No change).
  - $D^{(1)} = \begin{pmatrix} 0 & 3 & \infty \\ 2 & 0 & \infty \\ \infty & 7 & 0 \end{pmatrix}$
- **Step 2 ($k = 2$, using vertex 2 as intermediate)**:
  - Check path via vertex 2.
  - $D^{(1)[1][2]} + D^{(1)[2][3]} = 3 + \infty = \infty$.
  - $D^{(1)[3][2]} + D^{(1)[2][1]} = 7 + 2 = 9 < \infty$ ($D[3][1]$ updates to 9).
  - $D^{(2)} = \begin{pmatrix} 0 & 3 & \infty \\ 2 & 0 & \infty \\ 9 & 7 & 0 \end{pmatrix}$
- **Step 3 ($k = 3$, using vertex 3 as intermediate)**:
  - Check path via vertex 3.
  - $D^{(2)[1][3]} = \infty$, so no paths through vertex 3 improve distances.
  - Final Matrix $D^{(3)} = \begin{pmatrix} 0 & 3 & \infty \\ 2 & 0 & \infty \\ 9 & 7 & 0 \end{pmatrix}$

---

## 5 Viva Trap Questions

1. **Can Floyd-Warshall be used to find the shortest path in an unweighted graph?**
   - Yes, but it is overkill. Breadth-First Search (BFS) runs in $O(V + E)$ for single-source or $O(V(V+E))$ for all-pairs, whereas Floyd-Warshall strictly runs in $\Theta(V^3)$.

2. **How do you detect a negative weight cycle using the Floyd-Warshall algorithm?**
   - After completing the 3-loop execution, check the diagonal elements of the distance matrix. If any $dist[i][i] < 0$, a negative weight cycle exists in the graph.

3. **Why can't we use Dijkstra's algorithm $V$ times instead of Floyd-Warshall for graphs with negative edges?**
   - Dijkstra's greedy choice relies on the property that adding edges never decreases path length (non-negative weights). Negative edges violate this invariant, causing Dijkstra to fail. While Johnson's Algorithm uses Dijkstra $V$ times, it requires re-weighting edges first.

4. **What is the space optimization trick for Floyd-Warshall and what is its limitation?**
   - You can optimize space from $\Theta(V^2)$ to $\Theta(V)$ by performing operations in-place on a 1D array. However, this optimization **destroys path reconstruction capability**, as older intermediate row/column states are overwritten.

5. **How does Warshall's algorithm differ from Floyd-Warshall in terms of operations?**
   - Warshall's algorithm computes transitive closure using boolean matrices where addition ($+$) is replaced by logical **OR** ($\lor$) and multiplication is replaced by logical **AND** ($\land$). It completely eliminates arithmetic operations.

---

## Related Topics
- [[DAA/05_Dynamic_Programming|Dynamic Programming (0/1 Knapsack, LCS & Matrix Chain Multiplication)]]
- [[DAA/01_Asymptotic_Notation|Asymptotic Analysis & Notations (Big-O, Omega, Theta)]]
- [[DAA/02_Recurrence_Relations|Solving Recurrence Relations (Substitution, Tree & Master Theorem)]]
