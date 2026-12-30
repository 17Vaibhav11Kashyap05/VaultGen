---
tags: [daa, backtracking, search, semester4]
subject: DAA
semester: 4
difficulty: medium
status: draft
---

# Backtracking (N-Queens, Subset Sum & Graph Coloring)

## Concept Summary
- **Definition:** Backtracking is an algorithmic technique for solving problems recursively by trying to build a solution incrementally, one piece at a time, removing those solutions that fail to satisfy the constraints of the problem at any point of time.
- **State-Space Tree:** Backtracking systematically searches the state-space tree. Nodes represent partial solutions; edges represent choices.
- **Pruning (Bounding Functions):** The core advantage of backtracking over brute force is **bounding**. If a partial solution violates problem constraints, the algorithm prunes the entire subtree beneath it, instantly backtracking to the parent node.
- **Classic Variants:**
  - **N-Queens:** Place $N$ non-attacking queens on an $N \times N$ chessboard.
  - **Subset Sum:** Find subsets of numbers that sum up to a specific target $M$.
  - **Graph Coloring:** Color graph vertices using at most $m$ colors such that no adjacent vertices share the same color.

---

## Visual Diagram

```mermaid
graph TD
    Root([Root: Empty Board]) --> Q1_1[Queen at Row 1, Col 1]
    Root --> Q1_2[Queen at Row 1, Col 2]
    Q1_1 --> Q2_3[Queen at Row 2, Col 3]
    Q1_1 --> Q2_4[Queen at Row 2, Col 4]
    Q2_3 --> Prune[Constraint Violation: Prune Subtree]
    Q2_4 --> Valid[Valid Partial Solution]
```

---

## Complexity / Comparison Table

| Algorithm / Problem | Best Case Time | Average Case Time | Worst Case Time | Space Complexity (Auxiliary) |
| :--- | :--- | :--- | :--- | :--- |
| **N-Queens** | $O(N)$ | $O(N!)$ | $O(N!) \text{ or } O(N^N)$ | $O(N)$ (recursion stack + board) |
| **Subset Sum** | $O(2^n)$ (Best/Avg) | $O(2^n)$ | $O(2^n)$ | $O(n)$ (recursion stack) |
| **Graph Coloring** | $O(V + E)$ | $O(m^V)$ | $O(m^V)$ | $O(V)$ (color array + stack) |

---

## Code Example

### Python Implementation: N-Queens Problem
```python
def solve_n_queens(n):
    col = set()
    pos_diag = set()  # (r + c)
    neg_diag = set()  # (r - c)
    res = []
    board = [["." * n] for _ in range(n)]

    def backtrack(r):
        if r == n:
            res.append(["".join(row) for row in board])
            return

        for c in range(n):
            if c in col or (r + c) in pos_diag or (r - c) in neg_diag:
                continue

            col.add(c)
            pos_diag.add(r + c)
            neg_diag.add(r - c)
            board[r] = board[r][:c] + "Q" + board[r][c+1:]

            backtrack(r + 1)

            col.remove(c)
            pos_diag.remove(r + c)
            neg_diag.remove(r - c)
            board[r] = board[r][:c] + "." + board[r][c+1:]

    backtrack(0)
    return res
```

---

## Dry-Run Trace / Worked Example

### Subset Sum Trace
- **Input Set:** `[2, 3, 5]`, **Target ($M$):** `5`
- **Initial Call:** `backtrack(index=0, current_sum=0, path=[])`

1. **Index 0, Element `2`:** Include `2`. New sum = $0 + 2 = 2$. Path = `[2]`.
   - **Index 1, Element `3`:** Include `3`. New sum = $2 + 3 = 5$. Path = `[2, 3]`.
     - `current_sum == M` (5 == 5). **Valid Solution Found:** `[2, 3]`. Return.
2. **Backtrack from `3`:** Exclude `3`. Sum returns to $2$.
   - **Index 2, Element `5`:** Include `5`. New sum = $2 + 5 = 7 > 5$. Prune subtree (exceeds target).
3. **Backtrack to Root:** Exclude `2`. Sum = $0$. Path = `[]`.
   - **Index 1, Element `3`:** Include `3`. New sum = $3$. Path = `[3]`.
     - **Index 2, Element `5`:** Include `5`. New sum = $3 + 5 = 8 > 5$. Prune.
4. **Backtrack to Root:** Exclude `3`. Sum = $0$.
   - **Index 2, Element `5`:** Include `5`. New sum = $5$. Path = `[5]`.
     - Target reached. **Valid Solution Found:** `[5]`.

---

## 5 Viva Trap Questions

1. **What is the fundamental difference between Backtracking and Dynamic Programming?**
   - *Answer:* Dynamic Programming is used for optimization problems with overlapping subproblems, whereas Backtracking is a search strategy used for constraint satisfaction problems where overlapping subproblems are not mandatory.
2. **Why is the worst-case time complexity of Graph Coloring $O(m^V)$?**
   - *Answer:* In the worst-case, for each of the $V$ vertices, the algorithm tries all $m$ available colors before finding a contradiction or valid allocation, resulting in $m \times m \times \dots (V \text{ times})$.
3. **Can Backtracking be implemented iteratively?**
   - *Answer:* Yes, any recursive backtracking algorithm can be transformed into an iterative one using an explicit stack to mimic the system call stack.
4. **How does Branch and Bound differ from Backtracking?**
   - *Answer:* Backtracking is primarily a depth-first search used for finding *any* or *all* feasible solutions, whereas Branch and Bound is used specifically for *optimization* problems, evaluating bounds to find the global optimum.
5. **What is the role of state-space tree pruning?**
   - *Answer:* Pruning cuts off branches of the state-space tree that fail feasibility criteria early, preventing unnecessary exponential expansions and reducing time complexity.

---

## Related Topics
- [[DAA/01_Asymptotic_Notation|Asymptotic Analysis & Notations (Big-O, Omega, Theta)]]
- [[DAA/03_Divide_and_Conquer|Divide and Conquer (Merge Sort, Quick Sort & Binary Search)]]
- [[DAA/05_Dynamic_Programming|Dynamic Programming (0/1 Knapsack, LCS & Matrix Chain Multiplication)]]
- [[DAA/07_Branch_and_Bound|Branch and Bound (0/1 Knapsack & Traveling Salesperson Problem)]]
