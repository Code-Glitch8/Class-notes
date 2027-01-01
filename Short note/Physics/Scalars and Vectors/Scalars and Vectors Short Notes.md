# Scalars and Vectors — Short Notes

> **Subject:** Physics (Class 11 / JEE — Arjuna JEE 2.0 2027, Rahul Yadav / RY Sir)  
> **Primary Source PDFs:**
> - `Physics/Scalars and Vectors/Scalars and Vectors 01 _ Class Notes.pdf` through `Scalars and Vectors 06 Class Notes.pdf` (6 lectures, 172 pages)
> - `Physics/Top Relevant PYQs/Top Relevant PYQ's of JEE Mains  Vector.pdf` (16 pages — 25 curated JEE Main PYQs with Answer Key & Solutions)
> - **Cross-Chapter Sources:** `Physics/Motion in a Plane/Motion in a Plane 01 Class Notes.pdf` (`p5–p16`, solving HW-01 to HW-12 from `Scalars and Vectors 06 p20–p31`). *(Note: `Scalars and Vectors 01 p3–p14` and `p20–p29` are Chapter 3 **Motion in a Straight Line** 1D graph conversions — documented in that chapter.)*
>
> **Brand Shortcut Alert:** **0 literal `"RY Explosive"`** occurrences, **1 confirmed `"RY Exclusive"`** hit (`Scalars and Vectors 04 _ Class Notes.pdf`, `Page 6` — documented in full below!).

---

## 1. Fundamentals, Angle Between Vectors & Types of Vectors

**Sources:** `Scalars and Vectors 01 _ Class Notes.pdf` (`p15–p19`), `Scalars and Vectors 02 Class Notes.pdf` (`p4–p8`)

### Core Definitions
- **Scalar:** Physical quantity with magnitude only; obeys ordinary algebra (mass, time, speed, distance, current).
- **Vector:** Has magnitude, definite direction, **and obeys laws of vector algebra** (displacement, velocity, force, acceleration).
- **Unit Vector:** $\hat{A} = \dfrac{\vec{A}}{|\vec{A}|}$, dimensionless magnitude $= 1$, carries direction only.
- **Angle Between Two Vectors ($\theta$):** Bring both vectors **tail-to-tail** or **head-to-head**, then take the **smaller** angle: $0^\circ \le \theta \le 180^\circ$.
  - Parallel: $\theta = 0^\circ$ · Antiparallel: $\theta = 180^\circ$ · Orthogonal: $\theta = 90^\circ$.
- **Types of Vectors (`L02 p6–p8`):**
  - *Equal vectors:* Same magnitude, same direction, **same physical quantity** (all equal vectors are parallel, **but NOT all parallel vectors are equal!**).
  - *Negative / Opposite:* Same magnitude, opposite direction ($\theta = 180^\circ$).
  - *Co-initial:* Same starting point · *Coplanar:* Lie in the same plane (any 2 vectors are always coplanar!).
  - *Null (zero) vector:* $\vec{0} = \vec{b} - \vec{b}$, magnitude $0$, **direction indeterminate/undefined**.

---

## 2. Vector Addition, Subtraction & Polygon Law

**Sources:** `Scalars and Vectors 02 Class Notes.pdf` (`p9–p26`), `Scalars and Vectors 03 _ Class Notes.pdf` (`p3–p23`), `Scalars and Vectors 04 _ Class Notes.pdf` (`p7–p24`)

