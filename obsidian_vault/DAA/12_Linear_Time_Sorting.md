---
tags: [daa, semester4, sorting, linear-time]
subject: DAA
semester: 4
difficulty: medium
status: draft
---

# Non-Comparison Sorting (Counting Sort, Radix Sort & Bucket Sort)

## Concept Summary
- **Lower Bound Barrier**: Comparison-based sorting algorithms (Merge Sort, Quick Sort, Heapsort) cannot sort faster than $\Omega(n \log n)$ in the worst case. Non-comparison sorting bypasses this by exploiting properties of the input keys (e.g., indexing, digits, uniform distribution).
- **Counting Sort**: Operates on integers within a specific small range ($0$ to $k$). It counts occurrences of each distinct element, computes prefix sums to determine exact output positions, and is inherently **stable**.
- **Radix Sort**: Sorts data with integer keys by processing individual digits sequentially. Can use either **LSD** (Least Significant Digit) or **MSD** (Most Significant Digit) approaches. Relies on a stable inner sort (like Counting Sort).
- **Bucket Sort**: Works best when input is uniformly distributed over a range (typically $[0, 1)$). Elements are distributed into $k$ buckets, each bucket is sorted individually (often using Insertion Sort), and concatenated back together.

---

## Visual Diagram

```mermaid
flowchart TD
    Start([Input Array]) --> Choice{Key Property?}
    
    Choice -->|Small Range integers k| CS[Counting Sort]
    Choice -->|Fixed-length Digits d| RS[Radix Sort]
    Choice -->|Uniformly Distributed Floats| BS[Bucket Sort]
    
    CS --> Out([Sorted Output])
    RS --> Out
    BS --> Out
```

---

## Complexity / Comparison Table

| Algorithm | Best Case Time | Average Case Time | Worst Case Time | Auxiliary Space | Stable? | In-Place? |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Counting Sort** | $\Theta(n + k)$ | $\Theta(n + k)$ | $\Theta(n + k)$ | $\Theta(n + k)$ | Yes | No |
| **Radix Sort** | $\Theta(d(n + b))$ | $\Theta(d(n + b))$ | $\Theta(d(n + b))$ | $\Theta(n + b)$ | Yes | No |
| **Bucket Sort** | $\Theta(n + k)$ | $\Theta(n + k)$ | $\Theta(n^2)$ | $\Theta(n + k)$ | Yes | No |

*(Note: $n$ = number of elements, $k$ = range of input or number of buckets, $d$ = number of digits, $b$ = base of number system).*

---

## Code Example

### Python Implementation: Counting Sort
```python
def counting_sort(arr):
    if not arr:
        return arr
    
    max_val = max(arr)
    min_val = min(arr)
    range_val = max_val - min_val + 1
    
    # Create count and output arrays
    count = [0] * range_val
    output = [0] * len(arr)
    
    # Store frequency of each element
    for num in arr:
        count[num - min_val] += 1
        
    # Change count[i] so that it contains actual position in output array
    for i in range(1, len(count)):
        count[i] += count[i - 1]
        
    # Build the output array (traverse backwards for stability)
    for i in range(len(arr) - 1, -1, -1):
        output[count[arr[i] - min_val] - 1] = arr[i]
        count[arr[i] - min_val] -= 1
        
    return output
```

---

## Dry-Run Trace / Worked Example

### Input Array: `[4, 2, 2, 8, 3, 3, 1]` ($n = 7$, $\min = 1$, $\max = 8$, Range $k = 8$)

1. **Frequency Count Array** (`count` of size 8, initialized to 0):
   - Index (val - min): `0, 1, 2, 3, 4, 5, 6, 7`
   - Counts: `[1, 2, 2, 1, 0, 0, 0, 1]` (Values: 1 appears 1 time, 2 appears 2 times, etc.)

2. **Cumulative (Prefix Sum) Array**:
   - `count` becomes: `[1, 3, 5, 6, 6, 6, 6, 7]`
   - Meaning: Element `1` ends at index $\le 0$, element `2` ends at index $\le 2$, etc.

3. **Backwards Pass Construction** (`output` array of size 7):
   - Process `1` (last element): placed at index `count[1-1]-1 = count[0]-1 = 0`. `count[0]` decremented to `0`.
   - Process `3`: placed at index `count[3-1]-1 = count[2]-1 = 5-1 = 4`. `count[2]` decremented to `4`.
   - Continue for all elements to yield final sorted array: `[1, 2, 2, 3, 3, 4, 8]`.

---

## 5 Viva Trap Questions

1. **Q: Why is Counting Sort inefficient if the range $k$ is extremely large (e.g., $k = 10^9$ for $n = 10$ elements)?**
   - **A:** Its space and time complexity depends directly on $k$ ($\Theta(n + k)$). A large $k$ causes massive memory allocation overhead and wastes execution time on empty count buckets.

2. **Q: Can Radix Sort be used effectively with floating-point numbers?**
   - **A:** Generally no, because floating-point representation involves sign bits, exponents, and mantissas which do not map cleanly to standard lexicographical digit extraction without bit-level remapping.

3. **Q: Why does the counting sort inner loop traverse the input array backwards during the output phase?**
   - **A:** Traversing backwards ensures that elements with identical keys maintain their relative original input order, making Counting Sort **stable**.

4. **Q: What causes Bucket Sort to degrade to $\Theta(n^2)$ worst-case time?**
   - **A:** If the input data is poorly distributed and all elements fall into a single bucket, sorting that single bucket using an $O(n^2)$ algorithm like Insertion Sort causes the entire algorithm to degrade.

5. **Q: Does non-comparison sorting violate the $\Omega(n \log n)$ lower bound proven by decision trees?**
   - **A:** No. The decision tree lower bound applies *only* to comparison-based sorting models. Non-comparison sorting utilizes direct addressing and arithmetic properties of keys, bypassing the decision tree model entirely.

---

## Related Topics
- [[DAA/01_Asymptotic_Notation|Asymptotic Analysis & Notations (Big-O, Omega, Theta)]]
- [[DAA/03_Divide_and_Conquer|Divide and Conquer (Merge Sort, Quick Sort & Binary Search)]]
- [[Java/01_OOP_Pillars|OOP Pillars (Encapsulation, Inheritance, Polymorphism, Abstraction)]]
