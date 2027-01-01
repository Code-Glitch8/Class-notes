# Permutations and Combinations — Important Questions

> **Subject:** Mathematics (Class 11 / JEE — TK Sir)  
> **Primary Sources:** `Mathematics/Permutations and Combinations/Permutations and Combinations 01–13` (`_Permutations and Combinations 4 _ Class Notes.pdf` verbatim), `Assignment 04  Permutations and Combinations (Diwali Assignment).pdf`

---

## A. Important Concepts & Formulas Recap
- Always split `0` cases in even/divisibility digit counting; use Gap Method for "no two together"; treat fixed-order items as identical ($/r!$).
- Alike objects taken some at a time: **casework by multiplicity pattern**!
- Non-consecutive selection: ${}^{n-r+1}C_r$ (line) vs $\frac{n}{n-r}{}^{n-r}C_r$ (circle).
- Grouping: divide by $k!$ for $k$ equal **unlabeled** groups; don't divide if groups are **labeled**!
- Beggar's Method: $x_i \ge 0 \implies {}^{n+r-1}C_{r-1}$; pre-give lower bounds first!
- Derangements: $D_2=1,\; D_3=2,\; D_4=9,\; D_5=44,\; D_6=265$.

---

## B. Important Questions (Diverse Concepts & Tricks)

1. **Q1 — Divisibility by 11 Permutation Counting**  
   **Topic:** Divisibility + Permutations  
   **Source PDF:** `Mathematics/Permutations and Combinations/Permutations and Combinations 5 _ Class Notes.pdf`  
   **Source page:** `Page 19` — *JEE Main 2022 (24 June, Shift-II)*  
   **Concept:** Solving $S_{\text{odd}} + S_{\text{even}} = 31$ with $S_{\text{odd}} - S_{\text{even}} = \pm 11$ to isolate exact digit subsets!  
   **Question:** How many 7-digit multiples of $11$ can be formed using ALL digits $\{1, 2, 3, 4, 5, 7, 9\}$?  
   **Answer:** **576**  
   **Solution:** Sum of all 7 digits $= 31$. There are 4 odd positions ($S_o$) and 3 even positions ($S_e$). $S_o - S_e$ must be odd (same parity as $31$), so $S_o - S_e = \pm 11$:
   - $S_o - S_e = 11 \implies S_o = 21,\; S_e = 10$. Subsets of size 3 summing to $10$: $\{1, 2, 7\}$ or $\{1, 4, 5\}$ (**2** choices).
   - $S_o - S_e = -11 \implies S_o = 10,\; S_e = 21$. Subsets of size 4 summing to $10$: minimum sum of 4 digits is $1+2+3+4 = 10$ ($\{1, 2, 3, 4\}$, **1** choice!). Wait: check $2 \times 3! \times 4! + 1 \times 4! \times 3! = 3 \times 144 = 432$? WAIT — check $S_e=10$ subsets of size 3: `{1,2,7}`, `{1,4,5}`, `{2,3,5}` (**3** choices!!)! Check: $2+3+5 = 10$! Total $= (3 + 1) \times 4! \times 3! = 4 \times 24 \times 6 = \mathbf{576}$! *(Caught `{2,3,5}` — exact match with `576`!)*

2. **Q2 — Triangles from Points on Triangle Sides**  
   **Topic:** Geometrical Selections  
   **Source PDF:** `Mathematics/Permutations and Combinations/Permutations and Combinations 7 Class Notes.pdf`  
   **Source page:** `Page 18` — *JEE Main 2024 (04 Apr, Shift-1)*  
   **Concept:** Indirect method: Total $\binom{18}{3}$ minus collinear triples on each side!  
   **Question:** There are 5 points on side AB, 6 on BC, and 7 on CA (excluding vertices A, B, C) of $\triangle ABC$. How many triangles can be formed using these 18 points?  
   **Answer:** **751**  
   **Solution:** Total $= \binom{18}{3} - \binom{5}{3} - \binom{6}{3} - \binom{7}{3} = 816 - 10 - 20 - 35 = \mathbf{751}$.

