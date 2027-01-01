# Circles — Important Questions

> **Subject:** Mathematics (Class 11 / JEE — TK Sir)  
> **Primary Sources:** `Mathematics/Circles/Circles 1 Class Notes.pdf`, `Circles 2 _ Class Notes.pdf`, `Circles 3 _ Class Notes.pdf` (3 lectures, 118 pages total)  
> **Coverage note:** Only Lectures 01–03 of Circles exist in this repository; all questions below are strictly sourced from these 3 PDFs.

---

## A. Important Concepts & Formulas Recap
- **General form:** $x^2+y^2+2gx+2fy+c=0$ → centre $(-g, -f)$, $r = \sqrt{g^2+f^2-c}$. *(Divide by leading coeff first!)*
- **Diametric form:** $(x-x_1)(x-x_2)+(y-y_1)(y-y_2)=0$; tangent pair from $O$ gives circumcircle of $\triangle OPQ$ with diameter $OC$.
- **Intercepts:** $x$-axis $= 2\sqrt{g^2-c}$; $y$-axis $= 2\sqrt{f^2-c}$; chord length on any line $= 2\sqrt{r^2 - d^2}$.
- **Touches $x$-axis:** $g^2 = c$; **touches $y$-axis:** $f^2 = c$; **passes through origin:** $c = 0$.
- **Position test ($S_1$):** $<0$ inside (0 tangents), $=0$ on (1), $>0$ outside (2; length $= \sqrt{S_1}$).

---

## B. Important Questions (Diverse Concepts & Tricks)

1. **Q1 — Homogenization for Right-Angle Subtending Chord**  
   **Topic:** Homogenization  
   **Source PDF:** `Mathematics/Circles/Circles 1 Class Notes.pdf`  
   **Source page:** `Page 12`  
   **Concept:** Making $x^2+y^2=2$ homogeneous with $y - 2\sqrt{2}x = c$ and imposing $a + b = 0$!  
   **Question:** The pair of lines joining the origin to the intersections of $y = 2\sqrt{2}x + c$ and $x^2 + y^2 = 2$ are perpendicular if:  
   **Answer:** **$c^2 - 9 = 0$** (Option C)  
   **Solution:** Write $\frac{y - 2\sqrt{2}x}{c} = 1$. Homogenize: $x^2 + y^2 - \frac{2}{c^2}(y - 2\sqrt{2}x)^2 = 0$. Perpendicular condition $\text{coeff}(x^2) + \text{coeff}(y^2) = 0$: $\left(1 - \frac{16}{c^2}\right) + \left(1 - \frac{2}{c^2}\right) = 0 \implies 2 = \frac{18}{c^2} \implies c^2 - 9 = 0$.

2. **Q2 — Circumcircle of Tangent Triangle $\triangle OPQ$ (Diametric Shortcut)**  
   **Topic:** Diametric Form  
   **Source PDF:** `Mathematics/Circles/Circles 2 _ Class Notes.pdf`  
   **Source page:** `Page 18` — *JEE Main 2023*  
   **Concept:** Recognizing $\angle OPC = \angle OQC = 90^\circ$ immediately makes $OC$ the diameter of circumcircle $\triangle OPQ$!  
   **Question:** $OP$ and $OQ$ are tangents from origin $O(0, 0)$ to $x^2 + y^2 - 6x + 4y + 8 = 0$. If circumcircle of $\triangle OPQ$ passes through $(\alpha, 1/2)$, find $\alpha$.  
   **Answer:** **$\frac{5}{2}$** (Option C; also $\frac{1}{2}$ — check options!)  
   **Solution:** Circle centre $C = (3, -2)$. Circumcircle on diameter $OC$: $x(x - 3) + y(y + 2) = 0 \implies x^2 + y^2 - 3x + 2y = 0$. Put $y = \frac{1}{2}$: $\alpha^2 - 3\alpha + \frac{1}{4} + 1 = 0 \implies 4\alpha^2 - 12\alpha + 5 = 0 \implies (2\alpha - 5)(2\alpha - 1) = 0 \implies \alpha = \frac{5}{2}$ or $\frac{1}{2}$ (`Option C`: $\mathbf{5/2}$).

