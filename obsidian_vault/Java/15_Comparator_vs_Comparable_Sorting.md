---
tags: [java, semester4, collections, sorting]
subject: Java
semester: 4
difficulty: easy
status: draft
---

# Comparable vs Comparator, TimSort & Custom Ordering

## Concept Summary
- **`Comparable` Interface**: Package `java.lang`. Defines the *natural ordering* of objects. Contains a single method: `int compareTo(T o)`. Modifies the class itself.
- **`Comparator` Interface**: Package `java.util`. Defines *custom or multiple ordering* strategies external to the class. Contains a primary method: `int compare(T o1, T o2)`, alongside helper methods like `comparing()`, `thenComparing()`, and `reversed()`.
- **TimSort Algorithm**: Modern hybrid sorting algorithm derived from Merge Sort and Insertion Sort. It is the default sorting engine used by Java for objects (`Arrays.sort()`, `Collections.sort()`).
- **TimSort Characteristics**: Stable sorting algorithm, $O(N \log N)$ worst-case time complexity, $O(N)$ best-case time complexity (for pre-sorted arrays), and $O(N)$ space complexity. Highly adaptive to pre-existing runs of sorted data.
- **Sorting Gotchas**: Violating the `Comparator` contract (e.g., asymmetric or non-transitive logic) throws an `IllegalArgumentException` or `ArrayIndexOutOfBoundsException` during TimSort execution.

---

## Visual Diagram

```mermaid
classDiagram
    class Comparable {
        <<interface>>
        +int compareTo(T o)
    }
    class Comparator {
        <<interface>>
        +int compare(T o1, T o2)
        +Comparator thenComparing()
        +Comparator reversed()
    }
    class Student {
        -String name
        -int gpa
        +compareTo(Student s)
    }
    class StudentGpaComparator {
        +compare(Student s1, Student s2)
    }
    Student ..|> Comparable : implements
    StudentGpaComparator ..|> Comparator : implements
```

---

## Complexity / Comparison Table

| Feature / Metric | `java.lang.Comparable` | `java.util.Comparator` |
| :--- | :--- | :--- |
| **Package** | `java.lang` | `java.util` |
| **Method to Implement** | `compareTo(T o)` | `compare(T o1, T o2)` |
| **Number of Arguments** | 1 (compares `this` with parameter) | 2 (compares `o1` with `o2`) |
| **Order Type** | Single (Natural Ordering) | Multiple (Custom / Strategy Pattern) |
| **Class Modification** | Requires modifying source code of the class | External; no modification to target class needed |
| **Functional Interface?** | Yes | Yes |
| **TimSort Time Complexity** | $O(N \log N)$ average/worst, $O(N)$ best | $O(N \log N)$ average/worst, $O(N)$ best |
| **TimSort Space Complexity**| $O(N)$ auxiliary space | $O(N)$ auxiliary space |

---

## Code Example

```java
import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.List;

// 1. Implementing Comparable for Natural Ordering (by ID)
class Employee implements Comparable<Employee> {
    int id;
    String name;
    int salary;

    public Employee(int id, String name, int salary) {
        this.id = id;
        this.name = name;
        this.salary = salary;
    }

    @Override
    public int compareTo(Employee other) {
        // Natural sorting order: ascending by ID
        return Integer.compare(this.id, other.id);
    }

    @Override
    public String toString() {
        return "ID: " + id + ", Name: " + name + ", Salary: " + salary;
    }
}

public class SortingDemo {
    public static void main(String[] args) {
        List<Employee> empList = new ArrayList<>();
        empList.add(new Employee(3, "Alice", 50000));
        empList.add(new Employee(1, "Bob", 70000));
        empList.add(new Employee(2, "Charlie", 60000));

        // Using Comparable (Natural Order)
        Collections.sort(empList);
        System.out.println("Natural Sort (by ID): " + empList);

        // 2. Using Comparator for Custom Order (by Salary, descending)
        Comparator<Employee> salaryComparator = new Comparator<Employee>() {
            @Override
            public int compare(Employee e1, Employee e2) {
                // Gotcha: avoid overflow by using Integer.compare instead of subtraction
                return Integer.compare(e2.salary, e1.salary);
            }
        };

        empList.sort(salaryComparator);
        System.out.println("Custom Sort (by Salary Desc): " + empList);

        // 3. Modern Java 8+ Comparator chaining (by Name, then Salary)
        empList.sort(Comparator.comparing((Employee e) -> e.name)
                               .thenComparingInt(e -> e.salary));
        System.out.println("Chained Sort (Name then Salary): " + empList);
    }
}
```

---

## Dry-Run Trace / Worked Execution Trace

**Trace Scenario**: Executing `Collections.sort(empList)` using TimSort on `Employee` objects with IDs `[3, 1, 2]`.

1. **Initialization**: TimSort inspects the array length ($N = 3$). Because $N$ is small, it identifies "runs" (consecutive ascending or strictly descending sub-segments).
2. **Run Detection**: 
   - Element at index 0 (`3`) and index 1 (`1`) violate ascending order. A descending run is detected: `[3, 1]`. TimSort reverses descending runs in-place to make them ascending: `[1, 3]`.
   - The next element `2` forms a separate run: `[2]`.
3. **Merging Runs via Stack**: 
   - TimSort maintains a stack of pending runs to merge efficiently.
   - Stack contains Run 1: `[1, 3]` and Run 2: `[2]`.
4. **Merge Execution**:
   - Merge `[1, 3]` and `[2]` using temporary memory storage to ensure stability (preserving relative order of equal elements).
   - Compare elements: `1` vs `2` $\rightarrow$ take `1`. Next, `3` vs `2` $\rightarrow$ take `2`, then take `3`.
5. **Final State**: The sorted list `[1, 2, 3]` is successfully materialized in heap memory.

---

## 5 Viva Trap Questions

1. **What is the difference in return value implications between `o1.compareTo(o2)` and `o1.compare(o1, o2)`?**
   - Both return a negative integer if `o1 < o2`, zero if `o1 == o2`, and a positive integer if `o1 > o2`.
2. **Why is subtraction like `return e1.salary - e2.salary;` considered dangerous in a `Comparator`?**
   - It causes integer overflow if the difference between two salaries exceeds `Integer.MAX_VALUE` or `Integer.MIN_VALUE`, leading to incorrect sorting behavior. Use `Integer.compare(a, b)` instead.
3. **What sorting algorithm does Java use for object arrays, and what are its key advantages?**
   - Java uses **TimSort** (an adaptive, stable hybrid of Merge Sort and Insertion Sort). Its major advantages are $O(N)$ best-case performance on partially sorted data and guaranteed stability.
4. **Can you sort an array of primitive types using a `Comparator`?**
   - No. `Comparator` works exclusively with reference/object types (e.g., `Integer`, `Double`, custom classes) because primitives do not participate in object-oriented interface contracts.
5. **What exception is thrown if your `Comparator` violates the general contract (e.g., transitivity fails)?**
   - TimSort will throw an `IllegalArgumentException` stating that *"Comparison method violates its general contract!"* during runtime execution.

---

## Related Topics
- [[Java/14_HashMap_Equals_HashCode_Contract|HashMap Internals, Treeification & equals()/hashCode() Contract]]
- [[DAA/11_Heap_Sort_and_Priority_Queues|Binary Heaps, Heapify, Heap Sort & Priority Queues]]
- [[DAA/12_Linear_Time_Sorting|Non-Comparison Sorting (Counting Sort, Radix Sort & Bucket Sort)]]
- [[Java/10_Inner_Classes_and_Nested_Types|Inner Classes, Static Nested, Local & Anonymous Classes]]
