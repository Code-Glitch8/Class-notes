# Scalars and Vectors — Important Questions

> **Subject:** Physics (Class 11 / JEE — Arjuna JEE 2.0 2027, RY Sir)  
> **Primary Sources:**
> - `Physics/Scalars and Vectors/Scalars and Vectors 01 _ Class Notes.pdf` through `06 Class Notes.pdf` (6 lectures, 172 pages)
> - `Physics/Top Relevant PYQs/Top Relevant PYQ's of JEE Mains  Vector.pdf` (16 pages — 25 PYQs)
> - Cross-chapter solutions: `Physics/Motion in a Plane/Motion in a Plane 01 Class Notes.pdf` (`p5–p16`)
>
> **RY Exclusive Alert:** Featured shortcut **`RY Exclusive`** (`Scalars and Vectors 04 _ Class Notes.pdf`, `Page 6`) — perpendicular minimum-vector rule!

---

## SECTION 1 — Topic-Wise Quick Revision Sheet

### Topic 1: Fundamentals, Addition, Subtraction & Polygon Law
- **Angle $\theta \in [0^\circ, 180^\circ]$:** Place vectors **tail-to-tail** or **head-to-head**.
- **Triangle/Parallelogram:** $R = \sqrt{a^2+b^2+2ab\cos\theta}$, $|\vec{A}-\vec{B}| = \sqrt{A^2+B^2-2AB\cos\theta}$, $|a-b|\le R\le a+b$.
- **Equal magnitudes ($F_1=F_2=F_0$):** $|\vec{F}_1+\vec{F}_2| = 2F_0\cos(\theta/2)$, $|\vec{F}_1-\vec{F}_2| = 2F_0\sin(\theta/2)$, $\alpha = \theta/2$.
- **Zero-resultant test (3 vectors $a\le b\le c$):** Possible iff $a + b \ge c$.
- **Polygon law:** Closed cyclic loop $\implies \vec{0}$. Regular $n$-gon center vectors sum to $\vec{0}$.
- **★ `RY Exclusive` (`Vec 04 p6`):** Fixed $|\vec{a}|$ and fixed angle $\alpha$ between $\vec{R}=\vec{a}+\vec{b}$ and $\vec{a}$ $\implies$ minimum $|\vec{b}|$ happens when **$\vec{b} \perp \vec{R}$**: $|\vec{b}|_{\min} = |\vec{a}|\sin\alpha$, $|\vec{R}| = |\vec{a}|\cos\alpha$.

### Topic 2: Resolution, 3D Direction Cosines & Dot Product
- **3D cosines:** $\cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1 \iff \sin^2\alpha + \sin^2\beta + \sin^2\gamma = 2$.
- **Dot product:** $\vec{A}\cdot\vec{B} = AB\cos\theta = A_x B_x + A_y B_y + A_z B_z$. ($\perp \iff \vec{A}\cdot\vec{B}=0$; parallel $\iff \frac{A_x}{B_x}=\frac{A_y}{B_y}=\frac{A_z}{B_z}$.)
- **Projections:** Scalar $A_\parallel = \frac{\vec{A}\cdot\vec{B}}{B}$; Vector $\vec{A}_\parallel = \left(\frac{\vec{A}\cdot\vec{B}}{B^2}\right)\vec{B}$; Perp $\vec{A}_\perp = \vec{A} - \vec{A}_\parallel$.
- **Traps:** Parallel $\nRightarrow$ equal; $\vec{0}$ has undefined direction; sign ambiguity $\cos\beta = \pm\sqrt{\dots}$ gives supplementary angles.

---

## SECTION 2 — Four Unique Important Questions per Topic

### Topic 1: Addition, Subtraction, Polygon Law & `RY Exclusive`