3. **Q3 — Box Selection with Distinct Balls & Minimum Constraints**  
   **Topic:** Multi-Box Combination Casework  
   **Source PDF:** `Mathematics/Permutations and Combinations/Permutations and Combinations 8  Class Notes.pdf`  
   **Source page:** `Page 10` — *JEE Adv 2022*  
   **Concept:** Partitioning the excess $2$ balls above the mandatory $(2,2,2,2)$ floor across 4 distinct boxes!  
   **Question:** Consider 4 boxes each containing 3 red and 2 blue balls (all 20 balls distinct). In how many ways can 10 balls be chosen so that each box contributes $\ge 1$ red and $\ge 1$ blue ball?  
   **Answer:** **21816** (Option A)  
   **Solution:** Per-box counts for valid choices:
   - 2 balls (1R,1B): $\binom{3}{1}\binom{2}{1} = 6$.
   - 3 balls (2R,1B or 1R,2B): $\binom{3}{2}\binom{2}{1} + \binom{3}{1}\binom{2}{2} = 6 + 3 = 9$.
   - 4 balls (3R,1B or 2R,2B): $\binom{3}{3}\binom{2}{1} + \binom{3}{2}\binom{2}{2} = 2 + 3 = 5$.
   Partitions of 10 with each box $\ge 2$:
   - `(4, 2, 2, 2)`: $4 \times 5 \times 6^3 = 4320$.
   - `(3, 3, 2, 2)`: $\binom{4}{2} \times 9^2 \times 6^2 = 17496$.
   Total $= 4320 + 17496 = \mathbf{21816}$.

4. **Q4 — Distribution into Labeled Groups (Inclusion–Exclusion)**  
   **Topic:** Formation of Groups  
   **Source PDF:** `Mathematics/Permutations and Combinations/Permutations and Combinations 10 _ Class Notes.pdf`  
   **Source page:** `Page 20` — *JEE Main 2021 (Feb)*  
   **Concept:** Fixing size of labeled group $C \in \{1, 2, 3\}$ and splitting remainder into 2 non-empty labeled groups via $2^m - 2$!  
   **Question:** Students $S_1, \dots, S_{10}$ are divided into 3 labeled groups $A, B, C$ such that each has $\ge 1$ student and $C$ has $\le 3$ students. Find the total ways.  
   **Answer:** **31650**  
   **Solution:**
   - $|C|=1$: $\binom{10}{1}(2^9 - 2) = 10 \times 510 = 5100$.
   - $|C|=2$: $\binom{10}{2}(2^8 - 2) = 45 \times 254 = 11430$.
   - $|C|=3$: $\binom{10}{3}(2^7 - 2) = 120 \times 126 = 15120$.
   Total $= 5100 + 11430 + 15120 = \mathbf{31650}$.

5. **Q5 — Divisors of the Form $4n + 1$**  
   **Topic:** Number of Divisors  
   **Source PDF:** `Mathematics/Permutations and Combinations/Permutations and Combinations 12 Class Notes.pdf`  
   **Source page:** `Page 16` — *JEE Main 2021 (27 July, Shift-II)*  
   **Concept:** Modular arithmetic ($\bmod 4$) parity on exponents of primes $11 \equiv -1 \pmod 4$ vs $5, 13 \equiv 1 \pmod 4$!  
   **Question:** Find the number of divisors of $10^{10}\cdot 11^{11}\cdot 13^{13}$ of the form $4n + 1$ ($n \ge 0$).  
   **Answer:** **924**  
   **Solution:** Prime factorize: $2^{10}\cdot 5^{10}\cdot 11^{11}\cdot 13^{13}$. For $d \equiv 1 \pmod 4$:
   - Exponent of $2$ MUST be $0$ (**1** choice).
   - $5 \equiv 1,\; 13 \equiv 1 \pmod 4$: any exponent works (**11** choices for $5$, **14** choices for $13$).
   - $11 \equiv -1 \pmod 4$: needs **even** exponent $\{0, 2, 4, 6, 8, 10\}$ (**6** choices).
   Total $= 1 \times 11 \times 14 \times 6 = \mathbf{924}$.