### Triangle & Parallelogram Laws (`L02 p15` red-heart box, `L04 p7–p9`)
For two vectors $\vec{a}, \vec{b}$ inclined at angle $\theta$:
$$R = |\vec{a} + \vec{b}| = \sqrt{a^2 + b^2 + 2ab\cos\theta}, \qquad \tan\alpha = \frac{b\sin\theta}{a + b\cos\theta}, \qquad \tan\beta = \frac{a\sin\theta}{b + a\cos\theta}$$
where $\alpha$ is the angle of $\vec{R}$ with $\vec{a}$, and $\beta$ with $\vec{b}$.
- **Range (Triangle Inequality):** $|a - b| \le R \le a + b$ (`L02 p21–p23`).
- **Subtraction (`L03 p10–p11`):** $|\vec{A} - \vec{B}| = \sqrt{A^2 + B^2 - 2AB\cos\theta}$, $\tan\alpha_1 = \dfrac{B\sin\theta}{A - B\cos\theta}$ (i.e., add $-\vec{B}$!).
- **Parallelogram Special Cases (`L04 p8–p9`):**
  - Diagonals represent $\vec{a}+\vec{b}$ and $\vec{b}-\vec{a}$.
  - If $|\vec{a}| = |\vec{b}|$ (Rhombus): resultant **bisects** $\theta$, and $(\vec{a}+\vec{b}) \perp (\vec{a}-\vec{b})$.
  - $\theta < 90^\circ \implies |\vec{a}+\vec{b}| > |\vec{a}-\vec{b}|$; $\theta = 90^\circ \implies |\vec{a}+\vec{b}| = |\vec{a}-\vec{b}|$; $\theta > 90^\circ \implies |\vec{a}+\vec{b}| < |\vec{a}-\vec{b}|$.

### Equal-Magnitude Shortcut (`L03 p17`, red-heart box)
When $|\vec{F}_1| = |\vec{F}_2| = F_0$ with angle $\theta$ between them:
$$|\vec{F}_1 + \vec{F}_2| = 2F_0\cos\!\left(\frac{\theta}{2}\right), \qquad |\vec{F}_1 - \vec{F}_2| = 2F_0\sin\!\left(\frac{\theta}{2}\right), \qquad \alpha = \frac{\theta}{2}$$
- **Instant special angles:** $\theta = 60^\circ \to \sqrt{3}F_0$ (sum), $F_0$ (diff); $\theta = 90^\circ \to \sqrt{2}F_0$ (both); $\theta = 120^\circ \to F_0$ (sum), $\sqrt{3}F_0$ (diff).
- **Change in velocity at constant speed $v$ turning by $\theta$ (`L03 p21`):** $|\Delta\vec{v}| = 2v\sin(\theta/2)$.

### Polygon Law & Equilibrium (`L04 p13–p21`)
- Place $>2$ vectors head-to-tail: the resultant runs from the **first tail to the last head**.
- If the polygon **closes** in the same cyclic order: $\vec{a}_1 + \vec{a}_2 + \dots + \vec{a}_n = \vec{0}$ (translational equilibrium).
- **Zero-resultant check for 3 vectors (`L03 p8–p9`):** Three vectors of magnitudes $a \le b \le c$ can sum to $\vec{0}$ **iff $a + b \ge c$**! (e.g., `10, 20, 40` cannot give $\vec{0}$.)
- **Regular $n$-gon cyclic sum from center:** $\sum_{k=1}^n \vec{OA}_k = \vec{0}$. Used in octagon PYQ (`Top Relevant PYQ Vector p2, p9`: $\vec{AB}+\dots+\vec{AH} = 7\vec{AO} - \vec{OA} = 8\vec{AO}$!).
- **Section formula (`L04 p18`, JEE Adv 2017):** Midpoint $\vec{r} = \frac{\vec{p}+\vec{q}}{2}$; point dividing $PQ$ in ratio $b:(1-b)$: $\vec{S} = (1-b)\vec{P} + b\vec{Q}$.

---

## **RY EXPLOSIVE / RY EXCLUSIVE — TEACHER'S SHORTCUT**

### Occurrence: `Scalars and Vectors 04 _ Class Notes.pdf` — `Page 6` *(labeled **`RY Exclusive`**, magenta box; worked problem on `Page 5` Q3)*

