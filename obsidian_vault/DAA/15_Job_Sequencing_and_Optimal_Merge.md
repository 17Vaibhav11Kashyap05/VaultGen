---
tags: [daa, semester4, greedy]
subject: DAA
semester: 4
difficulty: easy
status: draft
---

# Job Sequencing with Deadlines & Optimal Merge Pattern

## Concept Summary
- **Greedy Paradigm Core**: Both algorithms make locally optimal choices to achieve a globally optimal solution.
- **Job Sequencing with Deadlines**: 
  - Given $n$ jobs, each with a specific profit $P_i$ and a deadline $D_i$.
  - Each job takes unit time (1 time slot) to complete.
  - A job earns its profit only if it is completed on or before its deadline.
  - Goal: Find a subset of jobs and an execution schedule that maximizes total profit.
- **Optimal Merge Pattern**:
  - Given $n$ sorted files of various sizes, merge them into a single file.
  - Cost of merging two files is the sum of their sizes.
  - Goal: Minimize the total external merging cost using a greedy approach (always merge the two smallest files first, analogous to Huffman Coding).

## Visual Diagram

```mermaid
flowchart TD
    A[Start Greedy Strategy] --> B{Choose Algorithm}
    B -->|Job Sequencing| C[Sort Jobs by Profit Descending]
    C --> D[Assign each job to latest available slot <= Deadline]
    B -->|Optimal Merge Pattern| E[Insert all file sizes into Min-Heap]
    E --> F[Extract two smallest files & add cost]
    F --> G[Push combined file back to Min-Heap]
    G --> H{Heap size > 1?}
    H -->|Yes| F
    H -->|No| I[Return Total Min Cost]
```

## Complexity / Comparison Table

| Algorithm / Variant | Best Case Time | Average Case Time | Worst Case Time | Auxiliary Space |
| :--- | :--- | :--- | :--- | :--- |
| **Job Sequencing (Simple)** | $O(n)$ | $O(n^2)$ | $O(n^2)$ | $O(n)$ |
| **Job Sequencing (Disjoint Set)** | $O(n \log n)$ | $O(n \log n)$ | $O(n \log n \alpha(n))$ | $O(n)$ |
| **Optimal Merge Pattern** | $O(n \log n)$ | $O(n \log n)$ | $O(n \log n)$ | $O(n)$ |

## Code Example

### Pseudocode
```text
Algorithm JobSequencing(Jobs, n, maxDeadline)
1. Sort all Jobs in descending order of Profit (P)
2. Initialize an array Result[] of size maxDeadline to false/empty
3. Initialize slot[] array of size maxDeadline to false
4. For i = 1 to n:
5.     For j = min(maxDeadline, Job[i].deadline) down to 1:
6.         If slot[j] is false:
7.             Result[j] = Job[i].id
8.             slot[j] = true
9.             Break
10. Return Result[]
```

### Python Implementation
```python
def job_sequencing(jobs):
    # Sort jobs in descending order of profit
    jobs.sort(key=lambda x: x['profit'], reverse=True)
    max_deadline = max(job['deadline'] for job in jobs)
    
    result = [None] * max_deadline
    slot = [False] * max_deadline
    total_profit = 0

    for job in jobs:
        # Find a free slot from deadline down to 0
        for j in range(min(max_deadline, job['deadline']) - 1, -1, -1):
            if not slot[j]:
                slot[j] = True
                result[j] = job['id']
                total_profit += job['profit']
                break
                
    return result, total_profit
```

## Dry-Run Trace / Worked Example

### Job Sequencing Trace
- **Input Jobs**: 
  - $J_1$: Profit = 20, Deadline = 2
  - $J_2$: Profit = 15, Deadline = 2
  - $J_3$: Profit = 10, Deadline = 1
  - $J_4$: Profit = 5, Deadline = 3
- **Step 1**: Sort by profit descending: $J_1(20), J_2(15), J_3(10), J_4(5)$. Max Deadline = 3.
- **Step 2**: Initialize slots for time periods: `[Slot 1, Slot 2, Slot 3]` $\rightarrow$ `[Empty, Empty, Empty]`.
- **Step 3**: 
  - Process $J_1$ (Profit 20, Deadline 2): Check slots 2, then 1. Slot 2 is free. Assign $J_1$ to Slot 2. Slots: `[Empty, J1, Empty]`.
  - Process $J_2$ (Profit 15, Deadline 2): Check slots 2, then 1. Slot 2 is full, Slot 1 is free. Assign $J_2$ to Slot 1. Slots: `[J2, J1, Empty]`.
  - Process $J_3$ (Profit 10, Deadline 1): Check slot 1. Slot 1 is full. Skip.
  - Process $J_4$ (Profit 5, Deadline 3): Check slots 3, 2, 1. Slot 3 is free. Assign $J_4$ to Slot 3. Slots: `[J2, J1, J4]`.
- **Final Output**: Execution Order: $J_2 \rightarrow J_1 \rightarrow J_4$, Total Profit = $15 + 20 + 5 = 40$.

## 5 Viva Trap Questions

1. **Q: Why do we assign jobs to the *latest* possible slot less than or equal to the deadline instead of the earliest?**
   - **A:** Assigning to the latest possible slot leaves earlier slots open for other jobs that have strict, tighter deadlines, maximizing our chances of fitting more high-profit jobs.

2. **Q: What is the primary data structure used to optimize the Optimal Merge Pattern algorithm to $O(n \log n)$?**
   - **A:** A Min-Heap (Priority Queue), which allows us to efficiently extract the two smallest file sizes in $O(\log n)$ time.

3. **Q: Can Job Sequencing with Deadlines be solved using Dynamic Programming?**
   - **A:** While it exhibits optimal substructure, it is typically solved via Greedy because the greedy choice property holds directly when sorted by maximum profit, avoiding DP state explosion.

4. **Q: What is the worst-case time complexity of the naive Job Sequencing algorithm and when does it occur?**
   - **A:** $O(n^2)$, which occurs when all jobs have the same large deadline, requiring a linear scan of the slot array for every single job.

5. **Q: How does Optimal Merge Pattern differ conceptually from Huffman Coding?**
   - **A:** Huffman Coding merges character frequencies to build a prefix code tree where edge lengths matter, whereas Optimal Merge Pattern simply aggregates file sizes to compute the minimal total merging cost.

## Related Topics
- [[DAA/04_Greedy_Algorithms|Greedy Algorithms (Activity Selection, Huffman Coding & Fractional Knapsack)]]
- [[DAA/01_Asymptotic_Notation|Asymptotic Analysis & Notations (Big-O, Omega, Theta)]]
- [[DAA/05_Dynamic_Programming|Dynamic Programming (0/1 Knapsack, LCS & Matrix Chain Multiplication)]]
