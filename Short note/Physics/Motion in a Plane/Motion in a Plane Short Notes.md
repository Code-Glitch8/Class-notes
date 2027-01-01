# Motion in a Plane — Short Notes

> **Subject:** Physics (Class 11 / JEE — Arjuna JEE 2.0 2027, Rahul Yadav / RY Sir, Physics Wallah)  
> **Primary Source PDFs:**
> - `Physics/Motion in a Plane/Motion in a Plane 01 Class Notes.pdf` through `Motion in a Plane 13 Class Notes.pdf` (13 lectures, **390 pages**; note exact double-space filename `Motion in a Plane 09  Class Notes.pdf`)
> - `Physics/Motion in a Plane/PRO 03  Motion in a Plane.pdf` (**29 pages**; exact double-space filename)
> - `Physics/Motion in a Plane/Top Relevant PYQ's of JEE Mains Motion in a Plane.pdf` (**31 pages**, curated JEE Main 2019–2025 PYQs)
>
> **Cross-Chapter Disclosure:** `Motion in a Plane 01 Class Notes.pdf` (`p5–p16`) solves the 12 **Vectors HW** problems assigned in `Scalars and Vectors 06 Class Notes.pdf` (`p20–p31`), including Q02 `[24 Jan, 2023 (Shift-II)]` (`p6`), rhombus diagonals (`p14`), and $a_T, a_N$ components (`p15–p16`). Those pages belong to **Scalars and Vectors** — Motion in a Plane theory begins at `Motion in a Plane 01 Class Notes.pdf`, `p18–p19` (`2D = 1D + 1D`).
>
> **RY Explosive / RY Exclusive Scan Summary (562 pages visually audited across Vectors + 2D):**
> - Literal `"RY Explosive"` / `"Mentos Zindagi"` / `"Aam Zindagi"` / `"RY Method"` / `"Shortcut"` / `"Trick"` tags: **0 occurrences**.
> - Confirmed literal **`"RY Exclusive"`** hits in **Motion in a Plane**: **2 occurrences** — **`L06 p27`** (Tower projection decomposition) and **`L07 p19`** (Inclined-plane range via horizontal projection). *(A third `"RY Exclusive"` hit, `Scalars and Vectors 04 _ Class Notes.pdf` `p6`, belongs to Vectors.)*
> - Additional starred / boxed heuristics & shortcuts: **6 occurrences** — **`L02 p12`** (axis along $\vec{a}$), **`L07 p23`** (angle-bisector rule), **`L08 p6`** ($\alpha \to -\alpha$ trick), **`L09 p13/p15/p16`** ($T = \frac{T_1 T_2}{T_1 + T_2}$), **`L10 p26`** (ground-frame $a_y = -g$ rule), **`L13 p13`** (cancel $\perp$ velocity components for collision). All 8 are compiled with worked comparisons in **Section 11**.

---

## 1. General 2D Motion (`2D = 1D + 1D`)

**Sources:** `Motion in a Plane 01 Class Notes.pdf` (`p18–p37`), `Motion in a Plane 02 Class Notes.pdf` (`p4–p14`), `PRO 03  Motion in a Plane.pdf` (`p3, p8`), `Top Relevant PYQ's of JEE Mains Motion in a Plane.pdf` (`p2–p7`)

### Core Principle (`L01 p19–p21`)
Two-dimensional motion is the superposition of **two independent 1D motions** along mutually perpendicular axes ($x$ and $y$), coupled strictly by the **common scalar parameter time ($t$)**.
- Change in $x$-parameters ($\vec{u}_x, \vec{a}_x$) has **zero effect** on $y$-motion, and vice versa.

### Kinematics Equations (Vector & Component Form)

| Quantity | Vector Form | $x$-Component (SI) | $y$-Component (SI) |
|---|---|---|---|
| Position | $\vec{r}(t) = x(t)\hat{i} + y(t)\hat{j}$ | $x(t)$ ($\text{m}$) | $y(t)$ ($\text{m}$) |
| Displacement | $\Delta\vec{r} = \vec{r}_f - \vec{r}_i$ | $\Delta x = x_f - x_i$ ($\text{m}$) | $\Delta y = y_f - y_i$ ($\text{m}$) |
| Instantaneous Velocity | $\vec{v} = \frac{d\vec{r}}{dt}$ | $v_x = \frac{dx}{dt}$ ($\text{m/s}$) | $v_y = \frac{dy}{dt}$ ($\text{m/s}$) |
| Average Velocity | $\langle\vec{v}\rangle = \frac{\Delta\vec{r}}{\Delta t} = \frac{\int_{t_1}^{t_2}\vec{v}\,dt}{t_2 - t_1}$ | $\langle v_x\rangle = \frac{\Delta x}{\Delta t}$ | $\langle v_y\rangle = \frac{\Delta y}{\Delta t}$ |
| Instantaneous Acceleration | $\vec{a} = \frac{d\vec{v}}{dt} = \frac{d^2\vec{r}}{dt^2}$ | $a_x = \frac{dv_x}{dt}$ ($\text{m/s}^2$) | $a_y = \frac{dv_y}{dt}$ ($\text{m/s}^2$) |
| Speed | $v = |\vec{v}| = \sqrt{v_x^2 + v_y^2}$ | — | — |

**For constant acceleration $\vec{a} = a_x\hat{i} + a_y\hat{j}$ only:**
$$\vec{v} = \vec{u} + \vec{a}t \qquad \Delta\vec{r} = \vec{u}t + \frac{1}{2}\vec{a}t^2 \qquad v_x^2 = u_x^2 + 2a_x\Delta x,\;\; v_y^2 = u_y^2 + 2a_y\Delta y$$

### Path (Equation of Trajectory) & Geometry Rules
- **Eliminate $t$** between $x(t)$ and $y(t)$ to obtain $y = f(x)$ (`L02 p7`, `L06 p31–p34`).
  - Example: $x = 3\cos\omega t,\; y = 3\sin\omega t \implies x^2 + y^2 = 3^2$ (circle); $x = 3\cos\omega t,\; y = 4\sin\omega t \implies \frac{x^2}{3^2} + \frac{y^2}{4^2} = 1$ (ellipse).
- **Straight-line vs Curved path (constant $\vec{a} \ne \vec{0}$):**
  - If $\vec{u} \parallel \vec{a}$ (or $\vec{u} = \vec{0}$): **straight line**.
  - If $\vec{u} \nparallel \vec{a}$: **parabola**.
- **Tangent / perpendicularity checks:**
  - $\vec{v} \perp \vec{a} \iff \vec{v}\cdot\vec{a} = 0$ (instant of **minimum/maximum speed**; tangential acceleration $a_T = 0$).
  - $\vec{v} \perp \vec{r} \iff \vec{v}\cdot\vec{r} = 0$ (constant $|\vec{r}|$, e.g., circular motion $\vec{r} = a\cos\omega t\,\hat{i} + a\sin\omega t\,\hat{j} \implies \vec{a} = -\omega^2\vec{r}$).

### Conditions, Limitations & Common Mistakes
- **Never apply $\vec{v} = \vec{u} + \vec{a}t$ or $\Delta\vec{r} = \vec{u}t + \frac{1}{2}\vec{a}t^2$ when $\vec{a}$ depends on $t, x,$ or $y$!** Integrate component-wise instead.
- **Chain-rule trap on curves** (`L01 p32–p33`, `PRO 03 Q38`): Given $y = f(x)$, $v_y = f'(x)v_x$ and $a_y = f''(x)v_x^2 + f'(x)a_x$ — never drop the $f''(x)v_x^2$ term when $v_x \ne 0$!
- **Distance from origin vs displacement:** $\vec{r}_f = \vec{r}_i + \Delta\vec{r}$. Always add initial position $\vec{r}_i$ before taking $|\vec{r}_f|$ (`PYQ p2 Q2`).
- **Direction of $\langle\vec{v}\rangle$ vs path:** $\langle\vec{v}\rangle$ points along the chord $\Delta\vec{r}$, **not** along the tangent.

### Verified Worked Examples
1. **Constant $\vec{a}$ with coupled coordinates** (`Top Relevant PYQ's of JEE Mains Motion in a Plane.pdf`, `Page 2`, Q5; also `Motion in a Plane 01 Class Notes.pdf`, `Page 29`, `[JEE(Main)-2020]`):  
   Start from origin with $\vec{u} = 3\hat{i}\text{ m/s}$, $\vec{a} = (6\hat{i} + 4\hat{j})\text{ m/s}^2$. When $y = 32\text{ m}$:
   $$32 = 0 + \frac{1}{2}(4)t^2 \implies t = 4\text{ s} \implies x = 3(4) + \frac{1}{2}(6)(4)^2 = 12 + 48 = 60\text{ m}.$$
2. **Parabolic path with constant $v_y$** (`PRO 03  Motion in a Plane.pdf`, `Page 8`, Q38; Sol `Page 27`):  
   $x = y^2 + 2y + 2$ with $v_y = \frac{dy}{dt} = 2\text{ m/s}$ constant. Differentiating:
   $$v_x = \frac{dx}{dt} = (2y + 2)v_y = 4y + 4 \implies a_x = \frac{dv_x}{dt} = 4v_y = 8\text{ m/s}^2,\;\; a_y = 0 \implies |\vec{a}| = 8\text{ m/s}^2.$$
3. **Rotated-axis heuristic preview** (`Motion in a Plane 02 Class Notes.pdf`, `Page 12`, Q5):  
   $u = 20\text{ m/s}$ horizontal, $a = 5\text{ m/s}^2$ at $37^\circ$ above negative horizontal. Choose $+x$ along $-\vec{a}$ and $+y \perp \vec{a}$: $u_x = 16, a_x = -5, u_y = 12, a_y = 0$. Speed is minimum when $v_x = 16 - 5t = 0 \implies t = 3.2\text{ s}$, giving $v_{\min} = 12\text{ m/s}$. *(Full comparison in Section 11.)*

