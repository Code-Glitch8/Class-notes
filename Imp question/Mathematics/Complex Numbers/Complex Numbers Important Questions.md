# Complex Numbers — Important Questions

> **Subject:** Mathematics (Class 11 / JEE — TK Sir)  
> **Primary Sources:** `Mathematics/Complex Numbers/Complex Number-I 01–06` (6 lectures, 229 pages)

---

## A. Important Concepts & Formulas Recap
- $|z|^2 = z\bar{z}$; when $|z| = 1$, replace $\bar{z} = 1/z$!
- Purely real $\iff z = \bar{z}$; purely imaginary $\iff z + \bar{z} = 0$ ($z \ne 0$).
- $\operatorname{Arg}(z) \in (-\pi, \pi]$; $\arg(z_1 z_2) = \arg z_1 + \arg z_2 + 2k\pi$.
- Cube roots of unity: $1+\omega+\omega^2=0$, $\omega^3=1$, roots of $x^2-x+1=0$ are $-\omega, -\omega^2$.
- DMT: $x + 1/x = 2\cos A \implies x^n + 1/x^n = 2\cos(nA)$.
- $i^i = e^{-\pi/2}$ (principal value is purely real!).

---

## B. Important Questions (Diverse Concepts & Tricks)

1. **Q1 — Solving $|z| + z = a + ib$**  
   **Topic:** Modulus & Equality of Complex Numbers  
   **Source PDF:** `Mathematics/Complex Numbers/Complex Number-I 02 Class Notes.pdf`  
   **Source page:** `Page 30` *(also `L03 p5`, `L02 p33`)*  
   **Concept:** Equating imaginary part FIRST gives $y$ directly, avoiding messy radicals!  
   **Question:** If $|z| + z = 3 + i$, find $|z|$.  
   **Answer:** **$\frac{5}{3}$** (Option B)  
   **Solution:** Put $z = x + iy$: $(\sqrt{x^2+y^2} + x) + iy = 3 + i \implies y = 1$ and $\sqrt{x^2+1} = 3 - x$ ($x \le 3$). Square: $x^2 + 1 = 9 - 6x + x^2 \implies x = \frac{4}{3} \le 3$. Thus $|z| = 3 - x = 3 - \frac{4}{3} = \mathbf{\frac{5}{3}}$.

2. **Q2 — Polygon Area from $\bar{z} = iz^2$**  
   **Topic:** Conjugate Equation & Geometry  
   **Source PDF:** `Mathematics/Complex Numbers/Complex Number-I 04 Class Notes.pdf`  
   **Source page:** `Page 4` *(also `L03 p29`)* — *JEE Main 2022*  
   **Concept:** Taking modulus immediately gives $|z| = 0$ or $|z| = 1$; non-real roots form an equilateral triangle!  
   **Question:** Find the area of the polygon formed by the **non-real** roots of $\bar{z} = iz^2$.  
   **Answer:** **$\frac{3\sqrt{3}}{4}$** (Option A)  
   **Solution:** Put $z = x + iy$: $x - iy = i(x^2 - y^2 + 2ixy) = -2xy + i(x^2 - y^2)$.
   - Real: $x(1 + 2y) = 0 \implies x = 0$ or $y = -\frac{1}{2}$.
   - If $x = 0$: $-y = -y^2 \implies y = 0$ (real!) or $y = 1$ ($z_1 = i$).
   - If $y = -\frac{1}{2}$: $\frac{1}{2} = x^2 - \frac{1}{4} \implies x = \pm\frac{\sqrt{3}}{2}$ ($z_{2,3} = \pm\frac{\sqrt{3}}{2} - \frac{i}{2}$).
   These 3 vertices lie on the unit circle at $120^\circ$ spacing (equilateral triangle of side $\sqrt{3}$). Area $= \frac{\sqrt{3}}{4}(\sqrt{3})^2 = \mathbf{\frac{3\sqrt{3}}{4}}$.