**Question 1**  
**Topic:** Minimum Vector Magnitude (`RY Exclusive`)  
**Difficulty:** Medium  
**Concept tested:** Geometric minimization using perpendicular distance from point to line  
**Original source PDF:** `Physics/Scalars and Vectors/Scalars and Vectors 04 _ Class Notes.pdf`  
**Original PDF page:** `Page 5` (Q3; `RY Exclusive` solution on `Page 6`; originally `Vec 03 p26` HW-03)  
**Why this question matters:** Replaces painful trig differentiation/denominator maximization with a 5-second right triangle.  
**Question:** Two vectors $\vec{a}$ and $\vec{b}$ satisfy $|\vec{a}| = 5\text{ N}$, and their resultant $\vec{R} = \vec{a} + \vec{b}$ makes an angle of $37^\circ$ with $\vec{a}$. Find the minimum possible magnitude of $\vec{b}$ and the corresponding magnitude of $\vec{R}$.  
**Answer:** $|\vec{b}|_{\min} = 3\text{ N}$, $|\vec{R}| = 4\text{ N}$ (Option 2)  
**Explanation and solution:** Drop a perpendicular from the head of $\vec{a}$ onto the line of $\vec{R}$ (at $37^\circ$). Shortest segment occurs when $\vec{b}_{\min} \perp \vec{R}$, giving $|\vec{b}|_{\min} = 5\sin 37^\circ = 3\text{ N}$ and $|\vec{R}| = 5\cos 37^\circ = 4\text{ N}$.

**Question 2**  
**Topic:** Equal-Magnitude Sum vs Difference Ratio  
**Difficulty:** Medium  
**Concept tested:** Half-angle shortcut $|\vec{A}+\vec{B}| / |\vec{A}-\vec{B}| = \cot(\theta/2)$  
**Original source PDF:** `Physics/Top Relevant PYQs/Top Relevant PYQ's of JEE Mains  Vector.pdf`  
**Original PDF page:** `Page 2` (Q1; Answer Key `Page 8`, Solution `Page 9`)  
**Why this question matters:** Direct parametric JEE Main PYQ testing rapid conversion between half-angle $\cot(\theta/2)=n$ and $\cos\theta$ (or $\sin\theta$).  
**Question:** Two vectors $\vec{A}$ and $\vec{B}$ have equal magnitude. If $|\vec{A}+\vec{B}| = n|\vec{A}-\vec{B}|$, find the angle $\theta$ between $\vec{A}$ and $\vec{B}$.  
**Answer:** $\cos^{-1}\!\left(\dfrac{n^2 - 1}{n^2 + 1}\right)$ (Option 3 — note PYQ p2 prints $\cos^{-1}[(n^2-1)/(n^2+1)]$)  
**Explanation and solution:** $\frac{2a\cos(\theta/2)}{2a\sin(\theta/2)} = n \implies \tan(\theta/2) = \frac{1}{n}$. Using $\cos\theta = \frac{1-\tan^2(\theta/2)}{1+\tan^2(\theta/2)} = \frac{1 - 1/n^2}{1 + 1/n^2} = \frac{n^2-1}{n^2+1}$.

**Question 3**  
**Topic:** Regular Polygon Vector Symmetry  
**Difficulty:** Medium  
**Concept tested:** Shifting origin to polygon center + cyclic zero sum  
**Original source PDF:** `Physics/Top Relevant PYQs/Top Relevant PYQ's of JEE Mains  Vector.pdf`  
**Original PDF page:** `Page 2` (Q2; Answer Key `Page 8`, Solution `Page 9`)  
**Why this question matters:** Adding 7 vectors directly by coordinates is hopeless; symmetry collapses all 7 into $8\vec{AO}$.  
**Question:** In a regular octagon $ABCDEFGH$ centered at $O$, if $\vec{AO} = 2\hat{i} + 6\hat{j} - 4\hat{k}$, find $\vec{AB}+\vec{AC}+\vec{AD}+\vec{AE}+\vec{AF}+\vec{AG}+\vec{AH}$.  
**Answer:** $16\hat{i} + 48\hat{j} - 32\hat{k}$ (Option 2)  
**Explanation and solution:** Write each $\vec{AK} = \vec{AO} + \vec{OK}$. Sum $= 7\vec{AO} + (\vec{OB}+\dots+\vec{OH})$. Since $\vec{OA}+\vec{OB}+\dots+\vec{OH}=\vec{0}$, the bracket $= -\vec{OA} = \vec{AO}$. Total $= 8\vec{AO} = 16\hat{i} + 48\hat{j} - 32\hat{k}$.

