# Straight Lines — Important Questions

> **Subject:** Mathematics (Class 11 / JEE — TK Sir)  
> **Primary Sources:** `Mathematics/Straight Lines/Straight Lines 1–12` (`Straight Lines 9 _ Class Notes.pdf.pdf` verbatim), plus `Circles 1 Class Notes.pdf` (`p3–p12`)

---

## A. Important Concepts & Formulas Recap
- Euler line: $G$ divides $HO$ in $2:1$. Right triangle: $H =$ right-angle vertex, $O =$ hypotenuse midpoint.
- Foot/Image: $\frac{x-x_1}{a} = \frac{y-y_1}{b} = \frac{-k(ax_1+by_1+c)}{a^2+b^2}$ ($k=1, 2$).
- Parametric line: $(x_1 + r\cos\theta, y_1 + r\sin\theta)$ — distance along $\theta$!
- Acute/Obtuse bisectors: make **$c_1, c_2 > 0$**, then check sign of $a_1a_2 + b_1b_2$ (`+` gives obtuse if $>0$, acute if $<0$).
- Same-side optimization: min $PA+PB \to$ reflect $B$; max $|PA-PB| \to$ direct $AB \cap L$.
- POSL: $\perp \iff a + b = 0$; diagonal trick $(u-c)(v-d) - uv = 0$.

---

## B. Important Questions (Diverse Concepts & Tricks)

1. **Q1 — Rotation of a Line About a Fixed Point**  
   **Topic:** Slope & Rotation  
   **Source PDF:** `Mathematics/Straight Lines/Straight Lines 5 Class Notes.pdf`  
   **Source page:** `Page 35` *(also `L04 p21`)* — *JEE Main 2024 (30 Jan, Shift-I)*  
   **Concept:** Subtracting the clockwise rotation angle directly from inclination $\theta = 30^\circ$!  
   **Question:** A line through $A(9, 0)$ makes $30^\circ$ with $+x$-axis. It is rotated about $A$ by $15^\circ$ **clockwise**. Find its new equation.  
   **Answer:** **$\dfrac{y}{\sqrt{3}-2} + x = 9$** (Option A)  
   **Solution:** New inclination $= 30^\circ - 15^\circ = 15^\circ \implies m_{\text{new}} = \tan 15^\circ = 2 - \sqrt{3}$. Equation: $y = (2-\sqrt{3})(x - 9) \implies x - 9 = \frac{y}{2-\sqrt{3}} \implies x + \frac{y}{\sqrt{3}-2} = 9$.

2. **Q2 — Euler-Line Orthocentre Shortcut**  
   **Topic:** 4 Centres of a Triangle  
   **Source PDF:** `Mathematics/Straight Lines/Straight Lines 6 _ Class Notes.pdf`  
   **Source page:** `Page 14` — *JEE Main 2020*  
   **Concept:** Checking side-slope orthogonality / using Euler line $H = 3G - 2O$.  
   **Question:** Find the orthocentre of $\triangle ABC$ with vertices $A(-1, 7),\; B(-7, 1),\; C(5, -5)$.  
   **Answer:** **$(-3, 3)$** (Option A)  
   **Solution:** Centroid $G = \left(\frac{-1-7+5}{3}, \frac{7+1-5}{3}\right) = (-1, 1)$. Test circumcentre $O = (0, 0)$: $OA^2 = 1 + 49 = 50$, $OB^2 = 49 + 1 = 50$, $OC^2 = 25 + 25 = 50$! Since $O = (0, 0)$, **$H = 3G - 2O = (-3, 3)$** in 5 seconds!

3. **Q3 — Fixed Point of a Family of Lines**  
   **Topic:** Family of Lines (Converse)  
   **Source PDF:** `Mathematics/Straight Lines/Straight Lines 8  Class Notes.pdf`  
   **Source page:** `Page 20` — *JEE Main 2019 (Jan-I)*  
   **Concept:** Dividing constraint $3p + 2q + 4r = 0$ by $4$ to read concurrency point directly!  
   **Question:** Consider all lines $px + qy + r = 0$ with $3p + 2q + 4r = 0$. Which statement holds?  
   **Answer:** **All lines are concurrent at $\left(\frac{3}{4}, \frac{1}{2}\right)$** (Option B)  
   **Solution:** Divide by $4$: $p\left(\frac{3}{4}\right) + q\left(\frac{1}{2}\right) + r = 0$, so every line passes through **$\left(\frac{3}{4}, \frac{1}{2}\right)$**.