---

## 2. Ground-to-Ground Projectile Motion

**Sources:** `Motion in a Plane 02 Class Notes.pdf` (`p15–p17`), `Motion in a Plane 03 Class Notes.pdf` (`p5–p24`), `Motion in a Plane 04 Class Notes.pdf` (`p3–p19`), `Motion in a Plane 05 Class Notes.pdf` (`p12–p26`), `PRO 03  Motion in a Plane.pdf` (`p2, p4, p6–p8`), `Top Relevant PYQ's of JEE Mains Motion in a Plane.pdf` (`p8–p14`)

### Core Assumptions (`L02 p15`)
1. Negligible air resistance ($a_x = 0$).
2. Constant magnitude and direction of gravity ($g$ uniform, vertically downward; $a_y = -g$).
3. Flat, horizontal Earth (curvature & rotation ignored).

### Fundamental Equations (Launch at speed $u$, angle $\theta$ with horizontal)
- **Initial components:** $u_x = u\cos\theta$, $u_y = u\sin\theta$.
- **At any instant $t$ ($0 \le t \le T$):**
  $$v_x = u\cos\theta = \text{const}, \qquad v_y = u\sin\theta - gt, \qquad \tan\alpha(t) = \frac{v_y}{v_x}$$
  $$x = (u\cos\theta)\,t, \qquad y = (u\sin\theta)\,t - \frac{1}{2}gt^2$$
- **Master Ground-to-Ground Formulas (`L03 p6–p7`):**

| Parameter | Speed-Angle Form | Component Form | SI Unit | Condition |
|---|---|---|---|---|
| **Time of Flight ($T$)** | $\displaystyle\frac{2u\sin\theta}{g}$ | $\displaystyle\frac{2u_y}{g}$ | $\text{s}$ | Lands at launch elevation ($y = 0$) |
| **Time to Peak ($t_{\text{up}}$)** | $\displaystyle\frac{u\sin\theta}{g}$ | $\displaystyle\frac{u_y}{g}$ | $\text{s}$ | $t_{\text{up}} = t_{\text{down}} = T/2$ |
| **Maximum Height ($H_{\max}$)** | $\displaystyle\frac{u^2\sin^2\theta}{2g}$ | $\displaystyle\frac{u_y^2}{2g}$ | $\text{m}$ | At $v_y = 0$ ($x = R/2$) |
| **Horizontal Range ($R$)** | $\displaystyle\frac{u^2\sin 2\theta}{g}$ | $\displaystyle\frac{2u_x u_y}{g}$ | $\text{m}$ | Same horizontal level, $a_x = 0$ |
| **Relation $R$ vs $H_{\max}$** | $\displaystyle\frac{H_{\max}}{R} = \frac{\tan\theta}{4}$ | $\displaystyle R = 4H_{\max}\cot\theta$ | — | $R = H_{\max} \implies \tan\theta = 4$ (`L03 p16`) |
| **Maximum Range ($R_{\max}$)** | $\displaystyle\frac{u^2}{g}$ | — | $\text{m}$ | $\theta = 45^\circ$ (at fixed $u$) |
| **Water Fountain Wet Area** | $\displaystyle A = \pi R_{\max}^2 = \frac{\pi u^4}{g^2}$ | — | $\text{m}^2$ | Omnidirectional spray at speed $u$ (`L05 p21`) |

### Key Physical Properties & Symmetry Results
1. **Five Properties at the Topmost Point (`L03 p8`):**
   $v_y = 0$, $v_x = u\cos\theta$, $\vec{a} = -g\hat{j} \ne \vec{0}$, $\vec{v}\cdot\vec{a} = 0$, $v_{\min} = u\cos\theta$, and $KE_{\min} = \frac{1}{2}m(u\cos\theta)^2 = E\cos^2\theta$ (zero only if $\theta = 90^\circ$).
2. **Horizontal Velocity Invariance (`L03 p9`):** $u\cos\theta = v_1\cos\alpha_1 = v_2\cos\alpha_2$ at every point along the trajectory.
3. **Symmetry at Equal Heights (`L04 p3`, `L04 p9`):**
   - If the projectile passes height $h$ at times $t_1$ and $t_2$: $t_1 + t_2 = T$, $t_1 t_2 = \frac{2h}{g}$, speed magnitudes are equal, and angles with horizontal are $+\alpha$ and $-\alpha$.
   - Separation between two hurdles of equal height $h$: $d = u_x |t_2 - t_1| = u_x \sqrt{T^2 - \frac{8h}{g}}$.
4. **Condition for $\vec{v}(t) \perp \vec{u}$ (`L03 p20–p21`, `PRO 03 Q12`):**
   Using $\vec{u}\cdot\vec{v} = 0$: $u^2\cos^2\theta + u\sin\theta(u\sin\theta - gt) = 0 \implies u^2 = ug\sin\theta\,t$, so:
   $$t = \frac{u}{g\sin\theta}, \qquad |\vec{v}| = u\cot\theta.$$
   *Existence condition:* Occurs **before landing** ($t \le T$) only when $\frac{u}{g\sin\theta} \le \frac{2u\sin\theta}{g} \iff \sin\theta \ge \frac{1}{\sqrt{2}} \iff \theta \ge 45^\circ$!
5. **Effect of Constant Horizontal Wind ($a_x \ne 0, a_y = 0$, `L04 p5`):**
   $T = \frac{2u_y}{g}$ and $H_{\max} = \frac{u_y^2}{2g}$ remain **strictly invariant**! Only range changes: $R = u_x T + \frac{1}{2}a_x T^2$.
6. **Change in Velocity & Average Velocity:**
   - Full flight: $\Delta\vec{v} = -2u\sin\theta\,\hat{j}$, $|\Delta\vec{v}| = 2u\sin\theta$; $\langle\vec{v}\rangle = u\cos\theta\,\hat{i}$ (purely horizontal!).
   - Launch to peak (`PRO 03 Q13`): $\langle\vec{v}\rangle = u\cos\theta\,\hat{i} + \frac{u\sin\theta}{2}\hat{j} \implies |\langle\vec{v}\rangle| = \frac{u}{2}\sqrt{1 + 3\cos^2\theta}$.
7. **Elastic Bounce on Ground / Vertical Wall:**
   - Vertical wall elastic collision (`PRO 03 Q36`): $v_x$ reverses, $v_y$ unchanged $\implies T$ and total unfolded horizontal path remain $R$.
   - Ground bounce losing fraction of KE (`L04 p15`, `PRO 03 Q22–Q23`): Treat each arc as a fresh G2G projectile with post-bounce velocity.

### Common Mistakes / Traps
- **Angle with vertical vs horizontal!** (`PRO 03 Q1`, `PYQ p9 Q11`): If $\phi$ is measured from the **vertical**, swap $\sin \leftrightarrow \cos$: $T = \frac{2u\cos\phi}{g}$, $H_{\max} = \frac{u^2\cos^2\phi}{2g}$, while $R = \frac{u^2\sin 2\phi}{g}$ stays identical!
- **Saying $v = 0$ or $a = 0$ at highest point:** False! Only $v_y = 0$; $v = u\cos\theta$ and $a = g$ downward.
- **Wet area scaling:** $R_{\max} \propto u^2$, so wet area $A = \pi R_{\max}^2 \propto \mathbf{u^4}$ (NOT $u^2$!).
- **Using $R = u^2\sin 2\theta/g$ when wind blows ($a_x \ne 0$):** Invalid — must use $u_x T + \frac{1}{2}a_x T^2$.

### Verified Worked Examples
1. **Horizontal wind invariance** (`Motion in a Plane 04 Class Notes.pdf`, `Page 5`, Q2):  
   $u_x = 30\text{ m/s}$, $u_y = 40\text{ m/s}$, horizontal wind gives $a_x = 2\text{ m/s}^2$.  
   $T = \frac{2(40)}{10} = 8\text{ s}$ (unchanged), $H_{\max} = \frac{40^2}{20} = 80\text{ m}$ (unchanged), $R = 30(8) + \frac{1}{2}(2)(8)^2 = 240 + 64 = 304\text{ m}$. At $t = 2\text{ s}$: $\vec{v} = 34\hat{i} + 20\hat{j}\text{ m/s}$, $\vec{r} = 64\hat{i} + 60\hat{j}\text{ m}$.
2. **Water fountain wet area** (`Motion in a Plane 05 Class Notes.pdf`, `Page 21`, Q05, `[AIEEE - 2011]`):  
   Water leaves in all directions at speed $v$. Max horizontal reach is $R_{\max} = \frac{v^2}{g}$ at $45^\circ$. Total wet area is the circle $A = \pi R_{\max}^2 = \frac{\pi v^4}{g^2}$.

---

## 3. Complementary Angles & Equation of Trajectory (EOT)

**Sources:** `Motion in a Plane 05 Class Notes.pdf` (`p12–p26`), `Motion in a Plane 06 Class Notes.pdf` (`p3, p31–p40`), `Motion in a Plane 07 Class Notes.pdf` (`p4–p12`), `PRO 03  Motion in a Plane.pdf` (`p4, p7`), `Top Relevant PYQ's of JEE Mains Motion in a Plane.pdf` (`p8–p10, p15, p18–p19`)

### Complementary Angles ($\alpha + \beta = 90^\circ$, same speed $u$, same $g$, level ground) (`L05 p13–p14`)

