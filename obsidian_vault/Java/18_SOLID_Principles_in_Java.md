---
tags: [java, semester4, oop, architecture]
subject: Java
semester: 4
difficulty: medium
status: draft
---

# SOLID Principles with Java Refactoring Examples

## Concept Summary
* **S - Single Responsibility Principle (SRP)**: A class should have one, and only one, reason to change. Separate business logic from persistence and logging.
* **O - Open/Closed Principle (OCP)**: Software entities should be open for extension, but closed for modification. Achieve via polymorphism and interfaces.
* **L - Liskov Substitution Principle (LSP)**: Subtypes must be substitutable for their base types without breaking application correctness or violating contracts.
* **I - Interface Segregation Principle (ISP)**: Clients should not be forced to depend upon interfaces that they do not use. Prefer many client-specific interfaces over one general-purpose interface.
* **D - Dependency Inversion Principle (DIP)**: Depend upon abstractions, not concretions. High-level modules should not depend on low-level modules; both should depend on abstractions.

## Visual Diagram
```mermaid
classDiagram
    class Invoice {
        +calculateTotal()
    }
    class InvoiceDao {
        +saveToDatabase(Invoice inv)
    }
    class InvoicePrinter {
        +printInvoice(Invoice inv)
    }
    InvoiceDao --> Invoice : uses
    InvoicePrinter --> Invoice : uses
```

## Complexity / Comparison Table

| SOLID Principle | Primary Design Goal | Java Mechanism Used | Refactoring Anti-Pattern |
| :--- | :--- | :--- | :--- |
| **SRP** | Separation of concerns | Multiple dedicated classes | God Class handling DB, UI, and Logic |
| **OCP** | Add features without modifying old code | Interfaces & Abstract Classes | `switch` or `if-else` chains on Type tags |
| **LSP** | Ensure subclass reliability | Method overriding & Contracts | Overriding methods to throw `UnsupportedOperationException` |
| **ISP** | Prevent fat, bloated interfaces | Role-based small interfaces | Fat interface with unused empty methods |
| **DIP** | Decoupling components | Dependency Injection (`@Inject` or Constructor) | Hardcoding `new ConcreteClass()` inside business logic |

## Code Example

```java
// BAD: Violates OCP and SRP
class BadPaymentProcessor {
    public void processPayment(String type, double amount) {
        if (type.equals("CREDIT")) {
            // Process credit card
        } else if (type.equals("PAYPAL")) {
            // Process PayPal
        }
    }
}

// GOOD: Refactored following OCP and DIP
interface PaymentMethod {
    void process(double amount);
}

class CreditCardPayment implements PaymentMethod {
    @Override
    public void process(double amount) {
        System.out.println("Processing credit card: $" + amount);
    }
}

class PayPalPayment implements PaymentMethod {
    @Override
    public void process(double amount) {
        System.out.println("Processing PayPal: $" + amount);
    }
}

class OrderService {
    private final PaymentMethod paymentMethod; // Depends on abstraction

    public OrderService(PaymentMethod paymentMethod) {
        this.paymentMethod = paymentMethod;
    }

    public void checkout(double amount) {
        paymentMethod.process(amount);
    }
}
```

## Worked Execution Trace
1. **Instantiation**: `PaymentMethod payment = new CreditCardPayment();` allocates memory on the heap for the concrete strategy.
2. **Dependency Injection**: `OrderService service = new OrderService(payment);` injects the abstraction into the high-level module (`OrderService`), satisfying DIP.
3. **Method Invocation**: `service.checkout(150.00);` delegates execution to `CreditCardPayment.process(double)`.
4. **Polymorphic Dispatch**: JVM uses vtable (virtual method table) lookup at runtime to invoke the correct overridden implementation without checking string types (`if/else` eliminated, satisfying OCP).

## 5 Viva Trap Questions

1. **Does SRP mean a class should only contain one method?**
   * *Answer*: No. SRP means a class should have only one reason to change, which implies a single cohesive responsibility. It can have multiple helper methods supporting that single responsibility.
2. **How does Dependency Injection relate to DIP?**
   * *Answer*: Dependency Injection (DI) is a design pattern/technique used to *implement* DIP. DIP is the architectural principle; DI is the mechanism to supply abstractions to dependent classes.
3. **If a subclass overrides a method and throws `UnsupportedOperationException`, does it violate LSP?**
   * *Answer*: Yes. Throwing an unexpected exception breaks the behavioral contract expected by the base class type, violating Liskov Substitution.
4. **Can applying all SOLID principles degrade performance in Java?**
   * *Answer*: It introduces more small classes and interfaces, which marginally increases class-loading footprint and creates objects on the heap, but modern JVM JIT compilers optimize interface dispatches heavily, making the performance impact negligible compared to maintainability gains.
5. **Why is `java.util.Calendar` considered a violation of good design principles?**
   * *Answer*: It violates SRP and ISP because it is a massive, bloated class handling parsing, formatting, math, and time zones simultaneously, forcing clients to deal with unsupported fields.

## Related Topics
- [[Java/01_OOP_Pillars|OOP Pillars (Encapsulation, Inheritance, Polymorphism, Abstraction)]]
- [[Java/05_Generics_Type_Erasure|Generics, Wildcards (PECS) & Type Erasure]]
- [[Java/06_Streams_and_Lambdas|Functional Interfaces, Lambda Expressions & Stream API]]
