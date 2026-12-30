---
tags: [java, exceptions, semester4, core]
subject: Java
semester: 4
difficulty: easy
status: draft
---

# Exception Handling (Hierarchy, try-catch-finally, Custom Exceptions)

### Concept Summary
- **Exception**: An abnormal event that disrupts the normal execution flow of a program at runtime.
- **`Throwable` Root**: The parent class of all errors and exceptions in Java. Divided into two main branches: `Error` and `Exception`.
- **`Error`**: Serious system-level problems (e.g., `OutOfMemoryError`, `StackOverflowError`). Applications should **not** attempt to catch them.
- **Checked Exceptions**: Checked at compile-time by the Java compiler. Must be explicitly caught or declared using `throws` (e.g., `IOException`, `SQLException`).
- **Unchecked Exceptions**: Runtime exceptions caused by logic errors (e.g., `NullPointerException`, `ArithmeticException`, `ArrayIndexOutOfBoundsException`). Subclasses of `RuntimeException`.
- **`try-catch-finally`**: 
  - `try`: Block of code monitored for exceptions.
  - `catch`: Block that handles specific exception types. Multiple catches must go from **most specific to most general**.
  - `finally`: Executes unconditionally regardless of whether an exception occurred or was caught (used for cleanup).
- **Custom Exceptions**: User-defined exception classes created by extending `Exception` (for checked) or `RuntimeException` (for unchecked).

---

### Visual Diagram

```mermaid
flowchart TD
    A[Throwable] --> B[Error]
    A --> C[Exception]
    C --> D[Checked Exceptions e.g., IOException]
    C --> E[Unchecked Exceptions RuntimeException]
    E --> F[NullPointerException]
    E --> G[ArithmeticException]
```

---

### Complexity / Comparison Table

| Feature | Checked Exceptions | Unchecked Exceptions | Errors |
| :--- | :--- | :--- | :--- |
| **Base Class** | `java.lang.Exception` | `java.lang.RuntimeException` | `java.lang.Error` |
| **Checked by Compiler?** | Yes | No | No |
| **Handling Requirement** | Mandatory (`try-catch` or `throws`) | Optional | Not recoverable / Do not catch |
| **Typical Cause** | External environment (File missing, Network drop) | Programming bugs (Null dereference, bad index) | JVM failure, hardware resource exhaustion |

---

### Code Example

```java
// Custom Checked Exception
class InvalidAgeException extends Exception {
    public InvalidAgeException(String message) {
        super(message);
    }
}

public class ExceptionDemo {
    // Declaring that method might throw checked exception
    public static void validateAge(int age) throws InvalidAgeException {
        if (age < 18) {
            throw new InvalidAgeException("Age must be 18 or older.");
        }
        System.out.println("Access granted.");
    }

    public static void main(String[] args) {
        try {
            validateAge(15);
        } catch (InvalidAgeException e) {
            // Handling custom exception
            System.out.println("Caught Exception: " + e.getMessage());
        } finally {
            // Always executes for resource cleanup
            System.out.println("Finally block executed.");
        }
    }
}
```

---

### Dry-Run Trace / Worked Example

**Execution Trace for `validateAge(15)`:**
1. `main` calls `validateAge(15)` inside the `try` block.
2. Inside `validateAge`, condition `15 < 18` evaluates to `true`.
3. `throw new InvalidAgeException(...)` creates a new exception object and throws it, interrupting normal execution.
4. The JVM looks for a matching `catch` block in the current call stack. It finds `catch (InvalidAgeException e)` in `main`.
5. The `catch` block executes, printing: `Caught Exception: Age must be 18 or older.`
6. Control immediately transfers to the `finally` block, printing: `Finally block executed.`
7. Program terminates normally.

---

### 5 Viva Trap Questions

1. **What happens if a `return` statement is placed inside both the `try` and `finally` blocks?**
   - The `return` statement inside the `finally` block overrides the `return` statement in the `try` block, discarding any return value or exception thrown in `try`.

2. **Can we have a `try` block without a `catch` block?**
   - Yes, but it must be followed by a `finally` block (`try-finally` structure is completely valid).

3. **Why should you catch specific exceptions before generic exceptions like `Exception`?**
   - Java evaluates catch blocks top-to-bottom. If a generic `Exception` is caught first, it acts as a catch-all, making subsequent specific catch blocks unreachable code (compilation error).

4. **Is `NullPointerException` checked or unchecked?**
   - It is an **unchecked** exception because it inherits from `RuntimeException` and represents a programming flaw rather than an external failure.

5. **Can an application program catch an `Error` object like `OutOfMemoryError`?**
   - Syntactically `catch (Throwable)` or `catch (Error)` allows catching it, but it is considered bad practice because `Error` conditions indicate abnormal states from which recovery is generally impossible.

---

### Related Topics
- [[Java/01_OOP_Pillars|OOP Pillars (Encapsulation, Inheritance, Polymorphism, Abstraction)]]
- [[Java/03_Multithreading_Concurrency|Multithreading & Concurrency (Lifecycle, Synchronization, Deadlock)]]
- [[Java/04_Collections_Framework|Collections Framework (List, Set, Map, Queue Internals)]]
- [[DAA/01_Asymptotic_Notation|Asymptotic Analysis & Notations (Big-O, Omega, Theta)]]
