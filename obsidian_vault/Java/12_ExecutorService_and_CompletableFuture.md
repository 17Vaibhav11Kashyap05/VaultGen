---
tags: [java, semester4, concurrency, multithreading]
subject: Java
semester: 4
difficulty: hard
status: draft
---

# Thread Pools, ExecutorService, Callable/Future & CompletableFuture

### Concept Summary
- **The Problem with `new Thread()`**: Thread creation is heavy (OS-level resource allocation, ~1MB stack space per thread). Creating threads on the fly leads to memory exhaustion and context-switching overhead.
- **`ExecutorService`**: Decouples task submission from thread execution. Manages a pool of reusable worker threads.
- **`ThreadPoolExecutor` Core Parameters**: 
  - `corePoolSize`: Threads kept alive even if idle.
  - `maximumPoolSize`: Upper bound of threads allowed.
  - `keepAliveTime`: Time excess idle threads wait before termination.
  - `BlockingQueue<Runnable> workQueue`: Holds tasks awaiting execution.
- **`Callable<V>` vs `Runnable`**: `Runnable` `run()` returns `void` and cannot throw checked exceptions. `Callable<V>` `call()` returns a generic type `V` and can throw checked exceptions.
- **`Future<V>`**: Represents the result of an asynchronous computation. Blocking `get()` retrieves the result once ready.
- **`CompletableFuture<T>`**: Extends `Future` with functional programming (fluent API, non-blocking callbacks like `thenApply`, `thenCompose`, and pipeline composition).

---

### Visual Diagram

```mermaid
flowchart TD
    A[Client Submits Task] --> B{ExecutorService}
    B -->|Queue Has Space| C[BlockingQueue]
    B -->|Queue Full & Threads < Max| D[Create New Worker Thread]
    B -->|Queue Full & Threads == Max| E[RejectedExecutionHandler]
    C --> F[Worker Threads Poll Queue]
    D --> F
    F --> G[Execute Task Callable / Runnable]
    G --> H[Store Result in Future / CompletableFuture]
```

---

### Complexity / Comparison Table

| Mechanism / Class | Returns Result? | Throws Checked Exception? | Supports Functional Pipelines? | Blocking Retrieval? |
| :--- | :--- | :--- | :--- | :--- |
| **`Runnable`** | No (`void`) | No | No | N/A |
| **`Callable<V>`** | Yes (`V`) | Yes | No | Yes (via `Future.get()`) |
| **`Future<V>`** | Yes (wrapper) | N/A | No | Yes (`get()` blocks thread) |
| **`CompletableFuture<T>`**| Yes (async) | Managed via wrappers | Yes (`thenApply`, etc.) | Optional (`join()` / `get()`) |

---

### Code Example

```java
import java.util.concurrent.*;

public class ConcurrencyDemo {
    public static void main(String[] args) {
        // Create an ExecutorService with a fixed pool of 2 threads
        ExecutorService executor = Executors.newFixedThreadPool(2);

        // Submit a Callable task returning a String
        Callable<String> task = () -> {
            TimeUnit.MILLISECONDS.sleep(500);
            return "Task executed by: " + Thread.currentThread().getName();
        };

        Future<String> future = executor.submit(task);

        try {
            // Blocking call to retrieve the result
            String result = future.get(1, TimeUnit.SECONDS);
            System.out.println(result);
        } catch (TimeoutException e) {
            System.err.println("Task timed out!");
            future.cancel(true);
        } catch (Exception e) {
            e.printStackTrace();
        }

        // Modern CompletableFuture pipeline
        CompletableFuture.supplyAsync(() -> "Hello")
            .thenApply(s -> s + " World")
            .thenAccept(System.out::println)
            .join(); // Block main thread to let async task complete

        // Always shutdown the ExecutorService to prevent JVM hanging
        executor.shutdown();
    }
}
```

---

### Dry-Run Trace / Worked Example

**Execution Trace for `CompletableFuture.supplyAsync(...).thenApply(...)`**:
1. `supplyAsync()` places the lambda task onto the common ForkJoinPool.
2. A worker thread picks up the supplier, computes `"Hello"`, and completes stage 1.
3. Stage 2 (`thenApply`) evaluates immediately once stage 1 completes, appending `" World"` to produce `"Hello World"`.
4. Stage 3 (`thenAccept`) consumes the string and prints it to `stdout`.
5. The calling thread executing `.join()` resumes execution once the terminal stage finishes.

---

### 5 Viva Trap Questions

1. **What happens to submitted tasks if a thread in a `FixedThreadPool` dies due to an unchecked exception?**
   - The thread dies, but the `ThreadPoolExecutor` transparently replaces it by spinning up a brand new thread to maintain the configured pool size.
2. **Why is `Executors.newCachedThreadPool()` considered dangerous in production environments?**
   - It has an unbounded maximum pool size (`Integer.MAX_VALUE`) and a synchronous queue. Heavy bursts of traffic will spawn unlimited threads, causing `OutOfMemoryError: unable to create new native thread`.
3. **What is the difference between `Future.get()` and `CompletableFuture.join()`?**
   - Both block waiting for completion, but `Future.get()` forces checked exception handling (`InterruptedException`, `ExecutionException`), whereas `CompletableFuture.join()` wraps exceptions in unchecked `CompletionException`.
4. **Can a `ThreadPoolExecutor` queue tasks if `corePoolSize` is reached but `maximumPoolSize` has not been reached?**
   - Depending on the queue type, standard bounded queues (like `ArrayBlockingQueue`) will enqueue tasks *before* spawning threads up to `maximumPoolSize`. Unbounded queues (`LinkedBlockingQueue`) will never spawn threads beyond `corePoolSize`.
5. **How does `thenApply` differ from `thenCompose` in `CompletableFuture`?**
   - `thenApply` takes a function returning a raw value and wraps the result in a new `CompletableFuture` (like `map` in streams). `thenCompose` takes a function returning a `CompletableFuture` and flattens nested futures (like `flatMap`).

---

### Related Topics

- [[Java/10_Inner_Classes_and_Nested_Types|Inner Classes, Static Nested, Local & Anonymous Classes]]
- [[Java/13_Locks_Atomic_and_ConcurrentCollections|ReentrantLock, volatile, Atomic Classes & ConcurrentHashMap]]
- [[DAA/11_Heap_Sort_and_Priority_Queues|Binary Heaps, Heapify, Heap Sort & Priority Queues]]
