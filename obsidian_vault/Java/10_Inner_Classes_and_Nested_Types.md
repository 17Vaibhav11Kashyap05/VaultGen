---
tags: [java, semester4, oop]
subject: Java
semester: 4
difficulty: medium
status: draft
---

# Inner Classes, Static Nested, Local & Anonymous Classes

## Concept Summary
- **Nested Classes**: A class defined within another class. Divided into two main categories: **Static Nested Classes** and **Inner Classes** (non-static).
- **Static Nested Class**: Associated with its outer class, not an instance. It **cannot** access non-static (instance) members of the outer class directly without a reference.
- **Inner Class (Member Inner Class)**: Associated with an instance of the outer class. It has unrestricted access to all members (even `private`) of the enclosing instance and implicitly holds a reference to `Outer.this`.
- **Local Inner Class**: Defined within a block (method, constructor, or `for` loop). Scoped strictly to that block. Can access local variables only if they are **effectively final**.
- **Anonymous Class**: A local inner class without a name, declared and instantiated simultaneously using an expression. Ideal for one-off interface implementations or subclass overrides (e.g., event listeners, `Comparator`).

## Visual Diagram

```mermaid
classDiagram
    class OuterClass {
        +int outerField
        +static int staticField
        class StaticNestedClass {
            +display()
        }
        class MemberInnerClass {
            +accessOuter()
        }
    }
    class LocalAndAnonymous {
        +myMethod()
    }
    OuterClass <-- StaticNestedClass : static association
    OuterClass "1" *-- "0..*" MemberInnerClass : instance association
    OuterClass .. LocalAndAnonymous : contains block/expression
```

## Complexity / Comparison Table

| Nested Class Type | Requires Outer Instance? | Access to Outer Instance Members? | Can Have Static Members? | Typical Use Case |
| :--- | :--- | :--- | :--- | :--- |
| **Static Nested** | No | No (Only static members) | Yes | Helper classes logically bundled with outer class (e.g., Builders) |
| **Member Inner** | Yes | Yes (All, including `private`) | No* | Component objects tightly coupled to outer state (e.g., Iterators) |
| **Local Inner** | Yes (if in instance context) | Yes (All + effectively final local vars) | No* | Specialized logic needed solely within a single method |
| **Anonymous** | Yes (if in instance context) | Yes (All + effectively final local vars) | No* | Quick implementation of interfaces/abstract classes |

*\*Note: Non-static nested classes cannot have static declarations unless they are compile-time constants (`static final primitive/String`).*

## Code Example

```java
public class Outer {
    private String outerField = "Outer Field";
    private static String staticOuterField = "Static Outer Field";

    // 1. Static Nested Class
    public static class StaticNested {
        public void print() {
            // System.out.println(outerField); // COMPILE ERROR: Cannot access non-static
            System.out.println(staticOuterField); // OK
        }
    }

    // 2. Member Inner Class
    public class MemberInner {
        public void print() {
            System.out.println(outerField);       // OK
            System.out.println(staticOuterField); // OK
        }
    }

    public void processMethod() {
        String localMsg = "Local Variable"; // Effectively final

        // 3. Local Inner Class
        class LocalInner {
            void printLocal() {
                System.out.println(outerField); // OK
                System.out.println(localMsg);   // OK (effectively final)
            }
        }
        new LocalInner().printLocal();

        // 4. Anonymous Class implementing Runnable
        Runnable r = new Runnable() {
            @Override
            public void run() {
                System.out.println("Anonymous running, seeing: " + localMsg);
            }
        };
        new Thread(r).start();
    }
}
```

## Worked Execution Trace

1. **Instantiation of Static Nested Class**:
   - `Outer.StaticNested nested = new Outer.StaticNested();`
   - *JVM State*: No instance of `Outer` is created on the heap. `StaticNested` resides independently in the class loader structures.
2. **Instantiation of Member Inner Class**:
   - `Outer outerObj = new Outer();`
   - `Outer.MemberInner innerObj = outerObj.new MemberInner();`
   - *JVM State*: `innerObj` contains a hidden synthetic field (typically named `this$0`) pointing directly to `outerObj`. This allows instance-level scoping and access.
3. **Execution of Local/Anonymous Class with Local Variables**:
   - When `processMethod()` executes, `localMsg` is pushed onto the thread stack.
   - Because the local inner or anonymous class might outlive the method execution (e.g., if passed to a new Thread), the compiler creates a **copy** of `localMsg` inside the inner class instance (captured variable). To prevent state divergence between stack and heap copies, Java forces local variables used inside inner/anonymous classes to be **effectively final**.

## 5 Viva Trap Questions

1. **Can a static nested class access non-static variables of the outer class directly?**
   - **Answer:** No. A static nested class does not possess a reference (`Outer.this`) to an instance of the outer class, making non-static field access impossible without an explicit outer object reference.
2. **Why must local variables accessed from within a local or anonymous class be effectively final?**
   - **Answer:** Because the inner class operates on a hidden copy of the local variable stored on the heap, not the stack variable itself. Requiring them to be effectively final prevents developer confusion over why mutations inside the inner class do not reflect on the stack variable (and vice versa).
3. **How do you instantiate a non-static member inner class from outside the outer class?**
   - **Answer:** You must chain it to an instance of the outer class using the syntax: `OuterName.InnerName innerObject = new OuterName().new InnerName();`.
4. **Can an inner class (non-static) declare static methods or static variables?**
   - **Answer:** No, unless they are declared as `static final` compile-time constants (e.g., `static final int X = 10;`). Otherwise, Java throws a compile-time error because inner classes are tied to specific object instances, not the class loader.
5. **What is the primary difference in bytecode generation between a local inner class and an anonymous class?**
   - **Answer:** Both generate separate `.class` files (e.g., `Outer$1LocalInner.class` and `Outer$1.class`). However, anonymous classes are given synthetic numeric identifiers by the compiler and cannot be referenced by name anywhere else in the code.

## Related Topics

- [[Java/09_Strings_StringBuilder_StringBuffer|String Immutability, String Pool, StringBuilder & StringBuffer]]
- [[Java/12_ExecutorService_and_CompletableFuture|Thread Pools, ExecutorService, Callable/Future & CompletableFuture]]
- [[Java/15_Comparator_vs_Comparable_Sorting|Comparable vs Comparator, TimSort & Custom Ordering]]
