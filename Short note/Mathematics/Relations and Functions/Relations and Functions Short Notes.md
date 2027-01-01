# Relations and Functions — Short Notes

> **Subject:** Mathematics (Class 11 / JEE — Arjuna JEE 2.0 2027, Tarun Khandelwal / TK Sir)  
> **Primary Source PDFs:**
> - `Mathematics/Relations and Functions/Relation And Function 1 _ Class Notes.pdf` (36 pages)
> - `Mathematics/Relations and Functions/Relation And Function 2 _ Class Notes.pdf` (34 pages)
> - `Mathematics/Relations and Functions/Relation And Function 3 _ Class Notes.pdf` (34 pages)
> - `Mathematics/Relations and Functions/Relation And Function 4 _ Class Notes.pdf` (44 pages)

---

## 1. Relations: Domain, Codomain & Range

**Sources:** `Relation And Function 1 _ Class Notes.pdf`, `Relation And Function 2 _ Class Notes.pdf` (`p3–p5`)

- A **relation** $R$ from set $A$ to set $B$ is any subset of $A \times B$: $R \subseteq A \times B$.
- **Domain of $R$:** $\{a \in A : (a, b) \in R \text{ for some } b \in B\}$ (first entries of ordered pairs).
- **Codomain of $R$:** the entire target set $B$.
- **Range of $R$:** $\{b \in B : (a, b) \in R \text{ for some } a \in A\}$ — always satisfies **$\text{Range} \subseteq \text{Codomain}$** (`L01 p16`).

### Method for Counting Integer Pairs in Inequality Relations
For relations like $R = \{(x, y) : 4x^2 + y^2 < 52,\; x, y \in \mathbb{Z}\}$ (`L01 p24`, `L02 p4`, JEE Mains 2026):
1. Fix the variable with the **larger coefficient** ($x$) so there are fewer cases ($4x^2 < 52 \implies |x| \le 3$).
2. For each $|x| \in \{0, 1, 2, 3\}$, count valid integer $y$ values (remembering $\pm$ symmetry: $0$ contributes $1$, each positive value contributes $2$!).
   - $x = 0$: $y^2 < 52 \implies y \in [-7, 7]$ ($15$ values).
   - $x = \pm 1$: $y^2 < 48 \implies y \in [-6, 6]$ ($2 \times 13 = 26$ values).
   - $x = \pm 2$: $y^2 < 36 \implies y \in [-5, 5]$ ($2 \times 11 = 22$ values; strict `<` excludes $y = \pm 6$!).
   - $x = \pm 3$: $y^2 < 16 \implies y \in [-3, 3]$ ($2 \times 7 = 14$ values; strict `<` excludes $y = \pm 4$!).
   - Total $= 15 + 26 + 22 + 14 = 77$.

---

## 2. Defining a Function

**Source:** `Relation And Function 1 _ Class Notes.pdf` (`p28–p29`)

A relation $f : A \to B$ is a **function** iff:
1. **Existence (Completeness):** Every element of $A$ has an image in $B$ ($\text{Domain}(f) = A$).
2. **Uniqueness:** No element of $A$ has more than one image in $B$.

- **Arrow-Diagram Rule (TK Sir, `L01 p29`):** **Converging rays (many-to-one) are ALLOWED**; **diverging rays (one-to-many) are NOT allowed**!
- **Vertical Line Test:** Any vertical line cuts the graph of a real function at **most once**.

---

## 3. Domain of Functions & Algebra of Domains

**Sources:** `Relation And Function 2 _ Class Notes.pdf` (`p7–p28`), `Relation And Function 3 _ Class Notes.pdf` (`p29–p31`), `Relation And Function 4 _ Class Notes.pdf` (`p9–p11`)

### Standard Function Domains Checklist

