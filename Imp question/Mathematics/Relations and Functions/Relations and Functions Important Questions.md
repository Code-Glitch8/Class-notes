# Relations and Functions — Important Questions

> **Subject:** Mathematics (Class 11 / JEE — TK Sir)  
> **Primary Sources:** `Mathematics/Relations and Functions/Relation And Function 1–4 _ Class Notes.pdf` (4 lectures, 148 pages)

---

## A. Important Concepts & Formulas Recap
- **Function test:** Every $x \in A$ has a **unique** image in $B$ (converging rays OK, diverging rays forbidden).
- **Domain rules:** $Q(x) \ne 0$; even root $f(x) \ge 0$; $\log_g f$: $f > 0, g > 0, g \ne 1$; $|\sin^{-1}\text{-arg}| \le 1$; $|\sec^{-1}\text{-arg}| \ge 1$.
- **Shortcut:** $|A/B| \le 1 \iff (A+B)(A-B) \le 0$ with $B \ne 0$ (reverse sign for $\ge 1$).
- **GIF inequalities ($n \in \mathbb{Z}$):** $[x] > n \iff x \ge n+1$; $[x] \le n \iff x < n+1$; $[x] < n \iff x < n$.
- **Quadratic range on $[p, q]$:** Check vertex $x_v = -\frac{b}{2a}$ **only if** $x_v \in [p, q]$; always evaluate endpoints $f(p), f(q)$.
- **Modulus bucket/ramp:** $|x-a|+|x-b|=k$ has min $b-a$ (flat bottom); $|x-a|-|x-b|=k$ stays in $[-(b-a),\, b-a]$.

---

## B. Important Questions (Diverse Concepts & Tricks)

1. **Q1 — Counting Integer Pairs in an Ellipse Relation**  
   **Topic:** Relations & Cardinality  
   **Source PDF:** `Mathematics/Relations and Functions/Relation And Function 1 _ Class Notes.pdf`  
   **Source page:** `Page 24` *(also discussed in `Relation And Function 2 _ Class Notes.pdf`, `Page 4`)* — *JEE Mains 2026 (22 Jan, Shift-2)*  
   **Concept:** Fixing the higher-coefficient variable and enforcing strict `<` boundary checks.  
   **Question:** Find the number of elements in $R = \{(x, y) : 4x^2 + y^2 < 52,\; x, y \in \mathbb{Z}\}$.  
   **Answer:** **77** (Option A)  
   **Solution:** Since $4x^2 < 52 \implies x^2 < 13 \implies x \in \{0, \pm 1, \pm 2, \pm 3\}$:
   - $x = 0$: $y^2 < 52 \implies y \in \{-7, \dots, 7\}$ ($15$ pairs).
   - $x = \pm 1$: $y^2 < 48 \implies y \in \{-6, \dots, 6\}$ ($2 \times 13 = 26$ pairs).
   - $x = \pm 2$: $y^2 < 36 \implies y \in \{-5, \dots, 5\}$ ($2 \times 11 = 22$ pairs).
   - $x = \pm 3$: $y^2 < 16 \implies y \in \{-3, \dots, 3\}$ ($2 \times 7 = 14$ pairs).
   Total $= 15 + 26 + 22 + 14 = \mathbf{77}$.

2. **Q2 — Sum of Range of a Logarithmic Relation**  
   **Topic:** Range of a Relation + Infinite GP  
   **Source PDF:** `Mathematics/Relations and Functions/Relation And Function 1 _ Class Notes.pdf`  
   **Source page:** `Page 27` *(also `Relation And Function 2 _ Class Notes.pdf`, `Page 3`)* — *JEE Mains 2025 (29 Jan, Shift-2)*  
   **Concept:** Rewriting $\log_e y = x \log_e(2/5)$ as $y = (2/5)^x$ over $x \in \mathbb{N}\cup\{0\}$.  
   **Question:** Let $S = \mathbb{N} \cup \{0\}$ and $R = \{(x, y) : \log_e y = x \log_e(2/5),\; x \in S,\; y \in \mathbb{R}\}$. Find the sum of all elements in the range of $R$.  
   **Answer:** **$\frac{5}{3}$** (Option D)  
   **Solution:** $\log_e y = \log_e\big((2/5)^x\big) \implies y = (2/5)^x > 0$ (valid for $\log_e y$ for every $x \in S$). Range is $\{1, 2/5, (2/5)^2, \dots\}$. Sum of infinite GP $= \frac{1}{1 - 2/5} = \mathbf{\frac{5}{3}}$. *(Trap: forgetting $0 \in S$ drops the first term $1$ and gives $2/3$!)*