3. **Q3 — Mirror Image of a Circle**  
   **Topic:** Circle Reflection  
   **Source PDF:** `Mathematics/Circles/Circles 2 _ Class Notes.pdf`  
   **Source page:** `Page 11` — *JEE Mains 2023 (Apr-I)*  
   **Concept:** Dividing $5x^2 + 5y^2 - 10fx - 10gy + 36 = 0$ by $5$ before equating radius & reflected centre!  
   **Question:** Circle $C_1: x^2 + y^2 - 4x - 2y = a - 5$ reflects in line $y = 2x + 1$ to $C_2: 5x^2 + 5y^2 - 10fx - 10gy + 36 = 0$ of radius $r$. Find $a + r$.  
   **Answer:** **2**  
   **Solution:** Centre of $C_1$ is $(2, 1)$. Image of $(2, 1)$ in $2x - y + 1 = 0$: $\frac{x-2}{2} = \frac{y-1}{-1} = \frac{-2(4-1+1)}{5} = -\frac{8}{5} \implies (f, g) = \left(-\frac{6}{5}, \frac{13}{5}\right)$. Radius of $C_2$: $r^2 = f^2 + g^2 - \frac{36}{5} = \frac{36 + 169 - 180}{25} = \frac{25}{25} = 1 \implies r = 1$. Since $C_1$ has the same radius: $4 + 1 + (a - 5) = 1 \implies a = 1$. Thus $a + r = 1 + 1 = \mathbf{2}$.

4. **Q4 — Exactly Three Common Points with Coordinate Axes**  
   **Topic:** Intercepts & Special Cases  
   **Source PDF:** `Mathematics/Circles/Circles 3 _ Class Notes.pdf`  
   **Source page:** `Page 18` — *JEE Adv 2017*  
   **Concept:** Exhaustive 3-case check (touches $x$-axis, touches $y$-axis, **passes through $(0, 0)$**)!  
   **Question:** For how many values of $p$ do $x^2 + y^2 + 2x + 4y - p = 0$ and the coordinate axes share **exactly 3 common points**?  
   **Answer:** **2** ($p = -1$ and $p = 0$)  
   **Solution:** Here $g = 1, f = 2, c = -p$ (centre $(-1, -2)$):
   - Case 1 (touches $x$-axis): $f^2 = c \implies 4 = -p \implies p = -4$; check $g^2 > c \implies 1 > 4$ (**FALSE — REJECT!**).
   - Case 2 (touches $y$-axis): $g^2 = c \implies 1 = -p \implies \mathbf{p = -1}$; check $f^2 > c \implies 4 > 1$ (**TRUE ✓**).
   - Case 3 (passes through origin): $c = 0 \implies \mathbf{p = 0}$; cuts $x$-axis at $(0,0), (-2,0)$ and $y$-axis at $(0,0), (0,-4)$ (**3 distinct points ✓**!).
   Total valid values of $p$: **2**!

5. **Q5 — Inscribed Equilateral Triangle & Chord Length**  
   **Topic:** Radius, Centre & Chord  
   **Source PDF:** `Mathematics/Circles/Circles 3 _ Class Notes.pdf`  
   **Source page:** `Page 32` — *JEE Main 2026*  
   **Concept:** Combining $R = s/\sqrt{3}$ for equilateral triangle with chord length formula $L^2 = 4(R^2 - d^2)$!  
   **Question:** Centre of $x^2 + y^2 + 2gx + 2fy + 25 = 0$ lies in Q-I on $2x - y = 4$. Area of inscribed equilateral triangle is $27\sqrt{3}$. Find square of chord length on $x = 1$.  
   **Answer:** **80**  
   **Solution:** $\frac{\sqrt{3}}{4}s^2 = 27\sqrt{3} \implies s = 6\sqrt{3} \implies R = \frac{s}{\sqrt{3}} = 6$. So $g^2 + f^2 - 25 = 36 \implies g^2 + f^2 = 61$. Let centre be $(h, k)$ ($h, k > 0$): $k = 2h - 4$ and $h^2 + (2h-4)^2 = 61 \implies 5h^2 - 16h - 45 = 0 \implies (5h+9)(h-5) = 0 \implies h = 5,\; k = 6$. Distance from $(5, 6)$ to line $x = 1$ is $d = 4$. Chord length squared $= 4(R^2 - d^2) = 4(36 - 16) = \mathbf{80}$.

6. **Q6 — Orthocentre-to-Circumcircle Deduction**  
   **Topic:** Circle + Triangle Orthocentre  
   **Source PDF:** `Mathematics/Circles/Circles 2 _ Class Notes.pdf`  
   **Source page:** `Page 23` *(also `L03 p34`)* — *JEE Adv 2021*  
   **Concept:** Using the **reflection of orthocentre $H$ in any side lies on the circumcircle!**  
   **Question:** Two sides of $\triangle$ lie on $y = 0$ and $x + y + 1 = 0$, and orthocentre is $H(1, 1)$. Find the circumcircle equation.  
   **Answer:** **$x^2 + y^2 + x + 3y = 0$** (Option B)  
   **Solution:** Vertex $B$ is $(-1, 0)$ (intersection of the two given sides).
   - Reflection of $H(1, 1)$ in $y = 0$ is $H_1(1, -1)$ (lies on circumcircle!).
   - Reflection of $H(1, 1)$ in $x + y + 1 = 0$: $\frac{x-1}{1} = \frac{y-1}{1} = \frac{-2(3)}{2} = -3 \implies H_2(-2, -2)$ (lies on circumcircle!).
   - Test Option B ($x^2 + y^2 + x + 3y = 0$): at $(-1, 0)$: $1 - 1 = 0$ ✓; at $(1, -1)$: $1 + 1 + 1 - 3 = 0$ ✓; at $(-2, -2)$: $4 + 4 - 2 - 6 = 0$ ✓! *(30-second JEE Adv kill!!)*

