---
tags: [java, semester4, gui, swing]
subject: Java
semester: 4
difficulty: easy
status: draft
---

# Event-Driven GUI Programming (AWT/Swing, Event Delegation Model & Listeners)

### Concept Summary
- **GUI Frameworks**: **AWT** (Abstract Window Toolkit) is heavy and peer-based (uses OS native components). **Swing** is lightweight, built on top of AWT, and is 100% Java-written (pluggable look and feel, component names start with `J` like `JButton`, `JFrame`).
- **Event Delegation Model**: The architecture used to handle events. It involves three primary actors:
  1. **Source**: The object that generates an event (e.g., a button, text field).
  2. **Event Object**: Encapsulates information about the state change (e.g., `ActionEvent`).
  3. **Listener**: An interface implemented by a class to handle the specific event. It must be registered with the source.
- **Listeners vs. Adapters**: Listeners require all abstract methods of an interface to be implemented. **Adapter classes** provide empty default implementations for listener interfaces, saving boilerplate code for mouse, key, or window events.
- **Event Dispatch Thread (EDT)**: All Swing GUI updates and event-handling code **must** execute on a single, dedicated thread called the EDT to maintain thread safety.

---

### Visual Diagram

```mermaid
flowchart TD
    User([User Action]) -->|Clicks| Source[JButton Source]
    Source -->|Creates & Dispatches| Event[ActionEvent Object]
    Event -->|Passed to registered| Listener[ActionListener Implementation]
    Listener -->|Executes Code| Handler[actionPerformed Method]
```

---

### Complexity / Comparison Table

| Feature / Class | AWT (`java.awt`) | Swing (`javax.swing`) |
| :--- | :--- | :--- |
| **Component Nature** | Heavyweight (relies on native peer GUI components) | Lightweight (drawn directly using Java 2D) |
| **Look and Feel** | Native to the host operating system | Pluggable / Customizable across platforms |
| **Naming Convention** | `Button`, `TextField`, `Panel` | `JButton`, `JTextField`, `JPanel` |
| **Performance Overhead** | Lower rendering footprint, high OS dependency | Slightly higher memory footprint, platform independent |
| **Thread Safety** | Not strictly enforced | Strict Single-Threaded Rule via Event Dispatch Thread |

---

### Code Example

```java
import javax.swing.*;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;

public class SimpleGUIExample {
    public static void main(String[] args) {
        // Always create GUI on the Event Dispatch Thread (EDT)
        SwingUtilities.invokeLater(() -> {
            JFrame frame = new JFrame("Exam Demo Frame");
            frame.setSize(300, 200);
            frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
            
            JButton button = new JButton("Click Me");
            
            // Registering an ActionListener using a Lambda expression
            button.addActionListener(new ActionListener() {
                @Override
                public void actionPerformed(ActionEvent e) {
                    System.out.println("Button was clicked!");
                }
            });
            
            frame.getContentPane().add(button);
            frame.setVisible(true);
        });
    }
}
```

---

### Worked Execution Trace

1. **Initialization (`main` thread)**: JVM executes `main()`. `SwingUtilities.invokeLater()` places the GUI creation task onto the **Event Dispatch Thread (EDT)** queue.
2. **EDT Pickup**: The EDT picks up the task, instantiates the `JFrame`, sets its bounds, and creates the `JButton` instance in the heap memory.
3. **Listener Registration**: `button.addActionListener(...)` registers the anonymous inner class instance into an internal listener list maintained inside the `JButton` source object.
4. **User Action**: The user physically clicks the button using a mouse. 
5. **Event Generation**: The OS / windowing toolkit catches the click and instructs the button source to instantiate an `ActionEvent` object containing timestamp and command details.
6. **Invocation**: The button iterates through its registered listeners, calling `actionPerformed(ActionEvent e)` on each. The console prints `"Button was clicked!"`.

---

### 5 Viva Trap Questions

1. **What happens if you update GUI components directly from a background thread instead of the EDT?**
   - It causes unpredictable multi-threading bugs, visual corruption, or deadlocks because Swing components are **not thread-safe**.
2. **Why do we prefix Swing component classes with the letter 'J'?**
   - To distinguish them easily from older legacy AWT components (e.g., `Button` vs `JButton`).
3. **What is the core difference between an interface listener and an adapter class?**
   - Listener interfaces force you to override *all* methods declared inside them. Adapter classes provide empty default method bodies, letting you override *only* the specific methods you need.
4. **Can a single listener object handle events from multiple different component sources?**
   - Yes. You can inspect the source using `e.getSource()` inside the callback method to figure out which component triggered the event.
5. **What is the purpose of `frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE)`?**
   - By default, closing a JFrame just hides it (`HIDE_ON_CLOSE`). This method ensures that closing the window terminates the application process completely (`System.exit(0)`).

---

### Related Topics
- [[Java/01_OOP_Pillars|OOP Pillars (Encapsulation, Inheritance, Polymorphism, Abstraction)]]
- [[Java/03_Multithreading_Concurrency|Multithreading & Concurrency (Lifecycle, Synchronization, Deadlock)]]
- [[Java/06_Streams_and_Lambdas|Functional Interfaces, Lambda Expressions & Stream API]]
