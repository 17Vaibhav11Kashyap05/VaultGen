---
tags: [java, semester4, modern-java]
subject: Java
semester: 4
difficulty: medium
status: draft
---

# Modern Java Features (Optional, Records, Sealed Classes & Pattern Matching)

### Concept Summary
- **`java.util.Optional<T>`**: A container object used to represent null with absent values, preventing `NullPointerException` (NPE). Avoid using as field types, method parameters, or collection elements.
- **Records (Java 16+)**: Transparent nominal carrier classes for immutable data. Automatically generates constructor, `equals()`, `hashCode()`, `toString()`, and private final fields.
- **Sealed Classes (Java 17+)**: Restrict which other classes or interfaces may extend or implement them, offering fine-grained control over inheritance hierarchies.
- **Pattern Matching (Java 16/21+)**: Extends `instanceof` and `switch` expressions to extract components from objects cleanly without explicit downcasting.

---

### Visual Diagram

```mermaid
classDiagram
    class Shape {
        <<sealed>>
        +double area()
    }
    class Circle {
        +double radius
    }
    class Square {
        +double side
    }
    Shape <|-- Circle : permits
    Shape <|-- Square : permits
```

---

### Complexity / Comparison Table

| Feature / Concept | Primary Purpose | Boilerplate Reduction | Mutable / Immutable | Null-Safety Benefit |
| :--- | :--- | :--- | :--- | :--- |
| **Traditional Class** | General purpose OOP | Low | Mutable (usually) | None |
| **`java.util.Optional`** | Express optional return values | Medium | Immutable | High (replaces `null` checks) |
| **Records** | Plain Data Transfer Objects (DTOs) | Very High | Immutable | Moderate (constructor validations) |
| **Sealed Classes** | Exhaustive domain modeling | High | Configurable | High (compiler-checked switches) |

---

### Code Example

```java
public class ModernJavaDemo {
    // 1. Sealed Class Hierarchy
    public sealed interface Shape permits Circle, Square {}
    
    public record Circle(double radius) implements Shape {}
    public record Square(double side) implements Shape {}

    // 2. Pattern Matching with switch (Java 21+)
    public static double getArea(Shape shape) {
        return switch (shape) {
            case Circle c -> Math.PI * c.radius() * c.radius();
            case Square s -> s.side() * s.side();
            // No default needed if permits list is exhaustive
        };
    }

    public static void main(String[] args) {
        Shape shape = new Circle(5.0);
        
        // 3. Optional usage
        java.util.Optional<Shape> optionalShape = java.util.Optional.ofNullable(shape);
        
        optionalShape
            .map(ModernJavaDemo::getArea)
            .ifPresent(area -> System.out.println("Area: " + area));
    }
}
```

---

### Dry-Run Trace / Worked Example

**Execution Target:** `getArea(new Circle(5.0))`

1. **Invocation:** `shape` reference points to a `Circle` heap object where `radius = 5.0`.
2. **Switch Pattern Match:** The JVM evaluates `switch (shape)` against permitted subtypes.
3. **Branch Selection:** Matches `Circle c`. The binding variable `c` is assigned the `Circle` reference (no casting required).
4. **Expression Evaluation:** Computes `Math.PI * 5.0 * 5.0` $\approx 78.539$.
5. **Return:** Returns the double value to the caller frame.

---

### 5 Viva Trap Questions

1. **Can a Java `record` extend another class?**
   - *Answer:* No. Records implicitly extend `java.lang.Record` and multiple inheritance of state is not allowed in Java. However, records *can* implement interfaces.
2. **What are the rules for subclasses of a `sealed` class?**
   - *Answer:* Subclasses must be located in the same module (or same package if unnamed module) and must explicitly declare themselves as `final`, `sealed`, or `non-sealed`.
3. **Is it a good practice to use `Optional` as a method parameter?**
   - *Answer:* No. It introduces unnecessary wrapping overhead and null checking; overloading or null-checking is preferred for parameters.
4. **Can you define a non-canonical constructor in a Record?**
   - *Answer:* Yes, but any compact or custom constructor *must* ultimately delegate to the canonical constructor using `this(...)` as its first statement.
5. **How does pattern matching in `instanceof` avoid ClassCastException safely?**
   - *Answer:* It combines the type check and the cast into a single operation. The binding variable is only brought into scope within the true branch where the type check passes.

---

### Related Topics

- [[Java/01_OOP_Pillars|OOP Pillars (Encapsulation, Inheritance, Polymorphism, Abstraction)]]
- [[Java/04_Collections_Framework|Collections Framework (List, Set, Map, Queue Internals)]]
- [[Java/06_Streams_and_Lambdas|Functional Interfaces, Lambda Expressions & Stream API]]