4. **Q4 — Parametric Distance Parallel to a Line**  
   **Topic:** Parametric Form  
   **Source PDF:** `Mathematics/Straight Lines/Straight Lines 9 _ Class Notes.pdf.pdf`  
   **Source page:** `Page 11` — *JEE Main 2024 (29 Jan, Shift-2)*  
   **Concept:** Walking along $\theta = 60^\circ$ (slope of $\sqrt{3}x - y + 1 = 0$) from $(2, 3)$!  
   **Question:** Find the distance of $(2, 3)$ from $2x - 3y + 28 = 0$ measured parallel to $\sqrt{3}x - y + 1 = 0$.  
   **Answer:** **$4 + 6\sqrt{3}$** (Option D)  
   **Solution:** Slope $= \sqrt{3} \implies \theta = 60^\circ$. Point at signed distance $r$: $(2 + \frac{r}{2},\; 3 + \frac{r\sqrt{3}}{2})$. Plug into $2x - 3y + 28 = 0$: $4 + r - 9 - \frac{3\sqrt{3}}{2}r + 28 = 0 \implies r\left(\frac{3\sqrt{3}-2}{2}\right) = 23 \implies r = \frac{46}{3\sqrt{3}-2} = \frac{46(3\sqrt{3}+2)}{27-4} = 2(3\sqrt{3}+2) = \mathbf{4 + 6\sqrt{3}}$.

5. **Q5 — Internal Angle Bisector via Angle Bisector Theorem**  
   **Topic:** Angle Bisector  
   **Source PDF:** `Mathematics/Straight Lines/Straight Lines 10 _ Class Notes.pdf`  
   **Source page:** `Page 28` — *JEE Main 2026 (24 Jan, Shift-1)*  
   **Concept:** Using $BD:DC = BA:BC$ instead of computing $\sqrt{a^2+b^2}$ twice!  
   **Question:** For $A(1, 0),\; B(2, -1),\; C(7/3, 4/3)$, if the bisector of $\angle ABC$ is $\alpha x + \beta y = 5$, find $\alpha^2 + \beta^2$.  
   **Answer:** **10**  
   **Solution:** $BA = \sqrt{1^2+1^2} = \sqrt{2}$; $BC = \sqrt{(1/3)^2 + (7/3)^2} = \frac{\sqrt{50}}{3} = \frac{5\sqrt{2}}{3}$. Ratio $BA : BC = 3 : 5$. Point $D$ dividing $AC$ internally in $3:5$: $D = \left(\frac{3(7/3)+5(1)}{8},\, \frac{3(4/3)+5(0)}{8}\right) = \left(\frac{3}{2},\, \frac{1}{2}\right)$. Line $BD$: slope $= \frac{1/2 - (-1)}{3/2 - 2} = -3 \implies y + 1 = -3(x - 2) \implies 3x + y = 5$. Thus $\alpha = 3, \beta = 1 \implies \alpha^2 + \beta^2 = \mathbf{10}$.

6. **Q6 — Minimum Time Reflection vs Max $|PA - PB|$**  
   **Topic:** Optimization  
   **Source PDF:** `Mathematics/Straight Lines/Straight Lines 11 _ Class Notes.pdf`  
   **Source page:** `Page 22` — *JEE Main 2021 (Sep)* *(and same-page max $|PA-PB|$ problem!)*  
   **Concept:** Reflecting $Q(0, 2)$ in $x$-axis to $Q'(0, -2)$ turns $PR + RQ$ into straight segment $PQ'$!  
   **Question:** A man walks from $P(-3, 4)$, touches the $x$-axis at $R$, and reaches $Q(0, 2)$ at constant speed in minimum time. Find $50\big((PR)^2 + (RQ)^2\big)$.  
   **Answer:** **1250**  
   **Solution:** Image of $Q(0, 2)$ in $x$-axis is $Q'(0, -2)$. Line $PQ'$: $y + 2 = -2x \implies$ cuts $x$-axis at $R(-1, 0)$. Now $PR^2 = (-3+1)^2 + 4^2 = 20$ and $RQ^2 = 1^2 + 2^2 = 5$. Thus $50(20 + 5) = 50 \times 25 = \mathbf{1250}$.

