# Trigonometric Equations — Short Notes

> **Subject:** Mathematics (Class 11 / JEE — Arjuna JEE 2.0 2027, TK Sir)  
> **Primary Source PDFs:** `Mathematics/Trigonometric Equations/Trigonometric Equation 01` through `07` (7 lectures, 250 pages)

---

## 1. Principal & General Solutions

**Sources:** `Trigonometric Equation 01–04` (`L01 p18–p41`, `L02 p4–p27`, `L03 p4–p28`, `L04 p9`)

- **Identity vs Equation:** An identity holds for all admissible $\theta$; an equation holds only for discrete values of $\theta$.
- **Principal Solutions:** Solutions lying in $[0, 2\pi)$.

### Standard General Solutions ($n \in \mathbb{Z}$)

| Equation | General Solution | Special Values Quick Table (`L04 p9`) |
|---|---|---|
| $\sin\theta = \sin\alpha$ | $\theta = n\pi + (-1)^n\alpha$ | $\sin\theta = 0 \implies n\pi$; $\sin\theta = 1 \implies (4n+1)\frac{\pi}{2}$; $\sin\theta = -1 \implies (4n-1)\frac{\pi}{2}$ |
| $\cos\theta = \cos\alpha$ | $\theta = 2n\pi \pm \alpha$ | $\cos\theta = 0 \implies (2n+1)\frac{\pi}{2}$; $\cos\theta = 1 \implies 2n\pi$; $\cos\theta = -1 \implies (2n+1)\pi$ |
| $\tan\theta = \tan\alpha$ | $\theta = n\pi + \alpha$ | $\tan\theta = 0 \implies n\pi$ (check $\cos\theta \ne 0$!) |
| $\sin^2\theta = \sin^2\alpha$ | $\theta = n\pi \pm \alpha$ | Same general solution for **all three**: $\sin^2$, $\cos^2$, $\tan^2$! |
| $\cos^2\theta = \cos^2\alpha$ | $\theta = n\pi \pm \alpha$ | (Beware: for $\tan^2\theta = \tan^2\alpha$, $\alpha \ne (2k+1)\frac{\pi}{2}$.) |
| $\tan^2\theta = \tan^2\alpha$ | $\theta = n\pi \pm \alpha$ | **Trap:** $\cos^2 x = 1/4$ is $x = n\pi \pm \frac{\pi}{3}$, NOT $n\pi \pm \frac{\pi}{4}$ (`L03 p4`). |

### **Golden Rules Before Finalizing Roots (`L01 p18`, `L05 p11`)**
1. **Domain FIRST:** Any root that makes $\tan x, \sec x$ ($\cos x = 0$), $\cot x, \csc x$ ($\sin x = 0$), a denominator, or a $\log$ argument invalid MUST be rejected!
2. **Never cancel a variable factor blindly (`L01 p18`):** Cancelling $\sin x$ from $\sin x \cdot f(x) = 0$ loses roots of $\sin x = 0$ (unless $\sin x = 0$ is already forbidden by domain!).
3. **Avoid squaring (`L05 p11`):** Squaring creates **extraneous (fake) roots** (e.g., $\text{LHS} > 0, \text{RHS} < 0$ both square to the same positive value!). If you MUST square, plug every candidate back into the **original** equation!
4. **Simultaneous equations:** Find the general/principal solution set of EACH equation in $[0, 2\pi)$ and take their **intersection**!

---

## 2. Classification of Trigonometric Equations (Types 1–8)

**Sources:** `Trigonometric Equation 03–06`