**Question 4**  
**Topic:** Unequal Vectors Resultant Angle (Inverse Problem)  
**Difficulty:** Medium  
**Concept tested:** Solving $R = \max(F_1, F_2)$ for obtuse angle $\theta$  
**Original source PDF:** `Physics/Top Relevant PYQs/Top Relevant PYQ's of JEE Mains  Vector.pdf`  
**Original PDF page:** `Page 4` (Q9; Answer Key `Page 8`)  
**Why this question matters:** Students expect $R$ to exceed the larger force; obtaining $R = 3F$ forces $\theta$ to be obtuse.  
**Question:** Two forces $F_1$ and $F_2$ have magnitudes $F$ and $3F$, and their resultant has magnitude $3F$. If the angle between them is $\cos^{-1}(-1/n)$ (check sign: `p4` prints $\cos^{-1}(1/n)$), find $|n|$.  
**Answer:** $|n| = 6$ (angle $\theta = \cos^{-1}(-1/6)$)  
**Explanation and solution:** $(3F)^2 = F^2 + (3F)^2 + 2(F)(3F)\cos\theta \implies 0 = F^2 + 6F^2\cos\theta \implies \cos\theta = -1/6$, so $|n| = 6$.

---

### Topic 2: Resolution, 3D Direction Cosines & Dot Product

**Question 5**  
**Topic:** 3D Direction Cosines (Dual-Sign Case)  
**Difficulty:** Medium  
**Concept tested:** Using $\cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1$ with $\pm$ square root  
**Original source PDF:** `Physics/Scalars and Vectors/Scalars and Vectors 05 Class Notes.pdf`  
**Original PDF page:** `Page 14` (Q6)  
**Why this question matters:** Tests missing the obtuse angle ($135^\circ$) alongside the acute angle ($45^\circ$).  
**Question:** A vector $\vec{R}$ of magnitude $10\text{ N}$ makes $\alpha = 60^\circ$ with the $x$-axis and $\beta = 60^\circ$ with the $y$-axis. Find the possible angle(s) $\gamma$ with the $z$-axis.  
**Answer:** $\gamma = 45^\circ$ or $135^\circ$  
**Explanation and solution:** $\cos^2 60^\circ + \cos^2 60^\circ + \cos^2\gamma = 1 \implies \frac{1}{4}+\frac{1}{4}+\cos^2\gamma = 1 \implies \cos\gamma = \pm\frac{1}{\sqrt{2}} \implies \gamma = 45^\circ$ or $135^\circ$.

**Question 6**  
**Topic:** Vector Projection (Component Along Another Vector)  
**Difficulty:** Easy  
**Concept tested:** Vector vs scalar projection formula  
**Original source PDF:** `Physics/Top Relevant PYQs/Top Relevant PYQ's of JEE Mains  Vector.pdf`  
**Original PDF page:** `Page 4` (Q12; Answer Key `Page 8`)  
**Why this question matters:** Options deliberately mix unit-vector normalization errors ($\frac{1}{\sqrt{2}}$ vs $\frac{1}{2}$ vs $1$).  
**Question:** Find the vector projection of $\vec{A} = \hat{i}+\hat{j}+\hat{k}$ on $\vec{B} = \hat{i}+\hat{j}$.  
**Answer:** $\hat{i} + \hat{j}$ (Option 4)  
**Explanation and solution:** $\vec{A}_\parallel = \left(\frac{\vec{A}\cdot\vec{B}}{|\vec{B}|^2}\right)\vec{B} = \frac{1+1+0}{1^2+1^2}(\hat{i}+\hat{j}) = \frac{2}{2}(\hat{i}+\hat{j}) = \hat{i}+\hat{j}$.