7. **Q7 — One-Line Parallelogram Diagonal & Parametric Sum of Angles**  
   **Topic:** POSL / Parametric Form  
   **Source PDF:** `Mathematics/Straight Lines/Straight Lines 12 _ Class Notes.pdf`  
   **Source page:** `Page 34` *(and `p36`, JEE Main 2026)* — *JEE Main 2021 (Sep)*  
   **Concept:** TK Sir's M-2 trick $(u-c)(v-d) - uv = 0$!  
   **Question:** Sides of a parallelogram are $2x+3y=0$, $2x+3y-5=0$, $3x-4y=0$, $3x-4y-3=0$. Find the diagonal **not** passing through $(0, 0)$.  
   **Answer:** **$21x - 11y - 15 = 0$** (Option D)  
   **Solution:** $(2x+3y-5)(3x-4y-3) - (2x+3y)(3x-4y) = 0 \implies -6x - 9y - 15x + 20y + 15 = 0 \implies -21x + 11y + 15 = 0 \implies \mathbf{21x - 11y - 15 = 0}$!

---

## C. Student-Trap Questions

| # | Topic | Source PDF & Page | Main Concept | Tricky Point & Common Wrong Approach | Correct Solution & Answer |
|---|---|---|---|---|---|
| T1 | Same vs Opposite Side Optimization | `Straight Lines 11 _ Class Notes.pdf`, `p15–p22` | Max $\|PA - PB\|$ for $A(5,2), B(3,4)$ on $3x+2y+10=0$ | Reflecting $B$ for max $\|PA-PB\|$ (confusing it with min $PA+PB$!). | Check signs of $A, B$ in $3x+2y+10$: $29 > 0$ and $27 > 0$ (**same side**!). So intersect line $AB$ ($x+y=7$) directly with $3x+2y+10=0 \implies P(h,k)$ lies on $x+y=7 \implies h+k = \mathbf{7}$! |
| T2 | Acute vs Obtuse Bisector Sign | `Straight Lines 10 _ Class Notes.pdf`, `p16–p21` | $3x-4y+7=0$ and $12x+5y-2=0$ | Applying $a_1a_2 + b_1b_2$ **before** making both constant terms positive! | Flip 2nd line to $-12x-5y+2=0$! Now $a_1a_2 + b_1b_2 = -36+20 = -16 < 0 \implies$ **`+` gives acute**: $11x-3y+9=0$ (`Opt B`, `p21`)! |
| T3 | Parallel Line Distance Matching | `Straight Lines 6 _ Class Notes.pdf` | $3x+4y=5$ vs $6x+8y=15$ | Using $\frac{\|5-15\|}{5} = 2$ without matching coefficients! | Halve 2nd line to $3x+4y=7.5$: $d = \frac{\|7.5-5\|}{5} = \mathbf{0.5}$! |
| T4 | Parametric Angle $\theta_1 + \theta_2$ | `Straight Lines 12 _ Class Notes.pdf`, `p36` (JEE Main 2026) | $\sin\theta + \cos\theta = \sqrt{3/2}$ | Solving two messy quadratics for $\theta_1, \theta_2$. | Symmetry of $\sin(\pi/2 - \theta) + \cos(\pi/2 - \theta) = \sin\theta + \cos\theta$ gives $\theta_1 + \theta_2 = \mathbf{\pi/2}$ (Opt A) immediately! |
| T5 | Homogenization Perpendicularity | `Circles 1 Class Notes.pdf`, `p12` | Line $y = 2\sqrt{2}x + c$ cuts $x^2+y^2=2$ subtending $90^\circ$ at origin | Plugging line into circle to solve messy intersection coords. | Homogenize: $x^2 + y^2 - 2\left(\frac{y-2\sqrt{2}x}{c}\right)^2 = 0$; set $a + b = 0 \implies 2 = \frac{16+2}{c^2} \implies \mathbf{c^2 - 9 = 0}$ (Opt C)! |
| T6 | Parallel Lines in Concurrency Det | `Straight Lines 9 _ Class Notes.pdf.pdf`, `p26` | $\Delta = 0$ | Assuming $\Delta = 0$ guarantees concurrency. | Always verify the lines are not parallel (2 slopes must differ)! |

---

## D. Answer Key Summary
`Q1: y/(√3-2) + x = 9` · `Q2: (-3, 3)` · `Q3: concurrent at (3/4, 1/2)` · `Q4: 4 + 6√3` · `Q5: 10` · `Q6: 1250` · `Q7: 21x - 11y - 15 = 0` · `T1: 7` · `T2: 11x - 3y + 9 = 0` · `T3: 0.5` · `T4: π/2` · `T5: c² - 9 = 0` · `T6: check slopes differ`.
