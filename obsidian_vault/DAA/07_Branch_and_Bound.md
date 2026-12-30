---
tags: [daa, branch-and-bound, tsp, semester4]
subject: DAA
semester: 4
difficulty: hard
status: draft
---

# Branch and Bound (0/1 Knapsack & Traveling Salesperson Problem)

## Concept Summary
- **Paradigm**: Systematic state-space search used for optimization problems. Unlike Backtracking (which explores paths to find *any* feasible solution), Branch and Bound guarantees finding the *optimal* solution.
- **Branching**: Dividing the problem into smaller sub-problems (child nodes in a state-space tree).
- **Bounding**: Calculating a bound (optimistic estimate) for the objective function of a node to determine its viability. 
- **Pruning**: Discarding any node whose bound is worse than the cost of the currently known best solution ($\text{BestSoFar}$). This drastically cuts down exponential search time.
- **Traversal Strategy**: Typically uses **Best-First Search** (via a Priority Queue) combined with Least-Cost or Greatest-Profit criteria to aggressively find optimal solutions faster.

---

## Visual Diagram

```mermaid
flowchart TD
    Root["Root Node (Level 0)<br>Bound = 40"] --> Left["Include Item 1<br>Bound = 40"]
    Root --> Right["Exclude Item 1<br>Bound = 35"]
    
    Left --> LeftLeft["Include Item 2<br>Bound = 38"]
    Left --> LeftRight["Exclude Item 2<br>Bound = 30"]
    
    Right --> RightLeft["Include Item 2<br>Bound = 35"]
    Right --> RightRight["Exclude Item 2<br>Bound = 20"]

    style Root fill:#4f46e5,stroke:#fff,stroke-width:2px,color:#fff
    style Left fill:#059669,stroke:#fff,stroke-width:2px,color:#fff
    style Right fill:#059669,stroke:#fff,stroke-width:2px,color:#fff
    style LeftLeft fill:#dc2626,stroke:#fff,stroke-width:2px,color:#fff
    style LeftRight fill:#059669,stroke:#fff,stroke-width:2px,color:#fff
```

---

## Complexity / Comparison Table

| Algorithm / Problem | Best Case Time | Worst Case Time | Auxiliary Space | Key Mechanism |
| :--- | :--- | :--- | :--- | :--- |
| **B&B 0/1 Knapsack** | $O(1)$ | $O(2^n)$ | $O(2^n)$ | Fractional knapsack relaxation for bounding |
| **B&B TSP** | $O(n)$ | $O(n!)$ | $O(n!) / O(n)$ | Reduced cost matrix / Lower bound evaluation |
| **Backtracking (Comparison)** | $O(1)$ | $O(2^n)$ | $O(n)$ | Feasibility checks without bounding metrics |
| **Dynamic Programming**| $O(n \cdot W)$ | $O(n \cdot W)$ | $O(n \cdot W)$ | Tabulation using pseudo-polynomial states |

---

## Code Example

### Pseudocode (0/1 Knapsack Branch and Bound)
```text
Algorithm KnapsackB&B(items, Capacity)
    Sort items by value/weight ratio descending
    PQ = PriorityQueue() // ordered by upper bound descending
    root = Node(level=0, profit=0, weight=0, bound=0)
    root.bound = calculateBound(root, items, Capacity)
    PQ.insert(root)
    maxProfit = 0
    
    while PQ is not empty:
        node = PQ.extractMax()
        if node.bound > maxProfit and node.level < items.length:
            // Branch 1: Include next item
            nextLevel = node.level + 1
            withItem = Node(nextLevel, node.profit + items[nextLevel].v, node.weight + items[nextLevel].w)
            if withItem.weight <= Capacity and withItem.profit > maxProfit:
                maxProfit = withItem.profit
            withItem.bound = calculateBound(withItem, items, Capacity)
            if withItem.bound > maxProfit:
                PQ.insert(withItem)
                
            // Branch 2: Exclude next item
            withoutItem = Node(nextLevel, node.profit, node.weight)
            withoutItem.bound = calculateBound(withoutItem, items, Capacity)
            if withoutItem.bound > maxProfit:
                PQ.insert(withoutItem)
    return maxProfit
```

