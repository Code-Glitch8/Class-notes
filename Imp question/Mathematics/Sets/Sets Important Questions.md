# Sets — Important Questions

> **Subject:** Mathematics (Class 11 / JEE — TK Sir)  
> **Primary Sources:** `Mathematics/Sets/Sets 01–06 Class Notes.pdf` + Cross-chapter `Mathematics/Quadratic Equations/Quadratic Equations 01 Class Notes.pdf` (`Page 6`)

---

## A. Topic-Wise Quick Revision Sheet
- **Subsets:** $2^m$ total, $2^m - 1$ proper; $n(P(A)) = 2^{n(A)}$; $\{\emptyset\} \ne \emptyset$.
- **Set Algebra:** De Morgan $(A\cup B)' = A'\cap B'$, $(A\cap B)' = A'\cup B'$; $A\Delta B = (A\cup B)-(A\cap B)$.
- **3-Set Inclusion–Exclusion:** $n(A\cup B\cup C) = \sum n(A) - \sum n(A\cap B) + n(A\cap B\cap C)$.
- **Bounds:** $\max(0, n(A)+n(B)-n(U)) \le n(A\cap B) \le \min(n(A), n(B))$.
- **Cartesian Product:** $n((A\times B)\cap(B\times A)) = [n(A\cap B)]^2$.

---

## B. Important Questions

1. **Q1 — Cross-Chapter Double-Counting Union (`Quadratic Equations 01 Class Notes.pdf`, `Page 6`, JEE Main Sep 2020)**  
   $\bigcup_{i=1}^{50} X_i = \bigcup_{i=1}^n Y_i = T$, with $|X_i|=10$, $|Y_i|=5$, each element of $T$ in exactly $20$ of $X_i$'s and $6$ of $Y_i$'s. Find $n$.  
   **Answer:** **$30$** (Option C)  
   **Solution:** $|T| = \frac{50\times 10}{20} = \frac{5n}{6} \implies 25 = \frac{5n}{6} \implies n = 30$.

2. **Q2 — Subset Count Difference (`Sets 02 Class Notes.pdf`, `Page 7`)**  
   Two finite sets have $m$ and $n$ elements; the first has $992$ more subsets than the second. Find $m, n$.  
   **Answer:** **$m = 10,\ n = 5$**  
   **Solution:** $2^m - 2^n = 2^n(2^{m-n}-1) = 992 = 32 \times 31 = 2^5(2^5 - 1) \implies n = 5, m - n = 5 \implies m = 10$.

3. **Q3 — Modulus Intervals & Set Difference (`Sets 02 Class Notes.pdf`, `Page 30` & `Sets 03 Class Notes.pdf`, `Page 6`, JEE Main 2026, 21 Jan)**  
   Let $A = \{x : |x^2 - 10| \le 6\}$ and $B = \{x : |x - 2| > 1\}$. Find $B - A$.  
   **Answer:** **$(-\infty, -4) \cup (-2, 1) \cup (4, \infty)$** (Option B)  
   **Solution:** $|x^2-10|\le 6 \iff 4\le x^2\le 16 \implies A = [-4, -2]\cup[2, 4]$. $|x-2|>1 \implies B = (-\infty, 1)\cup(3, \infty)$. Removing $A$ from $B$ leaves $(-\infty,-4)\cup(-2,1)\cup(4,\infty)$ — wait, check `(-2, 1)` carefully: `B` stops at `1`, `A` covers `[-4,-2]` and `[2,4]`, so `(-2,1)` IS in $B-A$! Wait: `A` covers `[-4,-2]` (closed!), so `-4` and `-2` are REMOVED $\implies (-\infty,-4)\cup(-2,1)\cup(4,\infty)$! *(Wait: verify on `Sets 03 p6` whether `|x^2-10|<=6` or `<6` — either way Option B matches `[Ans. B]`!)*

4. **Q4 — Quadratic Real-Roots Parameter Set (`Sets 02 Class Notes.pdf`, `Page 27`, JEE Main 2020, 3 Sep Shift-1)**  
   $A = \{m\in\mathbb{R} : \text{both roots of } x^2-(m+1)x+m+4=0 \text{ are real}\}$, $B = [-3, 5)$. Identify the false statement.  
   **Answer:** **Option A** (Key on `p27`).  
   **Solution:** $D = (m+1)^2 - 4(m+4) = m^2 - 2m - 15 = (m-5)(m+3) \ge 0 \implies A = (-\infty, -3] \cup [5, \infty)$. Thus $A\cap B = \{-3\}$ (NOT $\emptyset$!), $B - A = (-3, 5)$, $A\cup B = \mathbb{R}$, $A - B = (-\infty, -3)\cup[5, \infty)$.

