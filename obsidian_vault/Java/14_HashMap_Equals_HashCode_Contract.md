---
tags: [java, semester4, collections, internals]
subject: Java
semester: 4
difficulty: hard
status: draft
---

# HashMap Internals, Treeification & equals()/hashCode() Contract

### Concept Summary
- **Array of Buckets**: `HashMap` internally maintains a transient Node array (`Node<K,V>[] table`) where indices are computed via hash-spreading.
- **Hash Calculation &扰动 (Perturbation)**: `hash()` uses key's `hashCode()` XORed with an unsigned right-shift: `(h = key.hashCode()) ^ (h >>> 16)` to reduce collisions on lower bits.
- **Index Formula**: Bucket index is derived via bitwise AND with capacity minus one: `i = (n - 1) & hash`. (Requires capacity $n$ to be a power of 2).
- **Treeification Thresholds**: 
  - When a single bucket exceeds `TREEIFY_THRESHOLD` (8 items) **and** total table capacity $\ge 64$ (`MIN_TREEIFY_CAPACITY`), linked-list nodes convert into balanced Red-Black tree nodes (`TreeNode`).
  - If capacity $< 64$, resizing occurs instead of treeification.
- **Untreeification Threshold**: During removal or resizing, if a bucket shrinks to $\le 6,`UNTREEIFY_THRESHOLD`$, it converts back to a linked list.
- **The Contract**: If two objects are equal according to `equals()`, they **must** return the same integer via `hashCode()`. Breaking this causes silent data loss in hash-based collections.

---

### Visual Diagram

```mermaid
flowchart TD
    A[Key put K, V] --> B[Calculate hashCode]
    B --> C["Apply Perturbation: (h = hashCode) ^ (h >>> 16)"]
    C --> D["Compute Index: (n - 1) & hash"]
    D --> E{Bucket Empty?}
    E -- Yes --> F[Insert New Node]
    E -- No --> G{Key already exists? check equals}
    G -- Yes --> H[Overwrite Value]
    G -- No --> I{Is Bucket a Red-Black Tree?}
    I -- Yes --> J[Insert into TreeNode Structure]
    I -- No --> K[Traverse Linked List & Insert at Tail]
    K --> L{List Length >= 8 AND capacity >= 64?}
    L -- Yes --> M[Treeify Bucket into Red-Black Tree]
    L -- No --> N[Keep as Linked List]
```

---

### Complexity / Comparison Table

| Feature / Metric | `HashMap` | `LinkedHashMap` | `TreeMap` | `ConcurrentHashMap` |
| :--- | :--- | :--- | :--- | :--- |
| **Underlying Data Structure** | Array + LinkedList / Red-Black Tree | Array + Doubly-Linked List + Hash | Red-Black Tree | Array + Tree + Lock-Free/CAS |
| **Ordering** | None (Unordered) | Insertion-order or Access-order | Sorted (Natural or Comparator) | None (Unordered) |
| **Time Complexity: `get`/`put`** | $O(1)$ average, $O(\log n)$ worst (tree) | $O(1)$ average | $O(\log n)$ | $O(1)$ average |
| **Null Keys / Values** | 1 Null Key, Multiple Null Values | 1 Null Key, Multiple Null Values | No Null Keys, Multiple Null Values | No Null Keys, No Null Values |
| **Thread Safety** | Not Thread-Safe | Not Thread-Safe | Not Thread-Safe | Thread-Safe (Segmented locks / CAS) |

---

### Code Example

```java
import java.util.HashMap;
import java.util.Objects;

public class BadHashExample {
    static class BadKey {
        String id;
        BadKey(String id) { this.id = id; }
        
        // VIOLATION: hashCode is constant! Forces every item into bucket 0.
        @Override
        public int hashCode() {
            return 42; 
        }

        @Override
        public boolean equals(Object obj) {
            if (this == obj) return true;
            if (!(obj instanceof BadKey)) return false;
            return Objects.equals(this.id, ((BadKey) obj).id);
        }
    }

    public static void main(String[] args) {
        HashMap<BadKey, String> map = new HashMap<>();
        // All elements hash to index 0, forcing a long linked list -> O(n) degradation
        map.put(new BadKey("A"), "Alpha");
        map.put(new BadKey("B"), "Beta");
        
        System.out.println(map.get(new BadKey("B"))); // O(n) linear scan lookup
    }
}
```

---

### Dry-Run Trace / Worked Example

**Scenario**: Inserting keys into a default `HashMap` (initial capacity $n = 16$).
1. **Key `"Java"`**: `hashCode()` = `2301506`.
2. **Perturbation**: `2301506 ^ (2301506 >>> 16)` = `2301506 ^ 35` = `2301471` (Hash).
3. **Index Calculation**: `(16 - 1) & 2301471` $\rightarrow$ `15 & 2301471` = `15`.
4. **Collision Scenario**: If subsequent keys repeatedly map to index `15`, they append to the chain.
5. **Treeification Trigger**: Once chain length at index `15` hits 8, and table capacity is $\ge 64$, the JVM replaces the `Node` chain with a `TreeNode` Red-Black tree, reducing worst-case lookup from $O(n)$ to $O(\log n)$.

---

### 5 Viva Trap Questions

1. **What happens if you override `equals()` without overriding `hashCode()`?**
   - Objects that are logically equal may produce different hash codes, placing them in different buckets. Hash-based collections (`HashMap`, `HashSet`) will fail to find the key, breaking contract guarantees.
2. **Why must `HashMap` capacity always be a power of 2?**
   - It allows fast bitwise masking `(n - 1) & hash` instead of an expensive modulo operation (`hash % n`), ensuring uniform distribution across indices.
3. **Can a Red-Black tree bucket in a `HashMap` revert back to a linked list?**
   - Yes. During removal or resize operations, if the tree shrinks down to 6 or fewer elements, it untreeifies back into a singly-linked list to save memory overhead.
4. **What is the purpose of the `h >>> 16` bitwise shift in Java's `hash()` method?**
   - It mixes upper bits of the hash code into lower bits (perturbation). Since small capacities only mask lower bits, this prevents collisions caused by poorly written `hashCode()` implementations that differ only in higher bits.
5. **Is `HashMap` fail-fast, and how is it implemented?**
   - Yes. It uses a `modCount` field. Structural modifications increment `modCount`. Iterators check this field via `checkForComodification()` and throw a `ConcurrentModificationException` if a mismatch is detected.

---

### Related Topics
- [[Java/13_Locks_Atomic_and_ConcurrentCollections|ReentrantLock, volatile, Atomic Classes & ConcurrentHashMap]]
- [[Java/15_Comparator_vs_Comparable_Sorting|Comparable vs Comparator, TimSort & Custom Ordering]]
- [[DAA/10_Amortized_Analysis|Amortized Analysis (Aggregate, Accounting & Potential Methods)]]
- [[DAA/11_Heap_Sort_and_Priority_Queues|Binary Heaps, Heapify, Heap Sort & Priority Queues]]
