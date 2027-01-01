# Trigonometric Equations — Important Questions

> **Subject:** Mathematics (Class 11 / JEE — TK Sir)  
> **Primary Sources:** `Mathematics/Trigonometric Equations/Trigonometric Equation 01–07` (7 lectures, 250 pages)

---

## A. Important Concepts & Formulas Recap
- $\sin\theta = \sin\alpha \implies n\pi + (-1)^n\alpha$; $\cos\theta = \cos\alpha \implies 2n\pi \pm \alpha$; $\tan\theta = \tan\alpha \implies n\pi + \alpha$.
- $\sin^2\theta = \sin^2\alpha$, $\cos^2\theta = \cos^2\alpha$, $\tan^2\theta = \tan^2\alpha \implies n\pi \pm \alpha$.
- $a\sin x + b\cos x = c$ has a real solution iff $|c| \le \sqrt{a^2+b^2}$.
- **Rule #1:** Never square without checking for fake roots; check domain exclusions ($\sin x \ne 0$, $\cos x \ne 0$) last!
- **Shortcut:** Boundedness equality test ($\text{Range(LHS)} \cap \text{Range(RHS)} = \{M\}$).
- **Period when generalizing inequations:** $2n\pi$ for $\sin/\cos$; **$n\pi$** for $\tan/\cot$!

---

## B. Important Questions (Diverse Concepts & Tricks)

1. **Q1 — Modulus–Trig Case Splitting**  
   **Topic:** Domain + Case Splitting  
   **Source PDF:** `Mathematics/Trigonometric Equations/Trigonometric Equation 01 Class Notes.pdf`  
   **Source page:** `Page 18` — *JEE Main 2021*  
   **Concept:** Rejecting roots outside the assumed sign branch of $|\cot x|$!  
   **Question:** Find the number of solutions of $|\cot x| = \cot x + \frac{1}{\sin x}$ for $0 \le x \le 2\pi$.  
   **Answer:** **1** (Option B; $x = \frac{2\pi}{3}$ only)  
   **Solution:** Domain requires $\sin x \ne 0$ ($x \ne 0, \pi, 2\pi$).
   - Case 1 ($\cot x \ge 0$): $\cot x = \cot x + \frac{1}{\sin x} \implies \frac{1}{\sin x} = 0$ (impossible!).
   - Case 2 ($\cot x < 0$, i.e. **II or IV quadrant**): $-2\cot x = \frac{1}{\sin x} \implies -2\frac{\cos x}{\sin x} = \frac{1}{\sin x} \implies \cos x = -\frac{1}{2}$. In $[0, 2\pi]$, $x = \frac{2\pi}{3}$ (II quad, $\cot < 0$ ✓) and $\frac{4\pi}{3}$ (III quad, $\cot > 0$ **REJECTED**!). Unique solution: $x = \frac{2\pi}{3}$.

2. **Q2 — Simultaneous Quadratic Trig System**  
   **Topic:** Simultaneous Equations  
   **Source PDF:** `Mathematics/Trigonometric Equations/Trigonometric Equation 03  Class Notes.pdf`  
   **Source page:** `Page 25` *(also `L04 p7`)* — *JEE Main 2025 (22 Jan)*  
   **Concept:** Taking the **intersection** of solution sets of two separate equations in $[0, 2\pi]$.  
   **Question:** Find the sum of all $\theta \in [0, 2\pi]$ satisfying $2\sin^2\theta = \cos 2\theta$ **and** $2\cos^2\theta = 3\sin\theta$.  
   **Answer:** **$\pi$** (Option C)  
   **Solution:**
   - Eq 1: $2\sin^2\theta = 1 - 2\sin^2\theta \implies \sin^2\theta = \frac{1}{4} \implies \sin\theta = \pm\frac{1}{2}$.
   - Eq 2: $2(1 - \sin^2\theta) = 3\sin\theta \implies 2\sin^2\theta + 3\sin\theta - 2 = 0 \implies (2\sin\theta - 1)(\sin\theta + 2) = 0 \implies \sin\theta = \frac{1}{2}$.
   - Common condition: $\sin\theta = \frac{1}{2} \implies \theta = \frac{\pi}{6}, \frac{5\pi}{6}$. Sum $= \frac{\pi}{6} + \frac{5\pi}{6} = \mathbf{\pi}$.

