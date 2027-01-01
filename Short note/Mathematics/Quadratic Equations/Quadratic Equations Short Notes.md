# Quadratic Equations — Short Notes

> **Subject:** Mathematics (Class 11 / JEE — Arjuna JEE 2.0 2027, TK Sir)  
> **Primary Source PDFs:**
> - `Mathematics/Quadratic Equations/Quadratic Equations 01` through `11` (11 lectures, 433 pages)
> - `Mathematics/Quadratic Equations/Assignment 02  Quadratic Equations.pdf` (6 pages)  
> **Cross-chapter notes:**
> - `Quadratic Equations 01 Class Notes.pdf` (`p5–p6`) contains **Sets** revision PYQs (integrated into `Sets`).
> - `Trigonometric Functions 01 Class Notes.pdf` (`p2–p12`) covers **Miscellaneous Case of LOR, Nature of Roots of 2 Quadratics, & 2-degree Factorization Condition** — included here!

---

## 1. Basics, Nature of Roots & Vieta's Relations

**Sources:** `Quadratic Equations 01–03`, `Trigonometric Functions 01` (`p9–p12`)

- For $ax^2 + bx + c = 0$ ($a \ne 0$), $D = b^2 - 4ac$:
  - Sum of roots $\alpha + \beta = -\frac{b}{a}$; Product $\alpha\beta = \frac{c}{a}$; Difference $|\alpha - \beta| = \dfrac{\sqrt{D}}{|a|}$ *(note **$|a|$** in denominator!)*.
- **Equation vs Identity (`L02 p11`):** A quadratic equation has **more than 2 distinct roots** iff **$a = b = c = 0$** (it becomes an identity $0 = 0$!).
- **Root-ratio condition (`L02 p5, p8`):** If $\beta = k\alpha$, then $\mathbf{k b^2 = (k+1)^2 ac}$!
- **Conjugate Roots Theorem:**
  - If $a, b, c \in \mathbb{R}$, non-real roots occur in **conjugate pairs** $p \pm iq$ (so odd-degree real polynomials always have $\ge 1$ real root, `L06 p12`).
  - If $a, b, c \in \mathbb{Q}$, irrational roots of the form $p + \sqrt{q}$ ($q$ non-square rational) occur in **pairs** $p \pm \sqrt{q}$ (`L04 p6`).
- **Two Quadratics Discriminant Facts (`Trigonometric Functions 01 p9–p10`):**
  - If $D_1 D_2 < 0$: **exactly one** has real distinct roots, the other has non-real roots.
  - If $D_1 + D_2 \ge 0$: **at least one** has real roots.
  - If $D_1 + D_2 < 0$: **at least one** has non-real roots.
- **General 2nd-degree factorization into 2 linear factors (`TF 01 p12`):**
  $ax^2 + 2hxy + by^2 + 2gx + 2fy + c = 0 \iff \Delta = abc + 2fgh - af^2 - bg^2 - ch^2 = 0$.

### **SHORT TRICK 1 — Cyclic Coefficient $x = 1$ Check (`L01 p19, p29`)**
- Whenever coefficients sum to zero ($A + B + C = 0$), as in $a(b-c)x^2 + b(c-a)x + c(a-b) = 0$:
  **Do NOT compute $D = 0$!** One root is **immediately $\alpha = 1$**, and the second root is $\beta = \frac{C}{A}$!
  - Equal roots $\iff \beta = 1 \iff A = C$! (Instant 2-line solution!)

---

## 2. Polynomial Remainder, Factor Theorem & Construction

**Sources:** `Quadratic Equations 02–04` (`L03 p3–p26`, `L04 p3–p4`)

- **Remainder Theorem:** Dividing $P(x)$ by $(x - a)$ gives remainder $R = P(a)$.
- **Factor Theorem:** $(x - a)$ divides $P(x)$ iff $P(a) = 0$.
- **Auxiliary Polynomial Trick (`L03 p19–p26`, `L04 p3–p4`):**
  If a degree-$n$ polynomial $P(x)$ (leading coeff $k$) satisfies $P(r) = f(r)$ at $r = 1, 2, \dots, n$:
  Define **$Q(x) = P(x) - f(x)$**. Then $Q(1) = \dots = Q(n) = 0 \implies$
  $$P(x) - f(x) = k(x - 1)(x - 2)\cdots(x - n)$$
  *(Watch degree of $f(x)$! If $P(r) = \frac{1}{r}$, define $Q(x) = x P(x) - 1$, degree $n+1$ — `L04 p3`!)*

---

## 3. Equations Reducible to Quadratic (Types 0–6)

**Sources:** `Quadratic Equations 04–05` (`L04 p8–p21`, `L05 p3–p22`)

