# Quadratic Equations — Important Questions

> **Subject:** Mathematics (Class 11 / JEE — TK Sir)  
> **Primary Sources:** `Mathematics/Quadratic Equations/Quadratic Equations 01–11`, `Assignment 02  Quadratic Equations.pdf`, plus `Trigonometric Functions 01 Class Notes.pdf` (`p3–p12`)

---

## A. Important Concepts & Formulas Recap
- Cyclic coeffs ($A+B+C=0$) $\implies$ roots are $1$ and $C/A$.
- Newton's Formula: $a S_{n+2} + b S_{n+1} + c S_n = 0$ for $S_n = p\alpha^n + q\beta^n$.
- Common root: $(a_1b_2-a_2b_1)(b_1c_2-b_2c_1) = (a_2c_1-a_1c_2)^2$.
- Reciprocal quartic: divide by $x^2$, $t = x + 1/x$ ($|t| \ge 2$ for real $x$!).
- Rational range: cross-multiply, $D \ge 0$, **check leading coeff $= 0$ and cancelled holes!**
- LOR: **ALWAYS** check leading coeff $= 0$ (degenerates to linear!), and check boundary $f(d)=0, f(e)=0$ for "exactly one root in $(d,e)$".

---

## B. Important Questions (Diverse Concepts & Tricks)

1. **Q1 — Cyclic Coefficient Equal-Roots Shortcut**  
   **Topic:** Nature of Roots  
   **Source PDF:** `Mathematics/Quadratic Equations/Quadratic Equations 01 Class Notes.pdf`  
   **Source page:** `Page 19` — *JEE Main 2025 (23 Jan, Shift-I)*  
   **Concept:** Spotting $x = 1$ as a root instantaneously when coefficients sum to $0$!  
   **Question:** If $a(b-c)x^2 + b(c-a)x + c(a-b) = 0$ has equal roots, with $a + c = 15$ and $b = \frac{36}{5}$, find $a^2 + c^2$.  
   **Answer:** **117**  
   **Solution:** Sum of coefficients $= a(b-c) + b(c-a) + c(a-b) = 0 \implies$ one root is $\alpha = 1$. Equal roots means $\beta = \alpha = 1$, so product $\alpha\beta = \frac{c(a-b)}{a(b-c)} = 1 \implies ac - bc = ab - ac \implies 2ac = b(a+c) = \frac{36}{5}\times 15 = 108 \implies ac = 54$. Therefore $a^2 + c^2 = (a+c)^2 - 2ac = 225 - 108 = \mathbf{117}$.

2. **Q2 — Complex Roots in Power-Sum Equation**  
   **Topic:** Vieta's Formulas  
   **Source PDF:** `Mathematics/Quadratic Equations/Quadratic Equations 03 Class Notes.pdf`  
   **Source page:** `Page 11` *(also `L01 p31`)* — *JEE Mains 2023 (25 Jan, Shift-2)*  
   **Concept:** Handling $\alpha^4 + \beta^4 = -30 < 0$ without assuming roots must be real!  
   **Question:** Let $a \in \mathbb{R}$ and $\alpha, \beta$ be roots of $x^2 + 60^{1/4}x + a = 0$. If $\alpha^4 + \beta^4 = -30$, find the product of all possible values of $a$.  
   **Answer:** **45**  
   **Solution:** $\alpha+\beta = -60^{1/4}$, $\alpha\beta = a$. So $\alpha^2+\beta^2 = \sqrt{60} - 2a$. Square again: $\alpha^4 + \beta^4 + 2a^2 = 60 + 4a^2 - 4\sqrt{60}a \implies -30 = 60 + 2a^2 - 4\sqrt{60}a \implies a^2 - 2\sqrt{60}a + 45 = 0$. Check discriminant of this quadratic in $a$: $D = 240 - 180 = 60 > 0$, so both values of $a$ are **real**! Product $a_1 a_2 = \mathbf{45}$.

3. **Q3 — Newton's Formula Instant Collapse**  
   **Topic:** Newton's Formula  
   **Source PDF:** `Mathematics/Quadratic Equations/Quadratic Equations 06 Class Notes.pdf`  
   **Source page:** `Page 18` — *JEE Mains 2024 (06 Apr, Shift-2)*  
   **Concept:** Avoiding tenth-power expansions completely via $U_{n+2} + \sqrt{2}U_{n+1} - 8U_n = 0$.  
   **Question:** Let $\alpha, \beta$ be roots of $x^2 + \sqrt{2}x - 8 = 0$ and $U_n = \alpha^n + \beta^n$. Find $\dfrac{U_{10} + \sqrt{2}U_9}{2U_8}$.  
   **Answer:** **4**  
   **Solution:** Put $n = 8$ into Newton's recurrence $U_{n+2} + \sqrt{2}U_{n+1} - 8U_n = 0$: $U_{10} + \sqrt{2}U_9 = 8U_8$. Divide by $2U_8$: $\dfrac{8U_8}{2U_8} = \mathbf{4}$.