| Identity | Formula | Notes / Quick Check |
|---|---|---|
| Equal Range | $R_\alpha = R_\beta = R$ | $\sin 2(90^\circ - \alpha) = \sin 2\alpha$ |
| Ratio of Times | $\displaystyle\frac{T_\alpha}{T_\beta} = \tan\alpha$ | $T_\beta = \frac{2u\cos\alpha}{g}$ |
| Product of Times | $\displaystyle T_\alpha T_\beta = \frac{2R}{g}$ | Independent of $u$ and $\alpha$ once $R$ is known (`L06 p3` T1) |
| Ratio of Heights | $\displaystyle\frac{H_\alpha}{H_\beta} = \tan^2\alpha$ | Note square on $\tan\alpha$ |
| Product of Heights | $\displaystyle H_\alpha H_\beta = \frac{R^2}{16} \iff R = 4\sqrt{H_\alpha H_\beta}$ | Famous JEE Main relation (`L05 p17`, `L06 p3` T2) |
| Sum of Heights | $\displaystyle H_\alpha + H_\beta = \frac{u^2}{2g} = H_{\text{vertical}}$ | $\sin^2\alpha + \cos^2\alpha = 1$ |

- **Symmetric angles around $45^\circ$** (`PYQ p9 Q10`): For $45^\circ - \alpha$ and $45^\circ + \alpha$, $\frac{H_1}{H_2} = \frac{\sin^2(45^\circ-\alpha)}{\cos^2(45^\circ-\alpha)} = \frac{1 - \sin 2\alpha}{1 + \sin 2\alpha}$.
- **All 5 statements of `L06 p3` `TTTTT` drill are TRUE** (under standard G2G constant-$u$, level-ground, no-drag assumptions):
  1. $T_1 T_2 = 2R/g$ (complementary angles).
  2. $R^2 = 16h_1 h_2$ (same $u$, same $R$, different $h_1, h_2$).
  3. $R_{\max} = u^2/g$.
  4. Water fountain wet area $= \pi v^4/g^2$.
  5. Increasing $\theta$ from $30^\circ$ to $60^\circ$ at constant $u$ increases both $H_{\max}$ and $T$ (since $\sin\theta$ strictly increases on $[0^\circ, 90^\circ]$).

### Equation of Trajectory (EOT) (`L06 p35–p38`, `L07 p9`)
Eliminating $t = \frac{x}{u\cos\theta}$ from $y = u\sin\theta\,t - \frac{1}{2}gt^2$:

1. **Standard Form:**
   $$y = x\tan\theta - \frac{gx^2}{2u^2\cos^2\theta} = x\tan\theta - \frac{gx^2}{2u^2}(1 + \tan^2\theta)$$
2. **Range Form (`L07 p9`):**
   $$y = x\tan\theta\left(1 - \frac{x}{R}\right)$$
3. **Coefficient-Comparison Form ($y = ax - bx^2$, `L06 p36`, `L07 p12`):**
   $$\tan\theta = a, \qquad u = \sqrt{\frac{g(1+a^2)}{2b}}, \qquad R = \frac{a}{b}, \qquad H_{\max} = \frac{a^2}{4b}$$
4. **Slope & Area Meaning (`L04 p17–p18`, `L07 p9`):**
   $$\frac{dy}{dx} = \tan\alpha = \frac{v_y}{v_x} = \tan\theta - \frac{gx}{u^2\cos^2\theta}$$
   Graph of $\frac{dy}{dx}$ vs $x$ is a **straight line** with negative slope $-\frac{g}{u^2\cos^2\theta}$; its $x$-intercept is $R/2$, and $\int_{x_1}^{x_2}\frac{dy}{dx}\,dx = y_2 - y_1$ (vertical displacement).
5. **Target-Reachability Discriminant (`PRO 03 Q33`):**
   Rewriting EOT as a quadratic in $\tan\theta$: $\frac{gx^2}{2u^2}\tan^2\theta - x\tan\theta + \left(y + \frac{gx^2}{2u^2}\right) = 0$. Real launch angles exist iff $\Delta \ge 0$:
   $$y \le \frac{u^2}{2g} - \frac{gx^2}{2u^2}$$
   *(Equation of the **safety parabola** enclosing all points reachable at speed $u$!)*

### Common Mistakes / Traps
- **Equating $\frac{g}{2u^2\cos^2\theta}$ to $b$ and forgetting $\cos^2\theta = \frac{1}{1+\tan^2\theta}$** when extracting $u$ from $y = ax - bx^2$ (`PYQ p15 Q3–Q4`).
- **Missing the origin shift in $y = x\tan\theta(1 - x/R)$:** Formula assumes launch at $(0,0)$ and landing at $(R,0)$.
- **Confusing $T_\alpha T_\beta = 2R/g$ with $T_\alpha + T_\beta$:** Only the *product* equals $2R/g$.

### Verified Worked Example
- **Trajectory equation coefficients** (`Top Relevant PYQ's of JEE Mains Motion in a Plane.pdf`, `Page 15`, Q3; Sol `Page 18`; also `L06 p40`, `[JEE Main 2019]`):  
  Given $y = 2x - 9x^2$ ($g = 10\text{ m/s}^2$). Compare with $y = ax - bx^2$: $a = \tan\theta_0 = 2 \implies \cos\theta_0 = \frac{1}{\sqrt{5}}$, and $b = 9 = \frac{10}{2v_0^2 (1/5)} = \frac{25}{v_0^2} \implies v_0 = \frac{5}{3}\text{ m/s}$.

---

## 4. Horizontal Projection & Projection from a Tower

**Sources:** `Motion in a Plane 05 Class Notes.pdf` (`p27–p30`), `Motion in a Plane 06 Class Notes.pdf` (`p18–p30`), `PRO 03  Motion in a Plane.pdf` (`p2, p7`), `Top Relevant PYQ's of JEE Mains Motion in a Plane.pdf` (`p16–p21`)

### Case A — Horizontal Projection from Height $H$ ($\theta = 0^\circ$, $u_x = u$, $u_y = 0$) (`L05 p27–p30`, `L06 p18–p24`)
Choose origin at launch point, $+x$ horizontal, $+y$ downward (or $-H$ upward):
- **Time of flight:** $T = \sqrt{\frac{2H}{g}}$ (**independent of $u$ and mass $m$!**)
- **Horizontal range:** $R = u\sqrt{\frac{2H}{g}}$
- **Velocity at time $t$:** $\vec{v} = u\hat{i} - gt\hat{j}$, $|\vec{v}| = \sqrt{u^2 + g^2 t^2}$, $\tan\beta = \frac{gt}{u}$ below horizontal.
- **Impact speed on ground:** $v = \sqrt{u^2 + 2gH}$, angle $\tan\beta = \frac{\sqrt{2gH}}{u}$.
- **EOT (downward $+y$):** $y = \frac{gx^2}{2u^2}$.
- **Staircase landing (`PYQ p16 Q11`):** Step width $b$, height $h$. To just clear step $n$ and land on step $n+1$: $R = nb = ut$ and $nh = \frac{1}{2}gt^2$ (for landing on step 5, clear 4 steps: $x = 0.4\text{ m}, y = 0.4\text{ m}$).

### Case B — Oblique Projection from Tower of Height $H$ (`L06 p25–p30`)
Use **upward $+y$**, launch at $(0, 0)$, ground at $s_y = -H$, $a_y = -g$, $a_x = 0$:
- **Upward at $+\theta$ ($u_y = +u\sin\theta$):**
  $$-H = (u\sin\theta)T - \frac{1}{2}gT^2 \implies gT^2 - (2u\sin\theta)T - 2H = 0$$
  Take the positive root $T > 0$; then $R = (u\cos\theta)T$, $v_y = u\sin\theta - gT$, $H_{\max,\text{ground}} = H + \frac{u^2\sin^2\theta}{2g}$.
- **Downward at $-\theta$ ($u_y = -u\sin\theta$):**
  $$-H = -(u\sin\theta)T - \frac{1}{2}gT^2 \implies gT^2 + (2u\sin\theta)T - 2H = 0$$
- **Dropped from rest ($u = 0$):** $T_0 = \sqrt{\frac{2H}{g}}$ satisfies the famous geometric-mean relation for same-speed $+\theta$ / $-\theta$ throws: **$T_{\text{up}} \cdot T_{\text{down}} = \frac{2H}{g} = T_0^2$**!

> ### ★ `RY EXCLUSIVE` #1 — Tower Trajectory Decomposition (`Motion in a Plane 06 Class Notes.pdf`, `Page 27`)
> **Exact teacher tag:** Magenta box, yellow handwriting — **`RY: Exclusive.`**  
> Split an upward tower trajectory $A \to B$ at the horizontal line through launch point $A$ (re-crossing at point $C$):
> 1. **$A \to C$ (pure G2G projectile):** $T_{AC} = \frac{2u_y}{g}$, peak height above tower $H_1 = \frac{u_y^2}{2g}$.
> 2. **$C \to B$ (downward tower projection):** At $C$, speed is again $u$ at angle $-\theta$ **below** horizontal! Hence $T_{CB} = T_{\text{up}} - T_{AC} = T_{\text{down}}$.
> 3. **Quadratic-roots meaning:** Solving $-H = u_y t - \frac{1}{2}gt^2$ gives $t_1 = +T_{\text{up}}$ and $t_2 = -T_{\text{down}}$, so:
>    $$T_{\text{up}} - T_{\text{down}} = \frac{2u_y}{g} = T_{AC}, \qquad T_{\text{up}} \cdot T_{\text{down}} = \frac{2H}{g}.$$
> *(Full Standard vs RY Exclusive comparison in Section 11.)*

