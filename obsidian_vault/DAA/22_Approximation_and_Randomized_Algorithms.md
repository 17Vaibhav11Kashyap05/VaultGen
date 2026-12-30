---
tags: [daa, semester4, np, randomized]
subject: DAA
semester: 4
difficulty: hard
status: draft
---

# Approximation Algorithms (Vertex Cover, TSP) & Randomized QuickSort

### Concept Summary
- **Approximation Ratio**: Measures the quality of an approximation algorithm. An algorithm achieves a $\rho$-approximation if for every problem instance, the cost $C$ and optimal cost $C^*$ satisfy $\max\left(\frac{C}{C^*}, \frac{C^*}{C}\right) \le \rho$ (where $\rho \ge 1$).
- **Vertex Cover (2-Approx)**: A greedy approach picking arbitrary edges and adding both endpoints to the cover guarantees a 2-approximation for NP-hard Vertex Cover in $O(V + E)$ time.
- **Metric TSP (2-Approx)**: When triangle inequality holds ($d(u,v) \le d(u,w) + d(w,v)$), constructing a Minimum Spanning Tree (MST) and performing a preorder tree walk yields a 2-approximation for the Traveling Salesperson Problem.
- **Randomized QuickSort**: By selecting a pivot uniformly at random, the algorithm avoids worst-case $O(N^2)$ splits caused by malicious inputs, guaranteeing an **expected** time complexity of $O(N \log N)$.

---

### Visual Diagram

```mermaid
graph TD
    A[Start NP-Hard Optimization Problem] --> B{Special Property?}
    B -->|Graph Edges| C[Vertex Cover Greedy 2-Approx]
    B -->|Metric Space / Triangle Inequality| D[Metric TSP MST 2-Approx]
    B -->|No NP Constraint / Sorting| E[Randomized QuickSort Expected O(N log N)]
    C --> F[Pick Uncovered Edge, Add Both Endpoints]
    D --> G[Find MST -> Preorder Walk -> Shortcut]
    E --> H[Random Pivot Selection -> Partition]
```

---

### Complexity & Comparison Table

| Algorithm / Problem Variant | Time Complexity (Best) | Time Complexity (Average) | Time Complexity (Worst) | Auxiliary Space | Approximation Ratio / Note |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Vertex Cover Greedy** | $O(V + E)$ | $O(V + E)$ | $O(V + E)$ | $O(V + E)$ | $2$-Approximation |
| **Metric TSP (MST-based)**| $O(E \log V)$ | $O(E \log V)$ | $O(V^2)$ | $O(V + E)$ | $2$-Approximation |
| **Randomized QuickSort** | $O(N \log N)$ | $O(N \log N)$ | $O(N^2)$ | $O(\log N)$ | Expected $O(N \log N)$ |

---

### Code Example

#### Pseudocode (Randomized Partition)
```text
Randomized-Partition(A, p, r)
    i = Random(p, r)
    exchange A[r] with A[i]
    return Partition(A, p, r)

Randomized-Quicksort(A, p, r)
    if p < r
        q = Randomized-Partition(A, p, r)
        Randomized-Quicksort(A, p, q - 1)
        Randomized-Quicksort(A, q + 1, r)
```

#### Java Implementation (2-Approximation Vertex Cover)
```java
import java.util.*;

public class VertexCoverApprox {
    public static List<int[]> findVertexCover(int V, List<int[]> edges) {
        boolean[] visited = new boolean[V];
        List<int[]> cover = new ArrayList<>();
        
        for (int[] edge : edges) {
            int u = edge[0], v = edge[1];
            if (!visited[u] && !visited[v]) {
                cover.add(new int[]{u, v});
                visited[u] = true;
                visited[v] = true;
            }
        }
        return cover;
    }
}
```

---

### Dry-Run Trace / Worked Example

#### Vertex Cover 2-Approximation Trace
- **Input Graph**: Edges $E = \{(0,1), (1,2), (2,3)\}$ with vertices $V = \{0, 1, 2, 3\}$.
- **Step 1**: Process edge $(0,1)$. Neither $0$ nor $1$ is visited.
  - Add endpoints $\{0, 1\}$ to cover.
  - Mark visited: `visited[0] = true`, `visited[1] = true`.
- **Step 2**: Process edge $(1,2)$. Vertex $1$ is already visited (`true`). Skip adding new edges.
- **Step 3**: Process edge $(2,3)$. Vertex $2$ is not visited (`false`), but vertex $3$ is not visited either.
  - Add endpoints $\{2, 3\}$ to cover.
  - Mark visited: `visited[2] = true`, `visited[3] = true`.
- **Resulting Vertex Cover**: Vertices $\{0, 1, 2, 3\}$. Optimal cover size might be $2$ (e.g., vertices $\{1, 2\}$), making our cover size $4$, yielding a ratio of $4/2 = 2$.

---

### 5 Viva Trap Questions

1. **Q: Why can't we achieve a polynomial-time approximation algorithm with an approximation ratio better than $1.36$ for general TSP unless $P=NP$?**  
   **A:** Because general TSP does not assume the triangle inequality; reducing the Hamiltonian Cycle problem to general TSP proves that approximating it within any polynomial factor is NP-hard.
2. **Q: Does the greedy Vertex Cover approximation guarantee the *minimum* vertex cover?**  
   **A:** No. It guarantees that the size of the returned cover is at most twice the size of the optimal vertex cover ($\le 2 \cdot OPT$).
3. **Q: Why does Randomized QuickSort still have a worst-case time complexity of $O(N^2)$?**  
   **A:** Because randomness only affects the probability distribution of inputs; there is still a non-zero (though astronomically small) statistical chance that the random generator repeatedly picks the worst possible pivot.
4. **Q: What is the mandatory property required for the TSP approximation algorithm to achieve a 2-approximation?**  
   **A:** The metric space property, specifically the Triangle Inequality ($d(u,v) \le d(u,w) + d(w,v)$ for all vertices $u, v, w$).
5. **Q: Can we get a $1.5$-approximation for Metric TSP in polynomial time?**  
   **A:** Yes, using Christofides' Algorithm, which combines an MST with a Minimum Weight Perfect Matching on the odd-degree vertices of the MST.

---

### Related Topics
- [[DAA/01_Asymptotic_Notation|Asymptotic Analysis & Notations (Big-O, Omega, Theta)]]
- [[DAA/03_Divide_and_Conquer|Divide and Conquer (Merge Sort, Quick Sort & Binary Search)]]
- [[DAA/04_Greedy_Algorithms|Greedy Algorithms (Activity Selection, Huffman Coding & Fractional Knapsack)]]