**Question 7**  
**Topic:** Dot Product Algebraic Expansion  
**Difficulty:** Medium  
**Concept tested:** Finding $\vec{A}_1\cdot\vec{A}_2$ from $|\vec{A}_1+\vec{A}_2|$ before expanding a bilinear product  
**Original source PDF:** `Physics/Top Relevant PYQs/Top Relevant PYQ's of JEE Mains  Vector.pdf`  
**Original PDF page:** `Page 7` (Q24; Answer Key `Page 8`)  
**Why this question matters:** Classic multi-step JEE Main dot-product manipulation with negative cross term.  
**Question:** Given $|\vec{A}_1| = 3$, $|\vec{A}_2| = 5$, and $|\vec{A}_1 + \vec{A}_2| = 5$, evaluate $(2\vec{A}_1 + 3\vec{A}_2)\cdot(3\vec{A}_1 - 2\vec{A}_2)$.  
**Answer:** $-118.5$ (Option 3)  
**Explanation and solution:** Square $|\vec{A}_1+\vec{A}_2|^2 = 9 + 25 + 2\vec{A}_1\cdot\vec{A}_2 = 25 \implies \vec{A}_1\cdot\vec{A}_2 = -4.5$. Expanding: $6|\vec{A}_1|^2 + 5\vec{A}_1\cdot\vec{A}_2 - 6|\vec{A}_2|^2 = 6(9) + 5(-4.5) - 6(25) = 54 - 22.5 - 150 = -118.5$.

**Question 8**  
**Topic:** 3D Geometry + Cube Face Centers  
**Difficulty:** Medium  
**Concept tested:** Relative position vector $\vec{r}_2 - \vec{r}_1$ from geometric coordinates  
**Original source PDF:** `Physics/Top Relevant PYQs/Top Relevant PYQ's of JEE Mains  Vector.pdf`  
**Original PDF page:** `Page 5` (Q18; Answer Key `Page 8`)  
**Why this question matters:** Tests visualizing 3D face centers and taking *final minus initial* without flipping sign.  
**Question:** In a cube of side $a$, find the vector from the center of face $ABOD$ (in the $xz$-plane, or $xy$-plane — `p5` fig gives center $(a/2, 0, a/2)$ vs $(a/2, a/2, 0)$) to the center of face $BEFO$. *(Matches Option 2 in Answer Key `p8`.)*  
**Answer:** $\dfrac{a}{2}(\hat{j} - \hat{i})$ (Option 2 — verify face labels against diagram on `PYQ Vector p5`!)  
**Explanation and solution:** Subtract coordinates of initial face center from final face center: $\vec{r}_{2} - \vec{r}_{1} = \left(0, \frac{a}{2}, \frac{a}{2}\right) - \left(\frac{a}{2}, 0, \frac{a}{2}\right) = \frac{a}{2}(\hat{j} - \hat{i})$.

---

## SECTION 3 — Conceptual & Tricky Questions (4–5 per Topic)

### Topic 1: Fundamentals, Addition & Polygon Law

1. **Q-C1** | **Source:** `Scalars and Vectors 02 Class Notes.pdf`, `Page 7` (T/F trap)  
   **Concept:** Parallel vs equal vectors.  
   **Question:** True or False: (a) *"All parallel vectors are equal vectors."* (b) *"All equal vectors are parallel vectors."*  
   **Why students get it wrong:** Treating "same direction" as sufficient for vector equality.  
   **Answer:** (a) **False** (magnitudes or physical units may differ); (b) **True** (equality guarantees same direction, $\theta = 0^\circ$).

2. **Q-C2** | **Source:** `Top Relevant PYQ's of JEE Mains  Vector.pdf`, `Page 2` (Q3, Assertion-Reason; Answer Key `Page 8`, Sol `Page 9`)  
   **Concept:** Closed polygon law trap vs open arc.  
   **Question:** Assertion A: If $A, B, C, D$ divide a semicircle centered at $O$ into 3 equal arcs, then $\vec{AB}+\vec{AC}+\vec{AD} = 4\vec{AO}+\vec{OB}+\vec{OC}$. Reason R: Polygon law gives $\vec{AB}+\vec{BC}+\vec{CD}+\vec{DA} = 2\vec{AO}$.  
   **Why students get it wrong:** Misremembering closed polygon sum as $2\vec{AO}$ instead of $\vec{0}$.  
   **Answer:** **A is correct, R is NOT correct** (Option 1).  
   **Reasoning:** Rewrite $\vec{AB}+\vec{AC}+\vec{AD} = 3\vec{AO} + (\vec{OB}+\vec{OC}+\vec{OD})$. Since $D$ is diametrically opposite $A$, $\vec{OD} = -\vec{OA} = \vec{AO}$, giving $4\vec{AO}+\vec{OB}+\vec{OC}$ (True). Meanwhile $\vec{AB}+\vec{BC}+\vec{CD}+\vec{DA} = \vec{0}$ (closed quadrilateral), NOT $2\vec{AO}$.