### Common Mistakes / Traps
- **Forgetting the minus sign in $s_y = -H$** when upward is taken as $+y$! (Check `L06 p26` and `L06 p28`.)
- **Reporting $H_1 = \frac{u_y^2}{2g}$ instead of $H + H_1$** when asked for "maximum height *from the ground*" (`L06 p28`).
- **Using $R = u^2\sin 2\theta/g$ for tower projection:** **WRONG!** Because launch and landing elevations differ; always compute $R = u_x T$.
- **Confusing distance from tower foot ($R$) with straight-line displacement from release point ($\sqrt{R^2 + H^2}$)** (`PYQ p16 Q6, Q8`).

### Verified Worked Examples
1. **Tower upward throw** (`Motion in a Plane 06 Class Notes.pdf`, `Page 26–27`, Q6):  
   $H = 20\text{ m}$, $u = 25\text{ m/s}$, $\theta = 37^\circ$ ($u_x = 20\text{ m/s}$, $u_y = 15\text{ m/s}$).  
   $-20 = 15t - 5t^2 \implies t^2 - 3t - 4 = 0 \implies t = +4\text{ s}$ (and $-1\text{ s}$, giving $T_{\text{down}} = 1\text{ s}$). $R = 20(4) = 80\text{ m}$; $\vec{v} = 20\hat{i} - 25\hat{j}\text{ m/s}$; $\tan\beta = 25/20 = 5/4$. By `RY Exclusive`: $T_{AC} = 3\text{ s}$, $T_{CB} = 4 - 3 = 1\text{ s}$.
2. **Staircase minimum velocity** (`Top Relevant PYQ's of JEE Mains Motion in a Plane.pdf`, `Page 16`, Q11; Sol `Page 21`):  
   Steps $0.1\text{ m}$ high & $0.1\text{ m}$ wide; to just hit step 5, clear 4 steps: $\Delta y = 0.4\text{ m} = \frac{1}{2}(10)t^2 \implies t = \sqrt{0.08}\text{ s}$; $u = \frac{0.4}{\sqrt{0.08}} = \sqrt{2}\text{ m/s} \implies x = 2$.

---

## 5. Inclined-Plane Projectile Motion (Up & Down)

**Sources:** `Motion in a Plane 07 Class Notes.pdf` (`p13–p24`), `Motion in a Plane 08 Class Notes.pdf` (`p5–p8`), `Top Relevant PYQ's of JEE Mains Motion in a Plane.pdf` (`p15, p18`)

### Rotated Coordinate System (`L07 p13`, `L08 p8`)
Let $\alpha$ be the **incline angle with horizontal**, and $\theta$ be the **projection angle measured from the incline** (so angle with horizontal is $\theta + \alpha$ going up, or $\theta - \alpha$ going down).
Set **$+x$ along the incline** and **$+y$ perpendicular (outward) to the incline**:
- Initial velocity: $u_x = u\cos\theta$, $u_y = u\sin\theta$.
- Gravity components: $a_y = -g\cos\alpha$ (always); $a_x = -g\sin\alpha$ (**up** incline) or $+g\sin\alpha$ (**down** incline).

### Complete Side-by-Side Table (`Motion in a Plane 08 Class Notes.pdf`, `Page 8`)

| Parameter | **Up the Inclined Plane** | **Down the Inclined Plane** ($\alpha \to -\alpha$) |
|---|---|---|
| Time of Flight ($T$) | $\displaystyle\frac{2u\sin\theta}{g\cos\alpha}$ | $\displaystyle\frac{2u\sin\theta}{g\cos\alpha}$ *(unchanged!)* |
| Max Height $\perp$ to Incline ($H_{\max}$) | $\displaystyle\frac{u^2\sin^2\theta}{2g\cos\alpha}$ | $\displaystyle\frac{u^2\sin^2\theta}{2g\cos\alpha}$ *(unchanged!)* |
| Range Along Incline ($R$) | $\displaystyle u\cos\theta\,T - \frac{1}{2}g\sin\alpha\,T^2$ | $\displaystyle u\cos\theta\,T + \frac{1}{2}g\sin\alpha\,T^2$ |
| Range (Closed Form, `L08 p5`) | $\displaystyle\frac{u^2}{g\cos^2\alpha}\bigl[\sin(2\theta + \alpha) - \sin\alpha\bigr]$ | $\displaystyle\frac{u^2}{g\cos^2\alpha}\bigl[\sin(2\theta - \alpha) + \sin\alpha\bigr]$ |
| **Max-Range Angle $\theta$ (`L07 p23`, `L08 p6`)** | $\displaystyle\frac{\pi}{4} - \frac{\alpha}{2} = 45^\circ - \frac{\alpha}{2}$ | $\displaystyle\frac{\pi}{4} + \frac{\alpha}{2} = 45^\circ + \frac{\alpha}{2}$ |
| **Maximum Range ($R_{\max}$)** | $\displaystyle\frac{u^2}{g(1 + \sin\alpha)}$ | $\displaystyle\frac{u^2}{g(1 - \sin\alpha)}$ |
| **Perpendicular Strike on Incline (`L07 p18`)** | $\displaystyle 2\tan\alpha\tan\theta = 1 \iff \cot\theta = 2\tan\alpha$ | *Impossible for $\theta \in (0^\circ, 90^\circ)$* ($a_x > 0$!) |

> ### ★ `RY EXCLUSIVE` #2 — Inclined Range via Horizontal Projection (`Motion in a Plane 07 Class Notes.pdf`, `Page 19`)
> **Exact teacher tag:** Blue cloud border — **`# RY Exclusive.`**  
> Instead of grinding through $R = u\cos\theta\,T - \frac{1}{2}g\sin\alpha\,T^2$, project onto the **true horizontal** ($a_x^{\text{horiz}} = 0$):
> $$x = R\cos\alpha = u\cos(\alpha + \theta)\cdot T \implies \boxed{R = \frac{u\cos(\alpha + \theta)\cdot T}{\cos\alpha}} \quad \left(T = \frac{2u\sin\theta}{g\cos\alpha}\right)$$
> *(For down the incline, replace $\alpha \to -\alpha$: $R = \frac{u\cos(\theta - \alpha)\cdot T}{\cos\alpha}$. Notice $\alpha + \theta$ is simply the launch angle with the horizontal!)*

- **★ Angle-Bisector Rule (`L07 p23`):** *"Range is maximum if angle of projection with inclined plane is angle bisector of vertical line and inclined line."* (Up: bisects $90^\circ - \alpha \implies 45^\circ - \frac{\alpha}{2}$; Down: bisects $90^\circ + \alpha \implies 45^\circ + \frac{\alpha}{2}$.)
- **★ `α → -α` Substitution Trick (`L08 p6`):** *"up walle Result mai α ko => -α sai replace kar do."* Converts **every** up-incline formula immediately to down-incline!

### Common Mistakes / Traps
- **Confusing $\theta$ (angle with incline) vs $\beta = \theta + \alpha$ (angle with horizontal)!** Always check the wording (`L07 p20` gives $60^\circ$ with *horizontal*, so $\theta = 60^\circ - 30^\circ = 30^\circ$!).
- **Calling $H_{\max} = \frac{u^2\sin^2\theta}{2g\cos\alpha}$ "height above horizontal ground":** No! It is the maximum **perpendicular distance** from the inclined plane.
- **Using $R = \frac{u^2\sin 2\theta}{g}$ on an incline:** Invalid because $a_x \ne 0$ along the incline!

### Verified Worked Examples
1. **Using `RY Exclusive` #2** (`Motion in a Plane 07 Class Notes.pdf`, `Page 20`, Q13):  
   Incline $\alpha = 30^\circ$, stone projected at $60^\circ$ with horizontal, lands after time $t$.  
   $R\cos 30^\circ = u\cos 60^\circ \cdot t \implies R = \frac{u(1/2)t}{\sqrt{3}/2} = \frac{ut}{\sqrt{3}}$.
2. **Up vs Down maximum range** (`Motion in a Plane 08 Class Notes.pdf`, `Page 7`, Q1):  
   $u = 20\text{ m/s}$, $\alpha = 30^\circ$, $g = 10\text{ m/s}^2$.  
   Down: $\theta_A = 45^\circ + 15^\circ = 60^\circ$, $R_{A,\max} = \frac{400}{10(1 - 1/2)} = 80\text{ m}$.  
   Up: $\theta_B = 45^\circ - 15^\circ = 30^\circ$, $R_{B,\max} = \frac{400}{10(1 + 1/2)} = \frac{80}{3}\text{ m}$.

---

## 6. Relative Motion (1D & 2D)

**Sources:** `Motion in a Plane 08 Class Notes.pdf` (`p9–p17`), `Motion in a Plane 09  Class Notes.pdf` (`p4–p17`), `Motion in a Plane 10 Class Notes.pdf` (`p17–p26`), `PRO 03  Motion in a Plane.pdf` (`p4, p8–p9`), `Top Relevant PYQ's of JEE Mains Motion in a Plane.pdf` (`p22–p31`)

### Fundamental Frame Transformation Equations (`L08 p9–p11`)
For any two objects $A$ and $B$ observed from a common inertial frame (usually ground $G$):
$$\vec{r}_{BA} = \vec{r}_B - \vec{r}_A, \qquad \vec{v}_{BA} = \vec{v}_B - \vec{v}_A, \qquad \vec{a}_{BA} = \vec{a}_B - \vec{a}_A$$
- **Antisymmetry:** $\vec{v}_{AB} = -\vec{v}_{BA}$, $\vec{r}_{AB} = -\vec{r}_{BA}$, $\vec{a}_{AB} = -\vec{a}_{BA}$.
- **Ground-frame reconstruction:** $\vec{v}_B = \vec{v}_{BA} + \vec{v}_A$ (e.g., $\vec{v}_{\text{man/ground}} = \vec{v}_{\text{man/escalator}} + \vec{v}_{\text{escalator/ground}}$).
- **Time is frame-independent** (in Newtonian mechanics): $t$ of crossing, meeting, or landing is identical in all frames!
- **Constant relative acceleration equations:** When $\vec{a}_{BA} = \text{const}$:
  $$\vec{v}_{BA} = \vec{u}_{BA} + \vec{a}_{BA}t, \qquad \vec{s}_{BA} = \vec{u}_{BA}t + \frac{1}{2}\vec{a}_{BA}t^2, \qquad v_{BA}^2 = u_{BA}^2 + 2a_{BA}s_{BA}\;\text{(1D)}$$
