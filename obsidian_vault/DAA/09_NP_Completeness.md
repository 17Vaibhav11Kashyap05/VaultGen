---
tags: [daa, np-complete, complexity-theory, semester4]
subject: DAA
semester: 4
difficulty: hard
status: draft
---

# P, NP, NP-Hard & NP-Complete Problems with Polynomial Reductions

## Concept Summary
- **Class P**: Problems solvable in polynomial time $O(n^k)$ by a deterministic Turing machine. Example: Shortest Path, MST.
- **Class NP**: Problems verifiable in polynomial time by a deterministic Turing machine given a certificate/witness. Example: Subset Sum, Hamiltonian Cycle.
- **Polynomial Reduction ($A \le_p B$)**: If problem $A$ can be transformed into problem $B$ in polynomial time, then $B$ is at least as hard as $A$. If $A$ is intractable, $B$ is intractable.
- **NP-Hard**: Problems to which any NP problem can be reduced in polynomial time ($A \le_p B$). They do not need to be in NP. Example: Halting Problem, TSP.
- **NP-Complete (NPC)**: Problems that are both in NP and NP-Hard. If any NPC problem is solved in $P$, then $P = NP$. Cook-Levin Theorem proved SAT is the first NP-Complete problem.

## Visual Diagram
```mermaid
flowchart TD
    A[All Computational Problems] --> B[NP: Verifiable in Polynomial Time]
    B --> C[NP-Complete: Hardest in NP]
    C --> D[P: Solvable in Polynomial Time]
    A --> E[NP-Hard: At least as hard as NP]
    C --> E
    style D fill:#d4edda,stroke:#28a745
    style C fill:#fff3cd,stroke:#ffc107
    style E fill:#f8d7da,stroke:#dc3545
```

## Complexity / Comparison Table
| Complexity Class | Deterministic Verification | Deterministic Solution | Example Problem |
| :--- | :--- | :--- | :--- |
| **P** | Polynomial Time | Polynomial Time $O(n^k)$ | Merge Sort, Dijkstra |
| **NP** | Polynomial Time | Exponential Time $2^{poly(n)}$ (Unknown if $P$) | Subset Sum, 3-SAT |
| **NP-Hard** | Not necessarily verifiable | Exponential Time | Halting Problem, Max-TSP |
| **NP-Complete** | Polynomial Time | Exponential Time (Unless $P=NP$) | Vertex Cover, SAT |

## Code Example
```python
# Pseudocode & Python implementation for verifying a Subset Sum certificate (NP Verification)
def verify_subset_sum(S, target, certificate):
    """
    S: list of integers
    target: integer sum required
    certificate: list of boolean values indicating element inclusion
    """
    if len(S) != len(certificate):
        return False
    
    current_sum = 0
    for i in range(len(S)):
        if certificate[i]:
            current_sum += S[i]
            
    return current_sum == target

# Example Usage:
# S = [3, 34, 4, 12, 5, 2]
# target = 9
# certificate = [False, False, True, False, True, False] -> 4 + 5 = 9
```

## Dry-Run Trace / Worked Example
- **Input Set ($S$)**: $\{2, 3, 5\}$
- **Target Sum**: $5$
- **Certificate**: $[1, 0, 1]$ (meaning include $2$ and $5$)
- **Step 1**: Check index $0$: certificate is $1$, add $S[0] = 2$. Current Sum = $2$.
- **Step 2**: Check index $1$: certificate is $0$, skip. Current Sum = $2$.
- **Step 3**: Check index $2$: certificate is $1$, add $S[2] = 5$. Current Sum = $2 + 5 = 7$.
- **Step 4**: Compare Current Sum ($7$) with Target ($5$). $7 \neq 5 \implies$ Return `False`. (A valid certificate would be $[0, 1, 1]$ for $3+2=5$).

## 5 Viva Trap Questions
1. **Q: Is NP short for "Non-Polynomial"?**  
   A: **No!** NP stands for **Non-Deterministic Polynomial** time.
2. **Q: Can an NP-Hard problem be solved in polynomial time?**  
   A: Only if $P = NP$, but currently no NP-Hard problem has a known deterministic polynomial-time algorithm.
3. **Q: What are the two strict conditions for a problem to be classified as NP-Complete?**  
   A: It must be in **NP** AND it must be **NP-Hard**.
4. **Q: If $A \le_p B$ and $B \in P$, what can we infer about $A$?**  
   A: $A \in P$, because solving $B$ in polynomial time gives a polynomial-time solution for $A$.
5. **Q: What was the very first problem proven to be NP-Complete?**  
   A: The Boolean Satisfiability Problem (**SAT**), proved by Stephen Cook in 1971 (Cook-Levin Theorem).

## Related Topics
- [[DAA/01_Asymptotic_Notation|Asymptotic Analysis & Notations (Big-O, Omega, Theta)]]
- [[DAA/05_Dynamic_Programming|Dynamic Programming (0/1 Knapsack, LCS & Matrix Chain Multiplication)]]
- [[DAA/06_Backtracking|Backtracking (N-Queens, Subset Sum & Graph Coloring)]]