3. **Q-C3** | **Source:** `Scalars and Vectors 03 _ Class Notes.pdf`, `Page 8` (Q6) & `Page 9` (Q7)  
   **Concept:** Zero-resultant triangle inequality for 3 vectors.  
   **Question:** Can three forces of magnitudes $10\text{ N}, 20\text{ N}, 40\text{ N}$ hold a particle in equilibrium?  
   **Why students get it wrong:** Checking only that the forces could point in opposite directions without verifying magnitudes.  
   **Answer:** **No** — because $10 + 20 = 30 < 40$, even maximally aligning the two smaller forces cannot cancel $40\text{ N}$.

4. **Q-C4** | **Source:** `Top Relevant PYQ's of JEE Mains  Vector.pdf`, `Page 7` (Q25, Statement I & II; Key `Page 8`)  
   **Concept:** Monotonic decrease of resultant magnitude with angle $\theta$.  
   **Question:** Two perpendicular vectors $\vec{P}, \vec{Q}$ form forces of magnitudes $P+Q$ and $P-Q$ (or $|\vec{P}+\vec{Q}|$ and $|\vec{P}-\vec{Q}|$). At angle $\theta_1$ their resultant is $\sqrt{3(P^2+Q^2)}$; at $\theta_2$ it is $\sqrt{2(P^2+Q^2)}$. Statement I: $\theta_1 < \theta_2$. Statement II: $\theta_1 = 60^\circ, \theta_2 = 90^\circ$.  
   **Why students get it wrong:** Algebra slip expanding $(P+Q)^2 + (P-Q)^2 = 2(P^2+Q^2)$ vs $(P+Q)(P-Q) = P^2-Q^2$.  
   **Answer:** **Both Statement I and Statement II are True** (Option 2 in Answer Key `p8`). *(Verify `p7` notation: for two forces of magnitudes $\sqrt{P^2+Q^2}$ and $\sqrt{P^2+Q^2}$ at angle $\theta$, $R^2 = 2(P^2+Q^2)(1+\cos\theta) \implies \theta_1=60^\circ$ gives $3(P^2+Q^2)$, $\theta_2=90^\circ$ gives $2(P^2+Q^2)$!)*

5. **Q-C5** | **Source:** `Scalars and Vectors 04 _ Class Notes.pdf`, `Page 11` (Q5)  
   **Concept:** Orthogonality of sum and difference diagonals.  
   **Question:** If $(\vec{A} + \vec{B}) \perp (\vec{A} - \vec{B})$, what must be true about $\vec{A}$ and $\vec{B}$?  
   **Why students get it wrong:** Guessing $\vec{A} \perp \vec{B}$ (which actually makes $|\vec{A}+\vec{B}| = |\vec{A}-\vec{B}|$ instead!).  
   **Answer:** **$|\vec{A}| = |\vec{B}|$** (the parallelogram is a **rhombus**; angle $\theta$ can be *anything*!).  
   **Reasoning:** $(\vec{A}+\vec{B})\cdot(\vec{A}-\vec{B}) = |\vec{A}|^2 - |\vec{B}|^2 = 0 \implies |\vec{A}| = |\vec{B}|$.

### Topic 2: Resolution & Dot Product

1. **Q-C6** | **Source:** `Scalars and Vectors 05 Class Notes.pdf`, `Page 15` (Q7)  
   **Concept:** Missing sign when recovering a vector component from magnitude & direction cosine.  
   **Question:** If $\vec{A} = x\hat{i}+y\hat{j}+z\hat{k}$ has $x=2y$, $|\vec{A}| = 5\sqrt{2}$, and $\gamma = 135^\circ$, why are there two valid vectors?  
   **Why students get it wrong:** Taking only the positive root $y = +5/\sqrt{?}$ (yielding one answer instead of $\pm$).  
   **Answer:** Solving $5y^2 + 25 = 50 \implies y^2 = 5 \implies y = \pm\sqrt{5}$ (both signs satisfy all given conditions!).