### Python Implementation (TSP Reduced Cost Matrix Concept)
```python
import heapq

class TSPNode:
    def __init__(self, path, cost, reduced_matrix):
        self.path = path              # List of visited cities
        self.cost = cost              # Accumulated cost so far
        self.matrix = reduced_matrix  # Reduced cost matrix

    def __lt__(self, other):
        return self.cost < other.cost

def solve_tsp_bnb(cost_matrix):
    # Core framework for TSP Branch and Bound using Priority Queue
    n = len(cost_matrix)
    pq = []
    # Initial reduction and root creation omitted for brevity
    # Returns minimum cost tour
    return "Optimal Tour Cost via B&B Matrix Reduction"
```

---

## Dry-Run Trace / Worked Example

- **Input**: 0/1 Knapsack with Capacity $W = 10$.
- **Items**: 
  - Item 1: $val = 40, wt = 4$ ($ratio = 10$)
  - Item 2: $val = 42, wt = 6$ ($ratio = 7$)
  - Item 3: $val = 25, wt = 5$ ($ratio = 5$)

### Step-by-Step Execution:
1. **Sort Items**: Already sorted by value/weight ratio descending.
2. **Root Node (Level 0)**:
   - $\text{Profit} = 0, \text{Weight} = 0$.
   - Upper Bound calculation via fractional relaxation: Take Item 1 (40), Item 2 (42), and fractional Item 3 (Capacity left $10 - 4 - 6 = 0$). Wait, total weight $4+6+5 = 15 > 10$. 
   - Bound = $40 + 42 + (\frac{10 - 10}{5}) \times 25 = 82$. $\text{MaxProfit} = 0$.
3. **Branch from Root**:
   - **Include Item 1**: $\text{Profit} = 40, \text{Weight} = 4$. Bound = $40 + 42 + \frac{0}{5}\times 25 = 82$. Add to PQ.
   - **Exclude Item 1**: $\text{Profit} = 0, \text{Weight} = 0$. Bound = $0 + 42 + \frac{4}{6}\times 42 = 70$. Add to PQ.
4. **Expand Include Item 1 Node**:
   - **Include Item 2**: $\text{Profit} = 40 + 42 = 82, \text{Weight} = 10$. $\text{MaxProfit} = 82$. Bound = 82. Weight reaches capacity limit; further branching yields leaf node.
   - **Exclude Item 2**: $\text{Profit} = 40, \text{Weight} = 4$. Include Item 3: $\text{Profit} = 65, \text{Weight} = 9$. $\text{MaxProfit}$ remains $82$ since $65 < 82$.
5. **Termination**: PQ processed, optimal maximum profit found is **82** (Items 1 and 2 selected).

---

## 5 Viva Trap Questions

1. **What is the fundamental difference between Backtracking and Branch and Bound?**
   - Backtracking uses a DFS-like approach primarily for constraint satisfaction and finding *any/all* feasible solutions. Branch and Bound uses a Best-First Search approach specifically designed for *optimization* problems, utilizing bounds to prune non-optimal paths.
2. **Why is a Priority Queue used in Branch and Bound instead of a standard Stack or Queue?**
   - A Priority Queue ensures that nodes are processed based on their bounding values (best bound first, greedy choice), allowing the algorithm to quickly locate a high-quality solution early, which maximizes pruning efficiency for subsequent nodes.
3. **How is the bounding function formulated for the 0/1 Knapsack problem?**
   - It relaxes the integer constraint of the 0/1 knapsack, turning it into a Fractional (Continuous) Knapsack problem which can be solved greedily in $O(n \log n)$ or $O(n)$ time to yield an optimistic upper bound.
4. **Can Branch and Bound have a worst-case time complexity worse than Brute Force?**
   - Yes, in the worst-case scenario where bounding fails to prune any nodes (e.g., due to weak bounds), the algorithm explores the entire state-space tree, taking $O(2^n)$ or $O(n!)$ time while incurring extra overhead for queue management and bound calculations.
5. **What is "State-Space Tree" reduction in the context of the Traveling Salesperson Problem?**
   - It refers to reducing cost matrices by subtracting the minimum values from rows and columns so that at least one zero exists in each row and column, establishing a baseline lower bound and minimizing edge weight choices.

---

## Related Topics
- [[DAA/04_Greedy_Algorithms|Greedy Algorithms (Activity Selection, Huffman Coding & Fractional Knapsack)]]
- [[DAA/05_Dynamic_Programming|Dynamic Programming (0/1 Knapsack, LCS & Matrix Chain Multiplication)]]
- [[DAA/06_Backtracking|Backtracking (N-Queens, Subset Sum & Graph Coloring)]]
