---
tags: [java, semester4, networking, sockets]
subject: Java
semester: 4
difficulty: medium
status: draft
---

# Socket Programming in Java (TCP/UDP, ServerSocket & Multi-Client Server)

### Concept Summary
- **Network Socket**: An endpoint for communication between two machines, defined by an IP address and a Port number.
- **TCP (Transmission Control Protocol)**: Connection-oriented, reliable, stream-based. Uses `ServerSocket` for listeners and `Socket` for client endpoints.
- **UDP (User Datagram Protocol)**: Connectionless, unreliable, packet-based. Uses `DatagramSocket` and `DatagramPacket`.
- **Multi-Client Server**: A single `ServerSocket` blocks on `accept()`, spawning a new `Thread` (or submitting to a `ExecutorService`) per connected client to achieve concurrency.
- **Port Binding Gotcha**: Ports below 1010 often require root privileges; trying to bind to an already occupied port throws `BindException`.

---

### Visual Diagram

```mermaid
sequenceDiagram
    participant Client
    participant ServerSocket
    participant ServerThread

    Client->>ServerSocket: connect(port)
    ServerSocket->>ServerThread: accept() returns new Socket
    Note over ServerThread: Spawns new thread for client
    Client->>ServerThread: Send request (InputStream)
    ServerThread->>Client: Send response (OutputStream)
    Client->>ServerThread: close()
    Note over ServerThread: Thread terminates
```

---

### Complexity / Comparison Table

| Feature / Metric | TCP (`Socket` / `ServerSocket`) | UDP (`DatagramSocket` / `DatagramPacket`) |
| :--- | :--- | :--- |
| **Connection Type** | Connection-oriented (3-way handshake) | Connectionless |
| **Reliability** | Guaranteed delivery, ordered packets | Unreliable, packets may drop/reorder |
| **Speed / Overhead** | Slower, higher header overhead | Faster, minimal overhead |
| **Data Format** | Continuous Byte Stream (`InputStream`/`OutputStream`) | Discrete Packets (`DatagramPacket`) |
| **Time Complexity (Setup)** | $O(\text{Handshake Latency})$ | $O(1)$ (No setup) |
| **Space Complexity** | High (Maintains state buffers per connection) | Low (Stateless per packet) |

---

### Code Example

```java
import java.io.*;
import java.net.*;
import java.util.concurrent.*;

public class MultiClientServer {
    private static final int PORT = 8080;
    
    public static void main(String[] args) {
        // Using a thread pool to manage multiple clients efficiently
        ExecutorService pool = Executors.newFixedThreadPool(10);
        
        try (ServerSocket serverSocket = new ServerSocket(PORT)) {
            System.out.println("Server started on port " + PORT);
            
            while (true) {
                // Blocks until a client connects
                Socket clientSocket = serverSocket.accept();
                // Hand off client to a worker thread
                pool.execute(new ClientHandler(clientSocket));
            }
        } catch (IOException e) {
            System.err.println("Server exception: " + e.getMessage());
        } finally {
            pool.shutdown();
        }
    }
    
    private static class ClientHandler implements Runnable {
        private final Socket socket;
        
        public ClientHandler(Socket socket) {
            this.socket = socket;
        }
        
        @Override
        public void run() {
            try (
                BufferedReader reader = new BufferedReader(new InputStreamReader(socket.getInputStream()));
                PrintWriter writer = new PrintWriter(socket.getOutputStream(), true)
            ) {
                String line = reader.readLine();
                if (line != null) {
                    System.out.println("Received: " + line);
                    writer.println("Echo: " + line);
                }
            } catch (IOException e) {
                System.err.println("Handling client error: " + e.getMessage());
            } finally {
                try {
                    socket.close();
                } catch (IOException e) {
                    // Log close exception
                }
            }
        }
    }
}
```

---

### Worked Execution Trace

1. **Initialization**: `ServerSocket serverSocket = new ServerSocket(8080);` binds the JVM to local port 8080. OS network stack creates a listening backlog queue.
2. **Blocking State**: Main thread executes `serverSocket.accept()` and blocks. CPU utilization for this thread drops to 0%.
3. **Client Arrival**: A client machine performs a TCP 3-way handshake with the server IP/port. 
4. **Unblocking**: `accept()` unblocks, returning a *new* unique `Socket` object bound to an ephemeral port for communicating exclusively with this client.
5. **Delegation**: The new `Socket` is wrapped in `ClientHandler` and submitted to the `ExecutorService` thread pool.
6. **Concurrent Execution**: A worker thread reads from `InputStream`, flushes a response to `OutputStream`, and closes the socket, returning the thread to the pool while the main thread waits for the next `accept()`.

---

### 5 Viva Trap Questions

1. **What happens if you instantiate a `ServerSocket` on a port that is already in use by another application?**
   - *Answer:* It throws a `java.net.BindException: Address already in use`, terminating the program unless caught.
2. **Why must you close both the `Socket` and wrap streams in a `try-with-resources` block?**
   - *Answer:* Sockets hold OS file descriptors and network buffers. Failing to close them leads to resource leaks and socket exhaustion.
3. **Can a single `ServerSocket` handle multiple clients simultaneously without creating new threads?**
   - *Answer:* No. A standard `ServerSocket` processes `accept()` sequentially. Without multithreading or asynchronous I/O (NIO), subsequent clients must wait until the current client disconnects.
4. **What is the primary difference between `InputStream.read()` and `BufferedReader.readLine()` in network programming?**
   - *Answer:* `read()` processes raw bytes or byte arrays, whereas `readLine()` is text-oriented and blocks until it encounters a line delimiter (`\n` or `\r\n`), making it prone to hanging if the client does not send a newline.
5. **How does UDP differ from TCP regarding packet delivery guarantees?**
   - *Answer:* UDP provides no guarantees of delivery, order, or integrity (apart from an optional checksum), whereas TCP guarantees ordered, error-free delivery via acknowledgments and sequence numbers.

---

### Related Topics
- [[Java/02_Exception_Handling|Exception Handling (Hierarchy, try-catch-finally, Custom Exceptions)]]
- [[Java/03_Multithreading_Concurrency|Multithreading & Concurrency (Lifecycle, Synchronization, Deadlock)]]
- [[Java/04_Collections_Framework|Collections Framework (List, Set, Map, Queue Internals)]]
