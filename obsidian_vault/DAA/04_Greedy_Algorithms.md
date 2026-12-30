---
tags: [daa, greedy, optimization, semester4]
subject: DAA
semester: 4
difficulty: medium
status: draft
---

# Greedy Algorithms (Activity Selection, Huffman Coding & Fractional Knapsack)

## 1. Concept Summary
- **Greedy Strategy**: Makes the locally optimal choice at each stage with the hope of finding a global optimum. It never reconsiders previous choices.
- **Key Properties**:
  - **Greedy Choice Property**: A globally optimal solution can be arrived at by making a locally optimal (greedy) choice.
  - **Optimal Substructure**: An optimal solution to the problem contains optimal solutions to subproblems.
- **Activity Selection**: Maximize the number of mutually compatible activities. *Greedy Choice*: Always pick the activity with the earliest finish time.
- **Fractional Knapsack**: Maximize total value in a knapsack of capacity $W$ where items can be broken. *Greedy Choice*: Always pick the item with the highest value-to-weight ratio ($v_i/w_i$).
- **Huffman Coding**: Lossless data compression algorithm. *Greedy Choice*: Always merge the two nodes with the lowest frequencies to build an optimal prefix tree.

## 2. Visual Diagram

```mermaid
flowchart TD
    A[Greedy Problem Optimization] --> B[Activity Selection]
    A --> C[Fractional Knapsack]
    A --> D[Huffman Coding]
    
    B --> B1[Sort by Finish Time]
    B --> B2[Select Non-overlapping]
    
    C --> C1[Sort by Ratio v/w]
    C --> C2[Take Whole or Fraction]
    
    D --> D1[Sort by Frequencies]
    D --> D2[Merge Min-Freq Nodes]
```

## 3. Complexity / Comparison Table

| Algorithm | Best Case Time | Average Case Time | Worst Case Time | Auxiliary Space |
| :--- | :--- | :--- | :--- | :--- |
| **Activity Selection** | $O(N \log N)$ | $O(N \log N)$ | $O(N \log N)$ | $O(1)$ *(if pre-sorted)* |
| **Fractional Knapsack** | $O(N \log N)$ | $O(N \log N)$ | $O(N \log N)$ | $O(N)$ |
| **Huffman Coding** | $O(N \log N)$ | $O(N \log N)$ | $O(N \log N)$ | $O(N)$ |

*Note: The $O(N \log N)$ term in all three algorithms is dominated by the initial sorting step.*

## 4. Code Example

### Pseudocode & Python Implementation (Fractional Knapsack)
```python
class Item:
    def __init__(self, value, weight):
        self.value = value
        self.weight = weight
        self.ratio = value / weight

def fractional_knapsack(capacity, items):
    # Sort items by value-to-weight ratio in descending order
    items.sort(key=lambda x: x.ratio, reverse=True)
    total_value = 0.0
    
    for item in items:
        if capacity >= item.weight:
            capacity -= item.weight
            total_value += item.value
        else:
            total_value += item.value * (capacity / item.weight)
            break
            
    return total_value
```

## 5. Dry-Run Trace / Worked Example

### Input for Activity Selection
Consider 4 activities with Start ($S$) and Finish ($F$) times:
- $A_1 = (1, 3)$
- $A_2 = (2, 5)$
- $A_3 = (4, 7)$
- $A_4 = (1, 8)$

### Step-by-Step Execution
1. **Sort by finish time $F$**: Already sorted: $A_1(1,3), A_2(2,5), A_3(4,7), A_4(1,8)$.
2. **Select first activity**: Pick $A_1$ (Finish time = 3). Selected Set = $\{A_1\}$.
3. **Compare next ($A_2$)**: Start time of $A_2$ is 2, which is $< 3$ (overlap). **Reject $A_2$**.
4. **Compare next ($A_3$)**: Start time of $A_3$ is 4, which is $\ge 3$ (compatible). **Select $A_3$** (Finish time = 7). Selected Set = $\{A_1, A_3\}$.
5. **Compare next ($A_4$)**: Start time of $A_4$ is 1, which is $< 7$ (overlap). **Reject $A_4$**.
- **Final Output**: $\{A_1, A_3\}$.

## 6. 5 Viva Trap Questions

1. **Why does the Greedy approach fail for the 0/1 Knapsack problem?**
   - *Answer:* Because 0/1 Knapsack lacks the "Greedy Choice Property" due to capacity waste (residual empty space), meaning local ratio optimization might leave total space under-utilized compared to a global dynamic programming combination.
2. **What is the exact condition required for a problem to be solved via Greedy algorithms?**
   - *Answer:* It must exhibit both the **Greedy Choice Property** (local optimal choices lead to global optimum) and **Optimal Substructure** (optimal solution contains optimal sub-solutions).
3. **Can Huffman Coding generate variable-length codes that cause ambiguity during decoding?**
   - *Answer:* No. Huffman codes are **prefix codes** (no code is a prefix of another), which ensures unambiguous decoding without needing explicit delimiters.
4. **If Activity Selection is pre-sorted by finish time, what is its optimal time complexity?**
   - *Answer:* $O(N)$, because we only need a single linear scan to check compatibility against the last selected finish time.
5. **Is it always true that sorting by the highest value guarantees an optimal solution in Fractional Knapsack?**
   - *Answer:* No, sorting strictly by raw value (ignoring weight) fails. We must sort by the **value-to-weight ratio** ($v_i/w_i$).

## 7. Related Topics
- [[DAA/01_Asymptotic_Notation|Asymptotic Analysis & Notations (Big-O, Omega, Theta)]]
- [[DAA/03_Divide_and_Conquer|Divide and Conquer (Merge Sort, Quick Sort & Binary Search)]]
- [[DAA/05_Dynamic_Programming|Dynamic Programming (0/1 Knapsack, LCS & Matrix Chain Multiplication)]]
- [[Java/01_OOP_Pillars|OOP Pillars (Encapsulation, Inheritance, Polymorphism, Abstraction)]]