3. **Q3 — Product-to-Sum Counting (Positive vs Negative Roots)**  
   **Topic:** Type-4 Trigonometric Equation  
   **Source PDF:** `Mathematics/Trigonometric Equations/Trigonometric Equation 04 Class Notes.pdf`  
   **Source page:** `Page 13` — *JEE Main 2023*  
   **Concept:** Cancelling a common cosine term after de-factorization and carefully excluding $\theta = 0$ from positive/negative counts!  
   **Question:** If $m$ and $n$ are the numbers of positive and negative values of $\theta \in [-\pi, \pi]$ satisfying $\cos 2\theta\cos\frac{\theta}{2} = \cos 3\theta\cos\frac{9\theta}{2}$, find $mn$.  
   **Answer:** **25**  
   **Solution:** Multiply by $2$ and expand: $\cos\frac{5\theta}{2} + \cos\frac{3\theta}{2} = \cos\frac{15\theta}{2} + \cos\frac{3\theta}{2} \implies \cos\frac{15\theta}{2} = \cos\frac{5\theta}{2}$. Thus $\frac{15\theta}{2} = 2k\pi \pm \frac{5\theta}{2} \implies \theta = \frac{2k\pi}{5}$ or $\theta = \frac{k\pi}{5}$ (note $\frac{2k\pi}{5}$ is already a subset of $\frac{k\pi}{5}$!). In $[-\pi, \pi]$, valid values are $k \in \{-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5\}$. Excluding $0$: $m = 5$ positive, $n = 5$ negative $\implies mn = \mathbf{25}$.

4. **Q4 — Boundedness Inequality Collapse**  
   **Topic:** Type-7(a) Boundedness  
   **Source PDF:** `Mathematics/Trigonometric Equations/Trigonometric Equation 05 Class Notes.pdf`  
   **Source page:** `Page 24` — *JEE Main 2018*  
   **Concept:** Converting an exponential inequality to $\text{LHS} \ge 2 \ge \text{RHS} \implies \text{LHS} = \text{RHS} = 2$!  
   **Question:** Every pair $(x, y)$ satisfying $2^{\sqrt{\sin^2 x - 2\sin x + 5}}\cdot\frac{1}{4^{\sin^2 y}} \le 1$ also satisfies which equation?  
   **Answer:** **$\sin x = |\sin y|$** (Option B)  
   **Solution:** Rewrite as $\sqrt{(\sin x - 1)^2 + 4} \le 2\sin^2 y$. LHS has minimum $\sqrt{0 + 4} = 2$; RHS has maximum $2$. Hence equality MUST hold at $2$: $\sin x = 1$ **and** $\sin^2 y = 1 \implies |\sin y| = 1$. Therefore $\sin x = |\sin y|$ (whereas $2\sin x = \sin y$ fails if $\sin y = -1$!).

5. **Q5 — Single-Variable Range Touch (Exponential vs Cosine)**  
   **Topic:** Type-7(b) Boundedness  
   **Source PDF:** `Mathematics/Trigonometric Equations/Trigonometric Equation 07 Class Notes.pdf`  
   **Source page:** `Page 3` *(also `L06 p3`)* — *JEE Main 2022*  
   **Concept:** AM–GM on $4^x + 4^{-x} \ge 2$ colliding with $2\cos(\dots) \le 2$.  
   **Question:** Find the cardinality of $S = \left\{x \in \mathbb{R} : 2\cos\!\left(\frac{x^2+x}{6}\right) = 4^x + 4^{-x}\right\}$.  
   **Answer:** **1** (Option A)  
   **Solution:** $\text{LHS} \le 2 \le 4^x + 4^{-x} = \text{RHS}$. Equality requires $4^x = 4^{-x} \implies x = 0$. Checking $x = 0$ in LHS: $2\cos 0 = 2$ ✓! So $S = \{0\}$, $n(S) = \mathbf{1}$.

6. **Q6 — Triple-Angle Product Inequation & Maximizing $\cos 3\theta$**  
   **Topic:** Trigonometric Inequations  
   **Source PDF:** `Mathematics/Trigonometric Equations/Trigonometric Equation 07 Class Notes.pdf`  
   **Source page:** `Page 21` — *JEE Main 2024 (9 April)*  
   **Concept:** Compressing $\cos\theta\cos(60^\circ-\theta)\cos(60^\circ+\theta) = \frac{1}{4}\cos 3\theta$ before solving the inequation!  
   **Question:** Let $|\cos\theta\cos(60^\circ-\theta)\cos(60^\circ+\theta)| \le \frac{1}{8}$ for $\theta \in [0, 2\pi]$. Find the sum of all $\theta \in [0, 2\pi]$ where $\cos 3\theta$ attains its maximum allowed value.  
   **Answer:** **$6\pi$** (Option A)  
   **Solution:** $|\frac{1}{4}\cos 3\theta| \le \frac{1}{8} \implies -\frac{1}{2} \le \cos 3\theta \le \frac{1}{2}$. Maximum allowed value is $\cos 3\theta = \frac{1}{2}$. Since $3\theta \in [0, 6\pi]$, the 6 values are $3\theta = \frac{\pi}{3}, \frac{5\pi}{3}, 2\pi+\frac{\pi}{3}, 2\pi+\frac{5\pi}{3}, 4\pi+\frac{\pi}{3}, 4\pi+\frac{5\pi}{3}$ (sum of $3\theta = 2\pi + 6\pi + 10\pi = 18\pi$). Dividing by $3$: $\sum\theta = \mathbf{6\pi}$.