- **Source label:** **`RY Exclusive`** (alternate brand tag used by RY Sir in Kinematics/Vectors alongside `RY Explosive`)
- **Problem context (`L04 p5` Q3, originally `L03 p26` HW-03, 3-star):** Given $|\vec{a}| = 5\text{ N}$ and that the resultant $\vec{R} = \vec{a} + \vec{b}$ makes an angle $\alpha = 37^\circ$ with $\vec{a}$, find the **minimum possible magnitude** $|\vec{b}|_{\min}$ and the corresponding $|\vec{R}|$.
- **Step-by-step geometric shortcut:**
  1. Draw $\vec{a}$ horizontally with length $5\text{ N}$.
  2. Draw the dashed **line of action** of $\vec{R}$ starting at the tail of $\vec{a}$ at angle $\alpha = 37^\circ$.
  3. By the triangle law, $\vec{b}$ starts at the **head of $\vec{a}$** and must land **anywhere** on the line of $\vec{R}$.
  4. *"Perpendicular distance from point 'P' to line is always minimum."* Drop a **perpendicular** from the head of $\vec{a}$ onto the line of $\vec{R}$: $\vec{b}_{\min} \perp \vec{R}$.
  5. Read directly from the right triangle:
     $$|\vec{b}|_{\min} = |\vec{a}|\sin\alpha, \qquad |\vec{R}| = |\vec{a}|\cos\alpha$$
- **Mathematical proof (comparison with regular method on `L04 p5–p6`):**
  - *Regular algebraic method:* $\tan 37^\circ = \frac{3}{4} = \frac{b\sin\theta}{5 + b\cos\theta} \implies b = \frac{15}{4\sin\theta - 3\cos\theta}$. Maximize denominator via $a\sin\theta - c\cos\theta \le \sqrt{a^2+c^2} = 5 \implies b_{\min} = \frac{15}{5} = 3\text{ N}$.
  - *Geometric RY Exclusive method:* $|\vec{b}|_{\min} = 5\sin 37^\circ = 3\text{ N}$, $|\vec{R}| = 5\cos 37^\circ = 4\text{ N}$, and angle between $\vec{a}$ and $\vec{b}$ is $180^\circ - 53^\circ = 127^\circ$ — solved in **5 seconds**!
- **When it works:** Fixed $|\vec{a}|$ and fixed acute angle $0^\circ < \alpha < 90^\circ$ between $\vec{R}$ and $\vec{a}$.
- **When NOT to use:** If $\alpha \ge 90^\circ$ (then minimum $|\vec{b}|$ lies perpendicular to $\vec{R}$ *only* if $\vec{b}$ is allowed to point backward along $-\vec{a}$; check whether $|\vec{R}|$ must be strictly positive along the ray $\alpha$, because at $\alpha > 90^\circ$ the perpendicular lands on the *negative* extension of $\vec{R}$ so $|\vec{b}|_{\min} \to |\vec{a}|$ as $|\vec{R}| \to 0^+$!).

---

## 3. Resolution of Vectors & Direction Cosines (2D & 3D)

**Sources:** `Scalars and Vectors 05 Class Notes.pdf` (`p8–p19`)

- **2D components:** $\vec{R} = R_x\hat{i} + R_y\hat{j} = (R\cos\alpha)\hat{i} + (R\sin\alpha)\hat{j}$; $|R| = \sqrt{R_x^2 + R_y^2}$; $\tan\alpha = R_y/R_x$.
- **3D components & Direction Cosines (`L05 p9–p11`):**
  $$\vec{R} = R_x\hat{i} + R_y\hat{j} + R_z\hat{k}, \qquad |\vec{R}| = \sqrt{R_x^2 + R_y^2 + R_z^2}$$
  $$\cos\alpha = \frac{R_x}{R}, \qquad \cos\beta = \frac{R_y}{R}, \qquad \cos\gamma = \frac{R_z}{R}$$
  $$\cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1 \iff \sin^2\alpha + \sin^2\beta + \sin^2\gamma = 2$$
- **Plane projections (`L05 p10`):** $R_{xy} = \sqrt{R_x^2 + R_y^2}$, $R_{yz} = \sqrt{R_y^2 + R_z^2}$, $R_{xz} = \sqrt{R_x^2 + R_z^2}$.
- **Dual-sign trap (`L05 p15`):** When solving $\cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1$ for a missing component, remember $\cos\beta = \pm\sqrt{\dots}$ gives **two possible angles** ($\beta$ and $180^\circ - \beta$, e.g., $45^\circ$ or $135^\circ$!).

---

## 4. Dot Product (Scalar Product) & Projections

**Sources:** `Scalars and Vectors 06 Class Notes.pdf` (`p3–p19`), `Motion in a Plane 01 Class Notes.pdf` (`p5–p16`)

