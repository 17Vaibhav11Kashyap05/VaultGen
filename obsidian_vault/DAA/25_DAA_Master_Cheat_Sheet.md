---
tags: [daa, semester4, exam-prep, cheat-sheet]
subject: DAA
semester: 4
difficulty: medium
status: draft
---

# DAA Algorithm Selection & Complexity Master Cheat Sheet

### Concept Summary
- **Asymptotic Analysis**: Evaluates how running time scales as input size $n \to \infty$ using $O, \Omega, \Theta$.
- **Divide and Conquer**: Breaks a problem into subproblems, solves them recursively, and combines results (e.g., Merge Sort $\Theta(n \log n)$).
- **Greedy Paradigm**: Makes the locally optimal choice at each stage with the intent of finding the global optimum (e.g., Fractional Knapsack, Dijkstra).
- **Dynamic Programming (DP)**: Solves complex problems by breaking them down into overlapping subproblems, storing results in a table (memoization/tabulation) (e.g., 0/1 Knapsack, LCS).
- **Backtracking**: Builds candidates incrementally and abandons ("backtracks") a path as soon as it determines it cannot lead to a valid solution (e.g., N-Queens).

---

### Visual Diagram

```mermaid
flowchart TD
    Start([Start Algorithm Design]) --> Q1{Optimal Substructure & Overlapping Subproblems?}
    Q1 -- Yes --> DP[Dynamic Programming]
    Q1 -- No --> Q2{Greedy Choice Property Holds?}
    Q2 -- Yes --> Greedy[Greedy Algorithm]
    Q2 -- No --> Q3{Breaks into independent subproblems?}
    Q3 -- Yes --> DC[Divide and Conquer]
    Q3 -- No --> BT[Backtracking / Branch & Bound]
```

---

### Complexity & Comparison Table

| Paradigm / Algorithm | Best Case Time | Average Case Time | Worst Case Time | Auxiliary Space |
| :--- | :--- | :--- | :--- | :--- |
| **Merge Sort** | $\Omega(n \log n)$ | $\Theta(n \log n)$ | $O(n \log n)$ | $O(n)$ |
| **Quick Sort** | $\Omega(n \log n)$ | $\Theta(n \log n)$ | $O(n^2)$ | $O(\log n)$ |
| **Fractional Knapsack** | $\Omega(n \log n)$ | $\Theta(n \log n)$ | $O(n \log n)$ | $O(1)$ |
| **0/1 Knapsack (DP)** | $\Omega(nW)$ | $\Theta(nW)$ | $O(nW)$ | $O(nW)$ |
| **N-Queens (Backtracking)**| $\Omega(N)$ | $\Theta(N!)$ | $O(N!)$ | $O(N)$ |

---

### Code Example

#### Pseudocode
```text
Algorithm SelectionGuide(problemType, inputSize)
    if problemType == "Subproblems Overlap" and "Optimal Substructure"
        return DynamicProgramming(input)
    else if problemType == "Greedy Property Holds"
        return GreedyChoice(input)
    else
        return BacktrackingSearch(input)
end Algorithm
```

#### Java Implementation (Greedy Activity Selection Selector)
```java
import java.util.Arrays;
import java.util.Comparator;

public class ActivitySelector {
    public static void selectActivities(int[] start, int[] finish) {
        int n = start.length;
        Integer[] index = new Integer[n];
        for (int i = 0; i < n; i++) index[i] = i;

        Arrays.sort(index, Comparator.comparingInt(i -> finish[i]));

        int i = 0;
        System.out.print("Selected Activities: " + index[0] + " ");
        for (int j = 1; j < n; j++) {
            if (start[index[j]] >= finish[index[i]]) {
                System.out.print(index[j] + " ");
                i = j;
            }
        }
    }
}
```

---

### Dry-Run Trace / Worked Example

**Input**: Activity start times `[1, 3, 0, 5, 8, 5]`, finish times `[2, 4, 6, 7, 9, 9]`.
1. **Sort by Finish Time**: 
   - A0: (1, 2)
   - A1: (3, 4)
   - A2: (0, 6)
   - A3: (5, 7)
   - A4: (8, 9)
   - A5: (5, 9)
2. **Step 1**: Select first sorted activity A0 (finish = 2).
3. **Step 2**: Compare next (A1: start 3 $\ge$ finish 2). Select A1 (finish = 4).
4. **Step 3**: Compare A2 (start 0 < finish 4) $\to$ Skip.
5. **Step 4**: Compare A3 (start 5 $\ge$ finish 4). Select A3 (finish = 7).
6. **Step 5**: Compare A4 (start 8 $\ge$ finish 7). Select A4 (finish = 9).
- **Final Output**: Selected Activities: A0, A1, A3, A4.

---

### 5 Viva Trap Questions

1. **When should you choose Dynamic Programming over Divide and Conquer?**
   - Use DP when subproblems are **overlapping** (recomputed multiple times). Divide and Conquer splits problems into independent subproblems.
2. **Why is Quick Sort preferred over Merge Sort in practice despite having the same average time complexity?**
   - Quick Sort exhibits better cache locality and has a smaller constant factor, plus it can be implemented in-place ($O(\log n)$ auxiliary space vs Merge Sort's $O(n)$).
3. **Does the Greedy approach always yield the optimal solution for the 0/1 Knapsack problem?**
   - No. Greedy fails for 0/1 Knapsack because items cannot be broken; DP or Branch & Bound must be used. Greedy works for **Fractional** Knapsack.
4. **What is the primary limitation of Memoization compared to Tabulation?**
   - Memoization (top-down) incurs recursive function call overhead and stack space risk, whereas tabulation (bottom-up) is iterative and avoids recursion depth limits.
5. **How does Backtracking differ from Brute Force?**
   - Backtracking systematically prunes entire subtrees of invalid search spaces as soon as a constraint violation is detected, avoiding complete exhaustive enumeration.

---

### Related Topics
- [[DAA/01_Asymptotic_Notation|Asymptotic Analysis & Notations (Big-O, Omega, Theta)]]
- [[DAA/03_Divide_and_Conquer|Divide and Conquer (Merge Sort, Quick Sort & Binary Search)]]
- [[DAA/04_Greedy_Algorithms|Greedy Algorithms (Activity Selection, Huffman Coding & Fractional Knapsack)]]
- [[DAA/05_Dynamic_Programming|Dynamic Programming (0/1 Knapsack, LCS & Matrix Chain Multiplication)]]
- [[DAA/06_Backtracking|Backtracking (N-Queens, Subset Sum & Graph Coloring)]]