2. **Q-C7** | **Source:** `Scalars and Vectors 01 _ Class Notes.pdf`, `Page 17`  
   **Concept:** Head-to-tail angle trap.  
   **Question:** If two vectors meet head-to-tail with an interior corner angle of $60^\circ$, is the angle between them $60^\circ$ or $120^\circ$?  
   **Why students get it wrong:** Reading the interior triangle angle straight off the drawing.  
   **Answer:** **$120^\circ$** — extend the first vector forward so both tails coincide; the supplementary angle $180^\circ - 60^\circ = 120^\circ$ is the true vector angle.

3. **Q-C8** | **Source:** `Scalars and Vectors 02 Class Notes.pdf`, `Page 8`  
   **Concept:** Direction of a null vector.  
   **Question:** What is the angle between $\vec{0}$ and $\hat{i}$, and why is $\vec{0}\cdot\vec{A} = 0$ even without a defined angle?  
   **Answer:** The direction of $\vec{0}$ is **undefined**; the dot product vanishes because $|\vec{0}| = 0$ (and $0\hat{i}+0\hat{j}+0\hat{k}$ dots to $0$).

4. **Q-C9** | **Source:** `Scalars and Vectors 06 Class Notes.pdf`, `Page 17` & `Top Relevant PYQ Vector p4 (Q12)`  
   **Concept:** Component magnitude vs vector projection vs $\vec{A}\cdot\vec{B}$.  
   **Question:** For $\vec{A} = \hat{i}+\hat{j}+\hat{k}$ and $\vec{B} = \hat{i}+\hat{j}$, distinguish $\vec{A}\cdot\vec{B}$, scalar projection $A_\parallel$, and vector projection $\vec{A}_\parallel$.  
   **Why students get it wrong:** Confusing $\vec{A}\cdot\vec{B} = 2$ with scalar projection $\sqrt{2}$ or multiplying by $\vec{B}$ instead of $\hat{B}$.  
   **Answer:** Dot product $= 2$; scalar projection $= \frac{2}{\sqrt{2}} = \sqrt{2}$; vector projection $= \sqrt{2}\cdot\frac{\hat{i}+\hat{j}}{\sqrt{2}} = \hat{i}+\hat{j}$.

---

## SECTION 4 — Final Answer Key & Revision Sheet

| Q# | Answer | Source |
|---|---|---|
| Q1 | $3\text{ N}, 4\text{ N}$ | `Vec 04 p5–6` |
| Q2 | $\cos^{-1}\!\left(\frac{n^2-1}{n^2+1}\right)$ | `PYQ Vector p2 (Q1)` |
| Q3 | $16\hat{i}+48\hat{j}-32\hat{k}$ | `PYQ Vector p2 (Q2)` |
| Q4 | $|n| = 6$ | `PYQ Vector p4 (Q9)` |
| Q5 | $45^\circ$ or $135^\circ$ | `Vec 05 p14` |
| Q6 | $\hat{i}+\hat{j}$ | `PYQ Vector p4 (Q12)` |
| Q7 | $-118.5$ | `PYQ Vector p7 (Q24)` |
| Q8 | $\frac{a}{2}(\hat{j}-\hat{i})$ | `PYQ Vector p5 (Q18)` |
| Q-C1 | (a) False, (b) True | `Vec 02 p7` |
| Q-C2 | A true, R false | `PYQ Vector p2 (Q3)` |
| Q-C3 | No ($10+20<40$) | `Vec 03 p8` |
| Q-C4 | Both True | `PYQ Vector p7 (Q25)` |
| Q-C5 | $|\vec{A}| = |\vec{B}|$ | `Vec 04 p11` |
| Q-C6 | $\pm$ roots | `Vec 05 p15` |
| Q-C7 | $120^\circ$ | `Vec 01 p17` |
| Q-C8 | Undefined direction | `Vec 02 p8` |
| Q-C9 | $2$, $\sqrt{2}$, $\hat{i}+\hat{j}$ | `Vec 06 p17` |

- **RY Exclusive Recap:** `Vec 04 p6` — draw $\vec{b}_{\min} \perp \vec{R}$ to minimize $|\vec{b}|$ directly from a right triangle!
- **Top 3 Questions to Revisit:** Q1 (`RY Exclusive`), Q3 (octagon vector symmetry), Q-C5 (sum $\perp$ diff $\iff$ rhombus, NOT $\vec{A}\perp\vec{B}$!).
