---
tags: [java, semester4, concurrency, jmm]
subject: Java
semester: 4
difficulty: hard
status: draft
---

# ReentrantLock, volatile, Atomic Classes & ConcurrentHashMap

### Concept Summary
- **Java Memory Model (JMM) & `volatile`**: Guarantees visibility and prevents instruction reordering via memory barriers (acquire-release semantics), but **not** atomicity for compound operations (e.g., `count++`).
- **`ReentrantLock`**: An explicit mutual exclusion lock providing advanced features over `synchronized`: fairness policies, interruptible lock acquisition (`lockInterruptibly()`), timed tries (`tryLock()`), and multiple associated `Condition` queues.
- **Atomic Classes (`java.util.concurrent.atomic`)**: Lock-free, thread-safe primitives (`AtomicInteger`, `AtomicReference`) leveraging CPU-level Compare-And-Swap (CAS) instructions (`Unsafe` / `VarHandle`).
- **`ConcurrentHashMap`**: Highly concurrent map implementation that replaces coarse-grained locking with fine-grained bucket/node-level locking (using `synchronized` on individual bins) combined with CAS operations, avoiding global table locks.

---

### Visual Diagram

```mermaid
flowchart TD
    JMM["Java Memory Model (JMM)"] --> Vol["volatile (Visibility / Happens-Before)"]
    JMM --> Lock["ReentrantLock (Explicit Mutex / Fairness)"]
    JMM --> Atomic["Atomic Classes (CAS / Lock-Free)"]
    JMM --> CHM["ConcurrentHashMap (Bin-level Locking + CAS)"]

    Vol --> Barrier["Memory Barriers inserted by JVM"]
    Lock --> Cond["Condition Queues (await / signal)"]
    Atomic --> CAS["Compare-And-Swap (Unsafe / VarHandle)"]
    CHM --> Bucket["Treeified/Linked Bins Locked via synchronized"]
```

---

### Complexity / Comparison Table

| Mechanism / Class | Thread Safety Scope | Overhead / Contention | CAS vs Blocking | Best Use Case |
| :--- | :--- | :--- | :--- | :--- |
| `volatile` | Visibility only | Very Low | Non-blocking | Status flags, double-checked locking instances |
| `synchronized` | Mutual exclusion | Medium (biased to heavy) | Blocking (Monitor) | General critical sections with simple flow |
| `ReentrantLock` | Advanced mutual exclusion | Low to Medium | Blocking (AQS Queue) | Fairness required, timed/interruptible locks |
| `AtomicInteger` | Single-variable atomicity | Very Low | Non-blocking (CAS loop) | Counters, sequence generators, metrics |
| `ConcurrentHashMap` | Whole-map concurrency | Extremely Low | Hybrid (CAS + Bin Lock) | High-throughput concurrent key-value stores |

---

### Code Example

```java
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.atomic.AtomicInteger;
import java.util.concurrent.locks.ReentrantLock;

public class ConcurrencyToolkitDemo {
    private volatile boolean running = true;
    private final AtomicInteger requestCount = new AtomicInteger(0);
    private final ReentrantLock lock = new ReentrantLock(true); // Fair lock
    private final ConcurrentHashMap<String, Integer> cache = new ConcurrentHashMap<>();

    public void processTask(String key) {
        // 1. volatile check
        if (!running) return;

        // 2. Atomic increment
        requestCount.incrementAndGet();

        // 3. ConcurrentHashMap computeIfAbsent (atomic at bin level)
        cache.computeIfAbsent(key, k -> {
            lock.lock();
            try {
                // Critical section protected by ReentrantLock
                return 42;
            } finally {
                lock.unlock();
            }
        });
    }

    public void shutdown() {
        running = false; // Visibility guaranteed across threads
    }
}
```

---

### Dry-Run Trace / Worked Example

**Scenario**: Two threads concurrently call `requestCount.incrementAndGet()` where initial value = 5.
1. **Thread A** reads current value `5` from the `AtomicInteger` volatile internal value (`value`).
2. **Thread B** reads current value `5` concurrently via CPU cache or main memory.
3. **Thread A** executes CAS: expects `5`, attempts to set `6`. CAS succeeds because memory value matches expected `5`. Returns `6`.
4. **Thread B** executes CAS: expects `5`, attempts to set `6`. CAS **fails** because memory value is now `6`.
5. **Thread B** loops internally (spin-loop), re-reads current value `6`, attempts CAS: expects `6`, sets `7`. CAS succeeds. Returns `7`.

---

### 5 Viva Trap Questions

1. **Does `volatile` guarantee thread safety for compound statements like `count++`?**
   - No. `volatile` ensures visibility and ordering, but `count++` is read-modify-write (three distinct operations), which is non-atomic and susceptible to race conditions.
2. **What is the primary architectural difference between `synchronized` and `ReentrantLock`?**
   - `synchronized` is a JVM-managed intrinsic monitor lock (automatically acquired and released within scope). `ReentrantLock` is an API-level lock implemented via AQS (AbstractQueuedSynchronizer) requiring explicit `.lock()` and `.unlock()` calls in a `try-finally` block.
3. **What is the ABA problem in CAS operations, and how does Java mitigate it?**
   - A variable is read as A, changed to B, and then changed back to A. A CAS check sees A and succeeds, missing the intermediate change. Mitigated using `AtomicStampedReference` or `AtomicMarkableReference` which pair a version stamp or boolean mark with the reference.
4. **How does `ConcurrentHashMap` achieve high concurrency without locking the entire map?**
   - It uses a combination of CAS operations for inserting new nodes into empty buckets and fine-grained `synchronized` blocks exclusively on the specific table bin (head node) being modified, leaving other buckets completely unlocked.
5. **Why must `ReentrantLock` unlocking always be placed inside a `finally` block?**
   - To guarantee that the lock is released even if an exception is thrown inside the critical section, preventing permanent thread starvation and deadlocks.

---

### Related Topics
- [[Java/12_ExecutorService_and_CompletableFuture|Thread Pools, ExecutorService, Callable/Future & CompletableFuture]]
- [[Java/14_HashMap_Equals_HashCode_Contract|HashMap Internals, Treeification & equals()/hashCode() Contract]]
- [[DAA/10_Amortized_Analysis|Amortized Analysis (Aggregate, Accounting & Potential Methods)]]
