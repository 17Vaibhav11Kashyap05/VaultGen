---
tags: [daa, semester4, branch-and-bound]
subject: DAA
semester: 4
difficulty: hard
status: draft
---

# Branch & Bound Deep Dive (15-Puzzle Problem & Job Assignment)

### Concept Summary
- **Core Principle**: Systematic exploration of state-space trees using bounding functions to prune suboptimal branches early, guaranteeing optimal solutions for optimization and combinatorial problems.
- **Node Evaluation**: Each node $x$ is assigned a cost function $c(x) = g(x) + h(x)$, where $g(x)$ is the exact cost to reach $x$ from the root, and $h(x)$ is a lower bound on the cost to reach a goal from $x$.
- **Bounding**: If the cost of a node exceeds the cost of the current best-known solution (upper bound), the entire subtree rooted at that node is pruned.
- **Comparison to Backtracking**: Backtracking is depth-first with feasibility checks (finding *any* feasible solution), while Branch & Bound uses best-first search with cost bounds (finding the *optimal* solution).
- **FIFO vs LIFO vs LC (Least Cost)**: LC Branch & Bound uses a priority queue (Min-Heap) based on $c(x)$, expanding the most promising node first to minimize state expansions.

---

### Visual Diagram

```mermaid
flowchart TD
    Root["Root Node: Initial State\nCost c(x) = g(x) + h(x)"] --> A["Node A (Cost: 12)"]
    Root --> B["Node B (Cost: 8)"]
    B --> C["Node C (Cost: 10)"]
    B --> D["Node D (Cost: 14)"]
    C --> Goal["Optimal Goal State\nCost: 10"]
    C -.-> Pruned["Pruned Subtree\nCost > Upper Bound"]
    style Goal fill:#d4edda,stroke:#28a745
    style Pruned fill:#f8d7da,stroke:#dc3545
```

---

### Complexity / Comparison Table

| Problem / Algorithm Variant | Best Case Time | Worst Case Time | Auxiliary Space | Optimality Guaranteed? |
| :--- | :--- | :--- | :--- | :--- |
| **15-Puzzle (LC Branch & Bound)** | $O(1)$ | $O(b^d)$ | $O(b^d)$ | Yes (with admissible heuristic) |
| **Job Assignment (LC Branch & Bound)** | $O(n)$ | $O(n! \cdot n)$ | $O(n^2)$ | Yes |
| **0/1 Knapsack (BB)** | $O(1)$ | $O(2^n)$ | $O(n)$ | Yes |

*(Note: $b$ is the branching factor, $d$ is the depth of the optimal solution, and $n$ is the number of jobs/workers).*

---

### Code Example

#### Pseudocode: Least-Cost Branch & Bound Template
```text
Algorithm LeastCostBB(Root, CostFunction)
    PQ = PriorityQueue()
    PQ.push(Root)
    BestCost = Infinity
    BestSolution = null
    
    while PQ is not empty:
        Current = PQ.pop()
        if CostFunction(Current) < BestCost:
            if Current is Goal State:
                BestCost = CostFunction(Current)
                BestSolution = Current
            else:
                for each Child of Current:
                    if CostFunction(Child) < BestCost:
                        PQ.push(Child)
    return BestSolution
```

#### Python Implementation: Job Assignment Problem (Branch & Bound)
```python
import heapq

def calculate_cost(cost_matrix, assigned, worker, job):
    cost = 0
    available_jobs = set(range(len(cost_matrix))) - set(assigned[:worker])
    for w in range(worker + 1, len(cost_matrix)):
        min_val = min(cost_matrix[w][j] for j in available_jobs)
        cost += min_val
    return cost

def solve_job_assignment(cost_matrix):
    n = len(cost_matrix)
    pq = []
    # (cost, worker_id, current_total_cost, assigned_jobs_list)
    initial_bound = sum(min(row) for row in cost_matrix)
    heapq.heappush(pq, (initial_bound, 0, 0, [-1] * n))
    
    min_cost = float('inf')
    
    while pq:
        bound, worker, current_cost, assigned = heapq.heappop(pq)
        
        if worker == n:
            if current_cost < min_cost:
                min_cost = current_cost
            continue
            
        if bound >= min_cost:
            continue
            
        for job in range(n):
            if job not in assigned[:worker]:
                new_assigned = list(assigned)
                new_assigned[worker] = job
                new_cost = current_cost + cost_matrix[worker][job]
                
                if new_cost < min_cost:
                    next_bound = calculate_cost(cost_matrix, new_assigned, worker, job) + new_cost
                    if next_bound < min_cost:
                        heapq.heappush(pq, (next_bound, worker + 1, new_cost, new_assigned))
                        
    return min_cost
```