3. **Q3 — Unit-Circle Conjugate Substitution ($\bar{z} = 1/z$)**  
   **Topic:** Modulus + Unit Circle  
   **Source PDF:** `Mathematics/Complex Numbers/Complex Number-I 04 Class Notes.pdf`  
   **Source page:** `Page 9` — *JEE Mains 2025 (23 Jan, Shift-2)*  
   **Concept:** Replacing $\bar{z} = 1/z$ turns the modulus equation into a degree-8 polynomial!  
   **Question:** Find the number of complex numbers $z$ satisfying $|z| = 1$ and $\left|\frac{z}{\bar{z}} + \frac{\bar{z}}{z}\right| = 1$.  
   **Answer:** **8**  
   **Solution:** With $|z| = 1$, $\bar{z} = 1/z$, so $|z^2 + z^{-2}| = 1$. Square via $w\bar{w} = |w|^2$: since $\overline{z^2 + z^{-2}} = z^{-2} + z^2$, we get $(z^2 + z^{-2})^2 = 1 \implies z^2 + z^{-2} = \pm 1 \implies z^4 \mp z^2 + 1 = 0$. Using $z^4 = e^{\pm i\pi/3}$ or $e^{\pm i2\pi/3}$ (all have modulus $1$!), wait: $z^2 = e^{\pm i\pi/3}$ (2 roots each $\to$ 4) OR $z^2 = e^{\pm i2\pi/3}$ (2 roots each $\to$ 4). All **8** roots are distinct and satisfy $|z| = 1$!

4. **Q4 — Polar Rotation & Triangle Area**  
   **Topic:** Polar Form & Argument  
   **Source PDF:** `Mathematics/Complex Numbers/Complex Number-I 04 Class Notes.pdf`  
   **Source page:** `Page 27` *(solved `L05 p6`)* — *JEE Main 2021 (18 March, Shift-2)*  
   **Concept:** Recognizing $\arg z - \arg w = \frac{\pi}{2}$ means $\triangle Ozw$ is **right-angled at $O$**!  
   **Question:** Let $w = 1 - \sqrt{3}i$, $|zw| = 1$, and $\arg(z) - \arg(w) = \frac{\pi}{2}$. Find the area of $\triangle Ozw$.  
   **Answer:** **$\frac{1}{2}$** (Option B)  
   **Solution:** Area $= \frac{1}{2}|z||w|\sin\left(\frac{\pi}{2}\right) = \frac{1}{2}(1)(1) = \mathbf{\frac{1}{2}}$! *(Zero coordinate calculation needed!!)*

5. **Q5 — High Power of Complex Quadratic Roots (Polar Form)**  
   **Topic:** Polar / Euler Form  
   **Source PDF:** `Mathematics/Complex Numbers/Complex Number-I 05 Class Notes.pdf`  
   **Source page:** `Page 10` *(also `L04 p30`)* — *JEE Main 2026*  
   **Concept:** Turning roots of $z^2 + \sqrt{6}iz - 3 = 0$ into $\sqrt{3}\,e^{-i\pi/4}, \sqrt{3}\,e^{-3i\pi/4}$!  
   **Question:** Let $S = \{z \in \mathbb{C} : z^2 + \sqrt{6}iz - 3 = 0\}$. Find $\sum_{z \in S} z^8$.  
   **Answer:** **162**  
   **Solution:** $z = \frac{-\sqrt{6}i \pm \sqrt{-6+12}}{2} = \frac{\pm\sqrt{6} - i\sqrt{6}}{2} = \sqrt{3}\,e^{-i\pi/4}$ or $\sqrt{3}\,e^{-3i\pi/4}$. Raising to the 8th power: $z^8 = (\sqrt{3})^8 e^{-2\pi i} = 81$ and $(\sqrt{3})^8 e^{-6\pi i} = 81$. Sum $= 81 + 81 = \mathbf{162}$.

6. **Q6 — Number of Distinct Roots of Conjugate Quadratic**  
   **Topic:** Conjugate Equations  
   **Source PDF:** `Mathematics/Complex Numbers/Complex Number-I 02 Class Notes.pdf`  
   **Source page:** `Page 31` *(solved `L03 p11`)* — *JEE Adv 2022*  
   **Concept:** Separating real & imaginary parts of $\bar{z} - z^2 = i(\bar{z} + z^2)$ via $\bar{z}(1-i) = z^2(1+i) \implies \bar{z} = i z^2$!  
   **Question:** Find the number of distinct complex roots of $\bar{z} - z^2 = i(\bar{z} + z^2)$.  
   **Answer:** **4**  
   **Solution:** Rearrange: $\bar{z}(1-i) = z^2(1+i) \implies \bar{z} = \frac{1+i}{1-i}z^2 = iz^2$ (the EXACT same equation as Q2!). Solutions are $z = 0$, $z = i$, and $z = \pm\frac{\sqrt{3}}{2} - \frac{i}{2}$ — **4 distinct roots** (counting $z=0$ too, unlike Q2 which excluded real roots!).

