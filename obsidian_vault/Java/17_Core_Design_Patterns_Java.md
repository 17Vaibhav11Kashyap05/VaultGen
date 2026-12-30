---
tags: [java, semester4, design-patterns, oop]
subject: Java
semester: 4
difficulty: medium
status: draft
---

# GoF Design Patterns in Java (Singleton, Factory, Factory Method, Builder, Observer, Strategy)

### Concept Summary
- **Design Patterns** are reusable, time-tested architectural solutions to recurring software engineering problems.
- **Creational Patterns** (Singleton, Factory, Builder) deal with object creation mechanisms, decoupling instantiation logic from system implementation.
- **Behavioral Patterns** (Observer, Strategy) manage communication patterns and algorithmic flexibility between objects.
- **Singleton**: Ensures a class has only one instance and provides a global access point to it (Thread-safety requires careful synchronization or Bill Pugh idiom).
- **Factory Method**: Delegates object instantiation to subclasses using an interface, hiding concrete class creation.
- **Builder**: Step-by-step construction of complex immutable objects without massive overloaded constructors ( telescoping constructor anti-pattern).
- **Observer**: Defines a one-to-many dependency where state changes in a "Subject" automatically notify dependent "Observers".
- **Strategy**: Encapsulates interchangeable families of algorithms behind a common interface, allowing dynamic runtime selection.

---

### Visual Diagram

```mermaid
classDiagram
    class Subject {
        -List~Observer~ observers
        +register(Observer o)
        +notifyObservers()
    }
    class Observer {
        <<interface>>
        +update(String data)
    }
    class ConcreteObserver {
        +update(String data)
    }
    Subject --> Observer : notifies
    Observer <|.. ConcreteObserver : implements
```

---

### Complexity / Comparison Table

| Pattern Type | Pattern Name | Primary Intent | Key Java Implementation / Mechanism | Thread-Safety Considerations |
| :--- | :--- | :--- | :--- | :--- |
| **Creational** | **Singleton** | Single instance globally | Private constructor + `static getInstance()` | Critical (`volatile`, Double-Check, or Bill Pugh) |
| **Creational** | **Factory Method** | Subclass decides object type | Interface + Abstract/Concrete Creators | Thread-safe if created objects are stateless |
| **Creational** | **Builder** | Construct complex objects step-by-step | Static inner builder class + `final` fields | Thread-safe if constructed objects are immutable |
| **Behavioral** | **Observer** | Publish-subscribe state changes | `java.util.Observer` (deprecated) or Custom Lists | Requires synchronized collections or `CopyOnWriteArrayList` |
| **Behavioral** | **Strategy** | Swap algorithms dynamically at runtime | Strategy Interface + Context class holding reference | Inherently thread-safe if strategy implementations are stateless |

---

### Code Example

```java
import java.util.ArrayList;
import java.util.List;

// 1. STRATEGY PATTERN: Payment Strategy Interface
interface PaymentStrategy {
    void pay(int amount);
}

class CreditCardStrategy implements PaymentStrategy {
    private String cardNumber;
    public CreditCardStrategy(String cardNumber) { this.cardNumber = cardNumber; }
    @Override public void pay(int amount) { System.out.println("Paid $" + amount + " via Credit Card."); }
}

// 2. BUILDER PATTERN: Immutable Shopping Cart
class CartItem {
    private final String itemName;
    private final int price;

    private CartItem(Builder builder) {
        this.itemName = builder.itemName;
        this.price = builder.price;
    }

    public static class Builder {
        private String itemName;
        private int price;

        public Builder itemName(String itemName) { this.itemName = itemName; return this; }
        public Builder price(int price) { this.price = price; return this; }
        public CartItem build() { return new CartItem(this); }
    }
    public int getPrice() { return price; }
}

// 3. OBSERVER PATTERN: Order Status Notifier
interface OrderObserver {
    void update(String status);
}

class EmailNotifier implements OrderObserver {
    @Override public void update(String status) { System.out.println("Email sent: Order is " + status); }
}

class Order {
    private List<OrderObserver> observers = new ArrayList<>();
    private String status;

    public void attach(OrderObserver observer) { observers.add(observer); }
    
    public void setStatus(String status) {
        this.status = status;
        for (OrderObserver o : observers) { o.update(status); }
    }
}
```

---

### Dry-Run Trace / Worked Example

**Scenario Execution Flow**:
1. **Builder Pattern Execution**: 
   - `CartItem item = new CartItem.Builder().itemName("Laptop").price(1200).build();`
   - Memory allocation: `Builder` object created on heap; fields `itemName` and `price` populated.
   - `build()` instantiates `CartItem` with `final` fields, returning immutable reference.
2. **Observer Pattern Execution**:
   - `Order order = new Order();` -> List initialized.
   - `order.attach(new EmailNotifier());` -> `EmailNotifier` added to `observers` list.
   - `order.setStatus("SHIPPED");` -> Loop iterates through observers, invoking `update("SHIPPED")`, printing `"Email sent: Order is SHIPPED"`.

---

### 5 Viva Trap Questions

1. **Why is the traditional "Double-Checked Locking" Singleton implementation prone to failure without the `volatile` keyword?**
   - **Answer**: Out-of-order instruction reordering by the compiler/CPU. Without `volatile`, a thread might see a partially-constructed object reference before the memory write of the constructor execution finishes.
2. **What is the primary architectural difference between the Factory Method and Abstract Factory patterns?**
   - **Answer**: Factory Method uses inheritance and delegates object creation to subclasses via a single method. Abstract Factory uses object composition to create families of related or dependent objects without specifying their concrete classes.
3. **How does the Builder pattern solve the "Telescoping Constructor" anti-pattern?**
   - **Answer**: Instead of creating massive overloaded constructors with 5+ parameters (where mixing up parameter types causes silent bugs), a static inner builder uses fluent method chaining with explicit naming.
4. **In a multi-threaded Java environment, what exception can occur if an Observer pattern modifies its listener list while iterating over it?**
   - **Answer**: A `ConcurrentModificationException` thrown by the underlying `Iterator`. It is mitigated by using thread-safe collections like `CopyOnWriteArrayList`.
5. **Can a Strategy pattern implementation maintain state across algorithm executions?**
   - **Answer**: Yes, but it is discouraged. Strategies are ideally stateless; storing mutable state inside a strategy instance makes it non-thread-safe if the strategy object is shared across multiple concurrent context instances.

---

### Related Topics
- [[Java/10_Inner_Classes_and_Nested_Types|Inner Classes, Static Nested, Local & Anonymous Classes]]
- [[Java/12_ExecutorService_and_CompletableFuture|Thread Pools, ExecutorService, Callable/Future & CompletableFuture]]
- [[Java/13_Locks_Atomic_and_ConcurrentCollections|ReentrantLock, volatile, Atomic Classes & ConcurrentHashMap]]