| Type | Pattern | Substitution / Shortcut |
|---|---|---|
| **Type 0** (`L04 p8–p13`) | $\sqrt{A} \pm \sqrt{B} = c$ | Isolate one radical, square, **AND ALWAYS verify roots in the original equation!** |
| **Type 1** (`L04 p15–p20`) | Infinite nested radical/fraction | Let value $= t$; keep only root matching sign of $t$ (e.g., $\sqrt{a+\sqrt{a+\dots}} = \frac{1+\sqrt{1+4a}}{2}$) |
| **Type 4** (`L05 p3–p4`) | Reciprocal 4th-degree $ax^4+bx^3+cx^2+bx+a=0$ | Divide by $x^2$; put **$t = x + \frac{1}{x}$** ($|t| \ge 2$ for real $x$!) so $x^2 + \frac{1}{x^2} = t^2 - 2$ |
| **Type 5** (`L05 p17–p19`) | $(x+a)(x+b)(x+c)(x+d) = kx^2$ with **$ab = cd$** | Pair $(x+a)(x+b)$ and $(x+c)(x+d)$, divide by $x^2$, substitute **$t = x + \frac{ab}{x}$**! |
| **Type 6** (`L05 p20–p22`) | $(x - a)^4 + (x - b)^4 = k$ | Substitute midpoint **$t = x - \dfrac{a+b}{2}$** — all odd powers ($t^3, t$) vanish cleanly! |

---

## 4. Newton's Formula, Transformation of Equations & Common Roots

**Sources:** `Quadratic Equations 06–07` (`L06 p12–p22`, `L07 p4–p30`, `L08 p27–p34`)

- **Newton's Formula (`L06 p14–p22`):** If $\alpha, \beta$ are roots of $ax^2 + bx + c = 0$ and $S_n = \alpha^n + \beta^n$ (or $P_n = p\alpha^n + q\beta^n$ for ANY constants $p, q$!):
  $$\mathbf{a S_{n+2} + b S_{n+1} + c S_n = 0}$$
  *(Instant replacement of high powers like $U_{10}, U_9, U_8$ without ever computing $\alpha, \beta$!)*
- **Transformation of Roots (`L07 p6–p18`):** To get the equation whose roots are $y = f(\alpha)$, **invert to $\alpha = f^{-1}(y)$** and plug into the original equation!
  - Roots $-\alpha$: replace $x \to -x$.
  - Roots $1/\alpha$: replace $x \to 1/x$ (reverse coefficients!).
  - Roots $\alpha + k$: replace $x \to x - k$.
  - **Diminishing roots by $k$ to remove $x^{n-1}$ term (`L08 p27–p28`):** Put $x = y + k$; for $a_0 x^n + a_1 x^{n-1} + \dots = 0$, $k = -\dfrac{a_1}{n a_0}$!
- **Common Roots (`L07 p23–p30`):**
  - **Both roots common:** $\dfrac{a_1}{a_2} = \dfrac{b_1}{b_2} = \dfrac{c_1}{c_2}$ (assuming $a_2, b_2, c_2 \ne 0$).
  - **Exactly one root common:** Solve linear elimination for the common root $x$, OR use the determinant condition:
    $$(a_1 b_2 - a_2 b_1)(b_1 c_2 - b_2 c_1) = (a_2 c_1 - a_1 c_2)^2$$
    *(Note: Also checks if **both** are common; verify separately that the question asks for strictly one!)*

---

## 5. Graphs, Range of Rational Functions & Location of Roots (LOR)

**Sources:** `Quadratic Equations 08–11`, `Trigonometric Functions 01` (`p3–p8`)

- **Always Positive / Negative Quadratic (`L08–L09`):**
  - $ax^2 + bx + c > 0\;\forall x\in\mathbb{R} \iff \mathbf{a > 0 \text{ AND } D < 0}$ *(**check $a = 0$ separately** if $a$ depends on a parameter $m$ — e.g., `L09 p11`!)*
  - $ax^2 + bx + c < 0\;\forall x\in\mathbb{R} \iff a < 0 \text{ AND } D < 0$.
- **Range of $y = \dfrac{ax^2+bx+c}{px^2+qx+r}$ (`L10 p3–p11`):** Cross-multiply into a quadratic in $x$; impose **$D \ge 0$** (for real $x$) **AND check two edge cases separately:**
  1. Leading coefficient of $x^2$ vanishes ($y = a/p$): plug directly to see if a real $x$ gives that $y$!
  2. Common linear factor cancels: remove the $y$-value at the hole!

### Location of Roots Master Table (`L10 p17–p27`, `L11 p5–p27`, `TF 01 p3–p5`)

Let $f(x) = ax^2 + bx + c$ ($a \ne 0$):

| Condition on Roots ($\alpha \le \beta$) | Necessary & Sufficient Conditions |
|---|---|
| Both roots $> k$ | $D \ge 0$, $-\frac{b}{2a} > k$, $a\cdot f(k) > 0$ |
| Both roots $< k$ | $D \ge 0$, $-\frac{b}{2a} < k$, $a\cdot f(k) > 0$ |
| Opposite sides of $k$ ($\alpha < k < \beta$) | **$a\cdot f(k) < 0$** *(sufficient by itself!)* |
| Opposite signs ($\alpha < 0 < \beta$) | **$a\cdot f(0) < 0$** (i.e. $ac < 0$) |
| Both roots in $(d, e)$ | $D \ge 0$, $d < -\frac{b}{2a} < e$, $a\cdot f(d) > 0$, $a\cdot f(e) > 0$ |
| One root $< d$ and other $> e$ | $a\cdot f(d) < 0$ **and** $a\cdot f(e) < 0$ |
| **Exactly one** root in $(d, e)$ | **$f(d)\cdot f(e) < 0$** *(PLUS check boundary cases $f(d)=0$ and $f(e)=0$ manually!)* |
