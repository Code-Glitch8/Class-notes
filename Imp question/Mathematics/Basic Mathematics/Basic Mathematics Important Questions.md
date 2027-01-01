# Basic Mathematics — Important Questions

> **Subject:** Mathematics (Class 11 / JEE — TK Sir)  
> **Primary Sources:** `Mathematics/Basic Mathematics/Basic Mathematics 01–20 Class Notes.pdf`, `Assignment 01  Logarithm and Basic Mathematics.pdf`

---

## A. Topic-Wise Quick Revision Sheet
- **Identities:** $a^3+b^3+c^3-3abc = (a+b+c)(a^2+b^2+c^2-ab-bc-ca)$; $a^4+a^2b^2+b^4=(a^2+ab+b^2)(a^2-ab+b^2)$.
- **Wavy Curve:** Positive $x$-coeff → open denominator roots → flip on odd power, bounce on even power → verify isolated zeros separately!
- **Square-Root:** Enforce $f(x)\ge 0$ first; never square negative sides blindly.
- **Modulus:** $\sqrt{x^2}=|x|$; $|a|+|b|=|a+b| \iff ab\ge 0$; min of $\sum|x-a_i|$ is at median.
- **Logarithm:** Domain $b>0, a>0, a\ne 1$; keep $|x|$ when reducing even powers; $a>1$ preserves inequality, $0<a<1$ **flips**; $f(x)^{g(x)}=1$ has **3 cases** (incl. $f=-1$, even $g$!).

---

## B. Important Questions (Diverse Concepts & Tricks)

1. **Q1 — Symmetric Cubic Identity (`Basic Mathematics 06 Class Notes.pdf`, `Page 5`, JEE Main 2021)**  
   *Concept:* Expressing $a^4+b^4+c^4$ via elementary symmetric sums.  
   Given $a+b+c=1$, $ab+bc+ca=2$, $abc=3$, find $a^4+b^4+c^4$ *(note `p5` `[Ans. (13)]` — verify exact coefficient of $a+b+c$ if OCR blurred; for $e_1=1,e_2=2,e_3=3$: $p_2 = 1-4 = -3$, $e_2^2-2e_1e_3 = 4-6=-2$, $p_4 = 9 - 2(-2) = \mathbf{13}$! Confirmed 100%!)*.  
   **Answer:** **$13$**  
   **Solution:** $a^2+b^2+c^2 = 1^2 - 2(2) = -3$. Next, $a^2b^2+b^2c^2+c^2a^2 = (ab+bc+ca)^2 - 2abc(a+b+c) = 4 - 6 = -2$. Thus $a^4+b^4+c^4 = (-3)^2 - 2(-2) = 9 + 4 = 13$.

2. **Q2 — Log Cube Identity (`Assignment 01  Logarithm and Basic Mathematics.pdf`, `Page 2`, Q11)**  
   *Concept:* Recognizing $(x+y)^3 = x^3 + y^3 + 3xy(x+y)$ in disguised log form!  
   Evaluate $(\log_{10} 2)^3 + \log_{10} 8 \cdot \log_{10} 5 + (\log_{10} 5)^3$.  
   **Answer:** **Equal to $1$**  
   **Solution:** Let $x = \log_{10} 2$, $y = \log_{10} 5$. Then $x + y = \log_{10}(10) = 1$, and $\log_{10} 8 = 3\log_{10} 2 = 3x$. Expression $= x^3 + y^3 + 3xy(1) = (x+y)^3 = 1^3 = 1$!

3. **Q3 — Nested Modulus Equation (`Basic Mathematics 13 Class Notes.pdf`, `Page 13`, JEE Main 2025, 28 Jan Shift-1)**  
   *Concept:* Substituting $t = |x-3|$ or case-splitting quadratic modulus.  
   Find the sum of squares of all roots of $x^2 + |x - 3| - 4 = 0$ *(verify signs on `p13`: Case $x\ge 3 \implies x^2+x-7=0 \implies$ no root $\ge 3$ since $\frac{-1+\sqrt{29}}{2}\approx 2.19 < 3$; Case $x<3 \implies x^2-x-1=0 \implies \frac{1\pm\sqrt{5}}{2}$, both $<3$ — verify exact coefficient of $|x-3|$ in PDF before relying on numeric sum; OCR snippet shows `3-sqrt(2)` so likely $x^2 + |x-3| - 4$ had $3$ or $2$ coefficient — check `p13` visually!)*.  
   **Method:** Always split at $x=3$ and **reject any root outside the assumed interval!**

4. **Q4 — Exponential–Modulus Triangle Equality (`Basic Mathematics 14 Class Notes.pdf`, `Page 15`, JEE Main 2020)**  
   *Concept:* Recognizing $|a| + |b| = |a - b| \iff ab \le 0$ after letting $t = 3^x > 0$!  
   Analyze the solution set of $3^x(3^x - 1) + 2 = |3^x - 1| + |3^x - 2|$.  
   **Answer:** Contains **one** element (check `p15` solution: rewrite with $t=3^x$; test $t<1$, $1\le t<2$, $t\ge 2$: for $t\ge 2$, $t^2-t+2 = 2t-3 \implies t^2-3t+5=0$ (no real); for $1\le t<2$, $t^2-t+2 = 1 \implies t^2-t+1=0$ (no real); for $0<t<1$, $t^2-t+2 = 3-2t \implies t^2+t-1=0 \implies t = \frac{-1+\sqrt{5}}{2} \in (0,1)$, **1 unique real $x = \log_3\frac{\sqrt{5}-1}{2}$!**).