3. **Q3 — Mixed Log + Inverse Sine Domain (Modulus-Squaring Shortcut)**  
   **Topic:** Domain Intersection  
   **Source PDF:** `Mathematics/Relations and Functions/Relation And Function 2 _ Class Notes.pdf`  
   **Source page:** `Page 25` — *JEE Mains 2025 (April)*  
   **Concept:** Intersecting $\log$ positivity with $|\text{arg}| \le 1$ using TK Sir's squaring shortcut.  
   **Question:** If the domain of $f(x) = \log_e\!\left(\frac{2x-3}{5+4x}\right) + \sin^{-1}\!\left(\frac{4+3x}{2-x}\right)$ is $[\alpha, \beta)$, find $\alpha^2 + 4\beta$.  
   **Answer:** **4**  
   **Solution:**
   - $D_1$: $\frac{2x-3}{4x+5} > 0 \implies x \in (-\infty, -5/4) \cup (3/2, \infty)$.
   - $D_2$: $\left|\frac{4+3x}{2-x}\right| \le 1 \implies (3x+4)^2 - (2-x)^2 \le 0 \implies (2x+6)(4x+2) \le 0 \implies x \in [-3, -1/2]$ (and $x = 2$ is outside).
   - $D_1 \cap D_2 = [-3, -5/4) \implies \alpha = -3,\; \beta = -5/4 \implies \alpha^2 + 4\beta = 9 + 4(-5/4) = \mathbf{4}$.

4. **Q4 — Domain of $\sec^{-1}$ Rational Expression**  
   **Topic:** Inverse Trig Domain  
   **Source PDF:** `Mathematics/Relations and Functions/Relation And Function 2 _ Class Notes.pdf`  
   **Source page:** `Page 27` — *JEE Main 2023 (10 Apr, Shift-2)*  
   **Concept:** Using $|A| \ge |B|$ and remembering to **punch out the denominator root** inside the closed interval!  
   **Question:** If the domain of $f(x) = \sec^{-1}\!\left(\frac{2x}{5x+3}\right)$ is $[\alpha, \beta) \cup (\gamma, \delta]$, find $|3\alpha + 10(\beta + \gamma) + 21\delta|$.  
   **Answer:** **24**  
   **Solution:** $|2x| \ge |5x+3| \implies 4x^2 \ge 25x^2 + 30x + 9 \implies 7x^2 + 10x + 3 \le 0 \implies (7x+3)(x+1) \le 0 \implies x \in [-1, -3/7]$. Removing $5x+3 = 0 \implies x = -3/5 \in (-1, -3/7)$ splits the interval into $[-1, -3/5) \cup (-3/5, -3/7]$. Hence $\alpha = -1,\; \beta = \gamma = -3/5,\; \delta = -3/7$, and $|3(-1) + 10(-6/5) + 21(-3/7)| = |-3 - 12 - 9| = \mathbf{24}$.

5. **Q5 — Domain with Base $0.6 < 1$ Logarithm & Hidden Isolated Point**  
   **Topic:** Logarithmic Inequality + Repeated Factor  
   **Source PDF:** `Mathematics/Relations and Functions/Relation And Function 3 _ Class Notes.pdf`  
   **Source page:** `Page 30` — *JEE Main 2026*  
   **Concept:** Decreasing log flips inequality, AND an even-power numerator factor $(x-1)^2$ inserts an **isolated singleton $\{b\}$** into the domain!  
   **Question:** If the domain of $f(x) = \sqrt{\log_{0.6}\!\left(\left|\frac{2x-5}{x^2-4}\right|\right)}$ is $(-\infty, a] \cup \{b\} \cup [c, d) \cup (e, \infty)$, find $a + b + c + d + e$.  
   **Answer:** **4**  
   **Solution:** Since base $0.6 \in (0, 1)$, $\log_{0.6}(u) \ge 0 \iff 0 < u \le 1$.
   - $u > 0$: $x \ne 5/2$ and $x \ne \pm 2$.
   - $u \le 1$: $|2x-5| \le |x^2-4| \implies (2x-5)^2 - (x^2-4)^2 \le 0 \implies (x^2+2x-9)(-x^2+2x-1) \le 0 \implies (x^2+2x-9)(x-1)^2 \ge 0$.
   - Roots of $x^2+2x-9=0$ are $-1\pm\sqrt{10}$. Sign chart gives $(-\infty, -1-\sqrt{10}] \cup [\sqrt{10}-1, \infty)$, **plus** isolated zero $x = 1$ (since $(1-1)^2 = 0 \ge 0$!).
   - Removing $x = 5/2$ (note $\pm 2 \in (-1-\sqrt{10}, \sqrt{10}-1)$ are already outside!) yields $a = -1-\sqrt{10},\; b = 1,\; c = \sqrt{10}-1,\; d = e = 5/2$. Sum $= (-1-\sqrt{10}) + 1 + (\sqrt{10}-1) + 5 = \mathbf{4}$.

6. **Q6 — Domain with Greatest Integer Inside Square Root**  
   **Topic:** GIF Inequality  
   **Source PDF:** `Mathematics/Relations and Functions/Relation And Function 4 _ Class Notes.pdf`  
   **Source page:** `Page 10` — *JEE Main 2023 (11 Apr, Shift-2)*  
   **Concept:** Converting integer inequality on $[x]$ to real interval on $x$ without losing $[n, n+1)$.  
   **Question:** Find the domain of $f(x) = \frac{1}{\sqrt{[x]^2 - 3[x] - 10}}$.  
   **Answer:** **$(-\infty, -2) \cup [6, \infty)$** (Option B)  
   **Solution:** Let $t = [x] \in \mathbb{Z}$. $(t-5)(t+2) > 0 \implies t < -2$ or $t > 5$. Since $t$ is an **integer**, $[x] \le -3$ or $[x] \ge 6$. Converting to real $x$: $x < -2$ or $x \ge 6 \implies (-\infty, -2) \cup [6, \infty)$.

