---
tags: [daa, semester4, graphs, dfs]
subject: DAA
semester: 4
difficulty: medium
status: draft
---

# Topological Sort (Kahn's & DFS) & Strongly Connected Components (Kosaraju/Tarjan)

## Concept Summary
- **Topological Sort**: Linear ordering of vertices in a Directed Acyclic Graph (DAG) such that for every directed edge $u \to v$, vertex $u$ comes before $v$. **Impossible if the graph contains a cycle**.
- **Kahn’s Algorithm (Indegree-based)**: Uses a queue and an `indegree` array. Vertices with $indegree = 0$ are processed; removing an edge decrements neighbor indegrees. Can detect cycles (if count of processed nodes $< V$).
- **DFS-based Top Sort**: Performs post-order DFS. Pushes nodes to a stack upon finishing all outgoing edges. Reversing the stack yields the topological order.
- **Strongly Connected Component (SCC)**: A maximal subgraph where every vertex is reachable from every other vertex in that subgraph. Only applies to Directed Graphs.
- **Kosaraju’s Algorithm**: 
  1. Perform DFS and push nodes to a finish-time stack.
  2. Transpose the graph ($G^T$, reverse all edges).
  3. Pop nodes from the stack and run DFS on $G^T$; each tree in the resulting forest is an SCC.

---

## Visual Diagram

```mermaid
flowchart LR
    A["A (0)"] --> B["B (1)"]
    A --> C["C (2)"]
    B --> D["D (3)"]
    C --> D
    
    subgraph Kahn's Queue Process
        direction LR
        Q1["Indegree(A)=0"] --> Q2["Queue: [A]"] --> Q3["Process A, push B & C"]
    end
```

---

## Complexity / Comparison Table

| Algorithm | Purpose | Time Complexity (Best/Avg/Worst) | Auxiliary Space Complexity | Cycle Detection? |
| :--- | :--- | :--- | :--- | :--- |
| **Kahn's Algorithm** | Topological Sort | $O(V + E)$ | $O(V + E)$ | Yes |
| **DFS Top Sort** | Topological Sort | $O(V + E)$ | $O(V + E)$ | Yes (via back-edge tracking) |
| **Kosaraju's SCC** | Strongly Connected Comp. | $O(V + E)$ | $O(V + E)$ | N/A (Finds all SCCs) |

---

## Code Example

### Python Implementation: Kahn's Algorithm & Kosaraju's SCC

```python
from collections import defaultdict, deque

# Kahn's Algorithm for Topological Sort
def kahn_topological_sort(v_count, adj):
    indegree = [0] * v_count
    for u in adj:
        for v in adj[u]:
            indegree[v] += 1
            
    queue = deque([i for i in range(v_count) if indegree[i] == 0])
    topo_order = []
    
    while queue:
        curr = queue.popleft()
        topo_order.append(curr)
        for neighbor in adj[curr]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)
                
    if len(topo_order) != v_count:
        return [] # Graph has a cycle
    return topo_order

# Kosaraju's Algorithm for SCC
def kosaraju_scc(v_count, adj):
    def dfs1(u, visited, stack):
        visited[u] = True
        for v in adj[u]:
            if not visited[v]:
                dfs1(v, visited, stack)
        stack.append(u)

    def dfs2(u, visited, transpose_adj, component):
        visited[u] = True
        component.append(u)
        for v in transpose_adj[u]:
            if not visited[v]:
                dfs2(v, visited, transpose_adj, component)

    visited = [False] * v_count
    stack = []
    for i in range(v_count):
        if not visited[i]:
            dfs1(i, visited, stack)
            
    transpose_adj = defaultdict(list)
    for u in range(v_count):
        for v in adj[u]:
            transpose_adj[v].append(u)
            
    visited = [False] * v_count
    sccs = []
    while stack:
        node = stack.pop()
        if not visited[node]:
            component = []
            dfs2(node, visited, transpose_adj, component)
            sccs.append(component)
    return sccs
```

---

## Dry-Run Trace / Worked Example

### Input Graph (Kahn's Sort):
- Vertices: $0, 1, 2, 3$
- Edges: $0 \to 1, 0 \to 2, 1 \to 3, 2 \to 3$
- **Initial Indegrees**: `[0, 1, 1, 2]` (Nodes 0, 1, 2, 3)

**Trace Steps**:
1. **Initialize Queue**: Indegree of node `0` is 0. Queue = `[0]`.
2. **Pop `0`**: Add to `topo_order = [0]`. Decrement neighbors (`1` and `2`). Indegrees become: `[0, 0, 0, 2]`. Queue = `[1, 2]`.
3. **Pop `1`**: Add to `topo_order = [0, 1]`. Decrement neighbor (`3`). Indegrees become: `[0, 0, 0, 1]`. Queue = `[2, 3]`. *(Wait, node 2 was already in queue, queue = `[2, 3]`).*
4. **Pop `2`**: Add to `topo_order = [0, 1, 2]`. Decrement neighbor (`3`). Indegrees become: `[0, 0, 0, 0]`. Queue = `[3]`.
5. **Pop `3`**: Add to `topo_order = [0, 1, 2, 3]`. Queue empty.
- **Final Output**: `[0, 1, 2, 3]` (or `[0, 2, 1, 3]`).

---

## 5 Viva Trap Questions

1. **Can an undirected graph have a topological sort?**
   - No, topological sort is strictly defined for Directed Acyclic Graphs (DAGs). An undirected graph inherently contains cycles of length 2 ($u-v$ and $v-u$).
2. **What happens to Kahn's algorithm if the input graph contains a cycle?**
   - The queue will empty out before all vertices are processed because nodes in the cycle will never reach an indegree of 0. Checking if the result array length equals $V$ exposes this.
3. **Why do we reverse the edges ($G^T$) in Kosaraju's algorithm?**
   - Reversing edges ensures that reachability across different SCCs is broken while intra-SCC reachability remains intact, isolating components when performing the second DFS pass.
4. **Is the topological sorting of a graph always unique?**
   - No. If multiple nodes have an indegree of 0 simultaneously (or multiple valid choices exist in DFS order), multiple valid topological orderings can exist.
5. **Can DFS-based topological sort detect cycles directly?**
   - Yes, by tracking recursion stack states (gray/black coloring or a `recStack` boolean array). Encountering a back-edge to a node currently in recursion means a cycle exists.

---

## Related Topics
- [[DAA/01_Asymptotic_Notation|Asymptotic Analysis & Notations (Big-O, Omega, Theta)]]
- [[DAA/03_Divide_and_Conquer|Divide and Conquer (Merge Sort, Quick Sort & Binary Search)]]
- [[DAA/04_Greedy_Algorithms|Greedy Algorithms (Activity Selection, Huffman Coding & Fractional Knapsack)]]
- [[DAA/06_Backtracking|Backtracking (N-Queens, Subset Sum & Graph Coloring)]]
