---
tags: [daa, semester4, divide-and-conquer]
subject: DAA
semester: 4
difficulty: hard
status: draft
---

# Strassen's Matrix Multiplication & Closest Pair of Points

## Concept Summary
- **Standard Matrix Multiplication:** Multiplies two $n \times n$ matrices using 8 recursive multiplications of size $n/2$, yielding a recurrence of $T(n) = 8T(n/2) + \Theta(n^2)$ ($\Theta(n^3)$ total time).
- **Strassen's Algorithm:** A Divide and Conquer optimization that reduces recursive multiplications from 8 down to 7 by cleverly combining submatrix addition and subtraction terms.
- **Strassen's Recurrence:** $T(n) = 7T(n/2) + \Theta(n^2)$, which solves via Master Theorem to $O(n^{\log_2 7}) \approx O(n^{2.81})$.
- **Closest Pair of Points:** Solves the geometric problem of finding two points with the minimum Euclidean distance in a 2D plane.
- **Closest Pair Approach:** Sorts points by $x$-coordinate, splits them into left/right halves recursively, finds minimum distances $\delta_L$ and $\delta_R$ ($\delta = \min(\delta_L, \delta_R)$), and checks a narrow strip of width $2\delta$ across the dividing line in linear time $\Theta(n)$.
- **Closest Pair Complexity:** Recurrence $T(n) = 2T(n/2) + \Theta(n)$, resolving to $O(n \log n)$ due to initial sorting.

---

## Visual Diagram

```mermaid
flowchart TD
    A[Start: Matrix C = A x B of size n x n] --> B{Is n <= threshold?}
    B -- Yes --> C[Compute standard O n^3 multiplication]
    B -- No --> D[Partition A and B into four n/2 x n/2 submatrices]
    D --> E[Compute 7 intermediate products M1 to M7 using additions/subtractions]
    E --> F[Combine M products to form result quadrants C11, C12, C21, C22]
    F --> G[Return Result Matrix C]
```

---

## Complexity / Comparison Table

| Algorithm / Variant | Best Case Time | Average Case Time | Worst Case Time | Auxiliary Space |
| :--- | :--- | :--- | :--- | :--- |
| Standard Matrix Multiplication | $\Theta(n^3)$ | $\Theta(n^3)$ | $\Theta(n^3)$ | $\Theta(1)$ (in-place) |
| Strassen's Algorithm | $\Theta(n^{2.81})$ | $\Theta(n^{2.81})$ | $\Theta(n^{2.81})$ | $\Theta(n^2)$ (temp matrices) |
| Naive Closest Pair | $\Theta(n^2)$ | $\Theta(n^2)$ | $\Theta(n^2)$ | $\Theta(1)$ |
| Divide-and-Conquer Closest Pair | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n)$ (recursion stack/arrays) |

---

## Code Example

### Strassen's Algorithm Pseudocode
```text
Strassen(A, B, n):
    if n == 1:
        return A[0][0] * B[0][0]
    Partition A into A11, A12, A21, A22
    Partition B into B11, B12, B21, B22
    M1 = Strassen(A11 + A22, B11 + B22, n/2)
    M2 = Strassen(A21 + A22, B11, n/2)
    M3 = Strassen(A11, B12 - B22, n/2)
    M4 = Strassen(A22, B21 - B11, n/2)
    M5 = Strassen(A11 + A12, B22, n/2)
    M6 = Strassen(A21 - A11, B11 + B12, n/2)
    M7 = Strassen(A12 - A22, B21 + B22, n/2)
    C11 = M1 + M4 - M5 + M7
    C12 = M3 + M5
    C21 = M2 + M4
    C22 = M1 - M2 + M3 + M6
    return Matrix C built from C11, C12, C21, C22
```

### Python Implementation (Closest Pair Strip Check)
```python
import math

def distance(p1, p2):
    return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)

def strip_closest(strip, d):
    min_val = d
    strip.sort(key=lambda point: point[1])
    for i in range(len(strip)):
        for j in range(i + 1, len(strip)):
            if (strip[j][1] - strip[i][1]) >= min_val:
                break
            min_val = min(min_val, distance(strip[i], strip[j]))
    return min_val
```

---

## Dry-Run Trace / Worked Example

### Strassen's Matrix Multiplication (Operation Count Trace)
- **Input:** $2 \times 2$ matrices $A$ and $B$.
- **Step 1:** Compute scalar additions to form 7 matrix products:
  - $M_1 = (A_{11} + A_{22})(B_{11} + B_{22})$
  - $M_2 = (A_{21} + A_{22})B_{11}$
  - $M_3 = A_{11}(B_{12} - B_{22})$
  - $M_4 = A_{22}(B_{21} - B_{11})$
  - $M_5 = (A_{11} + A_{12})B_{22}$
  - $M_6 = (A_{21} - A_{11})(B_{11} + B_{12})$
  - $M_7 = (A_{12} - A_{22})(B_{21} + B_{22})$
- **Step 2:** Combine $M$ values using additions/subtractions. Standard multiplication takes 8 multiplications and 4 additions. Strassen takes 7 multiplications and 18 additions/subtractions. For small $n$, overhead makes it slower, but as $n$ grows large, multiplication savings dominate.

---

## 5 Viva Trap Questions

1. **Q: Why isn't Strassen's algorithm used universally in practice for all matrix sizes?**
   - **A:** Strassen's algorithm has a higher constant factor overhead due to extra matrix addition and memory allocation steps, making it slower than standard multiplication for small matrices. It also exhibits worse numerical stability due to accumulated floating-point rounding errors.

2. **Q: In the closest pair algorithm, why do we only need to check a constant number of points (specifically 7 or 8) in the strip?**
   - **A:** Geometric packing arguments prove that within a $d \times 2d$ rectangular region in the strip, no two points can be closer than distance $d$ without violating the minimum separation property of the left/right subproblems. Thus, at most 6 additional points can fit in that neighborhood.

3. **Q: Does Strassen's algorithm strictly require the matrix dimensions to be powers of 2?**
   - **A:** No. Matrices of arbitrary sizes can be padded with rows and columns of zeros up to the next power of 2, though padding can increase memory requirements and execution overhead.

4. **Q: What is the exact recurrence relation for Strassen's algorithm, and which theorem solves it?**
   - **A:** The recurrence is $T(n) = 7T(n/2) + \Theta(n^2)$, which is solved using Case 1 of the Master Theorem since $\log_2 7 \approx 2.807 > 2$.

5. **Q: Why must the strip points in the closest pair algorithm be sorted by their $y$-coordinate before the linear scan?**
   - **A:** Sorting by $y$-coordinate guarantees that we can safely break out of the inner loop as soon as the vertical distance exceeds the current minimum distance $\delta$, keeping the strip check strictly bounded in $\Theta(n)$ time.

---

## Related Topics
- [[DAA/02_Recurrence_Relations|Solving Recurrence Relations (Substitution, Tree & Master Theorem)]]
- [[DAA/03_Divide_and_Conquer|Divide and Conquer (Merge Sort, Quick Sort & Binary Search)]]
- [[DAA/01_Asymptotic_Notation|Asymptotic Analysis & Notations (Big-O, Omega, Theta)]]