4. **Q4 — Common Real Root Determinant**  
   **Topic:** Common Roots  
   **Source PDF:** `Mathematics/Quadratic Equations/Quadratic Equations 07 Class Notes.pdf`  
   **Source page:** `Page 30` *(also `p24`)* — *JEE Mains 2023 (30 Jan, Shift-2)*  
   **Concept:** Applying $(a_1b_2-a_2b_1)(b_1c_2-b_2c_1) = (a_2c_1-a_1c_2)^2$ (or instant subtraction!).  
   **Question:** If the value of real $a > 0$ for which $x^2 - 5ax + 1 = 0$ and $x^2 - ax - 5 = 0$ share a common real root is $\frac{3}{\sqrt{2\beta}}$, find $\beta$.  
   **Answer:** **13**  
   **Solution:** Subtract the two equations: $-4ax + 6 = 0 \implies x = \frac{3}{2a}$. Substitute into the second equation: $\frac{9}{4a^2} - \frac{3}{2} - 5 = 0 \implies \frac{9}{4a^2} = \frac{13}{2} \implies a^2 = \frac{9}{26} \implies a = \frac{3}{\sqrt{26}} = \frac{3}{\sqrt{2\cdot 13}}$. Thus $\beta = \mathbf{13}$. *(Note: verify $x$ is real since $a \in \mathbb{R}^+$ ✓!)*

5. **Q5 — Range of Rational Function with Excluded Points**  
   **Topic:** Range of Rational Functions  
   **Source PDF:** `Mathematics/Quadratic Equations/Quadratic Equations 10 Class Notes.pdf`  
   **Source page:** `Page 5`–`6` — *JEE Mains 2023*  
   **Concept:** Cross-multiplying and carefully distinguishing open vs closed endpoints from $x \in \mathbb{R} - \{2, 6\}$!  
   **Question:** Let $f : \mathbb{R} - \{2, 6\} \to \mathbb{R}$ be $f(x) = \dfrac{x^2 + 2x + 1}{x^2 - 8x + 12}$. Find the range of $f$.  
   **Answer:** **$(-\infty, -\frac{21}{4}] \cup [0, \infty)$** (Option A)  
   **Solution:** Rearrange: $(y-1)x^2 - 2(4y+1)x + (12y-1) = 0$.
   - $y \ne 1$: $D/4 \ge 0 \implies (4y+1)^2 - (y-1)(12y-1) \ge 0 \implies 4y^2 + 21y \ge 0 \implies y \in (-\infty, -21/4] \cup [0, \infty)$.
   - Check $y = 1$ explicitly: $0\cdot x^2 - 10x + 11 = 0 \implies x = 11/10 \notin \{2, 6\}$ ✓, so $y = 1$ IS attained!
   - Check excluded $x = 2, 6$: denominator is $0$ while numerator $(x+1)^2$ is $9, 49 \ne 0$ (no removable hole!). Answer: $(-\infty, -21/4] \cup [0, \infty)$.

6. **Q6 — Location of Roots with Variable Leading Coefficient**  
   **Topic:** Location of Roots (Case-1)  
   **Source PDF:** `Mathematics/Quadratic Equations/Quadratic Equations 11 Class  Notes.pdf`  
   **Source page:** `Page 7` — *JEE Main 2025 (April)*  
   **Concept:** Handling sign flip of $a = 1 - a$ (here parameter $a$ appears in leading term!) inside $a\cdot f(0) > 0$.  
   **Question:** If the set of all $a \in \mathbb{R} - \{1\}$ for which both roots of $(1-a)x^2 + 2(a-3)x + 9 = 0$ are positive is $(-\infty, -\alpha] \cup [\beta, \gamma)$, find $2\alpha + \beta + \gamma$.  
   **Answer:** **7**  
   **Solution:**
   1. $D/4 \ge 0$: $(a-3)^2 - 9(1-a) \ge 0 \implies a^2 + 3a \ge 0 \implies a \in (-\infty, -3] \cup [0, \infty)$.
   2. Sum $> 0$: $-\frac{2(a-3)}{1-a} > 0 \implies \frac{a-3}{a-1} > 0 \implies a \in (-\infty, 1) \cup (3, \infty)$.
   3. $(1-a)f(0) > 0$: $9(1-a) > 0 \implies a < 1$.
   - Intersection: $(-\infty, -3] \cup [0, 1) \implies \alpha = 3, \beta = 0, \gamma = 1 \implies 2(3) + 0 + 1 = \mathbf{7}$.