7. **Q7 — Log Modulus Inequality**  
   **Topic:** Modulus + Basic Math Log  
   **Source PDF:** `Mathematics/Complex Numbers/Complex Number-I 02 Class Notes.pdf`  
   **Source page:** `Page 34` — *JEE Mains 2021 (March)*  
   **Concept:** Base $\frac{1}{\sqrt{2}} < 1$ flips inequality into a quadratic in $r = |z| \ge 0$!  
   **Question:** If $|z| \ne 1$ and $\log_{1/\sqrt{2}}\!\left(\frac{|z|+11}{(|z|-1)^2}\right) \le 2$, find the largest value of $|z|$.  
   **Answer:** **7**  
   **Solution:** Flip sign: $\frac{r+11}{(r-1)^2} \ge \left(\frac{1}{\sqrt{2}}\right)^2 = \frac{1}{2}$. Multiply by $2(r-1)^2 > 0$: $2r + 22 \ge r^2 - 2r + 1 \implies r^2 - 4r - 21 \le 0 \implies (r-7)(r+3) \le 0$. With $r \ge 0, r \ne 1$: max $r = \mathbf{7}$.

---

## C. Student-Trap Questions

| # | Topic | Source PDF & Page | Main Concept | Tricky Point & Common Wrong Approach | Correct Solution & Answer |
|---|---|---|---|---|---|
| T1 | Counting $z = 0$ (Real vs All Roots) | `Complex Number-I 02 p31` vs `04 p4` | $\bar{z} = iz^2$ | Answering `3` for total roots (forgetting $z = 0$), or including $z = 0$ when asked for **non-real** roots! | Total distinct roots $= \mathbf{4}$; non-real roots $= \mathbf{3}$ (equilateral triangle area $\frac{3\sqrt{3}}{4}$). |
| T2 | Conjugate Real-Part Condition for $\bar{z}$ | `Complex Number-I 02 p25` | $\frac{3+2i\sin\theta}{1-2i\sin\theta}$ purely imaginary | Ignoring sign of $\theta$ or forgetting $1 - 4\sin^2\theta = 0$ gives **all** quadrants ($\sin\theta = \pm 1/2$)! | Check `p25` ($z + \bar{z} = 0$): $3 - 4\sin^2\theta = 0 \implies \sin\theta = \pm\frac{\sqrt{3}}{2}$ (watch whether $\cos$ or $\sin$!). |
| T3 | Principal Argument Quadrant | `Complex Number-I 05 Class Notes.pdf`, `p4` | $\arg(-5)$ | Writing $\arg(-5) = 0$ or $-\pi$ instead of $+\pi$! | Principal argument lies in $(-\pi, \pi]$: $\arg(-5) = \mathbf{+\pi}$! |
| T4 | $x^2 - x + 1 = 0$ vs $x^2 + x + 1 = 0$ | `Complex Number-I 05–06` | Cube roots of unity sign | Setting roots of $x^2 - x + 1 = 0$ equal to $\omega, \omega^2$! | Roots of $x^2 - x + 1 = 0$ are **$-\omega, -\omega^2$** (so $x^3 = -1$, NOT $+1$!). |
| T5 | DMT on $(\sin\theta + i\cos\theta)^n$ | `Complex Number-I 06 Class Notes.pdf`, `p15–p25` | Non-standard polar form | Writing $\sin(n\theta) + i\cos(n\theta)$! | First convert to $\cos(\frac{\pi}{2}-\theta) + i\sin(\frac{\pi}{2}-\theta)$, THEN multiply angle by $n$! |
| T6 | $|z_1 + z_2|$ vs $|z_1| + |z_2|$ & $i^i$ | `Complex Number-I 05 Class Notes.pdf`, `p12` | Simplifying $i^i$ | Thinking $i^i$ is imaginary or $-1$. | $i^i = (e^{i\pi/2})^i = \mathbf{e^{-\pi/2}}$ (purely real!). |

---

## D. Answer Key Summary
`Q1: 5/3` · `Q2: 3√3/4` · `Q3: 8` · `Q4: 1/2` · `Q5: 162` · `Q6: 4` · `Q7: 7` · `T1: 4 vs 3` · `T2: z+z̄=0` · `T3: +π` · `T4: -ω, -ω²` · `T5: convert to cos+i sin first` · `T6: e^(-π/2)`.
