# Straight Lines — Short Notes

> **Subject:** Mathematics (Class 11 / JEE — Arjuna JEE 2.0 2027, TK Sir)  
> **Primary Source PDFs:** `Mathematics/Straight Lines/Straight Lines 1` through `12` (12 lectures, 448 pages)  
> **Note on source filename:** Lecture 09 is stored verbatim with a double extension: `Straight Lines 9 _ Class Notes.pdf.pdf`.  
> **Cross-chapter note:** `Circles 1 Class Notes.pdf` (`p3–p12`) teaches **Homogenization of Pair of Straight Lines (POSL)** (summarized here AND linked from `Circles`).

---

## 1. Coordinates, Areas, 4 Centres & Locus

**Sources:** `Straight Lines 1–3` (`L01 p7–p31`, `L02 p6–p28`, `L03 p3–p31`)

- **Distance & Section Formula:** Internal $\left(\frac{mx_2+nx_1}{m+n}, \frac{my_2+ny_1}{m+n}\right)$; external replaces $+$ by $-$.
- **Shoelace Area of Polygon (`L02 p6–p8`):** $\frac{1}{2}\big|(x_1 y_2 - y_1 x_2) + \dots + (x_n y_1 - y_n x_1)\big|$ — **ALWAYS list vertices in cyclic (CW or ACW) order!**
- **Four Centres of $\triangle ABC$:**
  - **Centroid $G$:** $\left(\frac{\sum x_i}{3}, \frac{\sum y_i}{3}\right)$ — same as centroid of medial triangle (`L03 p4`).
  - **Incentre $I$:** $\left(\frac{ax_1+bx_2+cx_3}{a+b+c}, \frac{ay_1+by_2+cy_3}{a+b+c}\right)$ ($a,b,c$ are opposite side lengths!).
  - **Circumcentre $O$:** equidistant from $A, B, C$ (intersection of perpendicular bisectors).
  - **Orthocentre $H$:** intersection of altitudes; **in a right triangle, $H =$ right-angle vertex and $O =$ midpoint of hypotenuse!**
- **Euler Line Shortcut (`L02 p24`, `L06 p14`):** In any non-equilateral triangle, $H, G, O$ are collinear and **$G$ divides $HO$ internally in ratio $2 : 1$** ($G = \frac{2O + H}{3}$)!
- **Orthocentric System (`L06 p19–p20`):** $\{A, B, C, H\}$ — orthocentre of any 3 points is the 4th point!

---

## 2. Forms of Lines, Angles, Distances & Image

**Sources:** `Straight Lines 4–7` (`L04 p6–p33`, `L05 p5–p35`, `L06 p5–p25`, `L07 p6–p25`)

- **Forms:** Slope-intercept $y=mx+c$; point-slope $y-y_1=m(x-x_1)$; intercept $\frac{x}{a}+\frac{y}{b}=1$; normal $x\cos\alpha+y\sin\alpha=p$ ($p>0$).
- **Acute angle between lines:** $\tan\theta = \left|\dfrac{m_1 - m_2}{1 + m_1 m_2}\right|$ *(watch vertical line $m = \infty$!)*.
- **Parallel / Perpendicular:** $m_1 = m_2$ / $m_1 m_2 = -1$ (quick normal flip: line $\perp$ to $ax + by + c = 0$ is $bx - ay + k = 0$).
- **Distance point $\to$ line:** $d = \dfrac{|ax_1 + by_1 + c|}{\sqrt{a^2 + b^2}}$.
- **Distance between parallel lines:** $d = \dfrac{|c_1 - c_2|}{\sqrt{a^2 + b^2}}$ (**MATCH $a, b$ coefficients first!**).
- **Foot of Perpendicular & Mirror Image (`L07 p6–p8`):**
  $$\frac{x - x_1}{a} = \frac{y - y_1}{b} = \frac{-k(ax_1 + by_1 + c)}{a^2 + b^2} \qquad \big(k = 1 \text{ for Foot},\;\; k = 2 \text{ for Image!}\big)$$
- **Light Reflection Trick (`L07 p11–p16`):** Incident ray from $A$ reflects off line $L$ to pass through $B \iff$ **Reflected ray passes through $A'$ (image of $A$ in $L$) and $B$!**

---

## 3. Family of Lines, Parametric Form & Concurrency

**Sources:** `Straight Lines 8–9` (`L08 p10–p35`, `L09 p7–p26`)

- **Family of Lines:** $L_1 + \lambda L_2 = 0$ passes through the intersection of $L_1 = 0$ and $L_2 = 0$.
  - **Converse (Fixed-Point Trick, `L08 p17–p23`):** Given $ax + by + c = 0$ with linear constraint $pa + qb + rc = 0$ ($r \ne 0$), divide by $r$ and compare to get fixed point **$\left(\frac{p}{r}, \frac{q}{r}\right)$**!
  - **Farthest line from point $Q$ (`L08 p28–p29`):** Line through fixed point $P$ farthest from $Q$ is **$\perp$ to $PQ$**!
