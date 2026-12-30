---
tags: [daa, semester4, strings, kmp]
subject: DAA
semester: 4
difficulty: hard
status: draft
---

# String Matching Algorithms (Naive, Rabin-Karp, KMP & LPS Array)

### Concept Summary
* **String Matching Problem**: Given a text $T$ of length $n$ and a pattern $P$ of length $m$ (where $m \le n$), find all occurrences of $P$ inside $T$.
* **Naive Algorithm**: Slides $P$ over $T$ one by one, checking character by character. Worst case degrades to $O((n - m + 1)m)$ due to redundant comparisons.
* **Rabin-Karp Algorithm**: Uses rolling hash functions (such as polynomial rolling hash) to compute the hash of $P$ and every window of $T$ of length $m$ in $O(1)$ after $O(m)$ initialization. Worst-case time is $O(nm)$ due to hash collisions, but average time is $O(n + m)$.
* **KMP (Knuth-Morris-Pratt) Algorithm**: Eliminates backtracking in $T$ entirely. Uses a preprocessing array called **LPS (Longest Prefix which is also Suffix)** to shift the pattern efficiently.
* **LPS Array Construction**: $\text{LPS}[i]$ stores the length of the longest proper prefix of $P[0 \dots i]$ that is also a suffix of $P[0 \dots i]$. Computed in $O(m)$ time.

---

### Visual Diagram

```mermaid
flowchart TD
    A[String Matching Problem T & P] --> B{Choose Algorithm}
    B -->|Simple/Brute| C[Naive: O nm]
    B -->|Hashing/Average Fast| D[Rabin-Karp: Rolling Hash]
    B -->|Deterministic Worst-Case O n+m| E[KMP Algorithm]
    E --> F[Preprocess Pattern: Build LPS Array]
    F --> G[Scan Text Without Backtracking Pointer i]
```

---

### Complexity / Comparison Table

| Algorithm | Best Case Time | Average Case Time | Worst Case Time | Auxiliary Space |
| :--- | :--- | :--- | :--- | :--- |
| **Naive String Match** | $\Omega(n)$ | $O(n + m)$ | $O((n - m + 1)m)$ | $O(1)$ |
| **Rabin-Karp** | $\Omega(n + m)$ | $O(n + m)$ | $O((n - m + 1)m)$ | $O(1)$ |
| **KMP Algorithm** | $\Omega(n + m)$ | $O(n + m)$ | $O(n + m)$ | $O(m)$ (for LPS) |

---

### Code Example

#### KMP Search Pseudocode
```text
Algorithm KMPSearch(T, P):
    n = length(T), m = length(P)
    LPS = ComputeLPSArray(P)
    i = 0 // index for T
    j = 0 // index for P
    while i < n:
        if P[j] == T[i]:
            i++, j++
        if j == m:
            print "Pattern found at index " + (i - j)
            j = LPS[j - 1]
        else if i < n and P[j] != T[i]:
            if j != 0:
                j = LPS[j - 1]
            else:
                i++
```

#### Java Implementation
```java
public class KMPMatcher {
    public static void computeLPS(String pat, int M, int[] lps) {
        int len = 0;
        int i = 1;
        lps[0] = 0;
        while (i < M) {
            if (pat.charAt(i) == pat.charAt(len)) {
                len++;
                lps[i] = len;
                i++;
            } else {
                if (len != 0) {
                    len = lps[len - 1];
                } else {
                    lps[i] = 0;
                    i++;
                }
            }
        }
    }

    public static void KMPSearch(String pat, String txt) {
        int M = pat.length();
        int N = txt.length();
        int[] lps = new int[M];
        computeLPS(pat, M, lps);

        int i = 0, j = 0;
        while (i < N) {
            if (pat.charAt(j) == txt.charAt(i)) {
                i++; j++;
            }
            if (j == M) {
                System.out.println("Found at index " + (i - j));
                j = lps[j - 1];
            } else if (i < N && pat.charAt(pat.length() > j ? j : j) != txt.charAt(i)) {
                if (j != 0) j = lps[j - 1];
                else i++;
            }
        }
    }
}
```

---

### Dry-Run Trace / Worked Example
* **Text ($T$)**: `"ABABDABACDABABCABAB"` ($n = 18$)
* **Pattern ($P$)**: `"ABABCAB"` ($m = 7$)

#### 1. Building the LPS Array for $P =$ `"ABABCAB"`
* Indices: `0 1 2 3 4 5 6`
* Characters: `A B A B C A B`
* `lps[0] = 0` ('A')
* `lps[1] = 0` ('AB' -> prefix 'A', suffix 'B')
* `lps[2] = 1` ('ABA' -> prefix 'A', suffix 'A')
* `lps[3] = 2` ('ABAB' -> prefix 'AB', suffix 'AB')
* `lps[4] = 0` ('ABABC' -> no match)
* `lps[5] = 1` ('ABABCA' -> prefix 'A', suffix 'A')
* `lps[6] = 2` ('ABABCAB' -> prefix 'AB', suffix 'AB')
* **Final LPS Array**: `[0, 0, 1, 2, 0, 1, 2]`

#### 2. Matching Trace
* Scan $T$ with index $i$ and $P$ with index $j$.
* When a mismatch occurs at $T[4] =$ `'D'` and $P[4] =$ `'C'`, instead of resetting $i$ back to 1, we use `j = lps[3] = 2`.
* Pattern shifts intelligently, bypassing unnecessary re-comparisons of characters already validated.

---

### 5 Viva Trap Questions

1. **Why does the Naive string matching algorithm take $O((n-m+1)m)$ time in the worst case?**
   * *Answer:* Because for every valid starting position in text $T$, it can compare up to $m$ characters before finding a mismatch, and it resets the text pointer $i$ back by $j$ steps on every failure.
2. **What causes the worst-case time complexity of Rabin-Karp to become $O(nm)$?**
   * *Answer:* Hash collisions. If the rolling hash function maps many distinct substrings to the exact same hash value (spurious hits), the algorithm falls back to a brute-force character check for those windows.
3. **In the KMP algorithm, what does the value stored at $\text{LPS}[i]$ physically represent?**
   * *Answer:* It represents the length of the longest proper prefix of substring $P[0 \dots i]$ that is also a suffix of that same substring.
4. **Why is the text pointer $i$ never decremented in the KMP algorithm?**
   * *Answer:* KMP leverages the LPS array to shift the pattern forward relative to the text, ensuring that previously matched characters in $T$ are never re-scanned by $i$. This guarantees linear time $O(n + m)$.
5. **How can you modify Rabin-Karp or KMP to find *all* overlapping occurrences of a pattern?**
   * *Answer:* Upon finding a complete match where $j = m$, instead of shifting past the entire pattern length, advance the pattern pointer using $j = \text{LPS}[j - 1]$ (for KMP) or continue the rolling hash check at index $i - m + 2$ (for Rabin-Karp).

---

### Related Topics
* [[DAA/01_Asymptotic_Notation|Asymptotic Analysis & Notations (Big-O, Omega, Theta)]]
* [[DAA/03_Divide_and_Conquer|Divide and Conquer (Merge Sort, Quick Sort & Binary Search)]]
* [[DAA/05_Dynamic_Programming|Dynamic Programming (0/1 Knapsack, LCS & Matrix Chain Multiplication)]]
* [[Java/01_OOP_Pillars|OOP Pillars (Encapsulation, Inheritance, Polymorphism, Abstraction)]]