| Function Form | Domain Condition | Common Mistake |
|---|---|---|
| $\frac{P(x)}{Q(x)}$ | $Q(x) \ne 0$ | Cancelling common factors before removing zeros of $Q(x)$ (`L04 p4`) |
| $\sqrt{f(x)}$ (even root) | $f(x) \ge 0$ | Strict $> 0$ (allowed to be $0$ unless in denominator!) |
| $\frac{1}{\sqrt{f(x)}}$ | $f(x) > 0$ | Including $f(x) = 0$ |
| $\sqrt[2k+1]{f(x)}$ (odd root) | All $x \in \text{Dom}(f)$ | Imposing $f(x) \ge 0$ unnecessarily |
| $\log_{g(x)} f(x)$ | $f(x) > 0,\; g(x) > 0,\; g(x) \ne 1$ | Forgetting base condition $g(x) \ne 1$ (`L02 p17–p20`) |
| $\sin^{-1} u,\; \cos^{-1} u$ | $-1 \le u \le 1$ (i.e. $\|u\| \le 1$) | Forgetting denominator $\ne 0$ inside $u$ |
| $\sec^{-1} u,\; \csc^{-1} u$ | $u \le -1$ or $u \ge 1$ (i.e. $\|u\| \ge 1$) | Including $(-1, 1)$ |
| $\tan x,\; \sec x$ | $x \ne (2n+1)\frac{\pi}{2},\; n \in \mathbb{Z}$ | Missing odd multiples of $\pi/2$ |
| $\cot x,\; \csc x$ | $x \ne n\pi,\; n \in \mathbb{Z}$ | Missing $x = 0$ or $\pi$ |

### Algebra of Functions (`L02 p14`)
If $\text{Dom}(f) = D_1$ and $\text{Dom}(g) = D_2$:
- $\text{Dom}(f \pm g) = \text{Dom}(f \cdot g) = D_1 \cap D_2$
- $\text{Dom}(f / g) = (D_1 \cap D_2) \setminus \{x : g(x) = 0\}$

### **SHORT TRICK — Modulus Squaring for Inverse-Trig Rational Domains (`L02 p25`, `L02 p27`)**
- **Trick:** Instead of splitting $-1 \le \frac{ax+b}{cx+d} \le 1$ into two separate wavy-curve inequalities and intersecting them, rewrite as:
  $$\left|\frac{ax+b}{cx+d}\right| \le 1 \iff |ax+b| \le |cx+d| \quad (cx+d \ne 0)$$
  Square both sides (both sides are $\ge 0$!) and factor via $A^2 - B^2$:
  $$\big[(ax+b)+(cx+d)\big]\big[(ax+b)-(cx+d)\big] \le 0$$
  For $\sec^{-1}$ or $\csc^{-1}$, simply flip $\le$ to $\ge$!
- **Why it works:** $|A| \le |B| \iff A^2 \le B^2$ holds identically for all real $A, B$.
- **When NOT to use:** Do **not** skip recording $cx + d \ne 0$! And never apply this when the bound is non-symmetric like $-2 \le u \le 1$.
- **Worked Demo (`L02 p25`, JEE Mains 2025 April):** For $\sin^{-1}\!\left(\frac{4+3x}{2-x}\right)$:
  $|3x+4| \le |2-x| \implies (2x+6)(4x+2) \le 0 \implies x \in [-3, -\tfrac{1}{2}]$, with $2-x \ne 0$ (already outside $[-3, -\tfrac{1}{2}]$).
  Done in 3 lines instead of 2 wavy curves!

### Greatest Integer Function Inequalities (`L04 p5–p11`)
For $n \in \mathbb{Z}$ (critical boundary rules!):
- $[x] = n \iff n \le x < n + 1$
- $[x] \ge n \iff x \ge n$ · $[x] > n \iff x \ge n + 1$ (NOT $x > n$!)
- $[x] \le n \iff x < n + 1$ (NOT $x \le n$!) · $[x] < n \iff x < n$

---

## 4. Range of Functions & Completing the Square

**Source:** `Relation And Function 3 _ Class Notes.pdf` (`p3–p20`)

