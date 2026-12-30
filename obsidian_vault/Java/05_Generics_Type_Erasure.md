---
tags: [java, generics, semester4]
subject: Java
semester: 4
difficulty: medium
status: draft
---

# Generics, Wildcards (PECS) & Type Erasure

## Concept Summary
- **Generics**: Compile-time safety mechanism allowing classes, interfaces, and methods to operate on parameterized types ($\text{T}$). Prevents `ClassCastException` at runtime.
- **Type Erasure**: The compiler removes all generic type parameters post-compilation, replacing them with their bounds (or `Object`) and inserting explicit casts to maintain binary compatibility with pre-Java 5 bytecode.
- **Wildcards (`?`)**: Unknown types used in generic parameter definitions. Bounded wildcards control covariance and contravariance.
- **PECS Principle**: **P**roducer **E**xtends, **C**onsumer **S**uper. Use `<? extends T>` when reading from a data structure, and `<? super T>` when writing to a data structure.
- **Invariant Limitation**: `List<String>` is **not** a subtype of `List<Object>`; generics are invariant by default to prevent heap pollution.

---

## Visual Diagram

```mermaid
flowchart TD
    A[Generic Code: List<String>] -->|Compiler Check & Type Erasure| B[Bytecode: Raw List]
    B -->|Type Casting Injected| C[Runtime Execution]
    
    subgraph PECS Rule
    D[Producer Extends] -->|Read-only safe| E[<? extends T>]
    F[Consumer Super] -->|Write-only safe| G[<? super T>]
    end
```

---

## Complexity / Comparison Table

| Feature / Mechanism | Syntax Example | Read Capability | Write Capability | Underlying JVM State |
| :--- | :--- | :--- | :--- | :--- |
| **Invariant** | `List<Number>` | Yes (`Number`) | Yes (`Number` & subtypes) | Exact type match required |
| **Covariant (Producer)** | `List<? extends Number>` | Yes (`Number`) | No (except `null`) | Erased to upper bound (`Number`) |
| **Contravariant (Consumer)** | `List<? super Integer>` | Yes (`Object` only) | Yes (`Integer` & subtypes) | Erased to `Object` |
| **Unbounded Wildcard** | `List<?>` | Yes (`Object`) | No (except `null`) | Erased to `Object` |

---

## Code Example

```java
import java.util.List;
import java.util.ArrayList;

public class GenericsDemo {
    // Producer Extends: Reading elements safely
    public static double sumOfList(List<? extends Number> list) {
        double sum = 0.0;
        for (Number n : list) {
            sum += n.doubleValue(); // Safe to read as Number
        }
        // list.add(10); // COMPILE ERROR: Cannot add to producer-extends
        return sum;
    }

    // Consumer Super: Writing elements safely
    public static void addIntegers(List<? super Integer> list) {
        list.add(1);
        list.add(2); // Safe to write Integer or its subtypes
        // Number val = list.get(0); // COMPILE ERROR: Read returns Object
    }

    public static void main(String[] args) {
        List<Integer> ints = new ArrayList<>();
        ints.add(10);
        ints.add(20);
        
        System.out.println("Sum: " + sumOfList(ints)); // Works via covariance
        
        List<Number> nums = new ArrayList<>();
        addIntegers(nums); // Works via contravariance
        System.out.println("First element: " + nums.get(0));
    }
}
```

---

## Worked Execution Trace

1. **Compilation Phase**: 
   - Compiler evaluates `sumOfList(List<? extends Number> list)`. 
   - Type parameter `? extends Number` is erased to its upper bound: `Number`.
   - The method signature in bytecode becomes: `public static double sumOfList(List list)`.
2. **Bytecode Generation & Casting**:
   - Inside the loop, the compiler injects a checkcast instruction: `Number n = (Number) list.iterator().next();`.
3. **Runtime Execution**:
   - `List<Integer>` instance (`ints`) is passed. Because type erasure removes generic metadata, the JVM simply sees a raw `List` reference.
   - The loop successfully iterates over `Integer` items safely casted to `Number` at each step, preventing `ClassCastException`.

---

## 5 Viva Trap Questions

1. **Can you instantiate a generic type directly, like `T obj = new T();`?**
   - No. Due to type erasure, `T` does not exist at runtime, so the JVM cannot allocate memory for an unknown type parameter. Use factory patterns or `Class<T>` references instead.
2. **Why does Java enforce generic invariance (`List<String>` is not a `List<Object>`)?**
   - To prevent heap pollution. If invariance were allowed, you could pass a `List<String>` to a method expecting `List<Object>` and mistakenly insert an `Integer`, causing a `ClassCastException` elsewhere.
3. **What is the difference between `List<?>` and `List<Object>`?**
   - `List<Object>` is a concrete invariant list that can hold *any* object type. `List<?>` is a wildcard instantiation representing an unknown type, meaning you cannot add anything to it except `null`.
4. **Can static methods use class-level generic type parameters?**
   - No. Class-level type parameters depend on an instance of the class being created. Static methods belong to the class itself, so they must declare their own independent generic parameters (e.g., `public static <T> void print(T item)`).
5. **How does the compiler handle generic method return types during type erasure?**
   - The compiler replaces the generic return type with its bound (or `Object`) and automatically inserts a `checkcast` bytecode instruction at the call site to cast the returned object to the expected target type.

---

## Related Topics

- [[Java/01_OOP_Pillars|OOP Pillars (Encapsulation, Inheritance, Polymorphism, Abstraction)]]
- [[Java/04_Collections_Framework|Collections Framework (List, Set, Map, Queue Internals)]]
- [[Java/06_Streams_and_Lambdas|Functional Interfaces, Lambda Expressions & Stream API]]
- [[DAA/01_Asymptotic_Notation|Asymptotic Analysis & Notations (Big-O, Omega, Theta)]]
