---
tags: [daa, semester4, graphs, network-flow]
subject: DAA
semester: 4
difficulty: hard
status: draft
---

# Maximum Flow (Ford-Fulkerson, Edmonds-Karp & Max-Flow Min-Cut)

## Concept Summary
- **Flow Network**: A directed graph $G=(V,E)$ with source $s$, sink $t$, and edge capacities $c(u,v) \ge 0$.
- **Flow Constraints**: 
  1. *Capacity Constraint*: $0 \le f(u,v) \le c(u,v)$ for all edges.
  2. *Flow Conservation*: $\sum_{u} f(u,v) = \sum_{w} f(v,w)$ for all $v \in V \setminus \{s, t\}$.
- **Residual Graph ($G_f$)**: Shows remaining capacities ($c_f(u,v) = c(u,v) - f(u,v)$) and backward edges ($c_f(v,u) = f(u,v)$) to allow flow cancellation.
- **Augmenting Path**: Any simple path from $s$ to $t$ in the residual graph $G_f$ with positive residual capacity.
- **Max-Flow Min-Cut Theorem**: The maximum flow in a network is equal to the capacity of the minimum cut separating $s$ and $t$.

## Visual Diagram

```mermaid
flowchart LR
    S((Source s)) -->|c=10| A((Node A))
    S -->|c=5| B((Node B))
    A -->|c=15| T((Sink t))
    B -->|c=10| T
    A -->|c=4| B
```

## Complexity / Comparison Table

| Algorithm / Variant | Best Case Time | Average Case Time | Worst Case Time | Space Complexity |
| :--- | :--- | :--- | :--- | :--- |
| **Ford-Fulkerson (DFS)** | $O(E)$ | $O(E \cdot |f^*|)$ | $O(E \cdot |f^*|)$ *(pseudo-polynomial)* | $O(V + E)$ |
| **Edmonds-Karp (BFS)** | $O(V E^2)$ | $O(V E^2)$ | $O(V E^2)$ | $O(V + E)$ |
| **Dinic's Algorithm** | $O(V^2 E)$ | $O(V^2 E)$ | $O(V^2 E)$ | $O(V + E)$ |

*(Note: $|f^*|$ denotes the maximum flow value).*

## Code Example

```python
from collections import deque

def bfs(residual_graph, s, t, parent):
    visited = set([s])
    queue = deque([s])
    while queue:
        u = queue.popleft()
        for v, capacity in residual_graph[u].items():
            if v not in visited and capacity > 0:
                queue.append(v)
                visited.add(v)
                parent[v] = u
                if v == t:
                    return True
    return False

def edmonds_karp(graph, s, t):
    # residual_graph represented as adjacency dict of dicts
    residual_graph = {u: dict(v) for u, v in graph.items()}
    parent = {}
    max_flow = 0
    
    while bfs(residual_graph, s, t, parent):
        path_flow = float('Inf')
        s_node = t
        while s_node != s:
            u = parent[s_node]
            path_flow = min(path_flow, residual_graph[u][s_node])
            s_node = u
            
        v = t
        while v != s:
            u = parent[v]
            residual_graph[u][v] -= path_flow
            if v not in residual_graph: residual_graph[v] = {}
            if u not in residual_graph[v]: residual_graph[v][u] = 0
            residual_graph[v][u] += path_flow
            v = u
            
        max_flow += path_flow
    return max_flow
```

## Dry-Run Trace / Worked Example
**Input Graph**: Source $s=0$, Sink $t=3$. Edges: $(0 \rightarrow 1, c=10)$, $(0 \rightarrow 2, c=5)$, $(1 \rightarrow 2, c=15)$, $(1 \rightarrow 3, c=5)$, $(2 \rightarrow 3, c=10)$.

1. **Iteration 1 (Edmonds-Karp)**:
   - BFS finds augmenting path: $0 \rightarrow 1 \rightarrow 3$ with bottleneck capacity $\min(10, 5) = 5$.
   - Flow added: $5$. Residual capacities updated: $c_f(0,1)=5, c_f(1,0)=5, c_f(1,3)=0, c_f(3,1)=5$.
2. **Iteration 2**:
   - BFS finds augmenting path: $0 \rightarrow 2 \rightarrow 3$ with bottleneck capacity $\min(5, 10) = 5$.
   - Flow added: $5$ (Total Flow = 10). Residual capacities updated.
3. **Iteration 3**:
   - BFS finds augmenting path: $0 \rightarrow 1 \rightarrow 2 \rightarrow 3$ (using backward edge $1 \rightarrow 2$) with capacity $\min(5, 15, 5) = 5$.
   - Flow added: $5$ (Total Flow = 15).
4. **Termination**: No more paths from $s$ to $t$ with positive residual capacity. **Max Flow = 15**.

## 5 Viva Trap Questions

1. **Q: Why can Ford-Fulkerson fail or run infinitely with irrational capacities?**  
   **A:** If augmenting paths are chosen poorly, the flow values might converge to a value strictly less than the max flow, violating termination conditions.
2. **Q: What is the primary difference between Ford-Fulkerson and Edmonds-Karp?**  
   **A:** Ford-Fulkerson can use any path-finding algorithm (DFS/BFS), making it dependent on max flow magnitude. Edmonds-Karp specifically uses BFS to find shortest paths in terms of edge counts, guaranteeing $O(V E^2)$ complexity.
3. **Q: How is the Min-Cut extracted from the residual graph?**  
   **A:** After the algorithm terminates, perform a BFS/DFS from source $s$ in the final residual graph $G_f$ to find all reachable nodes. The min-cut partition is $(S, T)$ where $S$ contains all reachable nodes and $T$ contains the rest.
4. **Q: Can a network have multiple minimum cuts?**  
   **A:** Yes, while the value of the minimum cut is unique and equals max-flow, the exact set of edges forming the cut boundary can be non-unique.
5. **Q: What happens to the backward edge in the residual graph when flow is pushed through it?**  
   **A:** Pushing flow along a backward edge cancels out flow on the corresponding forward edge, effectively allowing the algorithm to "undo" a previous greedy choice.

## Related Topics
- [[DAA/01_Asymptotic_Notation|Asymptotic Analysis & Notations (Big-O, Omega, Theta)]]
- [[DAA/04_Greedy_Algorithms|Greedy Algorithms (Activity Selection, Huffman Coding & Fractional Knapsack)]]
- [[DAA/05_Dynamic_Programming|Dynamic Programming (0/1 Knapsack, LCS & Matrix Chain Multiplication)]]