---

### Dry-Run Trace / Worked Example

Consider a 3x3 Job Assignment Matrix where rows represent workers (0, 1, 2) and columns represent jobs (0, 1, 2):
$$
\text{Cost Matrix} = \begin{bmatrix} 9 & 2 & 7 \\ 6 & 4 & 3 \\ 5 & 8 & 1 \end{bmatrix}
$$

1. **Initial Lower Bound Calculation**:
   - Worker 0 min: $\min(9,2,7) = 2$
   - Worker 1 min: $\min(6,4,3) = 3$
   - Worker 2 min: $\min(5,8,1) = 1$
   - Initial Bound $B_0 = 2 + 3 + 1 = 6$. Push root to Min-Heap with cost $6$.

2. **Expanding Worker 0**:
   - Choose Job 1 (Cost = 2). Remaining workers (1 and 2) minimums from available columns:
     - Worker 1 min (jobs 0, 2): $\min(6, 3) = 3$
     - Worker 2 min (jobs 0, 2): $\min(5, 1) = 1$
   - Total Cost for path = $2 + 3 + 1 = 6$. Push to Priority Queue.

3. **Expanding Worker 1**:
   - From Worker 0 $\rightarrow$ Job 1, choose Worker 1 $\rightarrow$ Job 2 (Cost = 3).
   - Remaining Worker 2 must take Job 0 (Cost = 5).
   - Total Path Cost = $2 (\text{W0-J1}) + 3 (\text{W1-J2}) + 5 (\text{W2-J0}) = 10$.

4. **Terminal Optimization**:
   - Alternative path evaluating Worker 0 $\rightarrow$ Job 1, Worker 1 $\rightarrow$ Job 0 (Cost 6), Worker 2 $\rightarrow$ Job 2 (Cost 1) yields total cost $2 + 6 + 1 = 9$.
   - Algorithm tracks minimum cost = $9$ and prunes any branch whose lower bound $\ge 9$.

---

### 5 Viva Trap Questions

1. **What is the primary difference between Backtracking and Branch & Bound?**
   - Backtracking uses DFS with feasibility pruning to find *any* valid solution, whereas Branch & Bound uses Best-First Search with cost bounds to guarantee *optimal* solutions in optimization problems.

2. **What makes a heuristic function "admissible" in Branch & Bound?**
   - A heuristic $h(x)$ is admissible if it never overestimates the actual cost to reach the optimal goal state from node $x$ ($h(x) \le h^*(x)$).

3. **Why is the space complexity of Branch & Bound often a major bottleneck?**
   - Because Least-Cost Branch & Bound stores the entire state-space frontier in a priority queue (Min-Heap), which can grow exponentially with problem depth $d$.

4. **Can Branch & Bound be implemented using a Stack instead of a Priority Queue?**
   - Yes, that implements Depth-First Branch & Bound (or FIFO with a Queue), which trades away the efficiency of expanding the most promising node for lower memory usage ($O(d)$ space).

5. **In the 15-Puzzle problem, what heuristics are commonly used for $h(x)$?**
   - The Manhattan distance (sum of grid distances each tile is from its goal position) and Misplaced Tiles count; Manhattan distance is preferred as it is more informative and admissible.

---

### Related Topics
- [[DAA/05_Dynamic_Programming|Dynamic Programming (0/1 Knapsack, LCS & Matrix Chain Multiplication)]]
- [[DAA/06_Backtracking|Backtracking (N-Queens, Subset Sum & Graph Coloring)]]
- [[DAA/04_Greedy_Algorithms|Greedy Algorithms (Activity Selection, Huffman Coding & Fractional Knapsack)]]
