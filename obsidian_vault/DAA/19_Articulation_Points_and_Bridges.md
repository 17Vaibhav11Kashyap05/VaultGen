---
tags: [daa, semester4, graphs, dfs]
subject: DAA
semester: 4
difficulty: hard
status: draft
---

# Articulation Points, Bridges & Biconnected Components

### Concept Summary
- **Articulation Point (Cut Vertex):** A vertex whose removal (along with incident edges) increases the number of connected components in the graph.
- **Bridge (Cut Edge):** An edge whose removal increases the number of connected components in the graph.
- **Biconnected Graph:** A connected graph with **no** articulation points. Removing any single vertex leaves the graph connected.
- **Biconnected Component (BCC):** A maximal biconnected subgraph. Edges are partitioned into BCCs; articulation points can belong to multiple BCCs.
- **DFS Tree Properties:** 
  - `disc[u]`: Discovery time of vertex $u$.
  - `low[u]`: Earliest discovery time reachable from $u$ using at most one back-edge.
  - **Articulation Point Condition (Root):** If root has $\ge 2$ children in the DFS tree $\implies$ Articulation Point.
  - **Articulation Point Condition (Non-Root):** If a child $v$ has `low[v] >= disc[u]` $\implies$ $u$ is an Articulation Point.
  - **Bridge Condition:** If a child $v$ has `low[v] > disc[u]` $\implies$ edge $(u, v)$ is a Bridge.

---

### Visual Diagram

```mermaid
graph TD
    A(("A (disc=1, low=1)")) --- B(("B (disc=2, low=1)"))
    B --- C(("C (disc=3, low=1)"))
    C --- A
    A --- D(("D (disc=4, low=4)"))
    D --- E(("E (disc=5, low=4)"))
    E --- F(("F (disc=6, low=4)"))
    F --- D

    style A fill:#f9f,stroke:#333,stroke-width:2px
    style D fill:#f9f,stroke:#333,stroke-width:2px
```
*Note: Vertices A and D are Articulation Points. Edge AD is a Bridge connecting two biconnected components.*

---

### Complexity & Comparison Table

| Algorithm / Variant | Time Complexity (Best) | Time Complexity (Avg/Worst) | Auxiliary Space Complexity | Key Condition |
| :--- | :--- | :--- | :--- | :--- |
| **Tarjan's Articulation Points** | $O(V + E)$ | $O(V + E)$ | $O(V)$ | `low[v] >= disc[u]` |
| **Tarjan's Bridges** | $O(V + E)$ | $O(V + E)$ | $O(V)$ | `low[v] > disc[u]` |
| **Biconnected Components** | $O(V + E)$ | $O(V + E)$ | $O(V + E)$ | Edge stack tracking |

---

### Code Example

#### Pseudocode
```text
Algorithm TarjanAPAndBridges(u, parent):
    disc[u] = low[u] = ++timer
    children = 0
    
    For each neighbor v of u:
        If v == parent:
            continue
        If v is already visited:
            low[u] = min(low[u], disc[v])  // Back-edge
        Else:
            children = children + 1
            TarjanAPAndBridges(v, u)
            low[u] = min(low[u], low[v])  // Forward-edge
            
            // Articulation Point condition for non-root
            If parent != null AND low[v] >= disc[u]:
                Mark u as Articulation Point
                
            // Bridge condition
            If low[v] > disc[u]:
                Mark (u, v) as Bridge
                
    If parent == null AND children > 1:
        Mark u as Articulation Point
```

#### Python Implementation
```python
def find_articulation_points_and_bridges(V, adj):
    disc = [-1] * V
    low = [-1] * V
    is_ap = [False] * V
    bridges = []
    timer = 0

    def dfs(u, p=-1):
        nonlocal timer
        disc[u] = low[u] = timer
        timer += 1
        children = 0

        for v in adj[u]:
            if v == p:
                continue
            if disc[v] != -1:
                low[u] = min(low[u], disc[v])
            else:
                children += 1
                dfs(v, u)
                low[u] = min(low[u], low[v])
                
                if p != -1 and low[v] >= disc[u]:
                    is_ap[u] = True
                if low[v] > disc[u]:
                    bridges.append((u, v))

        if p == -1 and children > 1:
            is_ap[u] = True

    for i in range(V):
        if disc[i] == -1:
            dfs(i)
            
    return is_ap, bridges
```

