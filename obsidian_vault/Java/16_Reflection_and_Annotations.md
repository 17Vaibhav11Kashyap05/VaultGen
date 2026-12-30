---
tags: [java, semester4, reflection, annotations]
subject: Java
semester: 4
difficulty: medium
status: draft
---

# Reflection API, Custom Annotations & Runtime Retention

### Concept Summary
- **Reflection (`java.lang.reflect`)**: Allows inspecting and modifying runtime behavior of classes, interfaces, fields, and methods at runtime, bypassing compile-time checks.
- **`Class<T>` Object**: The entry point for all reflection operations. Obtained via `.class`, `Class.forName("...")`, or `obj.getClass()`.
- **Custom Annotations**: Metadata markers defined using `@interface`. They have no direct behavior of their own but can be queried via Reflection.
- **Retention Policy (`@Retention`)**: Determines how long an annotation is kept. For reflection to work, it *must* be set to `RetentionPolicy.RUNTIME`.
- **Target Policy (`@Target`)**: Restricts where an annotation can be applied (e.g., `ElementType.METHOD`, `ElementType.FIELD`, `ElementType.TYPE`).
- **Performance Trade-offs**: Reflection is significantly slower than direct code execution, bypasses language access control (via `setAccessible(true)`), and turns compile-time errors into runtime exceptions.

---

### Visual Diagram

```mermaid
flowchart TD
    A[Java Source Code] -->|Compile| B[.class Bytecode File]
    B -->|JVM ClassLoader| C[Runtime Class Object in Heap]
    C -->|Reflection API| D[Inspect Fields, Methods, Annotations]
    E[Custom Annotation] -->|Retention.RUNTIME| C
    D --> F[Execute Methods / Inject Values Dynamically]
```

---

### Complexity / Comparison Table

| Mechanism / Class | Primary Use Case | Performance Overhead | Safety / Compile-Time Checks |
| :--- | :--- | :--- | :--- |
| **Direct Method Invocation** | Standard OOP calls | Minimal (Inlined by JIT) | Full compile-time type safety |
| **Reflection (`Method.invoke`)** | Frameworks (Spring, JUnit) | High (Dynamic dispatch & checks) | Runtime exceptions (`NoSuchMethodException`, etc.) |
| **Custom Annotations** | Declarative configuration | Negligible at runtime | Validated via retention policies |
| **`setAccessible(true)`** | Bypassing `private` visibility | Moderate additional overhead | Breaks encapsulation rules |

---

### Code Example

```java
package com.exam.reflection;

import java.lang.annotation.*;
import java.lang.reflect.Method;

// 1. Define Custom Annotation with RUNTIME retention
@Retention(RetentionPolicy.RUNTIME)
@Target(ElementType.METHOD)
@interface ExecTest {
    String description() default "Default Test";
}

// 2. Class using the annotation
class Calculator {
    @ExecTest(description = "Addition Validation")
    public void add(int a, int b) {
        System.out.println("Result: " + (a + b));
    }
    
    public void unannotatedMethod() {
        System.out.println("Not a test.");
    }
}

// 3. Reflection Processor
public class ReflectionDemo {
    public static void main(String[] args) throws Exception {
        Calculator calc = new Calculator();
        Class<?> clazz = calc.getClass();

        // Iterate through all declared methods
        for (Method method : clazz.getDeclaredMethods()) {
            // Check if our custom annotation is present
            if (method.isAnnotationPresent(ExecTest.class)) {
                ExecTest annotation = method.getAnnotation(ExecTest.class);
                System.out.println("Executing: " + annotation.description());
                // Invoke method dynamically with arguments
                method.invoke(calc, 10, 20);
            }
        }
    }
}
```

---

### Dry-Run Trace / Worked Execution Trace

1. **Initialization**: JVM loads `ReflectionDemo` and `Calculator` classes into the Method Area. The `Class<Calculator>` metadata object is constructed in the Heap.
2. **Class Retrieval**: `calc.getClass()` returns the reference to `Calculator`'s runtime `Class` object.
3. **Method Inspection**: `clazz.getDeclaredMethods()` fetches an array of `Method` objects representing `add` and `unannotatedMethod`.
4. **Iteration 1 (`unannotatedMethod`)**: `method.isAnnotationPresent(ExecTest.class)` returns `false`. Skipped.
5. **Iteration 2 (`add`)**: 
   - `isAnnotationPresent(ExecTest.class)` returns `true`.
   - `method.getAnnotation(ExecTest.class)` extracts the metadata instance where `description = "Addition Validation"`.
   - `method.invoke(calc, 10, 20)` calls the `add` method on instance `calc` with parameters `10` and `20`.
6. **Console Output**: Prints `"Executing: Addition Validation"` followed by `"Result: 30"`.

---

### 5 Viva Trap Questions

1. **What happens if you omit `@Retention(RetentionPolicy.RUNTIME)` on a custom annotation and try to read it via reflection?**
   - *Answer:* The annotation defaults to `CLASS` retention. It will exist in the bytecode but will be invisible to reflection at runtime, causing `isAnnotationPresent()` to return `false`.

2. **Can reflection access `private` fields or methods? If yes, how?**
   - *Answer:* Yes, by obtaining the field/method object and invoking `setAccessible(true)` on it, which suppresses Java language access control checks.

3. **Why is reflection considered detrimental to performance?**
   - *Answer:* Reflection involves dynamic type resolution, prevents JIT compiler optimizations (like method inlining), and requires boxing/unboxing overhead for method arguments passed via `Object[]`.

4. **What is the difference entre `getMethods()` and `getDeclaredMethods()`?**
   - *Answer:* `getMethods()` returns all *public* methods, including inherited ones from superclasses and interfaces. `getDeclaredMethods()` returns *all* methods declared in the specific class itself, regardless of access modifier (public, private, protected), but excludes inherited methods.

5. **Can you create an instance of a class with a private constructor using reflection?**
   - *Answer:* Yes. You call `getDeclaredConstructor()`, set `setAccessible(true)` on that constructor object, and then call `newInstance()`. This is heavily used by dependency injection frameworks.

---

### Related Topics

- [[Java/10_Inner_Classes_and_Nested_Types|Inner Classes, Static Nested, Local & Anonymous Classes]]
- [[Java/11_Java_IO_Streams_and_NIO|Java I/O (Byte vs Character Streams), Serialization & NIO.2]]
- [[Java/12_ExecutorService_and_CompletableFuture|Thread Pools, ExecutorService, Callable/Future & CompletableFuture]]
- [[Java/13_Locks_Atomic_and_ConcurrentCollections|ReentrantLock, volatile, Atomic Classes & ConcurrentHashMap]]
- [[Java/14_HashMap_Equals_HashCode_Contract|HashMap Internals, Treeification & equals()/hashCode() Contract]]
