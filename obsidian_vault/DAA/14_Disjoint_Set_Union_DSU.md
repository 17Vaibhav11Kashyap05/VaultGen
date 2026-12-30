---
tags: [daa, semester4, data-structures, graphs]
subject: DAA
semester: 4
difficulty: medium
status: draft
---

# Disjoint Set Union (Union by Rank & Path Compression)

## Concept Summary
- **Definition**: A Disjoint Set Union (DSU) or Union-Find data structure maintains a collection of disjoint (non-overlapping) sets and supports two primary operations efficiently:
  - `Find(x)`: Determine which set a particular element $x$ is in, returning the representative (root) of that set's tree.
  - `Union(x, y)`: Merge the dynamic sets containing $x$ and $y$ into a single set.
- **Naive Representation**: Storing sets as simple trees where each node points to its parent. Without optimizations, tree height can grow linearly ($O(N)$), degrading operations to $O(N)$ time.
- **Union by Rank**: Always attach the smaller tree (lower rank/depth) under the root of the higher rank tree. If ranks are equal, increment the rank of the new root by 1.
- **Path Compression**: During every `Find(x)` operation, make every node visited on the path from $x$ directly point to the root. This flattens the tree structure.
- **Amortized Time Complexity**: With both optimizations combined, the time complexity per operation drops to **$O(\alpha(N))$**, where $\alpha$ is the inverse Ackermann function. For all practical inputs ($N \le 10^{60}$), $\alpha(N) \le 4$, making it practically **$O(1)$ (constant time)**.

---

## Visual Diagram

```mermaid
flowchart TD
    subgraph Before Path Compression
        A[Root: 1] --> B[Node: 2]
        B --> C[Node: 3]
        C --> D[Node: 4]
    end

    subgraph After Find 4 with Path Compression
        R[Root: 1] --> X[Node: 2]
        R --> Y[Node: 3]
        R --> Z[Node: 4]
    end
```

---

## Complexity / Comparison Table

| Algorithm / Variant | Find Time Complexity | Union Time Complexity | Space Complexity |
| :--- | :--- | :--- | :--- |
| **Naive (No optimizations)** | $O(N)$ worst-case | $O(N)$ worst-case | $O(N)$ |
| **Union by Rank Only** | $O(\log N)$ | $O(\log N)$ | $O(N)$ |
| **Path Compression Only** | $O(\log N)$ amortized | $O(\log N)$ amortized | $O(N)$ |
| **Union by Rank + Path Compression** | $O(\alpha(N))$ amortized | $O(\alpha(N))$ amortized | $O(N)$ |

---

## Code Example

### Pseudocode
```text
class DSU:
    parent = array of size N
    rank = array of size N initialized to 0

    function makeSet(i):
        parent[i] = i
        rank[i] = 0

    function find(i):
        if parent[i] == i:
            return i
        // Path Compression: point directly to the root
        parent[i] = find(parent[i])
        return parent[i]

    function union(i, j):
        root_i = find(i)
        root_j = find(j)
        
        if root_i != root_j:
            // Union by Rank
            if rank[root_i] < rank[root_j]:
                parent[root_i] = root_j
            else if rank[root_i] > rank[root_j]:
                parent[root_j] = root_i
            else:
                parent[root_j] = root_i
                rank[root_i] = rank[root_i] + 1
```

### Python Implementation
```python
class DisjointSet:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, i):
        if self.parent[i] == i:
            return i
        # Path compression
        self.parent[i] = self.find(self.parent[i])
        return self.parent[i]

    def union(self, i, j):
        root_i = self.find(i)
        root_j = self.find(j)

        if root_i != root_j:
            # Union by rank
            if self.rank[root_i] < self.rank[root_j]:
                self.parent[root_i] = root_j
            elif self.rank[root_i] > self.rank[root_j]:
                self.parent[root_j] = root_i
            else:
                self.parent[root_j] = root_i
                self.rank[root_i] += 1
```

---

## Dry-Run Trace / Worked Exercise

- **Input**: Elements $0, 1, 2, 3, 4$. Initially all singletons.
- **Operations Sequence**: `union(0, 1)`, `union(1, 2)`, `union(3, 4)`, `union(2, 4)`.

| Step | Operation | Action & Reasoning | `parent` Array State | `rank` Array State |
| :--- | :--- | :--- | :--- | :--- |
| **0** | Init | `makeSet` for all elements | `[0, 1, 2, 3, 4]` | `[0, 0, 0, 0, 0]` |
| **1** | `union(0, 1)` | Roots are 0 and 1. `rank[0]==rank[1]`. Make 0 parent of 1, increment `rank[0]`. | `[0, 0, 2, 3, 4]` | `[1, 0, 0, 0, 0]` |
| **2** | `union(1, 2)` | `find(1)` returns 0. `find(2)` returns 2. `rank[0] > rank[2]`. Make 0 parent of 2. | `[0, 0, 0, 3, 4]` | `[1, 0, 0, 0, 0]` |
| **3** | `union(3, 4)` | Roots are 3 and 4. `rank[3]==rank[4]`. Make 3 parent of 4, increment `rank[3]`. | `[0, 0, 0, 3, 3]` | `[1, 0, 0, 1, 0]` |
| **4** | `union(2, 4)` | `find(2)` returns 0. `find(4)` returns 3. `rank[0]==rank[3]`. Make 0 parent of 3, increment `rank[0]`. | `[0, 0, 0, 0, 3]` | `[2, 0, 0, 1, 0]` |

---

## 5 Viva Trap Questions

1. **Q: What is the exact mathematical definition of the time complexity when using both Union by Rank and Path Compression?**
   - **A:** $O(\alpha(N))$, where $\alpha$ is the inverse Ackermann function. It is not strictly $O(1)$, though it grows so slowly that it remains $\le 4$ for any input size physically representable in the universe.

2. **Q: Can we implement "Union by Size" instead of "Union by Rank"? Does it change the time complexity?**
   - **A:** Yes, Union by Size (attaching the tree with fewer nodes under the larger tree) can replace Union by Rank. It yields the exact same worst-case amortized time bound of $O(\alpha(N))$.

3. **Q: Why do we maintain ranks instead of exact tree heights when using Path Compression?**
   - **A:** Because Path Compression alters tree depth dynamically during `Find` operations, maintaining exact tree heights becomes computationally expensive. Rank acts as a safe upper bound (conservative estimate) of the tree depth.

4. **Q: What happens to the `rank` of a node when Path Compression is executed during a `Find` call?**
   - **A:** Nothing! Ranks are *not* updated during path compression. Because ranks are only upper bounds, leaving them unchanged preserves correctness while saving overhead.

5. **Q: Where is DSU most famously applied in graph algorithms?**
   - **A:** It is used in **Kruskal's Algorithm** for finding the Minimum Spanning Tree (MST) to efficiently check whether adding an edge creates a cycle.

---

## Related Topics
- [[DAA/01_Asymptotic_Notation|Asymptotic Analysis & Notations (Big-O, Omega, Theta)]]
- [[DAA/03_Divide_and_Conquer|Divide and Conquer (Merge Sort, Quick Sort & Binary Search)]]
- [[DAA/04_Greedy_Algorithms|Greedy Algorithms (Activity Selection, Huffman Coding & Fractional Knapsack)]]
- [[DAA/05_Dynamic_Programming|Dynamic Programming (0/1 Knapsack, LCS & Matrix Chain Multiplication)]]
- [[Java/01_OOP_Pillars|OOP Pillars (Encapsulation, Inheritance, Polymorphism, Abstraction)]]
