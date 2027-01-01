# Basic Mathematics — Short Notes

> **Subject:** Mathematics (Class 11 / JEE — Arjuna JEE 2.0 2027, Tarun Khandelwal / TK Sir)  
> **Primary Source PDFs:**
> - `Mathematics/Basic Mathematics/Basic Mathematics 01 Class Notes.pdf` through `Basic Mathematics 20 Class Notes.pdf` (20 lectures, 690 pages)
> - `Mathematics/Basic Mathematics/Assignment 01  Logarithm and Basic Mathematics.pdf` (8 pages)

---

## 1. Number System, Rationalization, Identities & Factorization

**Sources:** `Basic Mathematics 01–07 Class Notes.pdf`

### Core Classification & Facts (`L01–L04`)
- $\mathbb{N} \subset \mathbb{W} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R}$, with irrationals $\mathbb{Q}' = \mathbb{R} - \mathbb{Q}$ (non-terminating, non-repeating decimals).
- **Rational $\pm/\times/\div$ Irrational:** Always irrational (*exception:* multiplying or dividing by **$0$** gives $0$, which is rational!).
- **Irrational $\pm/\times/\div$ Irrational:** Can be **rational OR irrational** (e.g., $\sqrt{2}\cdot\sqrt{2} = 2 \in \mathbb{Q}$, $\sqrt{2}+\sqrt{3} \notin \mathbb{Q}$).
- **Prime / Composite:** $1$ is neither prime nor composite; $2$ is the only even prime; twin primes differ by $2$ (e.g., $3,5$).

### High-Yield Algebraic Identities (`L05–L07`)
- $a^2 - b^2 = (a-b)(a+b)$; $(a \pm b)^3 = a^3 \pm b^3 \pm 3ab(a\pm b)$
- $a^3 + b^3 + c^3 - 3abc = (a+b+c)(a^2+b^2+c^2-ab-bc-ca) = \frac{1}{2}(a+b+c)\big[(a-b)^2+(b-c)^2+(c-a)^2\big]$
  - **Conditional Trick:** If $a+b+c = 0$ **OR** $a = b = c$, then **$a^3 + b^3 + c^3 = 3abc$**!
- $a^4 + a^2 b^2 + b^4 = (a^2 + ab + b^2)(a^2 - ab + b^2)$ *(Sophie Germain–style factorization used constantly in JEE!)*.
- **Symmetric Power Trick (`L06 p5`, JEE Main 2021):** Given $e_1 = a+b+c$, $e_2 = ab+bc+ca$, $e_3 = abc$, compute $a^2+b^2+c^2 = e_1^2 - 2e_2$, $a^3+b^3+c^3 = e_1(e_1^2 - 3e_2) + 3e_3$, and $a^4+b^4+c^4 = (a^2+b^2+c^2)^2 - 2(e_2^2 - 2e_1 e_3)$!

---

## 2. Intervals, Rational Inequations & Wavy Curve Method

**Sources:** `Basic Mathematics 08–11 Class Notes.pdf`

### Step-by-Step Wavy Curve Method (`L08–L11`)
1. Move everything to the LHS so RHS $= 0$. Factor numerator and denominator completely into linear factors (or irreducible quadratics with $a > 0, D < 0$).
2. **Make every $x$-coefficient POSITIVE** (multiplying by $-1$ **flips** the inequality sign!).
3. **Cross out strictly positive factors** (like $x^2 + x + 1$ with $D < 0$, or $(x-r)^{2k}$ **— EXCEPT track the excluded/included isolated points where they equal $0$!**).
4. Plot all critical points on the number line. **Denominator roots are ALWAYS open circles `( )`**, even for $\le$ or $\ge$!
5. Start with $+$ on the far right. Moving left, **flip sign across odd-power roots**, **keep the same sign across even-power roots**.

### **SHORT TRICK — Even-Power Factor Trap Check**
- **Trick:** When deleting $(x - 2)^2$ from $\frac{(x-2)^2(x-1)}{x-3} \ge 0$, do **NOT** throw away $x = 2$ blindly! Check $x = 2$ separately: LHS $= 0 \ge 0$ (TRUE $\implies$ include $\{2\}$). If the inequality were strictly $> 0$, exclude $\{2\}$!
- **Why it works:** Even powers never change sign, so they don't affect the $+$ / $-$ regions, only the **equality ($=0$)** point!

---

## 3. Square-Root Inequations & Modulus ($|x|$)

**Sources:** `Basic Mathematics 11–15 Class Notes.pdf`