- **Same acceleration ($\vec{a}_A = \vec{a}_B \implies \vec{a}_{BA} = \vec{0}$):** Relative motion is **uniform straight-line motion** — crucial for two projectiles in flight (`L09 p17`, `L10 p20`)!
  - Time to meet: $T = \frac{|\vec{s}_{AB}|}{|\vec{u}_{AB}|}$ (provided $\vec{u}_{AB}$ points toward each other along $AB$).

### Classic 1D & 2D Relative-Motion Formulas
- **Two trains passing (`PRO 03 Q15`, `L09 p9–p10`):** Total distance $= l_1 + l_2$.
  - Opposite directions: $v_{\text{rel}} = v_1 + v_2$. Same direction: $v_{\text{rel}} = |v_1 - v_2|$.
- **Braking collision avoidance (`PYQ p23 Q8`, `L09 p8`):** Stop relative speed $u_{BA}$ under relative retardation $a_{BA}$: $s_{\text{stop}} = \frac{u_{BA}^2}{2a_{BA}} \le d_{\text{initial}}$. *(Watch unit traps like $1\text{ cm/s}^2$ vs $\text{m/s}^2$ in `L09 p8`!)*
- **Combined-Speed Time Shortcut — Moving Trolley / Walkway / Escalator (`L09 p13, p15–p16`):**
  If object alone takes $T_1$ to cover distance $d$ and moving medium alone takes $T_2$ to cover the **same** $d$:
  $$\boxed{T_{\text{same dir}} = \frac{T_1 T_2}{T_1 + T_2}}, \qquad T_{\text{opposite dir}} = \frac{T_1 T_2}{|T_2 - T_1|}\;\text{(for faster entity)}$$
  *Limitations:* Valid only for **constant speeds**, **same displacement $d$**, one-way trip (NOT round trips where return speed differs, e.g., `PRO 03 Q35`).
- **Projectile thrown from moving/accelerating platform (`L10 p24–p26`, `PRO 03 Q40`, `PYQ p24 Q16`):**
  > **★ Green-Boxed Ground-Frame Rule (`L10 p26`):** *"Jab bhi koi object hawa mai hoga uska acceleration ground frame mai = -g m/s²."*
  1. Initial ball velocity in ground frame: $\vec{u}_{b} = \vec{u}_{b/T} + \vec{u}_T(t=0)$ (only **velocity** adds, NOT platform acceleration!).
  2. In air: $\vec{a}_b = -g\hat{j}$ in ground frame! So $T = \frac{2u_{by}}{g}$, $H_{\max} = \frac{u_{by}^2}{2g}$, $R = u_{bx}T$.
  3. Meanwhile platform moves $s_T = u_T T + \frac{1}{2}a_T T^2$. Landing gap relative to thrower $= R - s_T$ (zero if $a_T = 0$ and thrown straight up relative to platform!).

### Common Mistakes / Traps
- **Adding $\vec{a}_T$ to the projectile in air** (in ground frame): Wrong! Once released, the ball loses contact with the truck; its ground acceleration is strictly $-g\hat{j}$.
- **Using the same symbol on both sides** (`PYQ p27 Q4` note): Write $\vec{v}_{b/g} = \vec{v}_{b/\text{esc}} + \vec{v}_{\text{esc}/g}$ clearly!
- **Mixing km/h and m/s** (`1 km/h = 5/18 m/s`) or **cm/s² and m/s²** (`L09 p8`).
- **Meeting twice / thrice (`L09 p6`, `PYQ p24 Q15`):** If $a_P = kt$ and $a_Q = a$ (constant), $\Delta x(t)$ is a **cubic** polynomial, permitting up to **3 crossings** (including $t = 0$)!

### Verified Worked Examples
1. **Escalator shortcut** (`Motion in a Plane 09  Class Notes.pdf`, `Page 16`, Q11, `[JEE Main 2019]`):  
   Standing on moving escalator: $T_1 = 60\text{ s}$. Walking on stationary escalator: $T_2 = 90\text{ s}$. Walking up moving escalator: $T = \frac{60 \times 90}{60 + 90} = \frac{5400}{150} = 36\text{ s}$.
2. **Ball thrown from accelerating truck** (`Motion in a Plane 10 Class Notes.pdf`, `Page 25–26`, Q9):  
   Truck has $u_T = 10\text{ m/s}$, $a_T = 2\text{ m/s}^2$. Billu throws ball at $50\text{ m/s}$ at $37^\circ$ w.r.t. himself ($\vec{v}_{bT} = 40\hat{i} + 30\hat{j}$).  
   Ground frame at $t=0$: $\vec{v}_b = (40+10)\hat{i} + 30\hat{j} = 50\hat{i} + 30\hat{j}\text{ m/s}$, $\vec{a}_b = -10\hat{j}\text{ m/s}^2$.  
   $T = \frac{2(30)}{10} = 6\text{ s}$, $H_{\max} = \frac{30^2}{20} = 45\text{ m}$, $R = 50(6) = 300\text{ m}$.  
   Truck displacement: $s_T = 10(6) + \frac{1}{2}(2)(6)^2 = 96\text{ m}$. Separation when ball lands $= 300 - 96 = 204\text{ m}$ ahead of Billu!

---

## 7. River-Boat Problems — All 4 Cases

**Sources:** `Motion in a Plane 10 Class Notes.pdf` (`p27–p35`), `Motion in a Plane 11 Class Notes.pdf` (`p8–p22`), `PRO 03  Motion in a Plane.pdf` (`p2–p3, p5, p10`), `Top Relevant PYQ's of JEE Mains Motion in a Plane.pdf` (`p23–p24, p28–p30`)

Let river width $= L$ (along $+y$), river flow $\vec{v}_R = u\hat{i}$ (along $+x$), boat velocity **relative to still water** $|\vec{v}_{BR}| = v$, steered at angle $\theta$ **west of normal** (upstream from $+y$):
$$\vec{v}_{BR} = (-v\sin\theta)\hat{i} + (v\cos\theta)\hat{j} \implies \vec{v}_B = \vec{v}_{BR} + \vec{v}_R = (u - v\sin\theta)\hat{i} + (v\cos\theta)\hat{j}$$
*(Note: $\theta$ with downstream flow is $\alpha = 90^\circ + \theta$!)*

**Master Crossing Equations (`L10 p31`):**
$$T = \frac{L}{v_y} = \frac{L}{v\cos\theta}, \qquad \text{Drift } D = v_x T = (u - v\sin\theta)\frac{L}{v\cos\theta}$$

### Summary of All 4 Special Cases (`L11 p8–p22`)

| Case | Objective | Condition | Steering Angle | Crossing Time ($T$) | Drift ($D$) |
|---|---|---|---|---|---|
| **Case 1** (`L11 p8–p9`) | **Minimum Time** | Any $u, v > 0$ | $\theta = 0^\circ$ ($\vec{v}_{BR} \perp$ bank; $90^\circ$ to flow) | $T_{\min} = \dfrac{L}{v}$ *(indep. of $u$!)* | $D = \dfrac{uL}{v}$ |
| **Case 2** (`L11 p10–p16`) | **Zero Drift / Shortest Path** | **Requires $v > u$** ($v_{BR} > v_R$) | $\sin\theta = \dfrac{u}{v}$ *(or $90^\circ+\theta$ from flow)* | $T = \dfrac{L}{\sqrt{v^2 - u^2}}$ | $D = 0$ (path $= L$) |
| **Case 3** (`L11 p17–p19`) | **Minimum Drift** | **When $v < u$** ($v_{BR} < v_R$) | $\sin\theta = \dfrac{v}{u}$ *(note inverted ratio!)* | $T = \dfrac{Lu}{v\sqrt{u^2 - v^2}}$ | $D_{\min} = L\cot\theta = L\dfrac{\sqrt{u^2 - v^2}}{v}$ |
| **Case 4** (`L11 p20–p22`) | **Reach Arbitrary Target $B$** (line $AB$ at $\theta$ to flow) | $\vec{v}_B$ strictly along $AB$ (angle $\alpha$ from $AB$ toward upstream) | $v\sin\alpha = u\sin\theta$ | $T = \dfrac{AB}{v\cos\alpha + u\cos\theta}$ | Hits $B$ directly |

*(Note: For Case 3, $D_{\min}$ requires $\frac{dD}{d\theta} = 0$, geometrically $\vec{v}_{BR} \perp \vec{v}_B$, giving $\sin\theta = v/u$ — exact inverse of Case 2!)*

### Common Mistakes / Traps
- **Reporting $\theta$ instead of $90^\circ + \theta$** when asked *"angle with respect to the **stream/flow** direction"* (`L11 p14`: $\theta = 30^\circ$, answer is $120^\circ$!).
- **Confusing $\sin\theta = u/v$ (Case 2, $v > u$) with $\sin\theta = v/u$ (Case 3, $v < u$)!** Check $\sin\theta \le 1$ to catch instantly!
- **Saying $v_{BR}$ speed is along ground path:** No! $v$ is relative to water; ground speed is $|\vec{v}_{BR} + \vec{v}_R|$.
- **Equal speeds $v = u$:** Zero drift is impossible ($\sin\theta = 1 \implies \theta = 90^\circ \implies v_y = 0$, never crosses!).

