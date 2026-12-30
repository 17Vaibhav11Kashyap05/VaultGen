---
tags: [daa, semester4, sorting, heaps]
subject: DAA
semester: 4
difficulty: medium
status: draft
---

# Binary Heaps, Heapify, Heap Sort & Priority Queues

### Concept Summary
- **Binary Heap Definition**: A complete binary tree satisfying the **Heap Property**:
  - **Max-Heap**: For every node $i$, $A[parent(i)] \ge A[i]$ (maximum element at the root).
  - **Min-Heap**: For every node $i$, $A[parent(i)] \le A[i]$ (minimum element at the root).
- **Array Representation**: For a node at index $i$ (0-indexed):
  - Left Child = $2i + 1$
  - Right Child = $2i + 2$
  - Parent = $\lfloor(i - 1) / 2\rfloor$
- **Heapify ($O(\log n)$)**: Fixes a single violation of the heap property at index $i$ by sifting the element down.
- **Build-Heap ($O(n)$)**: Bottom-up construction of a heap from an arbitrary array, starting from the last non-leaf node ($\lfloor n/2 \rfloor - 1$) down to index $0$.
- **Heap Sort ($O(n \log n)$)**: Builds a Max-Heap, repeatedly swaps the root (max element) with the last element, reduces heap size, and calls `maxHeapify`. In-place and not stable.
- **Priority Queue**: Abstract data type supported efficiently ($O(\log n)$ per operation) by Binary Heaps using `insert`, `extractMax`/`extractMin`, and `increaseKey`/`decreaseKey`.

---

### Visual Diagram

```mermaid
flowchart TD
    subgraph Max-Heap Array Representation
        direction LR
        A["Index 0: 90"] --> B["Index 1: 50"]
        A --> C["Index 2: 70"]
        B --> D["Index 3: 20"]
        B --> E["Index 4: 10"]
        C --> F["Index 5: 60"]
    end
```

---

### Complexity / Comparison Table

| Algorithm / Operation | Best Case Time | Average Case Time | Worst Case Time | Auxiliary Space |
| :--- | :--- | :--- | :--- | :--- |
| **Max-Heapify / Min-Heapify** | $O(1)$ | $O(\log n)$ | $O(\log n)$ | $O(1)$ (Iterative) / $O(\log n)$ (Recursive stack) |
| **Build-Heap** | $O(n)$ | $O(n)$ | $O(n)$ | $O(1)$ |
| **Heap Sort** | $O(n \log n)$ | $O(n \log n)$ | $O(n \log n)$ | $O(1)$ |
| **Priority Queue: Insert** | $O(1)$ | $O(\log n)$ | $O(\log n)$ | $O(1)$ |
| **Priority Queue: Extract-Max** | $O(1)$ | $O(\log n)$ | $O(\log n)$ | $O(1)$ |

---

### Code Example

#### Pseudocode (`Max-Heapify`)
```text
Max-Heapify(A, i, heapSize):
    l = 2 * i + 1
    r = 2 * i + 2
    largest = i
    
    if l < heapSize and A[l] > A[i]:
        largest = l
    if r < heapSize and A[r] > A[largest]:
        largest = r
        
    if largest != i:
        swap A[i] with A[largest]
        Max-Heapify(A, largest, heapSize)
```

#### Python Implementation (`Heap Sort`)
```python
def max_heapify(arr, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and arr[left] > arr[largest]:
        largest = left
    if right < n and arr[right] > arr[largest]:
        largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        max_heapify(arr, n, largest)

def heap_sort(arr):
    n = len(arr)
    # Build max heap
    for i in range(n // 2 - 1, -1, -1):
        max_heapify(arr, n, i)
    # Extract elements from heap one by one
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        max_heapify(arr, i, 0)
    return arr
```

---

### Dry-Run Trace / Worked Example

**Input Array**: `[3, 1, 6]` ($n = 3$)

1. **Step 1: Build-Heap (Bottom-Up)**
   - Last non-leaf node index = $\lfloor 3/2 \rfloor - 1 = 0$ (Value: `3`).
   - Call `maxHeapify(arr, 3, 0)`:
     - Left child index = $1$ (`1`), Right child index = $2$ (`6`).
     - `largest` becomes index $2$ (value `6`).
     - Swap `arr[0]` (`3`) and `arr[2]` (`6`). Array becomes: `[6, 1, 3]`.
   - Max-Heap constructed successfully: `[6, 1, 3]`.

2. **Step 2: Heap Sort Extraction**
   - Loop `i` from $2$ down to $1$:
     - **Iteration 1 ($i = 2$):**
       - Swap root `arr[0]` (`6`) with last element `arr[2]` (`3`). Array: `[3, 1, 6]`.
       - Reduce active heap size to $2$.
       - Call `maxHeapify(arr, 2, 0)` on sub-array `[3, 1]`. Heap property maintained.
     - **Iteration 2 ($i = 1$):**
       - Swap root `arr[0]` (`3`) with last active element `arr[1]` (`1`). Array: `[1, 3, 6]`.
       - Reduce active heap size to $1$. Loop terminates.
   - **Final Sorted Output**: `[1, 3, 6]`.

---

### 5 Viva Trap Questions

1. **Q: Why is the time complexity of `Build-Heap` $O(n)$ and not $O(n \log n)$?**
   - **Answer:** While there are $n$ elements, nodes at height $h$ take $O(h)$ time to heapify. The sum of work across all heights is $\sum_{h=0}^{\log n} \frac{n}{2^{h+1}} O(h)$, which converges geometrically to a tight upper bound of $O(n)$.

2. **Q: Is Heap Sort a stable sorting algorithm?**
   - **Answer:** No. Elements with identical keys can change their relative order due to non-adjacent swaps performed during the extraction phase of Heap Sort.

3. **Q: Can a binary heap be implemented using a linked list instead of an array?**
   - **Answer:** Yes, but it is highly inefficient. Arrays allow $O(1)$ index-based calculation of parent and child nodes and optimal cache locality without needing explicit pointer overhead.

4. **Q: What is the primary advantage of a Binary Heap over a standard Binary Search Tree (BST) for a Priority Queue?**
   - **Answer:** A Binary Heap guarantees complete binary tree structure and balanced operations in $O(\log n)$ worst-case time without requiring explicit rebalancing logic (like AVL or Red-Black trees).

5. **Q: What happens if you run `Max-Heapify` on an index that is a leaf node?**
   - **Answer:** Nothing. The algorithm's boundary checks (`left < heapSize`) fail instantly, making it a safe $O(1)$ no-op.

---

### Related Topics
- [[DAA/01_Asymptotic_Notation|Asymptotic Analysis & Notations (Big-O, Omega, Theta)]]
- [[DAA/03_Divide_and_Conquer|Divide and Conquer (Merge Sort, Quick Sort & Binary Search)]]
- [[DAA/04_Greedy_Algorithms|Greedy Algorithms (Activity Selection, Huffman Coding & Fractional Knapsack)]]