7. **Q7 — Restricted-Domain Quadratic Range**  
   **Topic:** Range of Quadratic  
   **Source PDF:** `Mathematics/Relations and Functions/Relation And Function 3 _ Class Notes.pdf`  
   **Source page:** `Page 17`  
   **Concept:** Vertex vs endpoints check.  
   **Question:** Find the range of $f(x) = -x^2 + 6x - 1$ for $x \in [0, 5]$.  
   **Answer:** **$[-1, 8]$**  
   **Solution:** $f(x) = 8 - (x - 3)^2$. Vertex $x = 3 \in [0, 5]$ gives maximum $f(3) = 8$. Endpoints: $f(0) = -1$ and $f(5) = 4$. Thus minimum is $-1$ and range is $[-1, 8]$.

---

## C. Student-Trap Questions

| # | Topic | Source PDF & Page | Main Concept | Tricky Point & Common Wrong Approach | Correct Solution & Final Answer |
|---|---|---|---|---|---|
| T1 | GIF + Modulus Root Domain | `Relation And Function 4 _ Class Notes.pdf`, `p11` (JEE Main 2021) | Domain of $\sqrt{\frac{\|[x]\|-2}{\|[x]\|-3}}$ | Converting $[x] \le 2$ to $x \le 2$ instead of $x < 3$, or forgetting negative integers $[x] = -2, -1$ and $[x] \le -4$! | Let $t = \|[x]\| \in \mathbb{W}$: $t \le 2$ or $t > 3 \implies [x] \in (-\infty, -4] \cup \{-2,-1,0,1,2\} \cup [4, \infty) \implies x \in (-\infty, -3) \cup [-2, 3) \cup [4, \infty)$. Thus $a=-3, b=-2, c=3 \implies a+b+c = \mathbf{-2}$ (Opt C). |
| T2 | Rational Function Cancellation Hole | `Relation And Function 4 _ Class Notes.pdf`, `p4` | Range of $f(x) = \frac{x^2-25}{x-5}$ | Cancelling $(x-5)$ directly and claiming range is $\mathbb{R}$. | $x = 5$ is excluded from the domain, creating a hole at $(5, 10)$. Range $= \mathbf{\mathbb{R} - \{10\}}$. |
| T3 | Constant-Base Inequality & Singleton | `Relation And Function 3 _ Class Notes.pdf`, `p30` (JEE Main 2026) | $\log_{0.6}(u) \ge 0$ | Using $u \ge 1$ (forgetting base $0.6 < 1$), OR dropping $(x-1)^2$ and missing $\{1\}$! | Flip sign ($0 < u \le 1$) and retain isolated root $x = 1$. Sum $= \mathbf{4}$. |
| T4 | Closed Interval Split by Denominator | `Relation And Function 2 _ Class Notes.pdf`, `p27` (JEE Main 2023) | $\sec^{-1}\!\left(\frac{2x}{5x+3}\right)$ | Keeping $[-1, -3/7]$ intact without removing $x = -3/5$ (which makes the fraction undefined!). | Domain splits at $-3/5 \implies [-1, -3/5)\cup(-3/5, -3/7]$; value $= \mathbf{24}$. |
| T5 | Modulus Difference Solutions | `Relation And Function 4 _ Class Notes.pdf`, `p41` | $\|x-5\| - \|x-7\| = k$ | Assuming a difference of moduli behaves like a sum (2 solutions when $k > 2$). | It plateaus at $\pm 2$! **Infinitely many** solutions at $k = \pm 2$, **no** solution for $\|k\| > 2$, **1** solution for $k \in (-2, 2)$ (**Ans: A, B, C**). |
| T6 | Relation on $\mathbb{Q}$ Involving $15^\circ$ | `Relation And Function 1 _ Class Notes.pdf`, `p26` & `L02 p5` | $a\cos 15^\circ + b\sin 15^\circ \notin \mathbb{Q}$ | Assuming $(a,b) = (0,0)$ kills the entire domain $\mathbb{Q}$ for $a$. | For $a = 0$, pick $b = 1 \implies \sin 15^\circ = \frac{\sqrt{6}-\sqrt{2}}{4} \notin \mathbb{Q}$, so $0$ IS in the domain! Domain $= \mathbf{\mathbb{Q}}$ (Opt A). |

---

## D. Answer Key Summary
`Q1: 77` · `Q2: 5/3` · `Q3: 4` · `Q4: 24` · `Q5: 4` · `Q6: (-∞, -2) ∪ [6, ∞)` · `Q7: [-1, 8]` · `T1: -2` · `T2: ℝ - {10}` · `T3: 4` · `T4: 24` · `T5: A, B, C` · `T6: ℚ`.
