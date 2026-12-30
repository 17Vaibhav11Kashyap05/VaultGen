---
tags: [java, collections, data-structures, semester4]
subject: Java
semester: 4
difficulty: medium
status: draft
---

# Collections Framework (List, Set, Map, Queue Internals)

## Concept Summary
- **Collection Hierarchy**: Root interfaces are `Collection` (`List`, `Set`, `Queue`) and `Map` (separate hierarchy, maps keys to values).
- **`ArrayList` Internals**: Dynamically resizing array. Default initial capacity is 10. When full, capacity increases by roughly $50$ percent via `oldCapacity + (oldCapacity >> 1)`. Fast random access $O(1)$, slow insertions/deletions in the middle $O(n)$.
- **`LinkedList` Internals**: Doubly linked list implementing `List` and `Deque`. $O(1)$ insertions/deletions if the node reference is known, but $O(n)$ random access due to sequential traversal. Higher memory overhead due to node wrapper objects (`prev`, `next`, `item`).
- **`HashSet` & `HashMap` Internals**: Backed by a hash table (an array of buckets containing singly-linked lists of nodes, converting to balanced red-black trees when a bucket exceeds TREEIFY_THRESHOLD = 8). Relies on `hashCode()` and `equals()` contracts.
- **`TreeSet` & `TreeMap` Internals**: Backed by a Red-Black tree (self-balancing binary search tree). Guarantees $O(\log n)$ operations and elements are kept sorted either via `Comparable` or an external `Comparator`.
- **`PriorityQueue` Internals**: Backed by a dynamic array acting as a min-heap (or max-heap via custom comparator). Retrieval of the head is $O(1)$, insertion and removal take $O(\log n)$.

---

## Visual Diagram

```mermaid
flowchart TD
    Iterable --> Collection
    Collection --> List
    Collection --> Set
    Collection --> Queue
    
    List --> ArrayList
    List --> LinkedList
    List --> Vector
    
    Set --> HashSet
    Set --> LinkedHashSet
    Set --> TreeSet
    
    Queue --> PriorityQueue
    Queue --> Deque
    Deque --> ArrayDeque
    Deque --> LinkedList

    classDef interface fill:#f9f,stroke:#333,stroke-width:2px;
    class Collection,List,Set,Queue,Deque interface;
```

---

## Complexity / Comparison Table

| Collection Class | Underlying Data Structure | Insertion Time | Search Time | Deletion Time | Duplicates Allowed? | Null Keys/Elements? |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`ArrayList`** | Dynamic Array | $O(1)$ amortized | $O(n)$ (unsorted) / $O(\log n)$ (sorted) | $O(n)$ | Yes | Yes (multiple) |
| **`LinkedList`** | Doubly Linked List | $O(1)$ (at ends) | $O(n)$ | $O(1)$ (if node known) | Yes | Yes (multiple) |
| **`HashSet`** | Hash Table (Array + Buckets + Trees) | $O(1)$ expected | $O(1)$ expected | $O(1)$ expected | No | Yes (only one `null`) |
| **`TreeSet`** | Red-Black Tree | $O(\log n)$ | $O(\log n)$ | $O(\log n)$ | No | No (if using natural ordering) |
| **`PriorityQueue`** | Binary Min/Max Heap | $O(\log n)$ | $O(n)$ | $O(\log n)$ | Yes (duplicates allowed) | No |

---

## Code Example

```java
import java.util.*;

public class CollectionsDemo {
    public static void main(String[] args) {
        // 1. List Example & Gotcha: Modifying while iterating via standard for-each
        List<String> list = new ArrayList<>(Arrays.asList("A", "B", "C"));
        
        // GOTCHA: list.remove("B") inside a for-each loop throws ConcurrentModificationException
        // Correct approach using Iterator:
        Iterator<String> it = list.iterator();
        while (it.hasNext()) {
            String val = it.next();
            if ("B".equals(val)) {
                it.remove(); // Safely removes current element
            }
        }
        System.out.println("List after safe removal: " + list);

        // 2. HashMap & Custom Object Contract
        Map<Student, String> map = new HashMap<>();
        Student s1 = new Student(1, "Alice");
        Student s2 = new Student(1, "Alice"); // Same logical identity
        
        map.put(s1, "Engineering");
        // If hashCode() and equals() are not overridden properly, s2 won't collide/match s1!
        System.out.println("Map lookup with s2: " + map.get(s2)); 
    }
}

class Student {
    int id;
    String name;

    public Student(int id, String name) {
        this.id = id;
        this.name = name;
    }

    @Override
    public boolean equals(Object o) {
        if (this == o) return true;
        if (!(o instanceof Student)) return false;
        Student student = (Student) o;
        return id == student.id && Objects.equals(name, student.name);
    }

    @Override
    public int hashCode() {
        return Objects.hash(id, name);
    }
}
```