### Square-Root Inequations (`L11–L12`) — Never Square Blindly!
- **Domain FIRST:** For $\sqrt{f(x)}$, always enforce $f(x) \ge 0$.
- **$\sqrt{f(x)} < g(x)$:** Equivalent to $f(x) \ge 0$ **AND** $g(x) > 0$ **AND** $f(x) < [g(x)]^2$.
- **$\sqrt{f(x)} > g(x)$:** Split into **TWO** cases:
  - Case 1: $g(x) < 0$ and $f(x) \ge 0$ (automatically true!).
  - Case 2: $g(x) \ge 0$ and $f(x) > [g(x)]^2$.

### Modulus Properties & Shortcuts (`L12–L15`)
- $|x| = x$ if $x \ge 0$, $-x$ if $x < 0$; $\sqrt{x^2} = |x|$ (**NOT $x$!**).
- $|x| \le a \iff -a \le x \le a$; $|x| \ge a \iff x \le -a$ or $x \ge a$ (for $a \ge 0$; if $a < 0$, $|x| \le a$ has **no solution** and $|x| \ge a$ is **all $\mathbb{R}$**!).
- **Triangle Equality Trick (`L15`, `L14 p15` JEE Main 2020):**
  - $|a| + |b| = |a + b| \iff \mathbf{ab \ge 0}$ (same sign or zero!)
  - $|a| + |b| = |a - b| \iff \mathbf{ab \le 0}$ (opposite sign or zero!)
  - $||a| - |b|| = |a - b| \iff \mathbf{ab \ge 0}$.
- **Minimum of Sum of Moduli (`L14–L15`):** $f(x) = \sum_{i=1}^n |x - a_i|$ ($a_1 \le \dots \le a_n$) attains its minimum at the **median**!
  - Odd $n$: unique point $x = a_{(n+1)/2}$.
  - Even $n$: entire closed interval $[a_{n/2},\, a_{n/2+1}]$.

| Equation Type | Fast Method | Classic Mistake |
|---|---|---|
| $\|x - 2\|^2 + \|x - 2\| - 2 = 0$ | Let $t = \|x - 2\| \ge 0$ | Accepting negative $t = -2$! |
| $\|A\| + \|B\| = \|A + B\|$ | Solve $AB \ge 0$ directly! | Opening 4 slow cases |
| $x^2 - 4\|x^2 - 1\| + x - 1 = 0$ (`L14 p8`) | Split at $x = \pm 1$ | Forgetting to check roots lie inside the assumed case! |

---

## 4. Logarithms, Characteristic–Mantissa & Log/Exp Inequations

**Sources:** `Basic Mathematics 16–20 Class Notes.pdf`, `Assignment 01  Logarithm and Basic Mathematics.pdf`

### Existence (Domain) Conditions — Check FIRST Every Time!
$\log_a b$ is defined iff **$b > 0$**, **$a > 0$**, and **$a \ne 1$**.

### Properties P-1 to P-12 (`L16–L18`)
1. $\log_a 1 = 0$, $\log_a a = 1$, $\log_a (1/a) = -1$
2. $a^{\log_a b} = b$ ($b>0$) · $a^{\log_c b} = b^{\log_c a}$ (exchange base & argument!)
3. $\log_a(xy) = \log_a|x| + \log_a|y|$ *(for $xy > 0$ — notice the **modulus** when splitting!)*
4. $\log_a(x/y) = \log_a|x| - \log_a|y|$
5. $\log_{a^k}(b^m) = \frac{m}{k}\log_a b$ *(if $m$ is even, keep $|b|$!)*
6. **Base change:** $\log_a b = \frac{\log_c b}{\log_c a} = \frac{1}{\log_b a}$; chain rule $\log_a b \cdot \log_b c = \log_a c$.

### Characteristic & Mantissa (`L19`)
Write $\log_{10} N = I + f$, where $I = [\log_{10} N] \in \mathbb{Z}$ (**characteristic**) and $f = \{\log_{10} N\} \in [0, 1)$ (**mantissa — always non-negative!**).
- If $I \ge 0$: number of digits before decimal $= I + 1$.
- If $I < 0$: number of leading zeros immediately after decimal $= |I| - 1$.

### Log & Exponential Inequations (`L19–L20`)
- **Base $a > 1$ (increasing):** $\log_a f > \log_a g \iff f > g > 0$ (sign **stays**).
- **Base $0 < a < 1$ (decreasing):** $\log_a f > \log_a g \iff 0 < f < g$ (sign **flips**!).
- **Power-tower trap (`L20 p28`, JEE Main 2016):** $f(x)^{g(x)} = 1$ has **THREE** cases:
  1. $g(x) = 0$ (with $f(x) \ne 0$, check $0^0$ undefined!),
  2. $f(x) = 1$,
  3. **$f(x) = -1$ AND $g(x)$ is an EVEN integer!** *(Most students forget Case 3!)*