- **Area of Parallelogram (`L08 p35`):** $\dfrac{|c_1 - c_2||d_1 - d_2|}{|a_1 b_2 - a_2 b_1|}$ (for $a_1x+b_1y+c_{1,2}=0$ and $a_2x+b_2y+d_{1,2}=0$).
- **Parametric Form (`L09 p7–p23`):**
  $$\frac{x - x_1}{\cos\theta} = \frac{y - y_1}{\sin\theta} = r \implies (x_1 + r\cos\theta,\; y_1 + r\sin\theta)$$
  Here **$|r|$ is the signed distance along inclination $\theta$**! *(Essential for "distance measured parallel to a given line" — `L09 p9–p12`!)*
- **Condition of Concurrency (`L09 p26`):** $\begin{vmatrix}a_1&b_1&c_1\\a_2&b_2&c_2\\a_3&b_3&c_3\end{vmatrix} = 0$ *(Note: also check for parallel lines — determinant $= 0$ too!).*

---

## 4. Position of Points, Angle Bisectors & Optimization

**Sources:** `Straight Lines 10–11` (`L10 p5–p28`, `L11 p6–p22`)

- **Same / Opposite Side:** $L(x_1, y_1)\cdot L(x_2, y_2) > 0$ (same side) vs $< 0$ (opposite sides).
- **Angle Bisectors (`L10 p16–p28`):** $\dfrac{a_1x+b_1y+c_1}{\sqrt{a_1^2+b_1^2}} = \pm\dfrac{a_2x+b_2y+c_2}{\sqrt{a_2^2+b_2^2}}$.
  - **Acute / Obtuse Bisector Rule (3 steps, `L10 p16–p17`):**
    1. Make **$c_1 > 0$ AND $c_2 > 0$** first!
    2. Compute sign of **$a_1 a_2 + b_1 b_2$**:
       - If $a_1 a_2 + b_1 b_2 > 0$: **`+` gives OBTUSE**, **`-` gives ACUTE** (and origin lies in obtuse angle!).
       - If $a_1 a_2 + b_1 b_2 < 0$: **`+` gives ACUTE**, **`-` gives OBTUSE** (and origin lies in acute angle!).
    *(Remember: both bisectors are always perpendicular to each other!)*
- **Optimization (`L11 p15–p22`):** For $A, B$ on the **same side** of line $L$ and $P \in L$:
  - **Min $(PA + PB)$:** Take image $B'$ of $B$ in $L$; $P = L \cap AB'$.
  - **Max $|PA - PB|$:** Simply take $P = L \cap AB$ directly (no reflection needed!).
  *(If $A, B$ are on **opposite sides**, roles swap: min $PA+PB$ is $L \cap AB$; max $|PA-PB|$ is $L \cap AB'$!)*

---

## 5. Shifting of Origin & Pair of Straight Lines (POSL)

**Sources:** `Straight Lines 11–12` (`L11 p6–p14`, `L12 p5–p36`), `Circles 1 Class Notes.pdf` (`p3–p12`)

- **Shifting Origin to $(h, k)$:** Substitute $x = X + h,\; y = Y + k$ (new coordinates of $(x_0, y_0)$ are $(x_0 - h, y_0 - k)$!).
- **Homogeneous POSL $ax^2 + 2hxy + by^2 = 0$ (`L12 p15–p29`):**
  - Always passes through $(0, 0)$! $m_1 + m_2 = -\frac{2h}{b}$, $m_1 m_2 = \frac{a}{b}$.
  - Real & distinct ($h^2 > ab$) · parallel/coincident ($h^2 = ab$) · imaginary ($h^2 < ab$).
  - **Perpendicular condition:** $\mathbf{a + b = 0}$ (`coeff of x² + coeff of y² = 0`!).
  - Angle between lines: $\tan\theta = \left|\dfrac{2\sqrt{h^2 - ab}}{a + b}\right|$.
  - Combined angle bisectors: $\dfrac{x^2 - y^2}{a - b} = \dfrac{xy}{h}$.
- **General 2nd-degree equation:** Represents POSL iff $\Delta = abc + 2fgh - af^2 - bg^2 - ch^2 = 0$ (and $h^2 \ge ab$ for real lines).
  - Distance between parallel pair: $2\sqrt{\dfrac{g^2 - ac}{a(a+b)}}$.
- **Homogenization (`Circles 1 p3–p12`):** To get the POSL joining $(0, 0)$ to intersections of curve $ax^2+2hxy+by^2+2gx+2fy+c=0$ and line $lx+my=n$, make **every** term degree 2 by multiplying linear terms by $\left(\frac{lx+my}{n}\right)$ and constant $c$ by $\left(\frac{lx+my}{n}\right)^2$!

### **SHORT TRICK — Parallelogram Diagonal in One Line (`L12 p34`, JEE Main 2021)**
Given opposite pairs $u = 0, u - c = 0$ and $v = 0, v - d = 0$ (where $A = (u=0, v=0)$ is the origin):
- The diagonal **NOT** passing through $A$ (joining $B$ and $D$) is simply:
  $$\mathbf{(u - c)(v - d) - u v = 0}$$
  The quadratic terms $uv$ cancel out completely, leaving the linear equation of diagonal $BD$ directly!
