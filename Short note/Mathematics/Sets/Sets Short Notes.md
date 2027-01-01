# Sets — Short Notes

> **Subject:** Mathematics (Class 11 / JEE — Arjuna JEE 2.0 2027, Tarun Khandelwal / TK Sir)  
> **Primary Source PDFs:** `Mathematics/Sets/Sets 01 Class Notes.pdf` through `Sets 06  Class Notes.pdf` (6 lectures, 230 pages)  
> **Cross-Chapter Source:** `Mathematics/Quadratic Equations/Quadratic Equations 01 Class Notes.pdf` (`Page 6`, JEE Main Sep 2020 union-counting PYQ!)

---

## 1. Foundations, Subsets & Power Set

**Sources:** `Sets 01 Class Notes.pdf`, `Sets 02 Class Notes.pdf` (`p1–p10`)

- **Set:** Well-defined collection of distinct objects (order and repetition do not matter!).
- **Representation:** Roster/Tabular vs Set-Builder.
- **Standard Sets:** $\mathbb{N}, \mathbb{W}, \mathbb{Z}, \mathbb{Q}, \mathbb{R}, \mathbb{C}$.
- **Cardinality $n(A)$:** Number of distinct elements. Empty set $\emptyset = \{\}$ has $n(\emptyset) = 0$. *(Trap: $\{\emptyset\}$ and $\{0\}$ are **singleton sets**, $n = 1$, NOT empty!)*
- **Subsets:** If $n(A) = m$, total subsets $= 2^m$; **proper subsets** $= 2^m - 1$ (excludes $A$ itself).
- **Power Set $P(A)$:** Set of ALL subsets of $A$, so $n(P(A)) = 2^{n(A)}$, and $n(P(P(\emptyset))) = 2^{2^0} = 2^1 = 2$!
- **Element vs Subset Trap:** $x \in A$ vs $\{x\} \subseteq A$. If $A = \{1, \{2\}\}$, then $\{2\} \in A$ AND $\{\{2\}\} \subseteq A$, whereas $2 \notin A$!

### **SHORT TRICK — Difference of Powers of 2 (`Sets 02 p7`)**
- *Question pattern:* Two finite sets have $m, n$ elements and $2^m - 2^n = K$ (e.g., $992$).
- *Trick:* Factor out $2^n$: $2^n(2^{m-n} - 1) = 2^5 \times 31 = 2^5(2^5 - 1) \implies n = 5, m - n = 5 \implies m = 10$! Express $K$ uniquely as `(power of 2) × (odd number)` — instant solution!

---

## 2. Operations, De Morgan's Laws & Set Algebra

**Sources:** `Sets 02 Class Notes.pdf` (`p15–p30`), `Sets 03 Class Notes.pdf`, `Sets 04 Class Notes.pdf` (`p5`)

| Operation | Notation | Meaning |
|---|---|---|
| Union | $A \cup B$ | $x \in A$ OR $x \in B$ |
| Intersection | $A \cap B$ | $x \in A$ AND $x \in B$ |
| Difference | $A - B$ (or $A \setminus B$) | $x \in A$ AND $x \notin B$ ($= A \cap B'$) |
| Symmetric Difference | $A \Delta B$ (or $A \oplus B$) | $(A - B) \cup (B - A) = (A \cup B) - (A \cap B)$ |
| Complement | $A'$ (or $A^c$) | $U - A$ |

- **Distributive Laws:** $A \cup (B \cap C) = (A \cup B) \cap (A \cup C)$; $A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$.
- **De Morgan's Laws:** $(A \cup B)' = A' \cap B'$; $(A \cap B)' = A' \cup B'$.
- **Interval Set Trap (`Sets 02 p29–p30`, `Sets 03 p6`):** Careful with **open vs closed endpoints** when taking $A - B$! If $x \in A$ is closed $[a, b]$ and $x \in B$ is closed $[c, b]$, removing $B$ makes endpoint $c$ **open** $[a, c)$!

---

## 3. Cardinal Number Formulas (Inclusion–Exclusion) & Max/Min Bounds

**Sources:** `Sets 04 Class Notes.pdf` (`p5–p36`), `Sets 05 Class Notes.pdf` (`p4–p20`)

### Exact Formulas (2 & 3 Sets)
- **2 sets:** $n(A \cup B) = n(A) + n(B) - n(A \cap B)$.
- **3 sets:**
  $$n(A \cup B \cup C) = n(A)+n(B)+n(C) - \sum n(A\cap B) + n(A\cap B\cap C)$$
- **Exactly 1 set (3 sets):** $\sum n(A) - 2\sum n(A\cap B) + 3n(A\cap B\cap C)$.
- **Exactly 2 sets (3 sets):** $\sum n(A\cap B) - 3n(A\cap B\cap C)$.
- **At least 2 sets:** $\sum n(A\cap B) - 2n(A\cap B\cap C)$.

### **SHORT TRICK — Venn-Diagram Max/Min Bounds (`Sets 05 p11–p13`)**
- For $A, B \subseteq U$:
  $$\max\!\big(0,\ n(A)+n(B)-n(U)\big) \le n(A\cap B) \le \min\!\big(n(A),\, n(B)\big)$$
  $$\max\!\big(n(A),\, n(B)\big) \le n(A\cup B) \le \min\!\big(n(U),\, n(A)+n(B)\big)$$
- **Double-Counting Union Trick (Cross-chapter `Quadratic Equations 01 p6`, JEE Main Sep 2020):** If $\bigcup_{i=1}^{50} X_i = \bigcup_{i=1}^{n} Y_i = T$, each $|X_i|=10$, $|Y_i|=5$, and each element of $T$ belongs to exactly $20$ of $X_i$'s and $6$ of $Y_i$'s:
  $$|T| = \frac{50 \times 10}{20} = \frac{n \times 5}{6} \implies 25 = \frac{5n}{6} \implies \mathbf{n = 30}!$$
  *(Why it works: sum of set sizes counts every element of $T$ exactly $k$ times!)*

---

## 4. Cartesian Product of Sets

**Sources:** `Sets 05 Class Notes.pdf`, `Sets 06  Class Notes.pdf`

- $A \times B = \{(a, b) : a \in A, b \in B\}$ (ordered pairs: $(a, b) \ne (b, a)$ if $a \ne b$!).
- $n(A \times B) = n(A)\cdot n(B)$. If $A$ or $B$ is $\emptyset$, then $A \times B = \emptyset$.
- **Distributive:** $A \times (B \cup C) = (A\times B)\cup(A\times C)$; $A \times (B \cap C) = (A\times B)\cap(A\times C)$.
- **Common Elements Trick:** If $n(A \cap B) = k$, then $n\big((A \times B) \cap (B \times A)\big) = \mathbf{k^2}$! *(Since $(x,y) \in (A\times B)\cap(B\times A) \iff x, y \in A\cap B$!)*