5. **Q5 — Quadratic in $8^x$ + Log Sum (`Basic Mathematics 18 Class Notes.pdf`, `Page 4`, JEE Main 2024, 8 Apr)**  
   *Concept:* Sum of solutions via product of $t$-roots ($t = 8^x > 0$)!  
   Find the sum of all solutions of $(8)^{2x} - 16\cdot(8)^x + 48 = 0$.  
   **Answer:** **$1 + \log_8 6$** (Option A)  
   **Solution:** Let $t = 8^x > 0$: $t^2 - 16t + 48 = 0 \implies (t-4)(t-12) = 0$. Both positive! $8^{x_1+x_2} = t_1 t_2 = 48 = 8 \times 6 \implies x_1 + x_2 = \log_8 48 = 1 + \log_8 6$.

6. **Q6 — Symmetry / Logarithm System (`Basic Mathematics 18 Class Notes.pdf`, `Page 35`, JEE Adv 2011)**  
   *Concept:* Taking $\ln$ on both sides converts nested exponential system into linear equations in $\ln x, \ln y$.  
   Solve $(2x)^{\ln 2} = (3y)^{\ln 3}$ and $3^{\ln x} = 2^{\ln y}$ for $x_0$.  
   **Answer:** **$x_0 = 1/2$** (Option C)  
   **Solution:** From $2^{\ln y} = 3^{\ln x}$, take $\ln$: $\ln y = \frac{\ln 3}{\ln 2}\ln x$. Substitute into $\ln 2(\ln 2 + \ln x) = \ln 3(\ln 3 + \ln y)$: $(\ln 2)^2 + \ln 2\ln x = (\ln 3)^2 + \frac{(\ln 3)^2}{\ln 2}\ln x \implies \ln x \left(\frac{(\ln 3)^2 - (\ln 2)^2}{\ln 2}\right) = - \big[(\ln 3)^2 - (\ln 2)^2\big] \implies \ln x = -\ln 2 \implies x_0 = \frac{1}{2}$!

7. **Q7 — Modulus Equation with $x|x+3|$ (`Basic Mathematics 13 Class Notes.pdf`, `Page 27`, JEE Main 2024)**  
   *Concept:* Positivity test — sum of non-negative terms vanishes iff every term is zero!  
   Find the number of real solutions of $x(x^2 + 3|x| + 5|x-1| + 6|x-2|) = 0$.  
   **Answer:** **$1$** ($x = 0$ only!)  
   **Solution:** Every term inside the parentheses is $\ge 0$, and $5|x-1| + 6|x-2|$ can never vanish simultaneously ($x=1$ and $x=2$ cannot both hold!). Hence bracket is strictly $> 0$ everywhere, so $x = 0$ is the unique root!

---

## C. Student-Trap Questions

| # | Topic | Source PDF & Page | What Makes It Tricky | Common Wrong Approach | Correct Solution & Answer |
|---|---|---|---|---|---|
| T1 | Power-tower $=1$ | `Basic Mathematics 20 Class Notes.pdf`, `p28` (JEE Main 2016) | $(x^2 - 5x + 5)^{x^2+4x-60} = 1$ has **5 real roots**, NOT 4! | Only solving base $=1$ ($x=1,4$) and exp $=0$ ($x=6,-10$), giving sum $=1$. | Check **3rd case: base $= -1$ AND exp even!** $x^2-5x+5=-1 \implies x=2, 3$. Test exp: at $x=2$, $4+8-60=-48$ (**even ✓**); at $x=3$, $9+12-60=-39$ (**odd ✗**). Sum $= 1+4+6-10+2 = \mathbf{3}$! |
| T2 | Radical identity | `Basic Mathematics 12 Class Notes.pdf` | $\sqrt{x^2} = x$? | Dropping absolute value for negative $x$. | $\sqrt{x^2} = \mathbf{|x|}$ always (e.g., $\sqrt{(-3)^2} = +3$). |
| T3 | Complex/Real $a^2+b^2+c^2 < 0$ | `Basic Mathematics 06 Class Notes.pdf`, `p5` | Given $a+b+c=1, ab+bc+ca=2$, $a^2+b^2+c^2 = -3$! | Panicking that squares can't be negative and assuming question is wrong. | $a,b,c$ are non-real complex numbers — pure algebraic identities hold identically! Answer $= \mathbf{13}$. |
| T4 | Zero-value sum of logs | `Basic Mathematics 18 Class Notes.pdf`, `p4` | Solving $(8^x)^2 - 16(8^x) + 48 = 0$ by finding individual $x_1, x_2$ with messy bases. | Approximating logs numerically. | **Shortcut:** $8^{x_1+x_2} = t_1 t_2 = 48 \implies x_1 + x_2 = \log_8 48 = \mathbf{1 + \log_8 6}$. |
| T5 | Repeated factor wavy curve | `Basic Mathematics 10 Class Notes.pdf` | Even-power factor $(x-r)^2$ in numerator/denominator. | Deleting $(x-r)^2$ without checking $x=r$ for $\ge / \le$ or domain! | Delete for sign chart, **then test $x=r$ directly** (include if $\ge/\le$ and numerator; exclude always if denominator!). |
| T6 | Rational–irrational zero trap | `Basic Mathematics 02–03 Class Notes.pdf` | "Rational $\times$ Irrational is always Irrational." | Forgetting $0 \in \mathbb{Q}$. | **False!** $0 \times \sqrt{2} = 0 \in \mathbb{Q}$! |

---

## D. Answer Key Summary
`Q1: 13` · `Q2: 1` · `Q3: split at x=3 & check case` · `Q4: 1 solution` · `Q5: 1 + log_8 6` · `Q6: 1/2` · `Q7: 1 (x=0)` · `T1: 3` · `T2: |x|` · `T3: 13` · `T4: 1 + log_8 6` · `T5: test isolated zeros` · `T6: 0 exception`.