| Type | Pattern | Solving Method |
|---|---|---|
| **Type 1–2** (`L03 p10–p27`) | Reducible to quadratic / algebraic polynomial in one T-ratio | Substitute $t = \sin x, \cos x, \tan x$; remember bounds $\|t\| \le 1$ for $\sin, \cos$! |
| **Type 3** (`L03 p28–p31`, `L04 p4`) | Sum/difference of sines or cosines ($\sin x + \sin 2x + \sin 3x = \dots$) | Group outer angles to share average angle, apply $C\text{–}D$ formulas, **factor** (do not cancel!) |
| **Type 4** (`L04 p11–p14`) | Product $= $ Product ($\cos 2\theta\cos\frac{\theta}{2} = \cos 3\theta\cos\frac{9\theta}{2}$) | Multiply by $2$ and apply de-factorization to cancel a common term cleanly |
| **Type 5–6** (`L04 p20–p29`) | $a\sin x + b\cos x = c$ | **M-1:** Divide by $\sqrt{a^2+b^2}$ (sol exists iff $\|c\| \le \sqrt{a^2+b^2}$). **M-2:** Half-angle $\tan(x/2)$ *(check $x = (2n+1)\pi$ separately!)* |
| **Type 7(a)** (`L05 p15–p24`) | Multi-variable bounded ($\sin x + \cos y = 2$) | Both terms hit their **extreme value simultaneously** ($\sin x = 1$ AND $\cos y = 1$) |
| **Type 7(b)** (`L05 p26`, `L06 p3`, `L07 p3`) | Single-variable LHS vs RHS boundary ($\text{LHS} \le M \le \text{RHS}$) | Only possible when **$\text{LHS} = \text{RHS} = M$** simultaneously! |
| **Type 8** (`L06 p9–p22`) | Mixed algebraic–trig ($x + 2\tan x = \pi$) | **Graphical intersection!** Count cuts between $y = \tan x$ branches and the straight line |

### **SHORT TRICK — Extremal / Boundedness Equality Test (`L05 p15, p24`, `L07 p3`)**
- **Trick:** When an equation mixes polynomial/exponential terms with $\sin/\cos$ (which cannot be solved algebraically!), compute the **Range of LHS** and **Range of RHS** separately. If their ranges touch only at a single boundary value $M$, solve $\text{LHS} = M$ AND $\text{RHS} = M$ simultaneously — then verify the same $x$ works in BOTH!
- **Demo (`L07 p3`, JEE Main 2022):** $2\cos\!\left(\frac{x^2+x}{6}\right) = 4^x + 4^{-x}$.
  - $\text{LHS} \in [-2, 2]$; $\text{RHS} = t + 1/t \ge 2$ (AM–GM, equality iff $t = 4^x = 1 \implies x = 0$).
  - Test $x = 0$ in LHS: $2\cos(0) = 2$ ✓! Unique solution: **$x = 0$** (count $= \mathbf{1}$).

### **SHORT TRICK — Symmetry Counting for Product-to-Sum Equations (`L04 p13`)**
- After rewriting $\cos(A+B) + \cos(A-B) = \cos(C+D) + \cos(C-D)$, cancel any identical term, solve $\cos X = \cos Y \implies X = 2n\pi \pm Y$, list all roots in the domain, **and check whether $\theta = 0$ is excluded** when asked for "positive" and "negative" roots separately (`m` and `n`).

---

## 3. Trigonometric Inequations

**Source:** `Trigonometric Equation 07 Class Notes.pdf` (`p7–p26`)

1. **Method-1 (Unit Circle / Quadrant Method):** Mark the boundary angles on $[0, 2\pi)$, shade the valid arc(s), and add **$2n\pi$** (for $\sin, \cos, \sec, \csc$) or **$n\pi$** (for $\tan, \cot$ — period is $\pi$!).
2. **Method-2 (Graph Method — `L07 p7`):** Sketch one fundamental period, draw horizontal line $y = c$, read the open/closed interval, and generalize by adding $n \times \text{Period}$.
3. **Quadratic Trig Inequation (`L07 p15, p18`):** Substitute $t = \sin x \in [-1, 1]$; drop strictly negative/positive factors (e.g., for $t - 2$, since $t \le 1$, **$t - 2 < 0$ always!** Flip the inequality sign when cancelling a negative factor!).
4. **Radian-Mixed Inequation (`L07 p18`):** When $x^2 - x - 2 < 0$ mixes with $\sin x$, use $\pi/6 \approx 0.52$, $\pi/2 \approx 1.57$, $5\pi/6 \approx 2.62$ to intersect intervals on the real line accurately!
