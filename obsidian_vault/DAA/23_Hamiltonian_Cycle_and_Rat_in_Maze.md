---
tags: [daa, semester4, backtracking]
subject: DAA
semester: 4
difficulty: medium
status: draft
---

# Backtracking Deep Dive (Hamiltonian Cycle, m-Coloring & Rat in a Maze)

## Concept Summary
- **Backtracking Definition**: An algorithmic technique for solving problems recursively by trying to build a solution incrementally, one piece at a time, removing those solutions that fail to satisfy the constraints of the problem at any point of time.
- **State-Space Tree**: Backtracking implicitly constructs a state-space tree where nodes represent partial solutions. Depth-First Search (DFS) is used to traverse this tree.
- **Pruning**: Bounding functions are applied to check validity; if a partial solution cannot lead to a valid final solution, the algorithm **prunes** the subtree and backtracks to the parent node.
- **Hamiltonian Cycle**: A closed walk in an undirected graph that visits every vertex exactly once and returns to the starting vertex. Uses backtracking to build paths of vertices sequentially.
- **Graph $m$-Coloring**: Assigning colors to graph vertices such that no two adjacent vertices share the same color, using at most $m$ distinct colors.
- **Rat in a Maze**: Finding a path for a rat from the top-left corner `(0,0)` to the bottom-right corner `(N-1, N-1)` in an $N \times N$ grid, moving only down and right (or in all 4 cardinal directions).

---

## Visual Diagram

```mermaid
flowchart TD
    Start([Start: Root Node]) --> Check{Is State Valid?}
    Check -- No --> Prune[Prune Subtree / Backtrack]
    Check -- Yes --> Goal{Is Goal Reached?}
    Goal -- Yes --> Success([Output Solution])
    Goal -- No --> Expand[Generate Next Child / Choice]
    Expand --> Check
    Prune --> BackTrackAction[Restore State & Try Next Choice]
```

---

## Complexity / Comparison Table

| Algorithm | Best Case Time | Average Case Time | Worst Case Time | Space Complexity |
| :--- | :--- | :--- | :--- | :--- |
| **Hamiltonian Cycle** | $O(V)$ | $O(V!)$ | $O(V!)$ | $O(V)$ |
| **Graph $m$-Coloring** | $O(V + E)$ | $O(m^V)$ | $O(m^V)$ | $O(V)$ |
| **Rat in a Maze (4-dir)** | $O(1)$ | $O(2^{N^2})$ | $O(4^{N^2})$ | $O(N^2)$ |

---

## Code Example

### Python Implementation: Graph $m$-Coloring
```python
def is_safe(node, graph, color, c):
    for neighbor in range(len(graph)):
        if graph[node][neighbor] == 1 and color[neighbor] == c:
            return False
    return True

def graph_coloring_util(graph, m, color, node):
    if node == len(graph):
        return True
    
    for c in range(1, m + 1):
        if is_safe(node, graph, color, c):
            color[node] = c
            if graph_coloring_util(graph, m, color, node + 1):
                return True
            color[node] = 0  # Backtrack
            
    return False

def graph_coloring(graph, m):
    color = [0] * len(graph)
    if not graph_coloring_util(graph, m, color, 0):
        return "No solution exists"
    return color
```

---

## Dry-Run Trace / Worked Example

### Graph $m$-Coloring Trace
- **Input Graph**: 3 vertices connected in a triangle ($0-1, 1-2, 2-0$), $m = 3$ colors.
- **Step 1**: Assign Node 0 -> Color 1 (`color = [1, 0, 0]`).
- **Step 2**: Move to Node 1. Try Color 1. Conflict with Node 0! Try Color 2. Valid (`color = [1, 2, 0]`).
- **Step 3**: Move to Node 2. Try Color 1. Conflict with Node 0! Try Color 2. Conflict with Node 1! Try Color 3. Valid (`color = [1, 2, 3]`).
- **Result**: All nodes colored successfully without adjacent conflicts.

---

## 5 Viva Trap Questions

1. **Q: What is the primary difference between Dynamic Programming and Backtracking?**
   - **Answer**: Dynamic Programming solves overlapping subproblems bottom-up and stores results (memoization/tabulation) to avoid recomputation, typically for optimization problems. Backtracking searches a state-space tree depth-first, pruning invalid paths, and is typically used for constraint satisfaction/combinatorial search problems.
2. **Q: Why is the worst-case time complexity of the Hamiltonian Cycle problem $O(V!)$?**
   - **Answer**: In the worst-case, the graph is a complete graph ($K_V$), and the algorithm may need to test permutations of vertices to check for a valid cycle, leading to $V!$ permutations.
3. **Q: Can Backtracking be implemented iteratively without recursion?**
   - **Answer**: Yes. Any recursive backtracking algorithm can be transformed into an iterative version using an explicit stack to mimic the system call stack and maintain the state of choices.
4. **Q: In Rat in a Maze, why must we reset the grid cell value (unmark it) when backtracking?**
   - **Answer**: We unmark the cell because a path that failed from a specific branch might still be part of a valid solution explored through a completely different branch of the state-space tree.
5. **Q: What is the Chromatic Number of a graph in the context of the $m$-Coloring problem?**
   - **Answer**: The chromatic number is the minimum number of colors $m$ needed to properly color the graph such that no two adjacent vertices share the same color.

---

## Related Topics

- [[DAA/01_Asymptotic_Notation|Asymptotic Analysis & Notations (Big-O, Omega, Theta)]]
- [[DAA/05_Dynamic_Programming|Dynamic Programming (0/1 Knapsack, LCS & Matrix Chain Multiplication)]]
- [[DAA/06_Backtracking|Backtracking (N-Queens, Subset Sum & Graph Coloring)]]