### Verified Worked Examples
1. **Shortest time vs shortest path** (`Motion in a Plane 11 Class Notes.pdf`, `Page 16`, Q09, 4-star `Reattempt`):  
   Min time $= 10\text{ min}$, drift $= 120\text{ m}$; shortest path $= 12.5\text{ min}$ ($v > \sqrt{2}u$).  
   From Case 1: $u = \frac{120}{10} = 12\text{ m/min}$, $\frac{L}{v} = 10$. From Case 2: $12.5 = \frac{L}{v\cos\theta} = \frac{10}{\cos\theta} \implies \cos\theta = \frac{4}{5} \implies \theta = 37^\circ$. Then $\sin 37^\circ = \frac{u}{v} = \frac{3}{5} \implies v = 20\text{ m/min}$, $L = 10(20) = 200\text{ m}$.
2. **Minimum drift ($v < u$)** (`Motion in a Plane 11 Class Notes.pdf`, `Page 19`, Q11):  
   $v = 5\text{ km/h}$, $u = 6\text{ km/h}$, $L = 200\text{ m}$. $\sin\theta = \frac{5}{6} \implies \cot\theta = \frac{\sqrt{36 - 25}}{5} = \frac{\sqrt{11}}{5}$. $D_{\min} = 200 \times \frac{\sqrt{11}}{5} = 40\sqrt{11}\text{ m}$.

---

## 8. Wind-Aeroplane Problems

**Sources:** `Motion in a Plane 12 Class Notes.pdf` (`p6–p11`)

### Core Equation
Exact 2D vector analogue of river-boat (`water → air/wind`, `boat → plane`):
$$\vec{v}_P = \vec{v}_{PW} + \vec{v}_W$$
where $\vec{v}_{PW}$ is plane velocity in **still air** (magnitude $v$), $\vec{v}_W$ is **wind** velocity (magnitude $u$), and $\vec{v}_P$ is plane velocity **relative to ground**.

### Round-Trip & Square-Loop Master Formulas (`L12 p10–p11`, requires $v > u$)
- **Along wind (length $L$, downwind + upwind):**
  $$T_\parallel = \frac{L}{v + u} + \frac{L}{v - u} = \frac{2vL}{v^2 - u^2}$$
- **Perpendicular to wind (length $L$, out + back, zero drift):**
  $$T_\perp = \frac{L}{\sqrt{v^2 - u^2}} + \frac{L}{\sqrt{v^2 - u^2}} = \frac{2L}{\sqrt{v^2 - u^2}}$$
- **Square loop of side $L$ (`L12 p11`, green-boxed formula):**
  $$\boxed{T_{\text{square}} = \frac{2vL}{v^2 - u^2} + \frac{2L}{\sqrt{v^2 - u^2}}}$$
- **Universal Inequality ($0 < u < v$):**
  $$T_\parallel > T_\perp > T_0 = \frac{2L}{v}$$
  *(Because $\frac{1}{1 - u^2/v^2} > \frac{1}{\sqrt{1 - u^2/v^2}} > 1$! Wind ALWAYS lengthens any closed round trip!)*

### Common Mistakes / Traps
- **"Wind blowing *from* the West" means $\vec{v}_W$ points *Eastward* ($+u\hat{i}$)!** Meteorological wording specifies the *origin* compass direction, NOT the destination. *(Note: On `L12 p9`, the written slide vector puts $-50\hat{i}$ instead of $+50\hat{i}$, though the resultant speed magnitude $\sqrt{50^2 + 200^2} = 50\sqrt{17}\text{ m/s}$ is unchanged.)*
- **"Heading North" vs "Flying straight North (relative to ground)":** *Heading* gives $\vec{v}_{PW}$; *actual track* gives $\vec{v}_P$.
- **Assuming tailwind & headwind cancel:** Wrong! You spend *more time* fighting the headwind than riding the tailwind, so $T_\parallel > T_0$.

### Verified Worked Example
- **Resultant speed with crosswind** (`Motion in a Plane 12 Class Notes.pdf`, `Page 9`, Q4, `[JEE Main 2024]`):  
  Plane heads straight North at $v_{PW} = 200\text{ m/s}$ ($\vec{v}_{PW} = 200\hat{j}$); wind blows *from* the West at $50\text{ m/s}$ ($\vec{v}_W = +50\hat{i}$ Eastward).  
  $\vec{v}_P = 50\hat{i} + 200\hat{j} \implies |\vec{v}_P| = \sqrt{50^2 + 200^2} = 50\sqrt{17}\text{ m/s}$.

---

## 9. Rain-Man & Flag-Fluttering Problems

**Sources:** `Motion in a Plane 12 Class Notes.pdf` (`p12–p23`), `Motion in a Plane 13 Class Notes.pdf` (`p4–p5`), `PRO 03  Motion in a Plane.pdf` (`p5`), `Top Relevant PYQ's of JEE Mains Motion in a Plane.pdf` (`p22, p26, p28`)

### Rain-Man Problems (`L12 p12–p21`)
- **Relative velocity of rain w.r.t. man:**
  $$\vec{v}_{RM} = \vec{v}_R - \vec{v}_M$$
- **Umbrella Rule:** Hold the umbrella **pointing directly opposite to $\vec{v}_{RM}$** (so rain hits the umbrella top along $\vec{v}_{RM}$).
- **Angle with vertical ($\theta$):** If $\vec{v}_R = v_{rx}\hat{i} - v_{ry}\hat{j}$ and $\vec{v}_M = v_m\hat{i}$, then $\vec{v}_{RM} = (v_{rx} - v_m)\hat{i} - v_{ry}\hat{j}$:
  $$\tan\theta = \frac{|v_{rx} - v_m|}{v_{ry}}$$
- **Vertical-rain special case** ($\vec{v}_R = -v_R\hat{j}$): Running at $v_M$ makes rain appear tilted **into the runner's face** at $\tan\theta = \frac{v_M}{v_R}$ from vertical.
- **Tilted-rain cancellation trick (`L12 p19`, `PRO 03 Q16`):** If rain appears vertical while man runs at $v_M$, then **$v_{rx} = v_M$** (both magnitude AND direction!).

### Flag-Fluttering Problems (`L12 p22–p23`, `L13 p4–p5`)
- **Relative velocity of wind w.r.t. car/boat/mast:**
  $$\vec{v}_{WC} = \vec{v}_W - \vec{v}_C$$
- **Fluttering Rule:** A flag mounted on a moving vehicle flutters strictly in the direction of **$\vec{v}_{WC}$**!
- *(A flag on the stationary ground/shore flutters strictly along $\vec{v}_W$ — see `PRO 03 Q17`.)*
- **Note on vector wording:** If $\vec{v}_{WC} = -a\hat{i} - b\hat{j}$ ($a, b > 0$), the flag flutters in the **South-West** quadrant (at $\tan^{-1}(b/a)$ South of West).

### Common Mistakes / Traps
- **Forgetting to reverse $\vec{v}_M$ or $\vec{v}_C$!** Always compute **subtracted** velocity ($\vec{v}_R - \vec{v}_M$, $\vec{v}_W - \vec{v}_C$), unlike River-Boat/Wind-Plane where velocities **add** ($\vec{v}_{BR} + \vec{v}_R$). *(Compare side-by-side summary on `L13 p5`!)*
- **Confusing angle with *vertical* vs angle with *horizontal*:** `PYQ p22 Q2` gives $60^\circ$ & $45^\circ$ with **horizontal** ($\cot 60^\circ$ vs $\tan 60^\circ$!).
- **Flag direction vs wind origin:** *"Wind from East to West"* = $\vec{v}_W = -v_W\hat{i}$ (Westward).

### Verified Worked Examples
1. **Rain-Man tilted rain** (`Motion in a Plane 12 Class Notes.pdf`, `Page 19`, Q10, `[JEE Main 2019]`):  
   Standing man holds umbrella at $30^\circ$ with vertical; running at $10\text{ km/h}$, rain hits head vertically. Hence $v_{rx} = 10\text{ km/h}$ and $\sin 30^\circ = \frac{v_{rx}}{v_R} = \frac{10}{v_R} \implies v_R = 20\text{ km/h}$.
2. **Flag fluttering** (`Motion in a Plane 12 Class Notes.pdf`, `Page 23`, Q12, `[JEE Main 2021]`):  
   Car moves North at $20\text{ km/h}$ ($\vec{v}_C = 20\hat{j}$); wind blows East→West at $20\text{ km/h}$ ($\vec{v}_W = -20\hat{i}$).  
   $\vec{v}_{WC} = \vec{v}_W - \vec{v}_C = -20\hat{i} - 20\hat{j} \implies$ flutters **South-West** ($45^\circ$ S of W).

---

## 10. Condition of Collision & Minimum Distance of Approach

**Sources:** `Motion in a Plane 13 Class Notes.pdf` (`p6–p21`), `PRO 03  Motion in a Plane.pdf` (`p4`)

### Condition of Collision
- **Case 1 — Uniform velocities ($\vec{a}_A = \vec{a}_B = \vec{0}$)** (`L13 p6–p9`).
- **Case 2 — Equal accelerations ($\vec{a}_A = \vec{a}_B = \vec{a}_0 \implies \vec{a}_{BA} = \vec{0}$, e.g., two projectiles in air!)** (`L13 p10–p16`).

In **both** cases, relative acceleration is zero, so in $A$'s frame, $B$ moves in a straight line at constant velocity $\vec{v}_{BA} = \vec{v}_B - \vec{v}_A$. They collide iff:
$$\vec{v}_{BA} \parallel \vec{r}_{AB} \quad (\text{i.e., } \vec{v}_{BA} \text{ points directly from } B \text{ toward } A)$$

