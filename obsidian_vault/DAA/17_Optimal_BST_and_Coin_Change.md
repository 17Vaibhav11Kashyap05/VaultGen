---
tags: [daa, semester4, dp]
subject: DAA
semester: 4
difficulty: hard
status: draft
---

# Optimal Binary Search Tree (OBST) & DP Coin Change / Edit Distance

### Concept Summary
- **Optimal Binary Search Tree (OBST):** Given a set of keys with specified search frequencies, construct a BST minimizing total search cost. Uses dynamic programming over subtrees; leverages the *Knuth's Speed-up Property* to optimize running time from $O(n^3)$ to $O(n^2)$.
- **Coin Change Problem (DP):** Find the minimum number of coins (or total number of ways) to make a target value using a given set of coin denominations. 
- **Edit Distance (Levenshtein Distance):** Computes the minimum number of single-character edits (insertions, deletions, substitutions) required to transform one string into another.

---

### Visual Diagram

```mermaid
flowchart TD
    subgraph OBST [Optimal BST Subtree Root Choice]
        Root["Root r (i to j)"] --> Left["Left Subtree (i to r-1)"]
        Root --> Right["Right Subtree (r+1 to j)"]
        Cost["Cost = sum(frequencies) + Cost(L) + Cost(R)"]
    end
```

---

### Complexity / Comparison Table

| Algorithm | Time Complexity (Best) | Time Complexity (Average/Worst) | Auxiliary Space |
| :--- | :--- | :--- | :--- |
| **OBST (Standard DP)** | $O(n^3)$ | $O(n^3)$ | $O(n^2)$ |
| **OBST (Knuth's Optimization)** | $O(n^2)$ | $O(n^2)$ | $O(n^2)$ |
| **Coin Change (Min Coins)** | $O(S \cdot n)$ | $O(S \cdot n)$ | $O(S)$ |
| **Edit Distance** | $O(m \cdot n)$ | $O(m \cdot n)$ | $O(m \cdot n)$ or $O(\min(m,n))$ |

*(Note: $n$ = number of keys/coins, $S$ = target sum, $m, n$ = lengths of strings)*

---

### Code Example

#### Python Implementation: Edit Distance
```python
def edit_distance(str1, str2):
    m, n = len(str1), len(str2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(m + 1):
        for j in range(n + 1):
            if i == 0:
                dp[i][j] = j  (Insertions)
            elif j == 0:
                dp[i][j] = i  (Deletions)
            elif str1[i - 1] == str2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(
                    dp[i][j - 1],    # Insert
                    dp[i - 1][j],    # Delete
                    dp[i - 1][j - 1] # Substitute
                )
    return dp[m][n]
```

---

### Dry-Run Trace / Worked Example

**Edit Distance Trace:** `str1 = "cat"`, `str2 = "cut"`
- Dimensions: $3 \times 3$ matrix (`dp[4][4]`).
- Base cases: `dp[0][j] = j` and `dp[i][0] = i`.
- Row 1 (`'c'`): matches `'c'` at `dp[1][1]`, cost becomes `0`. Rest calculated via min transitions.
- Final Matrix:
  ```text
    0 1 2 3
  0 [0, 1, 2, 3]
  1 [1, 0, 1, 2]
  2 [2, 1, 1, 2]
  3 [3, 2, 2, 1]
  ```
- Result at `dp[3][3] = 1` (Substitute `'a'` with `'u'`).

---

### 5 Viva Trap Questions

1. **Why can't we use a simple greedy approach for the Coin Change problem with arbitrary coin denominations?**
   - A greedy approach always picking the largest coin smaller than remaining value fails for certain systems (e.g., coins `{1, 3, 4}` for target `6`), where greedy yields `4+1+1` (3 coins) instead of optimal `3+3` (2 coins).
2. **What is the primary difference between Matrix Chain Multiplication and OBST DP state transitions?**
   - MCM minimizes scalar multiplication costs based on matrix dimensions, whereas OBST minimizes expected search cost weighted by access frequencies of keys.
3. **How does Knuth's optimization improve OBST time complexity from $O(n^3)$ to $O(n^2)$?**
   - It restricts the range of possible root choices for subproblems using root table bounds: $R[i][j-1] \le R[i][j] \le R[i+1][j]$.
4. **In Edit Distance, what does a backtracking path from `dp[m][n]` to `dp[0][0]` represent?**
   - It represents the exact sequence of optimal edit operations (insertions, deletions, substitutions) required to transform `str1` into `str2`.
5. **Can the space complexity of the Edit Distance algorithm be optimized to $O(\min(m, n))$? Why?**
   - Yes, because computing row $i$ in the DP table only requires values from row $i-1$ and row $i$, allowing space reduction if full traceback paths are not required.

---

### Related Topics
- [[DAA/05_Dynamic_Programming|Dynamic Programming (0/1 Knapsack, LCS & Matrix Chain Multiplication)]]
- [[DAA/03_Divide_and_Conquer|Divide and Conquer (Merge Sort, Quick Sort & Binary Search)]]
- [[DAA/04_Greedy_Algorithms|Greedy Algorithms (Activity Selection, Huffman Coding & Fractional Knapsack)]]
- [[DAA/02_Recurrence_Relations|Solving Recurrence Relations (Substitution, Tree & Master Theorem)]]