7. **Q7 — Intercept on $x$-axis via Centre-Line Constraint**  
   **Topic:** General Form & Intercepts  
   **Source PDF:** `Mathematics/Circles/Circles 3 _ Class Notes.pdf`  
   **Source page:** `Page 21` — *JEE Main 2022*  
   **Concept:** Plugging $(6, 1)$ and $(-g, -f)$ into line condition to solve $g, c$ cleanly.  
   **Question:** If $x^2 + y^2 - 2gx + 6y - 19c = 0$ passes through $(6, 1)$ and its centre lies on $x - 2cy = 8$, find its $x$-axis intercept.  
   **Answer:** **$2\sqrt{23}$**  
   **Solution:** Centre is $(g, -3)$. On line: $g + 6c = 8 \implies g = 8 - 6c$. Passes through $(6, 1)$: $36 + 1 - 12g + 6 - 19c = 0 \implies 43 - 12(8 - 6c) - 19c = 0 \implies 53c = 53 \implies c = 1,\; g = 2$. Here constant term in standard form is $C = -19c = -19$. Thus $x$-intercept $= 2\sqrt{g^2 - C} = 2\sqrt{4 - (-19)} = \mathbf{2\sqrt{23}}$.

---

## C. Student-Trap Questions

| # | Topic | Source PDF & Page | Main Concept | Tricky Point & Common Wrong Approach | Correct Solution & Answer |
|---|---|---|---|---|---|
| T1 | Origin Case in 3 Common Points | `Circles 3 _ Class Notes.pdf`, `p18` | $x^2+y^2+2x+4y-p=0$ | Only checking tangency to $x$/$y$-axis (getting $1$ or $0$ valid $p$!) and forgetting $(0, 0)$! | Must test $p = 0$ too (cuts $x$-axis at $0, -2$ and $y$-axis at $0, -4$): **2 values** ($p = -1, 0$). |
| T2 | Leading Coefficient $\ne 1$ in $C_2$ | `Circles 2 _ Class Notes.pdf`, `p11` | $5x^2+5y^2-10fx-10gy+36=0$ | Plugging $c = 36$ directly into $\sqrt{f^2+g^2-c}$! | Divide by $5$ FIRST ($c = 36/5$) $\implies r = 1, a = 1, a+r = \mathbf{2}$! |
| T3 | Sign Trap Below $x$-Axis | `Circles 3 _ Class Notes.pdf`, `p19` (JEE Main 2025) | Circle below $x$-axis touching at $(a, 0)$ | Taking centre $(a, +r)$ instead of $(a, -r)$. | Below $x$-axis forces $y$-centre $-r < 0$, so coeff of $y$ is $\beta = +2r > 0$! |
| T4 | Constant Sign in Intercept Formula | `Circles 3 _ Class Notes.pdf`, `p21` | $x^2+y^2-2gx+6y-19c=0$ | Computing $2\sqrt{g^2 - c}$ with $+1$ instead of $C = -19c = -19$! | Match $+C$ in general form: $2\sqrt{4 - (-19)} = \mathbf{2\sqrt{23}}$! |
| T5 | Number of Tangents from Interior Point | `Circles 3 _ Class Notes.pdf`, `p28` | Point $(-1, 2)$ to $x^2+y^2+2x-4y+4=0$ | Guessing `2` without evaluating $S_1$! | $S_1 = 1 + 4 - 2 - 8 + 4 = -1 < 0$ (**inside**) $\implies \mathbf{0}$ tangents (Opt D)! |
| T6 | Reflection of $H$ in Sides | `Circles 2 _ Class Notes.pdf`, `p23` | Circumcircle of $\triangle$ with given $H$ | Computing all 3 vertices & solving a $3\times 3$ linear system (slow & error-prone!). | Reflect $H(1,1)$ across both given sides $\to$ instantly get 3 points on circumcircle (`Opt B`)! |

---

## D. Answer Key Summary
`Q1: c² - 9 = 0 (C)` · `Q2: 5/2 (C)` · `Q3: 2` · `Q4: 2` · `Q5: 80` · `Q6: x² + y² + x + 3y = 0 (B)` · `Q7: 2√23` · `T1: 2 (p=-1,0)` · `T2: 2` · `T3: centre (a,-r)` · `T4: 2√23` · `T5: 0` · `T6: B`.