> **★ Starred Collision Rule (`Motion in a Plane 13 Class Notes.pdf`, `Page 13`):**  
> *"A and B ko join karne walli line kai $\perp$ components cancel out hone chahiye. $\vec{v}_{BA}$ along line 'AB' (towards A)."*
> 1. **Perpendicular condition:** $v_{A\perp} = v_{B\perp}$ (same sense $\perp$ to line $AB$).
> 2. **Closing condition:** $v_{\text{close}} = v_{B\parallel} - v_{A\parallel} > 0$ (directed toward each other along $AB$).
> 3. **Time of collision:** $T = \dfrac{AB}{v_{\text{close}}}$.

### Minimum Distance of Approach ($d_{\min}$) — When Collision Does Not Occur (`L13 p17–p21`)
For $\vec{a}_{BA} = \vec{0}$, fix $A$ at rest and draw the straight-line path of $B$ along $\vec{v}_{BA}$ from $B$'s initial position:
- **Geometric Method (RY Sir's method, `L13 p18`):**
  Drop a perpendicular from $A$ onto the line of $\vec{v}_{BA}$ (foot $Q$). If angle between initial line $BA$ and $\vec{v}_{BA}$ is $\phi$:
  - If **$0^\circ \le \phi < 90^\circ$ (closing initially):**
    $$d_{\min} = |\vec{r}_{BA}(0)|\sin\phi = \frac{|\vec{r}_{BA}(0) \times \vec{v}_{BA}|}{|\vec{v}_{BA}|}, \qquad t_{\min} = \frac{|\vec{r}_{BA}(0)|\cos\phi}{|\vec{v}_{BA}|} = -\frac{\vec{r}_{BA}(0)\cdot\vec{v}_{BA}}{|\vec{v}_{BA}|^2}$$
  - If **$\phi \ge 90^\circ$ (already separating, i.e., $\vec{r}_{BA}(0)\cdot\vec{v}_{BA} \ge 0$):**
    $$d_{\min} = |\vec{r}_{BA}(0)| \quad \text{at } t_{\min} = 0$$
- **Calculus Alternative (works even if $\vec{a}_{BA} \ne \vec{0}$!):** Write $s^2(t) = |\vec{r}_{BA}(t)|^2$, solve $\frac{d(s^2)}{dt} = 0$ for $t \ge 0$, check endpoints.

### Common Mistakes / Traps
- **Equating $\perp$ components without checking the *closing* sign!** If $\vec{v}_{BA}$ points *away* from $A$, they never collide.
- **Checking distance when Car A reaches intersection $O$ (`L13 p17`):** At $T_A = 90/12 = 7.5\text{ s}$, Car $B$ is still $90 - 9(7.5) = 22.5\text{ m}$ from $O$ — that's **NOT** $d_{\min}$ ($d_{\min} = 18\text{ m}$ occurs later, at $t = 8.4\text{ s}$!).
- **Applying $\vec{a}_{12} = \vec{0}$ to unequal launch times** without first evolving the earlier projectile up to the second launch instant!

### Verified Worked Examples
1. **Two projectiles colliding** (`PRO 03  Motion in a Plane.pdf`, `Page 4`, Q11; Sol `Page 16`):  
   $A$ is $100\text{ m}$ above and $100\sqrt{3}\text{ m}$ left of $B$ ($AB = 200\text{ m}$, line $AB$ at $30^\circ$ to horizontal). Both launched at $20\text{ m/s}$ ($A$ horizontal, $B$ at $\theta$ above line $AB$).  
   By `L13 p13`: $20\sin\theta = 20\sin 30^\circ \implies \theta = 30^\circ$; $v_{\text{close}} = 20\cos 30^\circ + 20\cos 30^\circ = 20\sqrt{3}\text{ m/s} \implies t = \frac{200}{20\sqrt{3}} = \frac{10}{\sqrt{3}}\text{ s}$.
2. **Perpendicular roads $d_{\min}$** (`Motion in a Plane 13 Class Notes.pdf`, `Page 17–19`, Q09, `Reattempt`):  
   $A$ at $(-90, 0)$ moving $+12\hat{i}\text{ m/s}$; $B$ at $(0, -90)$ moving $+9\hat{j}\text{ m/s}$.  
   $\vec{r}_{BA} = 90\hat{i} - 90\hat{j}$, $\vec{v}_{BA} = -12\hat{i} + 9\hat{j}$ ($|\vec{v}_{BA}| = 15\text{ m/s}$).  
   $t_{\min} = -\frac{90(-12) + (-90)(9)}{225} = \frac{1890}{225} = \frac{126}{15} = 8.4\text{ s}$.  
   At $t = 8.4\text{ s}$: $A = (10.8, 0)$, $B = (0, -14.4) \implies d_{\min} = \sqrt{10.8^2 + 14.4^2} = 18\text{ m}$.

---

## 11. `RY EXPLOSIVE / RY EXCLUSIVE` — Teacher's Shortcut Master Compendium

> **Tag Note:** Zero literal `"RY Explosive"` / `"Mentos Zindagi"` tags appear in this chapter's PDFs. RY Sir labels his branded shortcuts **`"RY Exclusive"`** (**2 confirmed hits**: `L06 p27`, `L07 p19`), supplemented by **6 starred / boxed rules** (`L08 p6`, `L07 p23`, `L09 p13`, `L02 p12`, `L10 p26`, `L13 p13`).

### Shortcut 1 — `RY: Exclusive.` Tower Projection Decomposition (`L06 p27`)
- **Rule:** Split an upward tower trajectory ($A \to B$) at launch elevation ($C$) into **G2G ($A \to C$)** + **downward tower throw ($C \to B$)**. Then $T_{AC} = \frac{2u_y}{g}$, $H_1 = \frac{u_y^2}{2g}$, and $T_{\text{up}} - T_{\text{down}} = T_{AC}$.
- **Conditions:** Constant $g$, flat ground at tower base, identical launch speed $u$ and angle magnitude $\theta$ for $+\theta$ vs $-\theta$.
- **Applied Q** (`Motion in a Plane 06 Class Notes.pdf`, `Page 26–27`, Q6): $H = 20\text{ m}$, $u = 25\text{ m/s}$, $\theta = 37^\circ$ ($u_y = 15\text{ m/s}$). Find time of flight for upward throw vs downward throw ($-37^\circ$).
  - *Standard method:* Solve two separate quadratics: $-20 = 15t - 5t^2 \implies T_{\text{up}} = 4\text{ s}$ and $-20 = -15t - 5t^2 \implies T_{\text{down}} = 1\text{ s}$.
  - *`RY Exclusive` method:* Solve only the upward quadratic (roots $+4, -1$), read off $T_{\text{up}} = 4\text{ s}$ and $T_{\text{down}} = |-1| = 1\text{ s}$ immediately — verified by $T_{\text{up}} - T_{\text{down}} = 3\text{ s} = \frac{2(15)}{10} = T_{AC}$!
  - *Why it wins:* Cuts quadratic solving in half and directly yields $H_{\max,\text{ground}} = H + \frac{u_y^2}{2g}$ (`L06 p28`).

### Shortcut 2 — `# RY Exclusive.` Inclined Range via Horizontal Projection (`L07 p19`)
- **Rule:** $R = \dfrac{u\cos(\alpha + \theta)\cdot T}{\cos\alpha}$, where $T = \dfrac{2u\sin\theta}{g\cos\alpha}$ (replace $\alpha \to -\alpha$ for down-incline).
- **Conditions:** Launch from incline surface ($\alpha$ = incline angle, $\theta$ = angle with incline, so $\alpha + \theta$ = angle with horizontal). Constant $g$, no air drag.
- **Applied Q** (`Motion in a Plane 07 Class Notes.pdf`, `Page 20`, Q13): Incline $\alpha = 30^\circ$, stone projected at $60^\circ$ with horizontal, lands after time $t$. Find $R = AB$.
  - *Standard method:* Compute $\theta = 30^\circ$, find $u$ in terms of $t$ from $t = \frac{2u\sin 30^\circ}{g\cos 30^\circ} \implies g = \frac{2u}{\sqrt{3}t}$, substitute into $R = u\cos 30^\circ\,t - \frac{1}{2}g\sin 30^\circ\,t^2 = \frac{\sqrt{3}}{2}ut - \frac{1}{2}\left(\frac{2u}{\sqrt{3}t}\right)\frac{1}{2}t^2 = \frac{ut}{\sqrt{3}}$.
  - *`RY Exclusive` method:* $R\cos 30^\circ = u\cos 60^\circ \cdot t \implies R = \frac{u(1/2)t}{\sqrt{3}/2} = \frac{ut}{\sqrt{3}}$.
  - *Why it wins:* **1 line vs 5 lines**; completely skips $g$ and $a_x = -g\sin\alpha$!

### Shortcut 3 — Up → Down Incline Substitution Trick (`L08 p6`, Star-Bordered)
- **Rule:** *"up walle Result mai α ko => -α sai replace kar do."*
- **Applied Q** (`Motion in a Plane 08 Class Notes.pdf`, `Page 7`, Q1): $u = 20\text{ m/s}$, $\alpha = 30^\circ$. Find $\theta$ and $R_{\max}$ down the incline.
  - *Standard method:* Re-derive $R(\theta) = \frac{u^2}{g\cos^2\alpha}[\sin(2\theta-\alpha)+\sin\alpha]$, differentiate $dR/d\theta = 0 \implies \cos(2\theta-\alpha) = 0$.
  - *Shortcut:* Take up-incline results $\theta = 45^\circ - \frac{\alpha}{2}$, $R_{\max} = \frac{u^2}{g(1+\sin\alpha)}$, flip $\alpha \to -\alpha$: $\theta = 45^\circ + 15^\circ = 60^\circ$, $R_{\max} = \frac{400}{10(1 - 1/2)} = 80\text{ m}$.
  - *Why it wins:* Halves formula memorization with zero sign-error risk (just remember $T$ and $H_{\max}$ stay unchanged since $\cos(-\alpha) = \cos\alpha$).

### Shortcut 4 — Angle-Bisector Rule for Max Range on Incline (`L07 p23`, Boxed)
- **Rule:** Optimal launch direction **bisects the angle between the vertical and the inclined plane**.
- **Applied Q:** For an incline at $\alpha = 37^\circ$ going up, angle between vertical and incline is $53^\circ \implies \theta_{\text{opt}} = 26.5^\circ$ above incline (i.e., $63.5^\circ$ above horizontal!). Going down, angle is $127^\circ \implies \theta_{\text{opt}} = 63.5^\circ$ above incline ($26.5^\circ$ above horizontal!).
- *Why it wins:* Instant geometric sanity check — works even on conceptual MCQs without writing a single trig identity!

### Shortcut 5 — Combined-Speed Time Shortcut (`L09 p13, p15–p16`, Green Box)
- **Rule:** $T = \dfrac{T_1 T_2}{T_1 + T_2}$ (same direction, constant speeds, equal distance $d$).
- **Applied Q** (`Motion in a Plane 09  Class Notes.pdf`, `Page 15`, Q10): Standing escalator $T_1 = 1\text{ min}$, walking off-escalator $T_2 = 3\text{ min}$.
  - *Standard method:* $v_1 = d/1$, $v_2 = d/3$, $T = d/(v_1 + v_2) = d/(4d/3) = 3/4\text{ min} = 45\text{ s}$.
  - *Shortcut:* $T = \frac{1 \times 3}{1 + 3}\text{ min} = \frac{3}{4}\text{ min} = 45\text{ s}$.
  - *Limitation:* Do **NOT** use for opposite direction (use $\frac{T_1 T_2}{|T_2 - T_1|}$) or round trips!

### Shortcut 6 — Select One Axis Along $\vec{a}$ (`L02 p12`, Starred)
- **Rule:** `# Select one axis along the acceleration.` Forces $a_y = 0$ (uniform motion perpendicular to $\vec{a}$), so $v_{\min} = |u_y|$ occurs immediately when $v_x = 0$ ($t = -u_x/a_x$).
- **Applied Q** (`PRO 03  Motion in a Plane.pdf`, `Page 8`, Q37): $v_0 = 40\text{ m/s}$, $a = 4\text{ m/s}^2$, angle between $\vec{v}_0$ and $\vec{a}$ is $\varphi = 143^\circ$.
  - *Standard method:* Compute $v^2(t) = v_0^2 + a^2 t^2 + 2v_0 a t\cos 143^\circ$, differentiate $\frac{d(v^2)}{dt} = 0$.
  - *Shortcut:* Axis along $-\vec{a}$: $u_x = 40\cos 37^\circ = 32\text{ m/s}$, $a_x = -4\text{ m/s}^2 \implies v_x = 0$ at $t = 32/4 = 8\text{ s}$ (and $v_{\min} = 40\sin 37^\circ = 24\text{ m/s}$!).

### Shortcut 7 — Ground-Frame In-Air Rule (`L10 p26`, Green Box)
- **Rule:** *"Jab bhi koi object hawa mai hoga uska acceleration ground frame mai = -g m/s²."*
- **Applied Q** (`PRO 03  Motion in a Plane.pdf`, `Page 9`, Q40): Box slides left at $V_1$; particle thrown at $10\text{ m/s}$, $60^\circ$ w.r.t. box floor; ground observer sees zero horizontal displacement.
  - *Standard method:* Track box position, add pseudo-force check if accelerating, equate $x_{\text{box}}(T) + x_{\text{rel}}(T) = 0$.
  - *Shortcut:* Directly in ground frame, $u_x = u_{x,\text{rel}} - V_1 = 5 - V_1$. Zero horizontal displacement $\implies 5 - V_1 = 0 \implies V_1 = 5\text{ m/s}$! (One line!)

### Shortcut 8 — Cancel $\perp$ Velocity Components for Collision (`L13 p13`, Starred)
- **Rule:** *"A and B ko join karne walli line kai $\perp$ components cancel out hone chahiye. $\vec{v}_{BA}$ along line 'AB' (towards A)."*
- **Applied Q** (`PRO 03  Motion in a Plane.pdf`, `Page 4`, Q11): $A$ ($20\text{ m/s}$ horizontal, $30^\circ$ above $AB$) and $B$ ($20\text{ m/s}$, $\theta$ above $BA$), $AB = 200\text{ m}$.
  - *Standard method:* Write $\vec{v}_{AB} = (20 + 20\cos(\theta+30^\circ))\hat{i} - 20\sin(\theta+30^\circ)\hat{j}$, equate $\frac{v_y}{v_x} = \tan 30^\circ$, solve trig sum identity.
  - *Shortcut:* Equate $\perp$ components directly: $20\sin\theta = 20\sin 30^\circ \implies \theta = 30^\circ$; $t = \frac{200}{20\cos 30^\circ + 20\cos 30^\circ} = \frac{10}{\sqrt{3}}\text{ s}$!

---

## 12. Master One-Glance Formula Sheet

| Topic | Key Formula | Condition / Watch-Out |
|---|---|---|
| General 2D | $\vec{v} = \vec{u} + \vec{a}t$, $\Delta\vec{r} = \vec{u}t + \frac{1}{2}\vec{a}t^2$ | Constant $\vec{a}$ only |
| Min speed (const $\vec{a}$) | $v_{\min} = \|u_\perp\|$ at $t = -u_\parallel / a$ | Exists for $t > 0$ only if $\vec{u}\cdot\vec{a} < 0$ |
| G2G Projectile | $T = \frac{2u\sin\theta}{g}$, $H = \frac{u^2\sin^2\theta}{2g}$, $R = \frac{u^2\sin 2\theta}{g}$ | Same level, $a_x = 0$, $\theta$ w.r.t. horizontal |
| Fountain wet area | $A = \pi u^4 / g^2$ | Scales as $u^4$, not $u^2$ |
| $\vec{v} \perp \vec{u}$ | $t = \frac{u}{g\sin\theta}$, $v = u\cot\theta$ | Occurs iff $\theta \ge 45^\circ$ |
| Complementary angles | $T_1 T_2 = \frac{2R}{g}$, $R^2 = 16H_1 H_2$, $H_1 + H_2 = \frac{u^2}{2g}$ | $\alpha + \beta = 90^\circ$, same $u$ |
| EOT | $y = x\tan\theta\left(1 - \frac{x}{R}\right) = ax - bx^2$ | $R = a/b$, $H = a^2/(4b)$, $u = \sqrt{\frac{g(1+a^2)}{2b}}$ |
| Safety parabola | $y \le \frac{u^2}{2g} - \frac{gx^2}{2u^2}$ | Max reachable height at horizontal range $x$ |
| Tower throw | $-H = u_y T - \frac{1}{2}gT^2$; $T_{\text{up}} - T_{\text{down}} = \frac{2u_y}{g}$ | $T_{\text{up}} T_{\text{down}} = 2H/g$ (`RY Exclusive` `L06 p27`) |
| Inclined plane (up) | $T = \frac{2u\sin\theta}{g\cos\alpha}$, $R = \frac{u\cos(\alpha+\theta)T}{\cos\alpha}$, $R_{\max} = \frac{u^2}{g(1+\sin\alpha)}$ | $\theta$ w.r.t. incline (`RY Exclusive` `L07 p19`) |
| Inclined plane (down) | Replace $\alpha \to -\alpha$; $R_{\max} = \frac{u^2}{g(1-\sin\alpha)}$ | $\theta_{\text{opt}} = 45^\circ + \frac{\alpha}{2}$ (`L08 p6`) |
| Escalator / trolley | $T = \frac{T_1 T_2}{T_1 + T_2}$ | Same direction, const speed, same $d$ (`L09 p13`) |
| River-boat (min time) | $T_{\min} = \frac{L}{v}$, $D = \frac{uL}{v}$ | $\theta = 0^\circ$ ($\perp$ bank) |
| River-boat (zero drift) | $\sin\theta = \frac{u}{v}$, $T = \frac{L}{\sqrt{v^2 - u^2}}$ | Requires $v > u$; angle w.r.t. flow $= 90^\circ+\theta$ |
| River-boat (min drift) | $\sin\theta = \frac{v}{u}$, $D_{\min} = L\frac{\sqrt{u^2 - v^2}}{v}$ | Requires $v < u$ |
| Wind-aeroplane loop | $T_\parallel = \frac{2vL}{v^2 - u^2}$, $T_\perp = \frac{2L}{\sqrt{v^2 - u^2}}$ | $T_\parallel > T_\perp > T_0$ |
| Rain-man / Flag | $\vec{v}_{RM} = \vec{v}_R - \vec{v}_M$, $\vec{v}_{WC} = \vec{v}_W - \vec{v}_C$ | Subtraction (not addition!) |
| $d_{\min}$ ($\vec{a}_{12} = \vec{0}$) | $d_{\min} = \frac{|\vec{r}_{BA}\times\vec{v}_{BA}|}{|\vec{v}_{BA}|}$, $t_{\min} = -\frac{\vec{r}_{BA}\cdot\vec{v}_{BA}}{|\vec{v}_{BA}|^2}$ | If $t_{\min} < 0$, take $t = 0$ ($d_{\min} = |\vec{r}_{BA}(0)|$) |