7. **Q7 — Graphical Solution Counting**  
   **Topic:** Type-8 Mixed Equation  
   **Source PDF:** `Mathematics/Trigonometric Equations/Trigonometric Equation 06 Class Notes.pdf`  
   **Source page:** `Page 21–22`  
   **Concept:** Counting intersections of $y = \tan x$ with a straight line $y = \frac{\pi - x}{2}$ over $[0, 2\pi]$.  
   **Question:** Find the number of solutions of $x + 2\tan x = \pi$ in $[0, 2\pi]$.  
   **Answer:** **3** (Option A)  
   **Solution:** Rewrite as $\tan x = \frac{\pi - x}{2}$. This straight line passes through $(0, \pi/2)$, $(\pi, 0)$, and $(2\pi, -\pi/2)$. It cuts **each** of the 3 branches of $\tan x$ on $[0, \pi/2)$, $(\pi/2, 3\pi/2)$, and $(3\pi/2, 2\pi]$ exactly once (total $= \mathbf{3}$).

---

## C. Student-Trap Questions

| # | Topic | Source PDF & Page | Main Concept | Tricky Point & Common Wrong Approach | Correct Solution & Answer |
|---|---|---|---|---|---|
| T1 | Sign-Branch Rejection | `Trigonometric Equation 01 Class Notes.pdf`, `p18` | $\|\cot x\| = \cot x + \frac{1}{\sin x}$ | Keeping both $x = 2\pi/3$ and $4\pi/3$ from $\cos x = -1/2$ (answering `2`). | $4\pi/3$ is in III quad where $\cot x > 0$, violating Case 2 ($\cot x < 0$)! Answer $= \mathbf{1}$. |
| T2 | Extraneous Roots from Squaring | `Trigonometric Equation 05 Class Notes.pdf`, `p11–p13` | $\sin 2x = \sqrt{9 + 10\sin 2x}$ | Accepting roots of the squared quadratic with $\sin 2x < 0$! | RHS $\ge 0$ forces **$\sin 2x \ge 0$**; reject negative roots immediately! |
| T3 | Negative Factor in Inequation | `Trigonometric Equation 07 Class Notes.pdf`, `p15` (JEE Adv 2006) | $2\sin^2\theta - 5\sin\theta + 2 > 0$ | Writing $(2t-1)(t-2) > 0 \implies t < 1/2$ **or $t > 2$** — forgetting $t \le 1$, OR getting confused with interval wrap-around at $0$ and $2\pi$! | Since $t - 2 < 0$ always, flip sign: $t < 1/2 \implies \theta \in (0, \pi/6) \cup (5\pi/6, 2\pi)$ (Opt A). |
| T4 | $\sin x = \sin y$ vs $\|\sin y\|$ | `Trigonometric Equation 05 Class Notes.pdf`, `p24` | Equality condition at $\sin^2 y = 1$ | Picking $2\sin x = \sin y$ or $\sin x = \sin y$ (fails when $\sin y = -1$). | $\sin^2 y = 1$ allows $\sin y = \pm 1$, so only **$\sin x = \|\sin y\|$** holds for ALL pairs (Opt B)! |
| T5 | $\cos^2 x = \cos^2 \alpha$ Formula | `Trigonometric Equation 03  Class Notes.pdf`, `p4` | General solution of $\cos^2 x = 1/4$ | Writing $x = 2n\pi \pm \pi/3$ (missing half the roots where $\cos x = -1/2$!). | $\cos^2 x = \cos^2(\pi/3) \implies x = \mathbf{n\pi \pm \pi/3}$. |
| T6 | Factoring vs Dividing | `Trigonometric Equation 03  Class Notes.pdf`, `p28` & `L04 p4` | $\cos x + \cos 2x + \cos 3x + \cos 4x = 0$ | Dividing by $\cos(5x/2)$ and losing all solutions of $\cos(5x/2) = 0$! | Factor $2\cos(5x/2)\cos(x/2)[2\cos x + 1] = 0$ and keep **both** factors: **7** solutions in $(0, 2\pi)$ (`L04 p4`). |

---

## D. Answer Key Summary
`Q1: 1` · `Q2: π` · `Q3: 25` · `Q4: sin x = |sin y| (B)` · `Q5: 1` · `Q6: 6π` · `Q7: 3` · `T1: 1` · `T2: sin 2x ≥ 0` · `T3: (0, π/6) ∪ (5π/6, 2π)` · `T4: B` · `T5: nπ ± π/3` · `T6: 7`.
