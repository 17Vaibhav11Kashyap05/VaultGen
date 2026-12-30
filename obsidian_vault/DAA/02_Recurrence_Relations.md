---
tags: [daa, recurrence, master-theorem, semester4]
subject: DAA
semester: 4
difficulty: medium
status: draft
---

# Solving Recurrence Relations (Substitution, Tree & Master Theorem)

## Concept Summary
- **Recurrence Relation**: An equation that defines a sequence recursively in terms of one or more smaller base cases. Essential for analyzing divide-and-conquer algorithms.
- **Substitution Method**: Guess the general form of the solution, then use **Mathematical Induction** to prove constants ($c, n_0$) exist.
- **Recursion Tree Method**: Visualizes the cost of subproblems at each level of the recursion tree. Summing costs across all levels yields the total time complexity.
- **Master Theorem**: A cookbook method for solving recurrences of the form $T(n) = aT(n/b) + f(n)$ where $a \ge 1, b > 1$. Compares $f(n)$ with $n^{\log_b a}$.
- **Limitations**: Master theorem does *not* apply if $f(n)$ is not polynomially larger/smaller than $n^{\log_b a}$, or if $a$ or $b$ are non-constants.

---

## Visual Diagram
```mermaid
graph TD
    A["T(n) -> Cost: f(n)"] --> B["a subproblems: T(n/b)"]
    A --> C["a subproblems: T(n/b)"]
    B --> D["Cost at level 1: a * f(n/b)"]
    C --> D
    D --> E["... Summing all levels ..."]
    E --> F["Total Complexity = Tree Height log_b(n) + Leaves n^(log_b a)"]
```

---

## Complexity / Comparison Table

| Method | Best Use Case | Primary Limitation | Time Complexity Outcome | Space (Auxiliary) |
| :--- | :--- | :--- | :--- | :--- |
| **Substitution Method** | When you can accurately guess the bound | Requires prior intuition/guesswork | Dependent on proof | $O(\text{Call Stack Depth})$ |
| **Recursion Tree** | Generating good guesses or direct solving | Can get messy with unbalanced trees | Sum of all tree levels | $O(\text{Tree Height})$ |
| **Master Theorem** | Standard divide & conquer forms $aT(n/b)+f(n)$ | Fails if $f(n)$ isn't polynomial compared to $n^{\log_b a}$ | $O(n^c \log^k n)$ | $O(\text{Max Depth})$ |

---

## Code Example

### Pseudocode
```text
function solveMergeSortRecurrence(n):
    if n <= 1:
        return 1
    else:
        // Divide: 2 subproblems of size n/2, Linear work O(n) for merging
        return 2 * solveMergeSortRecurrence(n / 2) + O(n)
```

### Python Implementation
```python
def master_theorem_helper(a: int, b: int, f_n_power: float) -> str:
    """Classifies recurrence T(n) = aT(n/b) + O(n^k)"""
    import math
    log_b_a = math.log(a, b)
    
    if f_n_power < log_b_a:
        return f"Theta(n^{log_b_a:.2f})"
    elif math.isclose(f_n_power, log_b_a):
        return f"Theta(n^{log_b_a:.2f} * log n)"
    else:
        return f"Theta(n^{f_n_power})"

# Example: T(n) = 2T(n/2) + O(n) -> Merge Sort
print("Merge Sort Complexity:", master_theorem_helper(2, 2, 1.0))
```

---

## Dry-Run Trace / Worked Example
**Recurrence:** $T(n) = 2T(n/2) + n$ (Merge Sort)

1. **Recursion Tree Construction:**
   - Root level ($i=0$): Problem size $n$, Cost = $n$.
   - Level 1 ($i=1$): $2$ subproblems of size $n/2$, Cost = $2 \times (n/2) = n$.
   - Level $i$: $2^i$ subproblems of size $n/2^i$, Cost = $2^i \times (n/2^i) = n$.
2. **Determine Height ($h$):**
   - Size at leaf = $1 \implies \frac{n}{2^h} = 1 \implies 2^h = n \implies h = \log_2 n$.
3. **Total Cost Calculation:**
   - Cost per level $\times$ Number of levels + Leaf work.
   - $\sum_{i=0}^{\log_2 n - 1} n + \text{Leaves}(O(1) \times 2^{\log_2 n})$
   - $= n \log_2 n + n = \Theta(n \log n)$.

---

## 5 Viva Trap Questions

1. **Q: Can the Master Theorem be applied if $a < 1$?**
   - **A:** No. $a$ represents the number of subproblems, which must be $\ge 1$. If $a < 1$, the number of subproblems decreases fractionally, invalidating standard Master theorem assumptions.
2. **Q: What happens in the Master Theorem if $f(n)$ is polynomially smaller than $n^{\log_b a}$ but not strictly polynomially smaller (e.g., gap of $\log n$)?**
   - **A:** Standard Case 1 fails. You must use the **Extended Master Theorem (Akra-Bazzi method)**.
3. **Q: In the substitution method, if your inductive hypothesis $T(n) \le cn \log n$ fails due to lower-order terms, how do you fix it?**
   - **A:** Subtract a lower-order term from your guess (e.g., guess $cn \log n - dn$ instead of $cn \log n$) to absorb the residual arithmetic terms.
4. **Q: Does the recursion tree method constitute a mathematically rigorous proof?**
   - **A:** No, recursion trees are heuristic tools used to discover bounds. A rigorous proof requires verification via the **Substitution Method** (Mathematical Induction).
5. **Q: For $T(n) = T(\sqrt{n}) + \log n$, can we use the Master Theorem directly?**
   - **A:** No, the recurrence is not in the form $aT(n/b) + f(n)$ because of the square root inside the argument. You must use a variable substitution (e.g., $m = \log n$).

---

## Related Topics
- [[DAA/01_Asymptotic_Notation|Asymptotic Analysis & Notations (Big-O, Omega, Theta)]]
- [[DAA/03_Divide_and_Conquer|Divide and Conquer (Merge Sort, Quick Sort & Binary Search)]]
- [[DAA/04_Greedy_Algorithms|Greedy Algorithms (Activity Selection, Huffman Coding & Fractional Knapsack)]]
- [[Java/01_OOP_Pillars|OOP Pillars (Encapsulation, Inheritance, Polymorphism, Abstraction)]]
