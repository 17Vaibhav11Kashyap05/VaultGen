---
tags: [daa, semester4, complexity, amortized]
subject: DAA
semester: 4
difficulty: hard
status: draft
---

# Amortized Analysis (Aggregate, Accounting & Potential Methods)

## Concept Summary
- **Amortized Analysis Definition**: Determines the average time per operation *in the worst-case scenario* over a sequence of operations, proving that high-cost operations are rare.
- **Aggregate Method**: Computes the total worst-case cost of a sequence of $n$ operations ($T(n)$) and divides by $n$. Amortized cost per operation = $T(n)/n$.
- **Accounting Method**: Assigns customized "amortized costs" to individual operations. Overcharging some operations stores "credit" in data structure components, which is later used to pay for undercharged, high-cost operations (Actual Cost $\le$ Amortized Cost + Credit Change).
- **Potential Method**: Represents accumulated credit globally via a potential function $\Phi$ mapping data structure states to real numbers. Amortized cost $\hat{c}_i = c_i + \Phi(D_i) - \Phi(D_{i-1})$.
- **Key Invariant**: Across all legal sequences of operations, total amortized cost must be an upper bound on total actual cost: $\sum \hat{c}_i \ge \sum c_i$ (ensured by keeping $\Phi(D_i) \ge \Phi(D_0)$).

---

## Visual Diagram

```mermaid
flowchart TD
    A[Amortized Analysis Techniques] --> B[Aggregate Method]
    A --> C[Accounting Method]
    A --> D[Potential Method]
    
    B --> B1[Compute Total Cost T n]
    B --> B2[Divide by n for Average]
    
    C --> C1[Overcharge Fast Ops]
    C --> C2[Store Credit in Nodes]
    C --> C3[Spend Credit on Slow Ops]
    
    D --> D1[Define Potential Function Phi D]
    D --> D2[Amortized = Actual + Delta Phi]
    D --> D3[Ensure Phi Final >= Phi Initial]
```

---

## Complexity / Comparison Table

| Data Structure / Operation | Aggregate Method (Worst-case / $n$) | Accounting Method (Amortized Cost) | Potential Method (Amortized Cost) | Auxiliary Space |
| :--- | :--- | :--- | :--- | :--- |
| **Dynamic Array Push** | $O(n) / n = O(1)$ | $O(1)$ | $O(1)$ | $O(n)$ |
| **Binary Counter Increment** | $O(n) / n = O(1)$ | $O(1)$ | $O(1)$ | $O(k)$ bits |
| **Splay Tree Access** | $O(n \log n) / n = O(\log n)$ | $O(\log n)$ | $O(\log n)$ | $O(n)$ |

---

## Code Example

```python
class DynamicArray:
    def __init__(self):
        self.capacity = 1
        self.size = 0
        self.array = [0] * self.capacity

    def push_back(self, element):
        # Actual cost: O(1) normally, O(size) when resizing
        if self.size == self.capacity:
            self._resize(2 * self.capacity)
        
        self.array[self.size] = element
        self.size += 1

    def _resize(self, new_capacity):
        new_array = [0] * new_capacity
        for i in range(self.size):
            new_array[i] = self.array[i]
        self.array = new_array
        self.capacity = new_capacity

# Python execution driver
if __name__ == "__main__":
    arr = DynamicArray()
    for i in range(5):
        arr.push_back(i)
    print("Final Array Size:", arr.size, "Capacity:", arr.capacity)
```

---

## Dry-Run Trace / Worked Example

**Trace**: Dynamic Array Expansion across 4 insertions ($n = 4$). Initial capacity = 1.

| Operation ($i$) | Element Added | Actual Cost ($c_i$) [Copy + Write] | Resize Triggered? | New Capacity | Amortized Cost ($\hat{c}_i$) [Accounting: 3 coins] | Credit Balance |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | `A` | $1$ ($0$ copies + $1$ write) | No | 1 | $3$ | $2$ |
| 2 | `B` | $2$ ($1$ copy + $1$ write) | Yes ($1 \to 2$) | 2 | $3$ | $2 + 3 - 2 = 3$ |
| 3 | `C` | $3$ ($2$ copies + $1$ write) | Yes ($2 \to 4$) | 4 | $3$ | $3 + 3 - 3 = 3$ |
| 4 | `D` | $1$ ($0$ copies + $1$ write) | No | 4 | $3$ | $3 + 3 - 1 = 5$ |

- **Total Actual Cost**: $1 + 2 + 3 + 1 = 7$ units.
- **Total Amortized Cost**: $3 + 3 + 3 + 3 = 12$ units ($\ge 7$, valid upper bound).

---

## 5 Viva Trap Questions

1. **Q: Can amortized analysis guarantee a bound on the worst-case execution time of a *single* operation?**
   - **A:** No. Amortized analysis bounds the average cost *per operation* over a *sequence* of operations. Individual operations can still be expensive ($O(n)$).
2. **Q: In the Accounting Method, what does it mean if the credit balance drops below zero at any point?**
   - **A:** It indicates an invalid choice of amortized costs; the assigned amortized cost is too low to cover actual costs, violating the invariant $\sum \hat{c}_i \ge \sum c_i$.
3. **Q: How does the Potential Method differ fundamentally from the Accounting Method?**
   - **A:** Accounting assigns credit to specific individual components (tokens on objects) of the data structure, whereas the Potential Method assigns credit as a single global scalar function $\Phi$ of the entire data structure state.
4. **Q: If $\Phi(D_n) < \Phi(D_0)$ after a sequence of $n$ operations, does the amortized cost still upper bound the actual cost?**
   - **A:** No. To ensure $\sum \hat{c}_i \ge \sum c_i$, we must establish that $\Phi(D_n) \ge \Phi(D_0)$ across all operation sequences (often initialized such that $\Phi(D_0) = 0$ and $\Phi(D_i) \ge 0$).
5. **Q: Why can't we use standard worst-case analysis for dynamic array resizes?**
   - **A:** Standard worst-case analysis yields $O(n)$ for a single insertion due to copying, which is overly pessimistic because resizing occurs infrequently. Amortized analysis captures the true amortized $O(1)$ cost.

---

## Related Topics
- [[DAA/01_Asymptotic_Notation|Asymptotic Analysis & Notations (Big-O, Omega, Theta)]]
- [[DAA/02_Recurrence_Relations|Solving Recurrence Relations (Substitution, Tree & Master Theorem)]]
- [[DAA/03_Divide_and_Conquer|Divide and Conquer (Merge Sort, Quick Sort & Binary Search)]]
- [[DAA/05_Dynamic_Programming|Dynamic Programming (0/1 Knapsack, LCS & Matrix Chain Multiplication)]]