7. **Q7 — Auxiliary Polynomial Evaluation**  
   **Topic:** Factor Theorem Trick  
   **Source PDF:** `Mathematics/Quadratic Equations/Quadratic Equations 04 Class Notes.pdf`  
   **Source page:** `Page 3`  
   **Concept:** Turning rational interpolation $f(r) = 1/r$ into polynomial $Q(x) = x f(x) - 1$.  
   **Question:** Let $f(x)$ be a polynomial of degree $8$ such that $f(r) = \frac{1}{r}$ for $r = 1, 2, \dots, 9$. Find $f(10)$.  
   **Answer:** **$\frac{1}{5}$** *(check: $\frac{1}{10} + \frac{1}{10} = \frac{1}{5}$! Wait — verify sign: $Q(0) = -1 = k(-1)^9 9! \implies k = \frac{1}{9!}$. Then $10 f(10) - 1 = \frac{9!}{9!} = 1 \implies 10f(10) = 2 \implies f(10) = \frac{2}{10} = \frac{1}{5}$! Note `p3` `[Ans. (5)]` asks for $1/f(10)$!)*  
   **Solution:** $Q(x) = xf(x) - 1$ has degree $9$ and roots $1, 2, \dots, 9$, so $xf(x) - 1 = k\prod_{r=1}^9 (x-r)$. Setting $x=0$ gives $-1 = k(-9!) \implies k = 1/9!$. At $x = 10$: $10f(10) - 1 = 9!/9! = 1 \implies f(10) = 1/5$ (so $1/f(10) = \mathbf{5}$).

---

## C. Student-Trap Questions

| # | Topic | Source PDF & Page | Main Concept | Tricky Point & Common Wrong Approach | Correct Solution & Answer |
|---|---|---|---|---|---|
| T1 | Parameter $m = 0$ Degeneracy | `Quadratic Equations 09 Class Notes.pdf`, `p11` | $mx^2 - 9mx + 5m + 1 > 0\;\forall x \in \mathbb{R}$ | Only solving $m > 0$ and $D < 0$, which gives $(0, 4/61)$ and **drops $m = 0$**! | Test $m = 0$: $0 + 0 + 1 > 0$ (TRUE $\forall x$!). Exact answer: **$[0, 4/61)$**! |
| T2 | Leading Coeff Vanishing in Range | `Quadratic Equations 10 Class Notes.pdf`, `p6` | $y = \frac{x^2+2x+1}{x^2-8x+12}$ | Assuming $y = 1$ fails because $D$ formula is quadratic only for $y \ne 1$. | Test $y = 1$ explicitly: $x = 11/10$ exists, so **$y = 1$ IS included** (`Opt A`)! |
| T3 | "Real" Roots vs Positive Discriminant in $x$ | `Quadratic Equations 05 Class Notes.pdf`, `p3–p4` | Reciprocal $e^{4x} + 8e^{3x} + \dots = 0$ | Accepting $t = e^x + e^{-x} < 2$ or negative $t$! | For real $x$, **$e^x > 0$**, so $e^x + e^{-x} \ge 2$! (Also $e^x < 1 \iff x < 0$ for negative roots, `p4`.) |
| T4 | Radical Equation Extraneous Root | `Quadratic Equations 04 Class Notes.pdf`, `p8` | $\sqrt{x+1} + \sqrt{2x-5} = 3$ | Accepting both roots of the squared quadratic ($x = 3$ and $x = 26$). | Check $x = 26$: $\sqrt{27} + \sqrt{47} \ne 3$! Only **$x = 3$** survives! |
| T5 | "At Least One" Real Root in $Q_1, Q_2$ | `Trigonometric Functions 01 Class Notes.pdf`, `p9–p10` | Sign of $D_1 + D_2$ | Confusing "$D_1 D_2 < 0$" (exactly one real quadratic) with "$D_1 + D_2 \ge 0$" (at least one real). | $D_1+D_2 \ge 0 \implies$ at least one $D_i \ge 0$; $D_1+D_2 < 0 \implies$ at least one $D_i < 0$. |
| T6 | Odd-Degree Polynomial & LOR Interval | `Quadratic Equations 11 Class  Notes.pdf`, `p24` | Exactly one root in $(-2, 0)$ for $x^2+mx+m^2+6m=0$ | Solving only $f(-2)f(0) < 0$ and forgetting boundary check **$m = -2$** (gives $x=0$ and $x=2$, wait: check $f(0)=0 \implies m=0, -6$; $f(-2)=0 \implies m=-2$ gives $x^2-2x-8=0 \implies x=-2, 4$, NO root strictly inside $(-2, 0)$!). | Check $f(-2)f(0)<0$ gives $(-6, 0)$, then **test $f(-2)=0, f(0)=0$**: at $m=-2$, roots are $-2, 4$ (reject!) $\implies \mathbf{(-6, 0) - \{-2\}}$! |

---

## D. Answer Key Summary
`Q1: 117` · `Q2: 45` · `Q3: 4` · `Q4: 13` · `Q5: (-∞, -21/4] ∪ [0, ∞)` · `Q6: 7` · `Q7: f(10)=1/5 (1/f(10)=5)` · `T1: [0, 4/61)` · `T2: y=1 included` · `T3: t ≥ 2` · `T4: x=3 only` · `T5: at least one` · `T6: (-6,0) - {-2}`.