---

## Dry-Run Trace / Worked Example

**Scenario**: Inserting 3 elements into a default `HashMap` with colliding hash codes.

1. **Initialization**: `Map<Integer, String> map = new HashMap<>();` 
   - Internal array `table` of buckets is created with initial capacity 16. All entries are `null`.
2. **First Insertion**: `map.put(16, "ValA");`
   - Hash of key `16` is computed. Index in bucket array = `hash & (capacity - 1)` $\rightarrow$ let's assume index `0`.
   - Bucket `0` is empty. A new node is created (`key=16, value="ValA", next=null`) and placed at `table[0]`. Size becomes 1.
3. **Second Insertion (Collision)**: `map.put(32, "ValB");`
   - Assume key `32` results in the same hash index (`0`) due to a hash collision function.
   - JVM checks existing nodes in bucket `0`. Key `32` is not equal to key `16` via `.equals()`.
   - A new node (`key=32, value="ValB"`) is chained to the *end* of the linked list at `table[0]` (Java 8+ tail-insertion). Node `16`'s `next` points to node `32`. Size becomes 2.
4. **Treeification Trigger**: If subsequent insertions push the chain length in bucket `0` past 8 (`TREEIFY_THRESHOLD`) and table capacity is $\ge 64$, the linked list transforms into a Balanced Red-Black Tree to guarantee $O(\log n)$ worst-case lookup instead of $O(n)$.

---

## 5 Viva Trap Questions

1. **Q: Why does `HashSet` allow only one `null` element while `ArrayList` allows multiple `null`s?**
   - **Answer:** `HashSet` is backed by a `HashMap` where elements act as keys. A `HashMap` can only store one mapping with a `null` key because all `null` keys hash to index `0`, overwriting any previous `null` key entry. `ArrayList` is a sequential index-based array which merely stores object references without uniqueness checks.

2. **Q: What happens if you modify an object's fields *after* using it as a key in a `HashMap`?**
   - **Answer:** Its `hashCode()` changes. When you later attempt to look it up, the map searches the *new* hash bucket instead of the bucket where it was originally stored, resulting in a failed lookup (`null` return) and a memory leak of the orphaned entry.

3. **Q: What is the difference between `Capacity` and `Size` in an `ArrayList`?**
   - **Answer:** `Size` is the actual number of elements currently stored in the list. `Capacity` is the physical length of the underlying array buffer allocated in memory. When `Size` exceeds `Capacity`, a larger array is allocated and elements are copied over.

4. **Q: Why does `TreeSet` throw a `ClassCastException` during insertion if elements do not implement `Comparable`?**
   - **Answer:** `TreeSet` maintains sorted order dynamically via a Red-Black tree. To position a new node, it must compare elements using `compareTo()`. If the elements do not implement `Comparable` (and no custom `Comparator` was supplied at construction), the JVM cannot order them and fails immediately.

5. **Q: Is `Vector` thread-safe, and should you use it in modern multi-threaded Java applications?**
   - **Answer:** Yes, `Vector` methods are synchronized, making it thread-safe. However, you should *not* use it because synchronization granularity is per-method, which creates performance bottlenecks. For thread-safe collections, modern Java uses `java.util.concurrent` classes like `ConcurrentHashMap` or explicit synchronization wrappers.

---

## Related Topics
- [[Java/01_OOP_Pillars|OOP Pillars (Encapsulation, Inheritance, Polymorphism, Abstraction)]]
- [[Java/03_Mult