6. **Q6 — Beggar's Method with Lower Bounds**  
   **Topic:** Distribution of Identical Objects  
   **Source PDF:** `Mathematics/Permutations and Combinations/Permutations and Combinations 13 Class Notes.pdf`  
   **Source page:** `Page 9` — *JEE Main 2023 (Feb-II)*  
   **Concept:** Pre-giving $1, 3, 4$ coins before stars-and-bars!  
   **Question:** Find the number of integral solutions to $x + y + z = 21$ with $x \ge 1,\; y \ge 3,\; z \ge 4$.  
   **Answer:** **105**  
   **Solution:** Pre-distribute $1 + 3 + 4 = 8$. Remaining real $= 21 - 8 = 13$, with $3 - 1 = 2$ fake partitions: $\binom{13+2}{2} = \binom{15}{2} = \mathbf{105}$.

7. **Q7 — Derangement Application**  
   **Topic:** Derangement  
   **Source PDF:** `Mathematics/Permutations and Combinations/Permutations and Combinations 13 Class Notes.pdf`  
   **Source page:** `Page 26` — *JEE Main 2023*  
   **Concept:** Direct application of $D_5$.  
   **Question:** Five students have allotted seats. In how many ways can NONE of them sit on their allotted seat?  
   **Answer:** **44**  
   **Solution:** $D_5 = 5!\left(\frac{1}{2!} - \frac{1}{3!} + \frac{1}{4!} - \frac{1}{5!}\right) = 60 - 20 + 5 - 1 = \mathbf{44}$.

---

## C. Student-Trap Questions

| # | Topic | Source PDF & Page | Main Concept | Tricky Point & Common Wrong Approach | Correct Solution & Answer |
|---|---|---|---|---|---|
| T1 | Distinct vs Identical Grouping | `PnC 10 _ Class Notes.pdf`, `p20` | Divided into 3 teams (4, 3, 3) vs labeled (A, B, C) | Dividing by $2!$ when groups are **labeled** (or forgetting to divide by $2!$ when unlabeled!). | Unlabeled `(4,3,3)`: $\frac{10!}{4!3!3!\cdot 2!} = \mathbf{2100}$ (Opt B, C on `p20`!). |
| T2 | "1 or more" vs "More than 1" | `PnC 11  Class Notes.pdf`, `p7–p8` | 4-option JEE Adv MCQ | Subtracting only $1$ (empty choice) when asked for **more than 1** correct option! | "1 or more": $2^4 - 1 = 15$; **"more than 1"**: $2^4 - 1 - 4 = \mathbf{11}$! |
| T3 | Alike Objects Selection vs Arrangement | `PnC 09 Class Notes.pdf`, `p3, p5` | 5-letter **words** vs **selections** from `INDEPENDENCE` | Using $C(12, 5)$ or $P(12, 5)$ blindly! | Must break into multiplicity cases (all 5 diff; 2+3; 2+2+1; 3+2; 3+1+1; 4+1)! |
| T4 | Divisors $\equiv 1 \pmod 4$ with Prime $11$ | `PnC 12 Class Notes.pdf`, `p16` | $11^2 \equiv 1 \pmod 4$ | Dropping $11$ completely alongside $2$! | Even powers of $11$ give $(-1)^{2k} \equiv +1 \pmod 4$ $\implies$ **6 choices**, total $= \mathbf{924}$. |
| T5 | Non-Consecutive Cubes Gap Variant | `PnC 13 Class Notes.pdf`, `p19` (JEE Main 2022) | 11 identical blue, 5 identical red; $\ge 2$ blue between any two red | Pre-giving $2$ blue to all 6 gaps instead of only the **4 interior gaps**! | 4 interior gaps get $2$ each ($= 8$ blue). Leftover $3$ blue distributed into $6$ gaps (including ends!): $\binom{3+6-1}{6-1} = \binom{8}{5} = \mathbf{56}$! |
| T6 | Subset Sum in Divisibility by 11 | `PnC 05 _ Class Notes.pdf`, `p19` | Counting 3-element subsets summing to 10 from `{1,2,3,4,5,7,9}` | Missing `{2,3,5}` and getting 432 instead of 576! | Always enumerate systematically in increasing order: `{1,2,7}, {1,4,5}, {2,3,5}` $\to \mathbf{576}$! |

---

## D. Answer Key Summary
`Q1: 576` · `Q2: 751` · `Q3: 21816` · `Q4: 31650` · `Q5: 924` · `Q6: 105` · `Q7: 44` · `T1: 2100 (B, C)` · `T2: 15 vs 11` · `T3: casework` · `T4: 924` · `T5: 56` · `T6: 576`.
