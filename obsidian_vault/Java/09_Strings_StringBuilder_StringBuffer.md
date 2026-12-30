---
tags: [java, semester4, strings, memory]
subject: Java
semester: 4
difficulty: easy
status: draft
---

# String Immutability, String Pool, StringBuilder & StringBuffer

### Concept Summary
- **Immutability**: Once a `String` object is created, its internal character state cannot be changed. Any modification operation (e.g., `.concat()`, `.toUpperCase()`) creates and returns a *new* `String` object on the heap.
- **String Pool**: A special memory region in the JVM Heap managed by the `String` class. It caches literal strings to save memory. If two variables are assigned the same literal, they point to the exact same memory address.
- **`String s = "Hello"` vs `String s = new String("Hello")`**: The literal form checks the String Pool first and reuses existing objects. The `new` keyword explicitly forces the creation of a brand-new object on the heap, bypassing/adding to the pool depending on circumstances.
- **`StringBuilder`**: A mutable sequence of characters. It is **not thread-safe** (unsynchronized), meaning methods can execute faster due to a lack of locking overhead. Ideal for single-threaded string manipulations.
- **`StringBuffer`**: A mutable sequence of characters, exactly like `StringBuilder`, but **thread-safe** (synchronized methods). Use this only when multiple threads modify the same string buffer concurrently.

---

### Visual Diagram

```mermaid
flowchart TD
    A["String s1 = 'Java'"] -->|Checks/Added| B["String Pool (Heap)"]
    C["String s2 = 'Java'"] -->|Points to same ref| B
    D["String s3 = new String('Java')"] -->|Forces new object| E["Heap (Outside Pool)"]
    
    subgraph Heap Memory
    B
    E
    end
```

---

### Comparison / Complexity Table

| Feature / Class | `String` | `StringBuilder` | `StringBuffer` |
| :--- | :--- | :--- | :--- |
| **Mutability** | Immutable | Mutable | Mutable |
| **Thread Safety** | Thread-safe (Immutable) | Not Thread-Safe | Thread-Safe (Synchronized) |
| **Performance** | Slow for frequent modifications | Fastest | Slower than Builder (due to sync overhead) |
| **Time Complexity (Append)** | $O(N^2)$ due to copying | $O(1)$ Amortized | $O(1)$ Amortized |
| **Space Complexity** | High if modified often | Optimal | Optimal |

---

### Code Example

```java
public class StringDemo {
    public static void main(String[] args) {
        // 1. String Pool Demonstration
        String s1 = "Hello";
        String s2 = "Hello";
        System.out.println(s1 == s2); // true (points to same object in String Pool)

        // 2. The 'new' keyword gotcha
        String s3 = new String("Hello");
        System.out.println(s1 == s3); // false (different memory references)
        System.out.println(s1.equals(s3)); // true (contents are identical)

        // 3. Immutability demonstration
        String s4 = "Java";
        s4.concat(" Programming"); // Creates new string, but result is unassigned/discarded
        System.out.println(s4); // Output: Java (s4 remains unchanged!)

        // 4. StringBuilder usage for mutable performance
        StringBuilder sb = new StringBuilder("Java");
        sb.append(" Programming");
        System.out.println(sb.toString()); // Output: Java Programming
    }
}
```

---

### Dry-Run Trace / Worked Example

**Execution Snippet:**
```java
String a = "Cat";
String b = a;
a = a + "s";
```

**Step-by-Step JVM State Trace:**
1. **Initial State**: `"Cat"` literal is created in the **String Pool**. Reference variable `a` points to `"Cat"`.
2. **Assignment (`String b = a;`)**: Reference variable `b` is assigned the value of `a`. Now both `a` and `b` point to the exact same `"Cat"` object in the pool.
3. **Concatenation (`a = a + "s";`)**: 
   - Under the hood (prior to Java 9, using `StringBuilder`), a temporary builder is instantiated, appending `"Cat"` and `"s"`.
   - A *brand new* `String` object containing `"Cats"` is instantiated on the heap.
   - Reference variable `a` is updated to point to this new `"Cats"` object.
4. **Final State**: 
   - `a` points to `"Cats"` (Heap/Pool).
   - `b` still safely points to the original `"Cat"` object. Immutability guarantees `b` is unaffected by `a`'s reassignment.

---

### 5 Viva Trap Questions

1. **What is the exact output of `String s = new String("xyz");` regarding the number of objects created?**
   - *Answer:* It can create up to two objects. One object is created in the String Pool (if `"xyz"` isn't already there), and a second object is created on the heap via the `new` keyword.

2. **Why are Strings designed to be immutable in Java?**
   - *Answer:* Security (classloading, network connections, file paths depend on unalterable strings), String Pool caching efficiency, and thread safety (immutable objects can be shared safely across threads without synchronization).

3. **Can you change the value of an immutable String using Java Reflection?**
   - *Answer:* Yes. Because the underlying `char[]` (or `byte[]` in newer versions) value array is technically accessible via Reflection (`Field.setAccessible(true)`), you *can* mutate the internal array values, though doing so violates Java design contracts and causes unpredictable bugs.

4. **What happens if you concatenate strings inside a loop using the `+` operator?**
   - *Answer:* It creates a new `String` object at every iteration, leading to $O(N^2)$ time complexity and massive garbage collection overhead. You should use `StringBuilder` inside loops instead.

5. **Is `StringBuffer` deprecated in modern Java?**
   - *Answer:* No, `StringBuffer` is not deprecated; it is still fully supported. However, it is discouraged for single-threaded applications due to the performance penalty of thread synchronization. `StringBuilder` is preferred unless thread safety is explicitly required.

---

### Related Topics

- [[Java/14_HashMap_Equals_HashCode_Contract|HashMap Internals, Treeification & equals()/hashCode() Contract]]
- [[Java/11_Java_IO_Streams_and_NIO|Java I/O (Byte vs Character Streams), Serialization & NIO.2]]
- [[Java/12_ExecutorService_and_CompletableFuture|Thread Pools, ExecutorService, Callable/Future & CompletableFuture]]
- [[DAA/10_Amortized_Analysis|Amortized Analysis (Aggregate, Accounting & Potential Methods)]]
