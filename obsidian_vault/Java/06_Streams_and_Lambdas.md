---
tags: [java, streams, lambdas, functional, semester4]
subject: Java
semester: 4
difficulty: medium
status: draft
---

# Functional Interfaces, Lambda Expressions & Stream API

### Concept Summary
- **Functional Interface**: An interface containing *exactly one* abstract method (SAM). Annotated with `@FunctionalInterface` to enforce compile-time checking. Can contain multiple `default` or `static` methods.
- **Lambda Expressions (`->`)**: Concise syntax to implement functional interfaces anonymously, eliminating boilerplate anonymous inner classes. Structure: `(parameters) -> expression` or `(parameters) -> { statements; }`.
- **Built-in Functional Interfaces (`java.util.function`)**:
  - `Predicate<T>`: Takes one argument, returns `boolean` (`test()`).
  - `Consumer<T>`: Takes one argument, returns `void` (`accept()`).
  - `Supplier<T>`: Takes no arguments, returns a result (`get()`).
  - `Function<T, R>`: Takes one argument of type `T`, returns type `R` (`apply()`).
- **Stream API (`java.util.stream`)**: A pipeline of declarative operations (not data structures) to process collections.
  - **Intermediate Operations**: Lazy (e.g., `filter`, `map`, `distinct`, `sorted`). Executed only when a terminal operation is invoked.
  - **Terminal Operations**: Eager (e.g., `forEach`, `collect`, `reduce`, `count`). Triggers pipeline execution and consumes the stream.

---

### Visual Diagram

```mermaid
flowchart TD
    A[Collection / Source] -->|stream()| B[Stream Pipeline]
    B --> C[Intermediate Op: filter]
    C --> D[Intermediate Op: map]
    D --> E[Terminal Op: collect / forEach]
    E --> F[Result / Side-effect]
    
    style B fill:#f9f,stroke:#333,stroke-width:2px
    style E fill:#bbf,stroke:#333,stroke-width:2px
```

---

### Complexity & Comparison Table

| Feature / Class | Abstract Method | Input Parameters | Return Type | Common Use Case |
| :--- | :--- | :--- | :--- | :--- |
| `Predicate<T>` | `boolean test(T t)` | 1 (`T`) | `boolean` | Filtering collections/streams |
| `Consumer<T>` | `void accept(T t)` | 1 (`T`) | `void` | Printing, logging, mutations |
| `Supplier<T>` | `T get()` | 0 | `T` | Lazy generation, factories |
| `Function<T,R>` | `R apply(T t)` | 1 (`T`) | `R` | Data transformation / mapping |

*Stream Pipeline Complexity:* For $N$ elements, an intermediate operation sequence running $k$ steps generally executes in $O(N \cdot k)$ time and $O(1)$ auxiliary space for sequential streams (excluding collection allocation). Parallel streams reduce execution time via fork-join pools depending on core availability ($O(N/P)$ where $P$ is processors).

---

### Code Example

```java
import java.util.List;
import java.util.stream.Collectors;

public class StreamDemo {
    public static void main(String[] args) {
        List<String> names = List.of("Alice", "Bob", "Charlie", "Anna", "David");

        // Pipeline using Lambda and Stream API
        List<String> result = names.stream()
                .filter(name -> name.startsWith("A")) // Intermediate
                .map(String::toUpperCase)             // Intermediate (Method Reference)
                .sorted()                             // Intermediate
                .collect(Collectors.toList());        // Terminal

        System.out.println(result); // Output: [ALICE, ANNA]
    }
}
```

*Gotchas:* 
1. **Streams cannot be reused**: Once a terminal operation is invoked, the stream is closed/consumed. Re-using it throws an `IllegalStateException`.
2. **Side-effects**: Avoid mutating external state inside lambda expressions (e.g., modifying an external list) to prevent thread-safety hazards in parallel streams.

---

### Dry-Run Trace / Worked Example

**Input Data:** `List<Integer> nums = List.of(1, 2, 3, 4);`  
**Operation:** `nums.stream().filter(n -> n % 2 == 0).map(n -> n * 10).collect(Collectors.toList());`

1. **Stream Initialization:** Source created from list `[1, 2, 3, 4]`. Pipeline is lazy; no execution yet.
2. **Element 1 (`1`):**
   - `filter(n -> 1 % 2 == 0)` evaluates to `false`. Discarded.
3. **Element 2 (`2`):**
   - `filter(2 % 2 == 0)` evaluates to `true`. Passes through.
   - `map(2 -> 2 * 10)` transforms value to `20`.
   - Collected into intermediate result buffer: `[20]`.
4. **Element 3 (`3`):**
   - `filter(3 % 2 == 0)` evaluates to `false`. Discarded.
5. **Element 4 (`4`):**
   - `filter(4 % 2 == 0)` evaluates to `true`. Passes through.
   - `map(4 -> 4 * 10)` transforms value to `40`.
   - Collected into intermediate result buffer: `[20, 40]`.
6. **Terminal Phase (`collect`):** Returns a new `List` containing `[20, 40]`.

---

### 5 Viva Trap Questions

1. **Can a functional interface contain multiple methods?**
   - *Answer:* Yes, but it can only have *one* abstract method. It can have any number of `default`, `static`, or `java.lang.Object` public methods (like `equals()`).
2. **What is the difference between `map()` and `flatMap()` in the Stream API?**
   - *Answer:* `map()` transforms each element to a single result (1-to-1 mapping), whereas `flatMap()` transforms each element to a stream of values and flattens the resulting streams into a single output stream (1-to-many mapping).
3. **Are intermediate operations executed eagerly or lazily?**
   - *Answer:* Lazily. They are only evaluated when a terminal operation begins processing the pipeline.
4. **Can a lambda expression modify local variables declared outside its scope?**
   - *Answer:* No, unless those variables are `final` or *effectively final* (their value is never changed after initialization), due to heap/stack lifecycle constraints in multi-threaded execution.
5. **What happens if you invoke a terminal operation on a Stream twice?**
   - *Answer:* An `IllegalStateException` is thrown because the stream has already been operated upon or closed.

---

### Related Topics

- [[Java/01_OOP_Pillars|OOP Pillars (Encapsulation, Inheritance, Polymorphism, Abstraction)]]
- [[Java/04_Collections_Framework|Collections Framework (List, Set, Map, Queue Internals)]]
- [[Java/05_Generics_Type_Erasure|Generics, Wildcards (PECS) & Type Erasure]]
