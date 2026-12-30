---
tags: [daa, dp, dynamic-programming, semester4]
subject: DAA
semester: 4
difficulty: hard
status: draft
---

# Dynamic Programming (0/1 Knapsack, LCS & Matrix Chain Multiplication)

### Concept Summary
- **Dynamic Programming (DP)** solves complex optimization problems by breaking them down into overlapping subproblems, solving each subproblem *only once*, and storing results in a table (memoization or tabulation).
- **Core Prerequisites**: Optimal Substructure (optimal solution of a problem incorporates optimal solutions to subproblems) and Overlapping Subproblems (the same subproblems are re-evaluated multiple times).
- **0/1 Knapsack Problem**: Given weights and values of $n$ items, put items in a knapsack of capacity $W$ to maximize total value. Each item can be picked whole or left behind (0 or 1).
- **Longest Common Subsequence (LCS)**: Find the length of the longest subsequence present in both sequences, where a subsequence maintains relative order but need not be contiguous.
- **Matrix Chain Multiplication (MCM)**: Find the most efficient way to multiply a chain of matrices to minimize the total number of scalar multiplications.

---

### Visual Diagram

```mermaid
flowchart TD
    subgraph DP Workflow
        A[Problem Statement] --> B{Optimal Substructure?}
        B -- Yes --> C{Overlapping Subproblems?}
        C -- Yes --> D[Apply Dynamic Programming]
        D --> E[Top-Down Memoization]
        D --> F[Bottom-Up Tabulation]
    end
```

---

### Complexity / Comparison Table

| Algorithm / Variant | Time Complexity (Best/Avg/Worst) | Auxiliary Space Complexity |
| :--- | :--- | :--- |
| **0/1 Knapsack (Tabulation)** | $O(n \cdot W)$ | $O(n \cdot W)$ (can be optimized to $O(W)$) |
| **Longest Common Subsequence (LCS)** | $O(m \cdot n)$ | $O(m \cdot n)$ (can be optimized to $O(\min(m, n))$) |
| **Matrix Chain Multiplication (MCM)** | $O(n^3)$ | $O(n^2)$ |

---

### Code Example

#### Python Implementation: 0/1 Knapsack (Tabulation)
```python
def knapsack_01(weights, values, capacity):
    n = len(weights)
    # Create a 2D DP table with dimensions (n+1) x (capacity+1) initialized to 0
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            if weights[i - 1] <= w:
                # Max of including the current item or excluding it
                dp[i][w] = max(values[i - 1] + dp[i - 1][w - weights[i - 1]], dp[i - 1][w])
            else:
                dp[i][w] = dp[i - 1][w]

    return dp[n][capacity]
```

---

### Dry-Run Trace / Worked Example

**Input for LCS**:
- Sequence $X = \text{"ABCBDAB"}$ ($m = 7$)
- Sequence $Y = \text{"BDCABA"}$ ($n = 6$)

**DP Table Construction Steps**:
1. Initialize a matrix of size $(7+1) \times (6+1)$ with zeros.
2. Iterate $i$ from 1 to 7 and $j$ from 1 to 6.
3. If $X[i-1] == Y[j-1]$, set $\text{dp}[i][j] = \text{dp}[i-1][j-1] + 1$.
4. Else, set $\text{dp}[i][j] = \max(\text{dp}[i-1][j], \text{dp}[i][j-1])$.

**Final Result**: The bottom-right cell $\text{dp}[7][6] = 4$, representing the length of the LCS (e.g., "BCBA" or "BDAB").

---

### 5 Viva Trap Questions

1. **Why can't the 0/1 Knapsack problem be solved efficiently using a Greedy approach?**
   - Answer: Greedy fails because the 0/1 constraint prevents taking fractions of items. Sorting by value-to-weight ratio does not guarantee global optimality due to remaining capacity gaps.
2. **What is the difference between Memoization and Tabulation?**
   - Answer: Memoization is top-down recursion with caching of subproblem results. Tabulation is bottom-up iteration building solutions iteratively from base cases upwards.
3. **In Matrix Chain Multiplication, why does the time complexity become $O(n^3)$?**
   - Answer: There are $O(n^2)$ subproblems (representing sub-chains from matrix $i$ to $j$), and computing each subproblem requires a loop of length $O(n)$ to try all possible split points $k$.
4. **Can LCS be solved in linear space?**
   - Answer: Yes, the space complexity can be reduced to $O(\min(m, n))$ by only storing the current row and the previous row of the DP table, provided we only need the length of the LCS and not the actual string.
5. **What critical property must a problem possess for DP to be applicable, which Divide and Conquer does not strictly require?**
   - Answer: Overlapping Subproblems. Divide and conquer algorithms solve independent subproblems, whereas DP specifically reuses solutions to overlapping subproblems.

---

### Related Topics
- [[DAA/04_Greedy_Algorithms|Greedy Algorithms (Activity Selection, Huffman Coding & Fractional Knapsack)]]
- [[DAA/02_Recurrence_Relations|Solving Recurrence Relations (Substitution, Tree & Master Theorem)]]
- [[DAA/01_Asymptotic_Notation|Asymptotic Analysis & Notations (Big-O, Omega, Theta)]]
- [[DAA/07_Branch_and_Bound|Branch and Bound (0/1 Knapsack & Traveling Salesperson Problem)]]
