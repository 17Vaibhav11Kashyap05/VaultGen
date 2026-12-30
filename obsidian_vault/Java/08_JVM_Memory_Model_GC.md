---
tags: [java, jvm, memory, gc, semester4]
subject: Java
semester: 4
difficulty: hard
status: draft
---

# JVM Architecture, Memory Model (Heap/Stack) & Garbage Collection

## Concept Summary
- **JVM Architecture**: Comprises the **Class Loader Subsystem** (Loading, Linking, Initialization), **Runtime Data Areas** (Heap, Stack, Method Area, PC Register, Native Method Stack), and the **Execution Engine** (Interpreter, JIT Compiler, Garbage Collector).
- **Memory Model**: 
  - **Heap**: Shared across all threads; stores all class instances and arrays. Divided into Young Generation (Eden, Survivor spaces $S_0, S_1$) and Old/Tenured Generation.
  - **Stack (JVM Stack)**: Thread-local; stores Frames containing local variables, operand stacks, and method return values.
  - **Method Area (Metaspace)**: Stores class metadata, constant pool, static variables, and method code (native memory in Java 8+).
- **Garbage Collection (GC)**: Automatically manages heap memory by identifying and discarding objects no longer reachable by any execution thread.
- **Stop-The-World (STW)**: Pauses all application threads during specific phases of GC (e.g., mark-and-sweep, compaction).

---

## Visual Diagram

```mermaid
flowchart TD
    subgraph JVM ["JVM Runtime Data Areas"]
        subgraph Shared ["Shared Across Threads"]
            Heap["Heap Memory (Eden | S0 | S1 | Old Gen)"]
            MethodArea["Method Area / Metaspace (Metadata & Statics)"]
        end
        subgraph Thread1 ["Thread 1 Local"]
            Stack1["JVM Stack 1 (Frames)"]
            PC1["PC Register 1"]
        end
        subgraph Thread2 ["Thread 2 Local"]
            Stack2["JVM Stack 2 (Frames)"]
            PC2["PC Register 2"]
        end
    end
    ExecutionEngine["Execution Engine (Interpreter + JIT Compiler + GC)"] --> JVM
```

---

## Complexity / Comparison Table

| Memory Area / GC Type | Thread Safety / Scope | Primary Storage Content | Allocation/Cleanup Performance |
| :--- | :--- | :--- | :--- |
| **JVM Stack** | Thread-local (Isolated) | Primitive variables, Object references, Frame data | $O(1)$ push/pop via Stack Pointer. Instant cleanup on method exit. |
| **Heap** | Shared Globally (All threads) | Objects, Arrays, Instance variables | Slower allocation (Thread Local Allocation Buffers help); cleaned via GC. |
| **Method Area** | Shared Globally | Class structures, bytecode, runtime constant pool | Long-lived; cleaned only during Full GC/class unloading. |
| **Serial GC** | Single-threaded | Small heaps, single-core machines | High STW pauses relative to heap size; simple algorithm. |
| **G1 GC** | Multi-threaded | Large heaps (multi-GB) | Predictable pause times; divides heap into equal-sized regions. |

---

## Code Example

```java
public class MemoryAllocationDemo {
    // Stored in Method Area (Metaspace) as part of class metadata
    private static final int STATIC_CONSTANT = 100; 

    public static void main(String[] args) {
        // 'localPrimitive' is stored directly on the main thread's JVM Stack
        int localPrimitive = 50; 
        
        // 'obj' reference is on the Stack; the actual Point object is on the Heap
        Point obj = new Point(10, 20);
        
        process(obj);
        
        // At this point, 'obj' might become eligible for GC if no other references exist
        obj = null; 
    }

    public static void process(Point p) {
        // 'p' is a stack reference pointing to the heap object passed as argument
        int temp = p.x + STATIC_CONSTANT;
        System.out.println(temp);
    }
}

class Point {
    // Stored on the Heap inside the Point object instance
    int x;
    int y;

    public Point(int x, int y) {
        this.x = x;
        this.y = y;
    }
}
```

---

## Dry-Run Trace / Worked Example

**Execution Trace for `MemoryAllocationDemo.main()`:**
1. **Class Loading**: `MemoryAllocationDemo` and `Point` classes are loaded by the Class Loader Subsystem. `STATIC_CONSTANT` (100) is registered in the Method Area.
2. **Main Thread Initialization**: A JVM Stack is allocated for the `main` thread.
3. **Execution - Step 1 (`int localPrimitive = 50;`)**: Stack frame for `main` pushes local variable `localPrimitive` with value `50`.
4. **Execution - Step 2 (`Point obj = new Point(10, 20);`)**: 
   - Memory is allocated on the Heap (Eden space) for a new `Point` object containing fields `x=10` and `y=20`.
   - Reference variable `obj` is stored in the `main` stack frame pointing to that heap address.
5. **Execution - Step 3 (`process(obj);`)**:
   - A new stack frame is pushed for `process(Point p)`.
   - Local parameter `p` copies the memory reference of `obj`.
   - Variable `temp` is calculated using `p.x` (fetched from Heap) and `STATIC_CONSTANT` (fetched from Method Area).
   - `process` frame is popped off the stack upon return.
6. **Execution - Step 4 (`obj = null;`)**:
   - The reference variable `obj` in `main` stack frame is set to null. 
   - The `Point` object on the heap is no longer reachable from any GC Root, making it eligible for garbage collection during the next minor GC sweep.

---

## 5 Viva Trap Questions

1. **Q: Where are local reference variables stored—Heap or Stack?**
   - **Answer:** The *reference variable* itself is stored on the **JVM Stack** inside the executing method's frame. However, the *actual object* it points to resides on the **Heap**.
2. **Q: Can an object on the heap become eligible for Garbage Collection if it has circular references with another unreferenced object?**
   - **Answer:** Yes. The JVM uses GC Roots (such as active stack frames, static variables) to determine reachability, not reference counts. If an isolated cluster of objects has zero paths leading from any GC Root, the entire cluster is collected regardless of internal circular links.
3. **Q: What is the difference between Java 7 PermGen and Java 8 Metaspace?**
   - **Answer:** PermGen was a fixed-size contiguous heap area prone to `OutOfMemoryError`. Metaspace dynamically resizes using native system memory (off-heap), eliminating PermGen space constraints.
4. **Q: Does calling `System.gc()` guarantee immediate garbage collection?**
   - **Answer:** No. It only *suggests* to the JVM that it should run the Garbage Collector, but the JVM runtime decides when and whether to execute it.
5. **Q: What causes a `java.lang.StackOverflowError` versus a `java.lang.OutOfMemoryError: Java heap space`?**
   - **Answer:** `StackOverflowError` occurs when a thread exhausts its allocated JVM stack space, typically due to infinite or excessively deep recursion. `OutOfMemoryError` occurs when the Heap cannot allocate memory for new object instances because it is full and GC cannot free up enough space.

---

## Related Topics
- [[Java/01_OOP_Pillars|OOP Pillars (Encapsulation, Inheritance, Polymorphism, Abstraction)]]
- [[Java/02_Exception_Handling|Exception Handling (Hierarchy, try-catch-finally, Custom Exceptions)]]
- [[Java/03_Multithreading_Concurrency|Multithreading & Concurrency (Lifecycle, Synchronization, Deadlock)]]
- [[Java/04_Collections_Framework|Collections Framework (List, Set, Map, Queue Internals)]]
- [[DAA/01_Asymptotic_Notation|Asymptotic Analysis & Notations (Big-O, Omega, Theta)]]
