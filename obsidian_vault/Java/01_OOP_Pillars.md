---
tags: [java, oop, semester4, core]
subject: Java
semester: 4
difficulty: easy
status: draft
---

# OOP Pillars (Encapsulation, Inheritance, Polymorphism, Abstraction)

### Concept Summary
- **Encapsulation**: Bundling data (fields) and methods acting on that data into a single unit (class) while restricting direct access via `private` modifiers and exposing controlled access via public getters/setters.
- **Inheritance**: Mechanism where a subclass inherits fields and methods of a superclass using the `extends` keyword, promoting code reuse and establishing an *IS-A* relationship.
- **Polymorphism**: The ability of a variable, function, or object to take multiple forms. Achieved via **Compile-Time** (Method Overloading) and **Run-Time** (Method Overriding via Dynamic Method Dispatch).
- **Abstraction**: Hiding complex implementation details and showing only essential features. Implemented using **Abstract Classes** (`abstract` keyword, can have state) and **Interfaces** (`interface` keyword, 100% abstract traditionally, supports multiple behavior inheritance).

---

### Visual Diagram

```mermaid
classDiagram
    class Animal {
        #String name
        +sound() void
    }
    class Dog {
        +sound() void
    }
    class Cat {
        +sound() void
    }
    Animal <|-- Dog : extends
    Animal <|-- Cat : extends
```

---

### Complexity / Comparison Table

| Feature / Pillar | Abstract Class (`abstract class`) | Interface (`interface`) |
| :--- | :--- | :--- |
| **Method Implementation** | Can have both abstract and concrete methods | Only abstract methods (default/static allowed in Java 8+) |
| **Multiple Inheritance** | Not supported (Java avoids diamond problem) | Supported (A class can implement multiple interfaces) |
| **Instance Variables** | Can have instance variables with any access modifier | Fields are implicitly `public static final` |
| **Constructor** | Can have constructors | Cannot have constructors |
| **Design Intent** | *IS-A* relationship (Shared base code/state) | *CAN-DO* relationship (Behavioral contract) |

---

### Code Example

```java
// Abstraction & Encapsulation
abstract class Vehicle {
    private String model; // Encapsulation

    public Vehicle(String model) {
        this.model = model;
    }

    public String getModel() {
        return model;
    }

    // Abstract method forcing implementation
    public abstract void startEngine();
}

// Inheritance & Polymorphism
class Car extends Vehicle {
    public Car(String model) {
        super(model);
    }

    @Override
    public void startEngine() {
        System.out.println(getModel() + " engine roars to life!");
    }
}

public class Main {
    public static void main(String[] args) {
        // Polymorphic reference
        Vehicle myCar = new Car("Tesla Model 3");
        myCar.startEngine(); // Dynamic Method Dispatch
    }
}
```

---

### Dry-Run Trace / Worked Example

**Execution Flow for `Vehicle myCar = new Car("Tesla Model 3"); myCar.startEngine();`:**
1. **Compilation Phase**: 
   - Compiler checks if `Vehicle` class has a `startEngine()` method. It does (abstract).
   - Compiler checks if `Car` class correctly implements `startEngine()`. Yes, it does.
2. **Runtime (Heap & Stack)**:
   - Memory is allocated on the Heap for a new `Car` object.
   - The constructor of `Vehicle` is invoked via `super("Tesla Model 3")`, setting the private `model` field to `"Tesla Model 3"`.
   - Reference variable `myCar` of type `Vehicle` is created on the Stack and points to the `Car` object on the Heap.
3. **Method Dispatch**:
   - At runtime, JVM uses **Dynamic Method Dispatch** (Virtual Method Table / vtable). 
   - Even though `myCar` is declared as type `Vehicle`, JVM looks at the actual object type (`Car`) on the heap and executes `Car.startEngine()`.
   - Console output prints: `Tesla Model 3 engine roars to life!`.

---

### 5 Viva Trap Questions

1. **Can an abstract class have a constructor even though we cannot instantiate it directly using `new`?**
   - **Answer**: Yes. The abstract class constructor is invoked via `super()` from the subclass constructor to initialize inherited fields.
2. **Why doesn't Java support multiple inheritance with classes, but allows it with interfaces?**
   - **Answer**: To avoid the **Diamond Problem** (ambiguity when two parent classes implement the same method differently). Interfaces avoid this traditionally because they lacked state/method bodies, though Java 8 default methods require explicit overriding if ambiguity arises.
3. **Is method overloading an example of runtime polymorphism?**
   - **Answer**: No. Method overloading is **compile-time (static) polymorphism** resolved by the compiler based on method signatures. Method overriding is runtime (dynamic) polymorphism.
4. **Can a `private` or `static` method be overridden in Java?**
   - **Answer**: No. `private` methods are not visible to subclasses, and `static` methods belong to the class, not the instance. Declaring a subclass method with the same signature as a static superclass method results in **method hiding**, not overriding.
5. **What is the difference between Encapsulation and Abstraction?**
   - **Answer**: Abstraction is about **hiding implementation details** (focusing on *what* an object does), while Encapsulation is about **data hiding and bundling** (protecting *how* state is modified using access modifiers).

---

### Related Topics
- [[Java/02_Exception_Handling|Exception Handling (Hierarchy, try-catch-finally, Custom Exceptions)]]
- [[Java/03_Multithreading_Concurrency|Multithreading & Concurrency (Lifecycle, Synchronization, Deadlock)]]
- [[Java/04_Collections_Framework|Collections Framework (List, Set, Map, Queue Internals)]]
- [[Java/05_Generics_Type_Erasure|Generics, Wildcards (PECS) & Type Erasure]]
- [[DAA/01_Asymptotic_Notation|Asymptotic Analysis & Notations (Big-O, Omega, Theta)]]
