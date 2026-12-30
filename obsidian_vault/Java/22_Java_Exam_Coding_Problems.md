---
tags: [java, semester4, exam-prep, lab]
subject: Java
semester: 4
difficulty: medium
status: draft
---

# Top 10 Java University Exam & Lab Coding Problems (Solved)

## Concept Summary
- **University Core Patterns**: Most lab/exam problems test String manipulation, Array/Matrix traversal, Collections sorting, File I/O exception handling, and basic Multithreading.
- **Input Handling**: Always prefer `BufferedReader` and `StringTokenizer` for high-performance competitive problems; use `Scanner` only for structured, simple inputs.
- **Object State**: Override `equals()` and `hashCode()` together when storing custom objects in Hash-based collections (`HashMap`, `HashSet`).
- **Null Safety**: Check for `null` explicitly or use `java.util.Optional` to prevent `NullPointerException` during recursive tree/graph node evaluations.
- **Resource Management**: Always use `try-with-resources` for file and socket operations to prevent resource leaks.

---

## Visual Diagram

```mermaid
flowchart TD
    A[Problem Statement] --> B{Identify Problem Type}
    B -->|String / Array| C[Two Pointers / Sliding Window]
    B -->|Custom Objects| D[Comparable / Comparator]
    B -->|Data Stream| E[Collections Framework]
    C --> F[Write Optimized Solution]
    D --> F
    E --> F
    F --> G[Dry Run with Edge Cases]
    G --> H[Final Exam Code]
```

---

## Complexity / Comparison Table

| Problem Category | Common Approach | Time Complexity | Space Complexity | Best Java Construct / API |
| :--- | :--- | :--- | :--- | :--- |
| **String Reversal / Palindrome** | Two Pointers | $O(N)$ | $O(1)$ | `StringBuilder.reverse()` |
| **Array Duplicates Removal** | HashSet / Sorting | $O(N \log N)$ | $O(N)$ | `LinkedHashSet` (maintains order) |
| **Matrix Rotation ($90^\circ$)** | Transpose + Reverse | $O(N^2)$ | $O(1)$ | 2D primitive arrays |
| **Frequency Counting** | Hash Map | $O(N)$ | $O(N)$ | `Map.getOrDefault()`, `Collectors.groupingBy()` |
| **Custom Sorting** | Comparator Interface | $O(N \log N)$ | $O(\log N)$ | `Collections.sort()`, `List.sort()` |

---

## Code Example

```java
import java.util.*;

/**
 * Exam Solution: Frequency Counting and Custom Sorting of Elements
 * Demonstrates Collections, Comparators, and Map iteration.
 */
public class ExamSolutionDemo {
    
    public static void sortByFrequency(List<Integer> list) {
        // Step 1: Count frequencies
        Map<Integer, Integer> freqMap = new HashMap<>();
        for (int num : list) {
            freqMap.put(num, freqMap.getOrDefault(num, 0) + 1);
        }
        
        // Step 2: Sort list using custom comparator (by frequency desc, then value asc)
        list.sort((a, b) -> {
            int freqCompare = freqMap.get(b).compareTo(freqMap.get(a));
            if (freqCompare != 0) {
                return freqCompare; // Higher frequency first
            }
            return a.compareTo(b); // Smaller value first if frequencies match
        });
    }

    public static void main(String[] args) {
        List<Integer> input = Arrays.asList(4, 5, 2, 4, 5, 9, 9, 9, 4);
        sortByFrequency(input);
        
        // Gotcha: Printing list elements cleanly
        System.out.println("Sorted by Frequency: " + input);
    }
}
```

---

## Dry-Run Trace / Worked Example

**Input List**: `[4, 5, 2, 4]`

1. **Frequency Building (`freqMap`)**:
   - Process `4`: `freqMap = {4: 1}`
   - Process `5`: `freqMap = {4: 1, 5: 1}`
   - Process `2`: `freqMap = {4: 1, 5: 1, 2: 1}`
   - Process `4`: `freqMap = {4: 2, 5: 1, 2: 1}`

2. **Lambda Sorting Evaluation**:
   - Compare elements `4` and `5`: frequencies are `2` vs `1`. `freqMap.get(5).compareTo(freqMap.get(4))` yields negative $\implies$ `4` comes before `5`.
   - Compare elements `5` and `2`: frequencies are both `1`. `5.compareTo(2)` yields positive $\implies$ `2` comes before `5`.

3. **Final Output State**: `[4, 4, 2, 5]` (or dependent on stable sorting order for ties).

---

## 5 Viva Trap Questions

1. **What is the primary difference between `String`, `StringBuilder`, and `StringBuffer`?**
   - `String` is immutable; `StringBuilder` is mutable and not thread-safe (fast); `StringBuffer` is mutable and thread-safe (synchronized, slower).

2. **Why should you override `hashCode()` whenever you override `equals()`?**
   - Hash-based collections (`HashMap`, `HashSet`) rely on `hashCode()` to bucket objects. If two objects are equal via `equals()` but have different hash codes, they will violate contract rules and fail to retrieve correctly from collections.

3. **Can a `try` block exist without a `catch` block?**
   - Yes, provided it has a `finally` block or uses `try-with-resources` to automatically close resources.

4. **What is the time complexity of searching an element in a `TreeSet` vs a `HashSet`?**
   - `HashSet` offers $O(1)$ average time complexity using hashing, whereas `TreeSet` offers $O(\log N)$ time complexity because it uses a Self-Balancing Binary Search Tree (Red-Black Tree).

5. **How do you prevent a deadlock when writing multithreaded code in Java?**
   - Always acquire locks in a consistent, global order across all threads, use lock timeouts via `tryLock()`, or keep synchronized blocks minimal and independent.

---

## Related Topics

- [[Java/01_OOP_Pillars|OOP Pillars (Encapsulation, Inheritance, Polymorphism, Abstraction)]]
- [[Java/04_Collections_Framework|Collections Framework (List, Set, Map, Queue Internals)]]
- [[Java/06_Streams_and_Lambdas|Functional Interfaces, Lambda Expressions & Stream API]]
- [[DAA/01_Asymptotic_Notation|Asymptotic Analysis & Notations (Big-O, Omega, Theta)]]
- [[DAA/03_Divide_and_Conquer|Divide and Conquer (Merge Sort, Quick Sort & Binary Search)]]