---

### Dry-Run Trace / Worked Example

**Input Graph:** $V = 3$, Edges = `(0, 1), (1, 2), (2, 0)` (A simple triangle cycle)

1. **Call `dfs(0, -1)`:**
   - `disc[0] = 0`, `low[0] = 0`, `timer = 1`. Neighbors: `[1, 2]`.
   - Iterate neighbor `1` (unvisited):
     - Call `dfs(1, 0)`:
       - `disc[1] = 1`, `low[1] = 1`, `timer = 2`. Neighbors: `[0, 2]`.
       - Neighbor `0` is parent, skipped.
       - Iterate neighbor `2` (unvisited):
         - Call `dfs(2, 1)`:
           - `disc[2] = 2`, `low[2] = 2`, `timer = 3`. Neighbors: `[1, 0]`.
           - Neighbor `1` is parent, skipped.
           - Neighbor `0` is visited and `!= parent` $\implies$ Back-edge!
           - `low[2] = min(low[2], disc[0])` $\implies$ `min(2, 0) = 0`. Return to `dfs(1)`.
       - Back to `dfs(1)`: `low[1] = min(low[1], low[2])` $\implies$ `min(1, 0) = 0`.
       - Check Bridge condition: `low[2] > disc[1]` ($0 > 1$ is False). Return to `dfs(0)`.
   - Back to `dfs(0)`: `low[0] = min(low[0], low[1])` $\implies$ `min(0, 0) = 0`.
   - Check Bridge condition: `low[1] > disc[0]` ($0 > 0$ is False).
2. **Final Output:** No articulation points, no bridges (Graph is 3-biconnected).

---

### 5 Viva Trap Questions

1. **Q: Why do we use `>=` for articulation points (`low[v] >= disc[u]`) but strict inequality `>` for bridges (`low[v] > disc[u]`)?**
   - **Answer:** For an articulation point, if a child $v$ has a back-edge to $u$ itself (`low[v] == disc[u]`), removing $u$ still disconnects $v$ and its subtree from the ancestors of $u$. For a bridge, equality (`low[v] == disc[u]`) implies an alternate path exists via a back-edge to $u$, meaning the edge $(u, v)$ is part of a cycle and not a bridge.

2. **Q: Can a directed graph have articulation points and bridges using the standard DFS algorithm?**
   - **Answer:** No. Standard articulation point and bridge definitions apply strictly to **undirected graphs**. For directed graphs, we must analyze Strongly Connected Components (SCCs) using Tarjan's or Kosaraju's algorithms.

3. **Q: What is the time complexity if the graph is represented using an Adjacency Matrix instead of an Adjacency List?**
   - **Answer:** It degrades from $O(V + E)$ to $O(V^2)$ because finding all neighbors of a vertex takes $O(V)$ time instead of $O(deg(u))$.

4. **Q: How do you identify Biconnected Components (BCCs) after finding articulation points?**
   - **Answer:** By pushing edges onto a stack during DFS traversal. When the condition `low[v] >= disc[u]` is met for an articulation point $u$, pop edges from the stack until edge $(u, v)$ is popped; those popped edges form a BCC.

5. **Q: What happens if the input graph is disconnected?**
   - **Answer:** The DFS algorithm must be wrapped in a loop that iterates through all vertices from $0$ to $V-1$, initiating a new `dfs()` call for any unvisited vertex to ensure every component is properly analyzed.

---

### Related Topics
- [[DAA/01_Asymptotic_Notation|Asymptotic Analysis &
