---
tags: [java, semester4, io, serialization]
subject: Java
semester: 4
difficulty: medium
status: draft
---

# Java I/O (Byte vs Character Streams), Serialization & NIO.2

## Concept Summary
- **Byte Streams (`InputStream`/`OutputStream`)**: Handle raw 8-bit binary data (images, audio, raw files). Base classes are abstract.
- **Character Streams (`Reader`/`Writer`)**: Handle 16-bit Unicode characters. Automatically manage character-encoding conversions (e.g., UTF-8, UTF-16).
- **Decorators / Buffered Streams**: Wrap base streams (`BufferedInputStream`, `BufferedReader`) to reduce expensive disk/network system calls via internal memory buffers.
- **Object Serialization**: Mechanism to convert object graphs into a byte stream (`Serializable` marker interface). `transient` fields are excluded. `serialVersionUID` ensures version compatibility.
- **NIO.2 (`java.nio.file`)**: Modern non-blocking I/O API replacing legacy `java.io.File`. Introduces `Path`, `Paths`, `Files`, and asynchronous channels for high-performance file operations.

## Visual Diagram

```mermaid
flowchart TD
    A[Data Source / Sink] --> B{Stream Type}
    B -->|Binary Data| C[Byte Streams]
    B -->|Text Data| D[Character Streams]
    
    C --> E[InputStream / OutputStream]
    E --> F[FileInputStream / FileOutputStream]
    E --> G[BufferedInputStream / BufferedOutputStream]
    
    D --> H[Reader / Writer]
    H --> I[FileReader / FileWriter]
    H --> J[BufferedReader / BufferedWriter]
    
    C --> K[Object Streams: ObjectInputStream / ObjectOutputStream]
    
    style A fill:#f9f,stroke:#333,stroke-width:2px
    style C fill:#bbf,stroke:#333,stroke-width:2px
    style D fill:#bfb,stroke:#333,stroke-width:2px
```

## Complexity / Comparison Table

| Feature / Class | Byte Streams (`InputStream`/`OutputStream`) | Character Streams (`Reader`/`Writer`) | NIO.2 (`java.nio.file.Files`) |
| :--- | :--- | :--- | :--- |
| **Unit of Transfer** | 8-bit bytes | 16-bit Unicode characters | Blocks, Channels, or Paths |
| **Primary Use Case** | Binary data, images, media | Text files, source code, strings | Modern disk I/O, metadata, globbing |
| **Encoding Handling** | None (raw bytes) | Automatic conversion via Charset | Configurable (defaults to UTF-8) |
| **Time Complexity** | $O(N)$ where $N$ is byte count | $O(M)$ where $M$ is char count | Optimized OS-level system calls |
| **Space Complexity** | $O(1)$ stream buffer | $O(1)$ stream buffer | $O(1)$ to $O(K)$ for memory-mapped files |

## Code Example

```java
import java.io.*;
import java.nio.file.*;

public class IOExample {
    // 1. Serialization Object Definition
    public static class User implements Serializable {
        private static final long serialVersionUID = 1L;
        private String username;
        private transient String password; // Will not be serialized

        public User(String u, String p) { this.username = u; this.password = p; }
        public String toString() { return "User{" + username + ", pwd=" + password + "}"; }
    }

    public static void main(String[] args) {
        Path source = Paths.get("test.txt");
        
        try {
            // 2. NIO.2 Writing and Reading Text with UTF-8
            Files.writeString(source, "Hello, NIO.2 Modern Java!");
            String content = Files.readString(source);
            System.out.println("NIO Read: " + content);

            // 3. Object Serialization
            File serializedFile = new File("user.ser");
            try (ObjectOutputStream oos = new ObjectOutputStream(new FileOutputStream(serializedFile))) {
                oos.writeObject(new User("alice", "secret123"));
            }

            // 4. Object Deserialization
            try (ObjectInputStream ois = new ObjectInputStream(new FileInputStream(serializedFile))) {
                User restored = (User) ois.readObject();
                // password will print as null because it is transient
                System.out.println("Restored: " + restored); 
            }

        } catch (IOException | ClassNotFoundException e) {
            e.printStackTrace();
        }
    }
}
```

## Dry-Run Trace / Worked Example

**Execution Trace for Object Serialization of `User("alice", "secret123")`:**
1. **JVM Heap State**: `User` object allocated with fields `username = "alice"` (String reference) and `password = "secret123"` (String reference).
2. **`ObjectOutputStream.writeObject()` invoked**: JVM checks if `User` implements `Serializable`. If not, throws `NotSerializableException`.
3. **Stream Header Written**: Magic number (`0xaced`) and stream version (`0x0005`) written to file.
4. **Field Inspection**: 
   - `username` is serialized (written as modified UTF string).
   - `password` is marked `transient`; JVM completely bypasses it, writing default value (`null` reference marker) instead.
5. **Deserialization (`ObjectInputStream`)**: Reads stream header, instantiates `User` via reflection (bypassing constructors), and populates `username = "alice"`. `password` remains uninitialized (`null`).

## 5 Viva Trap Questions

1. **What happens if a serializable class contains a non-serializable instance variable, and you attempt to serialize it?**
   - **Answer**: At runtime, serialization will throw a `NotSerializableException` the moment it encounters the un-serializable field unless that field is explicitly marked as `transient` or the class handles it via custom `writeObject`/`readObject` methods.

2. **Why should you always define a explicit `serialVersionUID` in a `Serializable` class?**
   - **Answer**: If omitted, the JVM automatically computes one using class details (methods, fields). Any minor class modification (e.g., adding a private helper method) can change this hash, causing `InvalidClassException` during deserialization of older stored objects.

3. **What is the fundamental difference between `java.io.File` and `java.nio.file.Path`?**
   - **Answer**: `java.io.File` represents a pathname as a heavy, stateful string wrapper with poor exception handling (many methods return `false` instead of throwing exceptions). `java.nio.file.Path` is a lightweight, immutable interface representing a hierarchical path, offering rich metadata, symbolic link support, and clear checked exceptions via `Files`.

4. **Can a `BufferedReader` wrap a `FileInputStream` directly?**
   - **Answer**: No, because `BufferedReader` expects a `Reader` (Character Stream) argument, whereas `FileInputStream` is an `InputStream` (Byte Stream). You must bridge them using an intermediate `InputStreamReader`.

5. **Does the `transient` keyword prevent a field from being modified via reflection after deserialization?**
   - **Answer**: No. `transient` only instructs the default serialization mechanism to ignore the field during stream writing/reading. The field remains mutable and can be accessed or modified via standard Java reflection anytime post-deserialization.

## Related Topics
- [[Java/09_Strings_StringBuilder_StringBuffer|String Immutability, String Pool, StringBuilder & StringBuffer]]
- [[Java/12_ExecutorService_and_CompletableFuture|Thread Pools, ExecutorService, Callable/Future & CompletableFuture]]
- [[Java/14_HashMap_Equals_HashCode_Contract|HashMap Internals, Treeification & equals()/hashCode() Contract]]
