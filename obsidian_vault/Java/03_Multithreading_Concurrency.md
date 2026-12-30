---
tags: [java, multithreading, concurrency, semester4]
subject: Java
semester: 4
difficulty: hard
status: draft
---

# Multithreading & Concurrency (Lifecycle, Synchronization, Deadlock)

## Concept Summary
- **Process vs. Thread**: A process has its own isolated memory space; threads within the same process share the heap and system resources, making context-switching lightweight but introducing synchronization hazards.
- **Thread Lifecycle**: Transitions explicitly defined by `Thread.State`: `NEW`, `RUNNABLE`, `BLOCKED`, `WAITING`, `TIMED_WAITING`, and `TERMINATED`.
- **Synchronization**: Prevents race conditions by granting mutually exclusive access (`monitorenter`/`monitorexit` bytecode instructions via `synchronized` keyword or `java.util.concurrent.locks`).
- **Deadlock Conditions (Coffman)**: Mutual Exclusion, Hold and Wait, No Preemption, and Circular Wait. All four must hold simultaneously for a deadlock to occur.
- **Thread Interference & Memory Visibility**: The Java Memory Model (JMM) dictates how threads interact through main memory; the `volatile` keyword ensures visibility across threads by disabling CPU register caching, though it does not provide atomicity.

---

## Visual Diagram

```mermaid
flowchart TD
    New[NEW] -->|start()| Runnable[RUNNABLE]
    Runnable -->|CPU Scheduler / yield| Running[RUNNING]
    Running -->|run() completes| Terminated[TERMINATED]
    Running -->|sleep() / wait(timeout)| TimedWaiting[TIMED_WAITING]
    Running -->|wait() / join()| Waiting[WAITING]
    Running -->|synchronized block contended| Blocked[BLOCKED]
    
    TimedWaiting -->|timeout / notify()| Runnable
    Waiting -->|notify() / notifyAll()| Runnable
    Blocked -->|lock acquired| Runnable
```

---

## Complexity / Comparison Table

| Mechanism / Concept | Mutex / Mutual Exclusion | Complexity (Overhead) | Reentrancy Support | Use Case / Best Practice |
| :--- | :--- | :--- | :--- | :--- |
| **`synchronized` (Method/Block)** | Implicit (Object Monitor) | Low-to-Medium | Yes (Same thread can re-enter) | Simple critical sections where explicit lock management is overkill. |
| **`ReentrantLock`** | Explicit (`lock()` / `unlock()`) | Medium (Supports tryLock, fair queues) | Yes | Advanced locking: timed waits, interruptible locks, fairness policies. |
| **`volatile`** | None (Visibility only) | Extremely Low | N/A | Status flags, double-checked locking variables. |
| **`AtomicInteger` / CAS** | Lock-Free (Compare-And-Swap) | Very Low (Hardware-level instruction) | N/A | High-throughput counters, low-contention variables. |

---

## Code Example

```java
public class ThreadSafetyDemo {
    private static int counter = 0;
    private static final Object lock = new Object();

    public static void increment() {
        // Synchronized block enforcing mutual exclusion on monitor 'lock'
        synchronized (lock) {
            counter++; // Not atomic on its own; requires synchronization
        }
    }

    public static void main(String[] args) throws InterruptedException {
        Thread t1 = new Thread(() -> {
            for (int i = 0; i < 1000; i++) increment();
        });

        Thread t2 = new Thread(() -> {
            for (int i = 0; i < 1000; i++) increment();
        });

        t1.start();
        t2.start();

        t1.join(); // Main thread waits for t1 to finish
        t2.join(); // Main thread waits for t2 to finish

        System.out.println("Final Counter Value: " + counter); // Guaranteed 2000
    }
}
```

---

## Dry-Run Trace / Worked Example

**Scenario**: Two threads (`T1`, `T2`) executing a synchronized block on the same object monitor `obj`.

1. **Initial State**: `obj` monitor is unlocked. `counter = 0`.
2. **Step 1**: `T1` enters `synchronized(obj)` block. JVM executes `monitorenter` bytecode. `T1` successfully acquires the monitor lock. `T1` status changes from `RUNNABLE` to executing.
3. **Step 2**: `T2` attempts to enter the same `synchronized(obj)` block. JVM executes `monitorenter`, finds the monitor held by `T1`. `T2` is suspended and transitioned to the `BLOCKED` state, placed in the entry queue for `obj`.
4. **Step 3**: `T1` finishes execution inside the block. JVM executes `monitorexit`. `T1` releases the monitor.
5. **Step 4**: JVM selects `T2` from the entry queue. `T2` transitions from `BLOCKED` back to `RUNNABLE`, acquires the lock, and enters the critical section.

---

## 5 Viva Trap Questions

1. **Can you call `start()` on a Java `Thread` object more than once?**
   - No. Calling `start()` on a thread that has already been started throws an `IllegalThreadStateException`. A thread can only be executed once in its lifecycle.
2. **What is the difference between `wait()` and `sleep()`?**
   - `sleep()` is a static method on `Thread` that pauses execution for a specified duration **without releasing** any monitor locks. `wait()` is an instance method on `Object` that pauses execution **and releases** the object monitor, requiring invocation from within a synchronized context.
3. **Does the `volatile` keyword guarantee atomicity for compound operations like `count++`?**
   - No. `volatile` only guarantees visibility and ordering (preventing instruction reordering via memory barriers). Operations like `count++` involve read-modify-write, which requires atomic synchronization (`synchronized` or `AtomicInteger`).
4. **Why is calling `Thread.stop()` deprecated in Java?**
   - It is inherently unsafe because it abruptly unlocks all monitors that the thread holds, leaving shared objects in a corrupted or inconsistent state across the application.
5. **What is Thread Starvation, and how does it differ from Deadlock?**
   - Deadlock occurs when two or more threads are permanently blocked waiting for resources held by each other. Starvation occurs when a greedy thread perpetually denies another thread access to CPU or synchronization locks (prevented via fair locking strategies).

---

## Related Topics
- [[Java/01_OOP_Pillars|OOP Pillars (Encapsulation, Inheritance, Polymorphism, Abstraction)]]
- [[Java/02_Exception_Handling|Exception Handling (Hierarchy, try-catch-finally, Custom Exceptions)]]
- [[Java/04_Collections_Framework|Collections Framework (List, Set, Map, Queue Internals)]]