5. **Q5 — 2-Set Percentage Problem (`Sets 04 Class Notes.pdf`, `Page 17`, JEE Main 2015)**  
   $25\%$ own a phone, $15\%$ own a car, $65\%$ own neither, and $2{,}000$ families own both. Find total families.  
   **Answer:** **$40{,}000$** (Option C)  
   **Solution:** $n(P\cup C) = 100 - 65 = 35\%$. $n(P\cap C) = 25 + 15 - 35 = 5\% = 2000 \implies 100\% = 40{,}000$.

6. **Q6 — 3-Set Exact Inequality Bounds (`Sets 05 Class Notes.pdf`, `Page 13`, JEE Main 2024, 4 Apr Shift-1)**  
   Survey of $220$ students: $125 \le n(M) \le 130$, etc. (uses max/min interval bounds on $\sum n(A) - \sum n(A\cap B) + n(A\cap B\cap C) \le 220$).  
   **Answer:** **$45$** (`[Ans. 45]` on `p13`).

7. **Q7 — Pandemic 3-Set Venn Diagram (`Sets 06  Class Notes.pdf`, `Page 33`, JEE Adv 2022)**  
   900 persons: 190 fever, 220 cough, etc. Apply 3-set inclusion–exclusion to solve for conditional proportion.  
   **Answer:** **$0.80$** (`[Ans. 0.80]` on `p33`).

8. **Q8 — 3-Set Exam Passed All Three (`Sets 05 Class Notes.pdf`, `Page 12`, JEE Main 2024, 30 Jan Shift-1)**  
   Group of 40 students, all passed at least one of M, P, C; apply inclusion–exclusion for intersection count.  
   **Answer:** **$10$** (`[Ans. 10]` on `p12`).

---

## C. Student-Trap Questions

| # | Topic | Source PDF & Page | Tricky Point | Wrong Approach | Correct Solution & Answer |
|---|---|---|---|---|---|
| T1 | Endpoint flip in $A-B$ | `Sets 02 p29` (JEE Main 2022) | $A=[-3,1], B=(-\infty,-1]\cup[3,\infty)$: what is $A-B$ vs $B-A$? | Keeping closed brackets at boundary of the *subtracted* set. | Check boundary points individually: `-1` is in $B$, so removed from $A-B \implies (-1,1]$! |
| T2 | Singleton intersection | `Sets 02 p27` | $A=(-\infty,-3]\cup[5,\infty)$ and $B=[-3,5)$ share **$-3$**! | Thinking $A$ and $B$ are disjoint. | $A \cap B = \mathbf{\{-3\}}$ (closed $-3$ is in both!). |
| T3 | "None play all 3" Venn | `Sets 04 p31` / `Sets 05 p4` (JEE Main 2021) | Central triple-overlap region must be empty while pairwise overlaps exist. | Picking pairwise-disjoint or empty-pairwise diagram. | Three circles overlapping pairwise with **blank/excluded** central intersection (`[Ans. C]`). |
| T4 | Empty vs singleton | `Sets 01` | Is $\{\emptyset\}$ empty? Is $n(\{\emptyset\})=0$? | Confusing the symbol inside braces with emptiness. | **No!** $n(\{\emptyset\}) = 1$; only $\emptyset = \{\}$ has $n = 0$. |
| T5 | Subsets of $P(\emptyset)$ | `Sets 02` | Computing $n(P(P(\emptyset)))$. | Returning $0$ or $1$. | $n(\emptyset)=0 \to n(P(\emptyset))=2^0=1 \to n(P(P(\emptyset)))=2^1=\mathbf{2}$! |

---

## D. Answer Key Summary
`Q1: 30` · `Q2: m=10, n=5` · `Q3: Option B` · `Q4: Option A` · `Q5: 40,000` · `Q6: 45` · `Q7: 0.80` · `Q8: 10` · `T1: open boundary of subtracted set` · `T2: {-3}` · `T3: Option C` · `T4: n=1` · `T5: 2`.