### Standard Function Ranges
- $y = x^2 \implies [0, \infty)$; $y = |x| \implies [0, \infty)$; $y = 1/x \implies \mathbb{R} - \{0\}$; $y = e^x, a^x\;(a>0, a\ne 1) \implies (0, \infty)$; $y = \ln x, \log_a x \implies \mathbb{R}$; $y = \{x\} \implies [0, 1)$; $y = [x] \implies \mathbb{Z}$.
- **Cancellation Hole Trap (`L04 p4`):** $f(x) = \frac{x^2 - 25}{x - 5} = x + 5$ for **$x \ne 5$**, so $\text{Range} = \mathbb{R} - \{10\}$, NOT $\mathbb{R}$!

### Range of Quadratic $y = ax^2 + bx + c$ (`L03 p12–p20`)
- **Unrestricted ($x \in \mathbb{R}$):**
  - If $a > 0$: $\text{Range} = \left[-\dfrac{D}{4a},\, \infty\right)$, minimum at $x = -\dfrac{b}{2a}$.
  - If $a < 0$: $\text{Range} = \left(-\infty,\, -\dfrac{D}{4a}\right]$, maximum at $x = -\dfrac{b}{2a}$.
- **5-Step Completing the Square Method (`L03 p15`):**
  1. Factor out the coefficient of $x^2$.
  2. Compute half the new coefficient of $x$ (with its sign).
  3. Form $(x \pm k)^2$.
  4. Subtract the extra constant created and simplify.
  5. Use $(x \pm k)^2 \ge 0$ (or its restricted bounds!) to read the exact range.
- **Restricted Domain $[p, q]$ (`L03 p17`):** Find vertex $x_v = -\frac{b}{2a}$.
  - If $x_v \in [p, q]$, check **$\{f(p), f(q), f(x_v)\}$**.
  - If $x_v \notin [p, q]$, the quadratic is monotonic on $[p, q]$ — range is bounded by $f(p)$ and $f(q)$ only!

---

## 5. Greatest Integer ($[x]$), Fractional Part ($\{x\}$) & Graphical Transformations

**Source:** `Relation And Function 4 _ Class Notes.pdf` (`p5–p41`)

- $x = [x] + \{x\}$, where $[x] \in \mathbb{Z}$ and $0 \le \{x\} < 1$.
- **For negative numbers (classic trap!):** $[-2.3] = -3$ (NOT $-2$), so $\{-2.3\} = -2.3 - (-3) = +0.7 \in [0, 1)$!
- **Graphical Transformations:**
  - $y = f(x) + b$ ($b > 0$): shift **UP** by $b$; $y = f(x) - b$: shift **DOWN** by $b$ (`L04 p18`).
  - $y = f(x - a)$ ($a > 0$): shift **RIGHT** by $a$; $y = f(x + a)$: shift **LEFT** by $a$.
  - $y = -f(x)$: reflect about $x$-axis; $y = f(-x)$: reflect about $y$-axis.
  - $y = |f(x)|$: keep portion above $x$-axis; flip portion below $x$-axis upward.
  - $y = f(|x|)$: erase left of $y$-axis; mirror right half onto left half.

### **SHORT TRICK — Graphical Counting for $|x - a| \pm |x - b| = k$ (`L04 p38–p41`)**
- **Sum (Bucket / Tub Graph) $|x - a| + |x - b| = k$ ($a < b$):**
  - Flat bottom at height $b - a$ on $[a, b]$, rises with slope $\pm 2$ outside.
  - $k < b - a \implies$ **no solution** · $k = b - a \implies$ **infinitely many solutions** ($[a, b]$) · $k > b - a \implies$ **exactly 2 solutions**.
- **Difference (Step-Ramp Graph) $|x - a| - |x - b| = k$ ($a < b$):**
  - Constant $-(b-a)$ for $x \le a$, constant $+(b-a)$ for $x \ge b$, straight line between them.
  - $k = \pm(b - a) \implies$ **infinitely many solutions** · $|k| > b - a \implies$ **no solution** · $|k| < b - a \implies$ **exactly 1 solution**!