$$\vec{A}\cdot\vec{B} = AB\cos\theta = A_x B_x + A_y B_y + A_z B_z$$

### Key Properties & Applications
- Commutative ($\vec{A}\cdot\vec{B} = \vec{B}\cdot\vec{A}$), distributive, $\hat{i}\cdot\hat{i}=\hat{j}\cdot\hat{j}=\hat{k}\cdot\hat{k}=1$, $\hat{i}\cdot\hat{j}=\hat{j}\cdot\hat{k}=\hat{k}\cdot\hat{i}=0$.
- $\theta < 90^\circ \iff \vec{A}\cdot\vec{B} > 0$; $\theta = 90^\circ \iff \vec{A}\cdot\vec{B} = 0$; $\theta > 90^\circ \iff \vec{A}\cdot\vec{B} < 0$.
- **Angle between two vectors:** $\cos\theta = \dfrac{\vec{A}\cdot\vec{B}}{AB}$.
- **Parallel condition (`L06 p16`):** $\dfrac{A_x}{B_x} = \dfrac{A_y}{B_y} = \dfrac{A_z}{B_z}$.
- **Component / Projection of $\vec{A}$ along $\vec{B}$ (`L06 p17–p19`):**
  - *Scalar projection:* $A_\parallel = \vec{A}\cdot\hat{B} = \dfrac{\vec{A}\cdot\vec{B}}{B}$
  - *Vector projection:* $\vec{A}_\parallel = \left(\dfrac{\vec{A}\cdot\vec{B}}{B^2}\right)\vec{B}$
  - *Perpendicular vector component:* $\vec{A}_\perp = \vec{A} - \vec{A}_\parallel$ (used to find $a_T$ and $a_N$ along/perp to $\vec{v}$ in `L06 p30–p31` & `MIP 01 p15–p16`!).
- **Physics note:** Work $W = \vec{F}\cdot\vec{s}$; Power $P = \vec{F}\cdot\vec{v}$. *(Note: Cross product is introduced later alongside Torque/Angular Momentum — it is not yet covered in Vectors Lectures 01–06.)*

---

## 5. Key Worked Examples (with Source Attribution)

1. **Octagon Vector Sum (`Top Relevant PYQ's of JEE Mains  Vector.pdf`, `p2`, `p9`, Q2):** Given $\vec{AO} = 2\hat{i}+6\hat{j}-4\hat{k}$ to the center $O$ of a regular octagon, find $\vec{AB}+\vec{AC}+\dots+\vec{AH}$. Rewrite each as $\vec{AO} + \vec{OB}, \dots, \vec{AO}+\vec{OH}$ → $7\vec{AO} + (\vec{OB}+\dots+\vec{OH})$. Since $\sum_{k=1}^8 \vec{OA}_k = \vec{0}$, the bracket equals $-\vec{OA} = +\vec{AO}$, giving $8\vec{AO} = 16\hat{i}+48\hat{j}-32\hat{k}$.
2. **JEE Adv 2018 Vector Ratio (`Scalars and Vectors 05 Class Notes.pdf`, `p18`, Q10):** $\vec{A} = a\hat{i}$, $\vec{B} = a(\cos\omega t\,\hat{i} + \sin\omega t\,\hat{j})$. Since $|\vec{A}|=|\vec{B}|=a$, use the equal-magnitude shortcut: $\frac{|\vec{A}+\vec{B}|}{|\vec{A}-\vec{B}|} = \cot(\omega t/2) = \sqrt{3} \implies \omega t/2 = \pi/6 \implies \tau = \pi/(3\omega)$ (with given $\omega$, $\tau = 2\text{ s}$).
3. **JEE Main 2024 Perpendicular + 45° Vectors (`Scalars and Vectors 04 _ Class Notes.pdf`, `p24` & `05 p6`):** Using horizontal/vertical resolution of 3 forces yields $x = 3$.
4. **Tangential & Normal Components (`Scalars and Vectors 06 p30–p31`, solved `Motion in a Plane 01 p15–p16`):** Compute $a_T = \vec{a}\cdot\hat{v}$ and $a_N = \sqrt{|\vec{a}|^2 - a_T^2}$ using dot-product projection!
