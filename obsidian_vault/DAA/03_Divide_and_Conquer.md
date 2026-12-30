---
tags: [daa, divide-and-conquer, sorting, semester4]
subject: DAA
semester: 4
difficulty: medium
status: draft
---

# Divide and Conquer (Merge Sort, Quick Sort & Binary Search)

## Concept Summary
- **Paradigm Steps**: 
  1. *Divide*: Break the problem into smaller sub-problems of the same type.
  2. *Conquer*: Solve the sub-problems recursively (if base case is reached, solve directly).
  3. *Combine*: Merge the solutions of the sub-problems to form the original solution.
- **Merge Sort**: Stable, out-of-place sorting algorithm. Always divides the array in half ($T(n) = 2T(n/2) + \Theta(n)$), yielding guaranteed $\Theta(n \log n)$ time complexity across all cases.
- **Quick Sort**: Unstable, in-place sorting algorithm based on partitioning around a *pivot*. Performance depends heavily on pivot choice ($O(n \log n)$ average, $O(n^2)$ worst case).
- **Binary Search**: Search algorithm applied to sorted arrays. Cuts search space in half at each step, yielding $O(\log n)$ time and $O(1)$ space.

---

## Visual Diagram
```mermaid
flowchart TD
    A["Unsorted Array [38, 27, 43, 3, 9, 82, 10]"] --> B["Divide"]
    B --> C["Left: [38, 27, 43, 3]"]
    B --> D["Right: [9, 82, 10]"]
    C --> E["Merge Sort Recursion"]
    D --> F["Merge Sort Recursion"]
    E --> G["Combined Sorted Left: [3, 27, 38, 43]"]
    F --> H["Combined Sorted Right: [9, 10, 82]"]
    G --> I["Final Merge: [3, 9, 10, 27, 38, 43, 82]"]
    H --> I
```

---

## Complexity / Comparison Table

| Algorithm / Variant | Best Case Time | Average Case Time | Worst Case Time | Auxiliary Space | Stable? | In-Place? |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Merge Sort** | $\Omega(n \log n)$ | $\Theta(n \log n)$ | $O(n \log n)$ | $O(n)$ | Yes | No |
| **Quick Sort (Random Pivot)** | $\Omega(n \log n)$ | $\Theta(n \log n)$ | $O(n^2)$ | $O(\log n)$ | No | Yes |
| **Binary Search (Iterative)** | $\Omega(1)$ | $\Theta(\log n)$ | $O(\log n)$ | $O(1)$ | N/A | Yes |

---

## Code Example

### Python Implementation: Merge Sort
```python
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result
```

---

## Dry-Run Trace / Worked Example

### Tracing Binary Search for target `7` in array `[2, 4, 7, 10, 15]`
- **Initial Setup**: `low = 0`, `high = 4`
- **Iteration 1**:
  - `mid = (0 + 4) // 2 = 2`
  - `arr[mid] = arr[2] = 7`. 
  - Match found! Return index `2`.

### Tracing Quick Sort Partition (Lomuto Partition Scheme) on `[3, 1, 4, 1]` with Pivot = `1` (last element)
- `i = -1`, `j` scans from index `0` to `2`.
- Compare `arr[j]` with pivot `1`:
  - `j=0`: `arr[0]=3` not $\le 1$.
  - `j=1`: `arr[1]=1` $\le 1 \implies i=0$, swap `arr[0]` (`3`) and `arr[1]` (`1`). Array: `[1, 3, 4, 1]`.
  - `j=2`: `arr[2]=4` not $\le 1$.
- Swap pivot into correct position: swap `arr[i+1]` (`arr[1]=3`) with `arr[3]` (`1`). 
- Resulting array structure places pivot correctly: `[1, 1, 4, 3]`.

---

## 5 Viva Trap Questions

1. **Why is Merge Sort not considered an in-place sorting algorithm?**
   - Because it requires auxiliary arrays (or temporary lists) of proportional size $O(n)$ to merge the sorted sub-arrays, violating the $O(1)$ or $O(\log n)$ extra space constraint of in-place sorting.
2. **What is the worst-case scenario for Quick Sort, and how can it be avoided?**
   - The worst case occurs when the chosen pivot is always the smallest or largest element (e.g., sorting an already sorted array with the last element as a pivot), resulting in $O(n^2)$ time. It can be avoided by using Randomized Quick Sort or picking the median-of-three as the pivot.
3. **Can Binary Search be implemented on a Singly Linked List efficiently?**
   - No. Binary search requires direct index access in $O(1)$ time to jump to the middle element. Linked lists require $O(n)$ traversal to reach the middle node, degrading overall search time to $O(n)$.
4. **Is Merge Sort stable? What does stability mean?**
   - Yes, Merge Sort is stable. Stability means that elements with identical keys maintain their relative input order in the sorted output.
5. **How does the Master Theorem apply to Binary Search recurrence $T(n) = T(n/2) + O(1)$?**
   - Here, $a=1$, $b=2$, and $f(n) = O(1) = \Theta(n^0)$. Since $\log_b a = \log_2 1 = 0$, $f(n) = \Theta(n^{\log_b a})$, falling under Case 2 of the Master Theorem. Thus, $T(n) = \Theta(\log n)$.

---

## Related Topics
- [[DAA/01_Asymptotic_Notation|Asymptotic Analysis & Notations (Big-O, Omega, Theta)]]
- [[DAA/02_Recurrence_Relations|Solving Recurrence Relations (Substitution, Tree & Master Theorem)]]
- [[DAA/04_Greedy_Algorithms|Greedy Algorithms (Activity Selection, Huffman Coding & Fractional Knapsack)]]
- [[DAA/05_Dynamic_Programming|Dynamic Programming (0/1 Knapsack, LCS & Matrix Chain Multiplication)]]
- [[Java/01_OOP_Pillars|OOP Pillars (Encapsulation, Inheritance, Polymorphism, Abstraction)]]
