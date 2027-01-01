# Motion in a Plane — Important Questions

> **Subject:** Physics (Class 11 / JEE — Arjuna JEE 2.0 2027, Rahul Yadav / RY Sir, Physics Wallah)  
> **Primary Sources:**
> - `Physics/Motion in a Plane/Motion in a Plane 01 Class Notes.pdf` through `Motion in a Plane 13 Class Notes.pdf` (exact double-space filename: `Motion in a Plane 09  Class Notes.pdf`)
> - `Physics/Motion in a Plane/PRO 03  Motion in a Plane.pdf` (exact double-space filename)
> - `Physics/Motion in a Plane/Top Relevant PYQ's of JEE Mains Motion in a Plane.pdf`
>
> **Cross-Chapter Disclosure:** `Motion in a Plane 01 Class Notes.pdf` (`p5–p16`) solves the 12 Vectors HW problems from `Scalars and Vectors 06 Class Notes.pdf` (`p20–p31`). Those belong to *Scalars and Vectors* and are excluded from this question bank.  
> **RY Explosive / RY Exclusive Scan:** 0 literal `"RY Explosive"` tags; **2 confirmed `"RY Exclusive"` hits** (`L06 p27` tower decomposition & `L07 p19` inclined range formula) + **6 starred shortcuts** (`L02 p12`, `L07 p23`, `L08 p6`, `L09 p13/15/16`, `L10 p26`, `L13 p13`).

---

## SECTION 1 — Topic-Wise Quick Revision Sheet

### Topic 1: General 2D Motion
- **Core Rule:** `2D = 1D + 1D` (`L01 p19–p20`). Independent $x, y$ motions linked only by time $t$.
- **Constant $\vec{a}$ only:** $\vec{v} = \vec{u} + \vec{a}t$, $\Delta\vec{r} = \vec{u}t + \frac{1}{2}\vec{a}t^2$, $v_x^2 = u_x^2 + 2a_x\Delta x$. Variable $\vec{a}$ $\implies$ integrate component-wise!
- **Path rules:** $\vec{u}\parallel\vec{a}$ or $\vec{u}=0 \implies$ straight line; $\vec{u}\nparallel\vec{a} \implies$ parabola. $\vec{v}\cdot\vec{a} = 0 \implies$ extremum of speed.
- **★ Rotated-Axis Heuristic (`L02 p12`):** *"# Select one axis along the acceleration."* Makes $a_y = 0$, so $v_{\min} = |u_y|$ occurs when $v_x = 0$ ($t = -u_x/a_x$).
- **Traps:** Forgetting initial position $\vec{r}_i$ when computing $|\vec{r}_f|$; dropping $f''(x)v_x^2$ when differentiating $y = f(x)$.

### Topic 2: Ground-to-Ground Projectile & Equation of Trajectory
- **G2G Formulas ($\theta$ w.r.t. horizontal):** $T = \frac{2u\sin\theta}{g} = \frac{2u_y}{g}$, $H_{\max} = \frac{u^2\sin^2\theta}{2g} = \frac{u_y^2}{2g}$, $R = \frac{u^2\sin 2\theta}{g} = \frac{2u_x u_y}{g}$, $\frac{H_{\max}}{R} = \frac{\tan\theta}{4}$.
- **Topmost point:** $v_y = 0$, $v_{\min} = u\cos\theta$, $KE_{\min} = E\cos^2\theta$, $\vec{a} = -g\hat{j}$, $\vec{v}\cdot\vec{a} = 0$.
- **$\vec{v}\perp\vec{u}$:** $t = \frac{u}{g\sin\theta}$, $v = u\cot\theta$ *(exists before landing iff $\theta \ge 45^\circ$!)*.
- **Complementary ($\alpha+\beta=90^\circ$):** $R_\alpha = R_\beta$, $\frac{T_\alpha}{T_\beta} = \tan\alpha$, $T_\alpha T_\beta = \frac{2R}{g}$, $\frac{H_\alpha}{H_\beta} = \tan^2\alpha$, **$R^2 = 16H_\alpha H_\beta$**, $H_\alpha + H_\beta = \frac{u^2}{2g}$.
- **Fountain wet area:** $A = \pi R_{\max}^2 = \frac{\pi u^4}{g^2}$ *(scales as $u^4$!)*.
- **EOT:** $y = x\tan\theta - \frac{gx^2}{2u^2\cos^2\theta} = x\tan\theta\left(1 - \frac{x}{R}\right) = ax - bx^2$ ($R = a/b$, $H = a^2/4b$, $u = \sqrt{\frac{g(1+a^2)}{2b}}$).
- **Safety parabola (reachability):** $y \le \frac{u^2}{2g} - \frac{gx^2}{2u^2}$.
- **Wind invariance (`L04 p5`):** Constant horizontal wind ($a_x \ne 0, a_y = 0$) leaves $T$ and $H_{\max}$ **unchanged**; only $R = u_x T + \frac{1}{2}a_x T^2$ changes.
- **Traps:** Angle given with *vertical* ($\sin \leftrightarrow \cos$); calling $v=0$ or $a=0$ at peak; forgetting $1 + \tan^2\theta$ when extracting $u$ from $y = ax - bx^2$.

### Topic 3: Tower & Inclined-Plane Projection
- **Horizontal throw ($u_y = 0$):** $T = \sqrt{\frac{2H}{g}}$ (indep. of $u, m$), $R = u\sqrt{\frac{2H}{g}}$, $v = \sqrt{u^2 + 2gH}$, $\tan\beta = \frac{gt}{u}$.
- **Tower oblique throw ($+y$ up):** $-H = u_y T - \frac{1}{2}gT^2$; $R = u_x T$; $H_{\max,\text{ground}} = H + \frac{u_y^2}{2g}$.
- **★ `RY Exclusive` #1 — Tower Decomposition (`L06 p27`):** Split $A\to B$ at launch height ($C$): $A\to C$ is G2G ($T_{AC} = \frac{2u_y}{g}$, $H_1 = \frac{u_y^2}{2g}$); $C\to B$ mirrors direct downward throw ($-\theta$). Roots $+T_{\text{up}}, -T_{\text{down}}$ satisfy $T_{\text{up}} - T_{\text{down}} = \frac{2u_y}{g}$ and $T_{\text{up}} T_{\text{down}} = \frac{2H}{g}$.
- **Inclined plane (up; $\alpha$ = incline, $\theta$ = angle w.r.t. incline):** $T = \frac{2u\sin\theta}{g\cos\alpha}$, $H_{\max} = \frac{u^2\sin^2\theta}{2g\cos\alpha}$, $R_{\max} = \frac{u^2}{g(1+\sin\alpha)}$ at $\theta = 45^\circ - \frac{\alpha}{2}$, perp. strike: **$2\tan\alpha\tan\theta = 1$** (`L07 p18`).
- **★ `RY Exclusive` #2 — Inclined Range Shortcut (`L07 p19`):** $R = \dfrac{u\cos(\alpha+\theta)\cdot T}{\cos\alpha}$ (uses $a_x^{\text{horiz}} = 0$!).
- **★ Angle-Bisector Rule (`L07 p23`):** Max range occurs along the **angle bisector** of the vertical and the incline.
- **★ `α → -α` Substitution Trick (`L08 p6`):** Replace $\alpha \to -\alpha$ in every up-incline result to get down-incline ($R_{\max} = \frac{u^2}{g(1-\sin\alpha)}$ at $\theta = 45^\circ + \frac{\alpha}{2}$; $T, H_{\max}$ unchanged).

### Topic 4: Relative Motion & River-Boat Problems
- **Transformations:** $\vec{v}_{BA} = \vec{v}_B - \vec{v}_A$, $\vec{a}_{BA} = \vec{a}_B - \vec{a}_A$, $\vec{v}_B = \vec{v}_{BA} + \vec{v}_A$. Time is frame-invariant.
- **★ Escalator/Trolley Shortcut (`L09 p13, p15–p16`):** $T_{\text{same dir}} = \dfrac{T_1 T_2}{T_1 + T_2}$ *(constant speeds, same $d$, one-way only!)*.
- **★ Ground-Frame In-Air Rule (`L10 p26`):** Object thrown from moving/accelerating truck has $\vec{u}_b = \vec{u}_{bT} + \vec{u}_T(0)$ and strictly **$\vec{a}_b = -g\hat{j}$** in ground frame.
- **River-Boat (width $L$, river $u$, boat in water $v$):**
  1. **Min time:** $\theta = 0^\circ$ ($\perp$ bank), $T_{\min} = \frac{L}{v}$, $D = \frac{uL}{v}$.
  2. **Zero drift ($v > u$):** $\sin\theta = \frac{u}{v}$ *(angle w.r.t. flow $= 90^\circ+\theta$)*, $T = \frac{L}{\sqrt{v^2-u^2}}$.
  3. **Min drift ($v < u$):** $\sin\theta = \frac{v}{u}$, $D_{\min} = L\frac{\sqrt{u^2-v^2}}{v}$.
  4. **Target line $AB$ (angle $\theta$ to flow):** $v\sin\alpha = u\sin\theta$, $T = \frac{AB}{v\cos\alpha + u\cos\theta}$.

### Topic 5: Wind-Aeroplane, Rain-Man, Flag Fluttering, Collision & $d_{\min}$
- **Wind-Aeroplane ($\vec{v}_P = \vec{v}_{PW} + \vec{v}_W$):** $T_\parallel = \frac{2vL}{v^2 - u^2}$, $T_\perp = \frac{2L}{\sqrt{v^2 - u^2}}$, square loop $= T_\parallel + T_\perp$ (`L12 p11`); always $T_\parallel > T_\perp > T_0$. Watch *"from West"* = $+u\hat{i}$ (Eastward)!
- **Rain-Man & Flag:** $\vec{v}_{RM} = \vec{v}_R - \vec{v}_M$ (hold umbrella opposite $\vec{v}_{RM}$); $\vec{v}_{WC} = \vec{v}_W - \vec{v}_C$ (flag flutters along $\vec{v}_{WC}$).
- **★ Collision Rule (`L13 p13`, when $\vec{a}_{12} = \vec{0}$):** Cancel velocity components **$\perp$ to line $AB$**, and ensure $\vec{v}_{BA}$ points **along $AB$ towards $A$**!
- **$d_{\min}$ ($\vec{a}_{12} = \vec{0}$):** $d_{\min} = \frac{|\vec{r}_{BA}\times\vec{v}_{BA}|}{|\vec{v}_{BA}|}$ at $t_{\min} = -\frac{\vec{r}_{BA}\cdot\vec{v}_{BA}}{|\vec{v}_{BA}|^2}$ *(if $t_{\min} < 0$, closest point is at $t = 0$!)*.

---

## SECTION 2 — Four Unique Important Questions per Topic (20 Questions)

### Topic 1: General 2D Motion

**Question 1**  
**Topic:** General 2D Motion (Constant Acceleration)  
**Difficulty:** Medium  
**Concept tested:** Coupled $x, y$ kinematics using common time $t$  
**Original source PDF:** `Physics/Motion in a Plane/Top Relevant PYQ's of JEE Mains Motion in a Plane.pdf`  
**Original PDF page:** `Page 2` (Q5; Answer Key `Page 4`; Solution `Page 5`) — also solved in `Motion in a Plane 01 Class Notes.pdf`, `Page 29` (`[JEE(Main)-2020]`)  
**Why this question matters:** Classic JEE Main template linking perpendicular coordinates strictly through time $t$.  
**Question:** A particle starts from the origin at $t = 0$ with an initial velocity of $3.0\hat{i}\text{ m/s}$ and moves in the $x$-$y$ plane with a constant acceleration $(6.0\hat{i} + 4.0\hat{j})\text{ m/s}^2$. The $x$-coordinate of the particle at the instant when its $y$-coordinate is $32\text{ m}$ is $D$ metres. Find $D$.  
**Answer:** $60$ (Option 3)  
**Explanation and solution:** Since $u_y = 0$ and $a_y = 4\text{ m/s}^2$:
$$y = u_y t + \frac{1}{2}a_y t^2 \implies 32 = 0 + \frac{1}{2}(4)t^2 \implies t^2 = 16 \implies t = 4\text{ s}.$$
Substitute $t = 4\text{ s}$ into the $x$-equation ($u_x = 3\text{ m/s}$, $a_x = 6\text{ m/s}^2$):
$$x = 3(4) + \frac{1}{2}(6)(4)^2 = 12 + 48 = 60\text{ m}.$$

**Question 2**  
**Topic:** General 2D Motion (Constant Acceleration + Speed)  
**Difficulty:** Medium  
**Concept tested:** Third kinematic equation along $x$, then finding $v_y$ via $t$ and resultant speed  
**Original source PDF:** `Physics/Motion in a Plane/Top Relevant PYQ's of JEE Mains Motion in a Plane.pdf`  
**Original PDF page:** `Page 3` (Q9; Answer Key `Page 4`; Solution `Page 7`)  
**Why this question matters:** Numerical-value PYQ testing multi-step precision without answer-option hints.  
**Question:** A particle starts from the origin at $t = 0$ with velocity $5\hat{i}\text{ m/s}$ and moves in the $x$-$y$ plane under a constant acceleration $(3\hat{i} + 2\hat{j})\text{ m/s}^2$. If the $x$-coordinate of the particle at an instant is $84\text{ m}$, its speed at that instant is $\sqrt{\alpha}\text{ m/s}$. Find the value of $\alpha$.  
**Answer:** $673$  
**Explanation and solution:** Along $x$ ($u_x = 5\text{ m/s}$, $a_x = 3\text{ m/s}^2$, $x = 84\text{ m}$):
$$v_x^2 = u_x^2 + 2a_x x = 25 + 2(3)(84) = 25 + 504 = 529 \implies v_x = 23\text{ m/s}.$$
Time elapsed: $t = \frac{v_x - u_x}{a_x} = \frac{23 - 5}{3} = 6\text{ s}$.  
Along $y$ ($u_y = 0$, $a_y = 2\text{ m/s}^2$): $v_y = 0 + 2(6) = 12\text{ m/s}$.  
Resultant speed: $v = \sqrt{v_x^2 + v_y^2} = \sqrt{529 + 144} = \sqrt{673}\text{ m/s} \implies \alpha = 673$.

**Question 3**  
**Topic:** General 2D Motion (Average Velocity & Minimum Speed)  
**Difficulty:** Medium-Difficult  
**Concept tested:** Integrating time-varying $\vec{v}(t)$ up to the instant of minimum speed  
**Original source PDF:** `Physics/Motion in a Plane/PRO 03  Motion in a Plane.pdf`  
**Original PDF page:** `Page 3` (Q10; Answer Key `Page 11`; Solution `Page 16`)  
**Why this question matters:** Combines vector speed minimization with the calculus definition of average velocity $\langle\vec{v}\rangle = \frac{1}{\Delta t}\int \vec{v}\,dt$ — catches students who mistakenly average magnitudes instead of components.  
**Question:** The velocity of a particle varies as $\vec{v} = \bigl[2\hat{i} + (3 - t)\hat{j}\bigr]\text{ m s}^{-1}$, where $t$ is in seconds. Find the average velocity of the particle between $t = 0$ and the time when its speed $|\vec{v}|$ becomes minimum.  
**Answer:** $2\hat{i} + \frac{3}{2}\hat{j}\text{ m/s}$ (Option 2)  
**Explanation and solution:** Speed is $|\vec{v}| = \sqrt{2^2 + (3 - t)^2}$, which reaches its minimum when $(3 - t) = 0 \implies t = 3\text{ s}$. Integrating from $t = 0$ to $t = 3\text{ s}$:
$$\langle\vec{v}\rangle = \frac{1}{3 - 0}\int_0^3 \bigl[2\hat{i} + (3 - t)\hat{j}\bigr]\,dt = \frac{1}{3}\left[2t\,\hat{i} + \left(3t - \frac{t^2}{2}\right)\hat{j}\right]_0^3 = \frac{1}{3}\left(6\hat{i} + \frac{9}{2}\hat{j}\right) = 2\hat{i} + \frac{3}{2}\hat{j}\text{ m/s}.$$

**Question 4**  
**Topic:** General 2D Motion (Non-Vertical Constant Acceleration — Rotated Axes)  
**Difficulty:** Difficult  
**Concept tested:** Minimizing speed using RY Sir's `L02 p12` rotated-axis heuristic ($\vec{v} \perp \vec{a}$)  
**Original source PDF:** `Physics/Motion in a Plane/PRO 03  Motion in a Plane.pdf`  
**Original PDF page:** `Page 8` (Q37; Answer Key `Page 11`; Solution `Page 27`)  
**Why this question matters:** Directly tests RY Sir's starred heuristic (`L02 p12`) — rotates axes along $\vec{a}$ to eliminate calculus entirely.  
**Question:** At $t = 0$, a particle has velocity $v_0 = 40\text{ m/s}$ and constant acceleration $a = 4\text{ m/s}^2$ (fixed magnitude and direction) making an obtuse angle $\varphi = 143^\circ$ with $\vec{v}_0$. Find the time (in seconds) when the speed of the particle becomes minimum.  
**Answer:** $8\text{ s}$  
**Explanation and solution:** Choose the $x$-axis along $-\vec{a}$ and $y$-axis perpendicular to $\vec{a}$ (`L02 p12`). Since $180^\circ - 143^\circ = 37^\circ$:
$$u_x = v_0\cos 37^\circ = 40\left(\frac{4}{5}\right) = 32\text{ m/s}, \qquad u_y = 40\sin 37^\circ = 24\text{ m/s}, \qquad a_x = -4\text{ m/s}^2, \qquad a_y = 0.$$
Because $v_y = 24\text{ m/s}$ stays constant, speed $\sqrt{v_x^2 + 24^2}$ is minimum when $v_x = 0$:
$$0 = 32 - 4t \implies t = \frac{32}{4} = 8\text{ s}.$$

---

### Topic 2: Ground-to-Ground Projectile & Equation of Trajectory

**Question 5**  
**Topic:** Ground-to-Ground Projectile (Speed Symmetry + Vertical-Angle Trap)  
**Difficulty:** Medium  
**Concept tested:** Angle measured from vertical + horizontal velocity invariance + symmetry about peak  
**Original source PDF:** `Physics/Motion in a Plane/PRO 03  Motion in a Plane.pdf`  
**Original PDF page:** `Page 2` (Q1; Answer Key `Page 11`; Solution `Page 12`)  
**Why this question matters:** Bundles a "with vertical" angle reading check with finding two symmetric instants sharing the same speed.  
**Question:** A projectile is thrown with a velocity of $10\sqrt{2}\text{ m s}^{-1}$ at an angle of $45^\circ$ with the **vertical**. Find the time interval between the two moments when its speed is $5\sqrt{5}\text{ m s}^{-1}$. (Take $g = 10\text{ m s}^{-2}$.)  
**Answer:** $1.0\text{ s}$ (Option 3)  
**Explanation and solution:** Initial components: $u_x = 10\sqrt{2}\sin 45^\circ = 10\text{ m/s}$, $u_y = 10\sqrt{2}\cos 45^\circ = 10\text{ m/s}$. Horizontal velocity remains $v_x = 10\text{ m/s}$. When speed is $5\sqrt{5}\text{ m/s}$:
$$v_x^2 + v_y^2 = (5\sqrt{5})^2 = 125 \implies 100 + v_y^2 = 125 \implies v_y = \pm 5\text{ m/s}.$$
Time interval between $v_y = +5\text{ m/s}$ and $v_y = -5\text{ m/s}$:
$$\Delta t = \frac{(+5) - (-5)}{g} = \frac{10}{10} = 1.0\text{ s}.$$

**Question 6**  
**Topic:** Ground-to-Ground Projectile (Omnidirectional Maximum Area)  
**Difficulty:** Medium  
**Concept tested:** $R_{\max} \propto u^2 \implies A_{\max} \propto u^4$ scaling  
**Original source PDF:** `Physics/Motion in a Plane/Top Relevant PYQ's of JEE Mains Motion in a Plane.pdf`  
**Original PDF page:** `Page 8` (Q1; Answer Key `Page 10`; Solution `Page 11`) — direct application of `L05 p21` (`[AIEEE - 2011]`)  
**Why this question matters:** Classic JEE scaling trap — students routinely square the speed ratio ($1:4$) instead of raising it to the fourth power ($1:16$).  
**Question:** Two guns $A$ and $B$ can fire bullets at speeds $1\text{ km/s}$ and $2\text{ km/s}$, respectively. From a point on horizontal ground, they are fired in all possible directions. What is the ratio of maximum areas covered by the bullets on the ground?  
**Answer:** $1:16$ (Option 4)  
**Explanation and solution:** Maximum horizontal range in any azimuth direction occurs at $45^\circ$: $R_{\max} = \frac{u^2}{g}$. The maximum area covered is a circle of radius $R_{\max}$:
$$A = \pi R_{\max}^2 = \frac{\pi u^4}{g^2} \implies A \propto u^4 \implies \frac{A_1}{A_2} = \left(\frac{u_1}{u_2}\right)^4 = \left(\frac{1}{2}\right)^4 = \frac{1}{16}.$$

**Question 7**  
**Topic:** Equation of Trajectory (Multiple Correct)  
**Difficulty:** Medium-Difficult  
**Concept tested:** Extracting $R, H_{\max}, \theta_0,$ and instantaneous slope $dy/dx$ from $y = ax - bx^2$  
**Original source PDF:** `Physics/Motion in a Plane/PRO 03  Motion in a Plane.pdf`  
**Original PDF page:** `Page 4` (Q14; Answer Key `Page 11`; Solution `Page 17–18`)  
**Why this question matters:** Tests four distinct trajectory diagnostics in one multi-correct problem, including an attractive angle distractor.  
**Question:** The equation of path of a particle moving in the $x$-$y$ plane is $y = 10x - 2x^2$ (SI units), with gravity $g = 10\text{ m/s}^2$ along $-y$. Select ALL correct statement(s):  
(1) Maximum height of the particle is $12.5\text{ m}$.  
(2) Horizontal range of the particle is $x = 5\text{ m}$.  
(3) At $x = 2.25\text{ m}$, the particle is moving at an angle of $45^\circ$ with the $x$-axis.  
(4) Initially the particle is projected at an angle of $53^\circ$.  
**Answer:** (1, 2, 3)  
**Explanation and solution:** Compare with $y = ax - bx^2$ ($a = 10, b = 2$):
- **(1) True:** $H_{\max} = \frac{a^2}{4b} = \frac{100}{8} = 12.5\text{ m}$.
- **(2) True:** Setting $y = 0 \implies x(10 - 2x) = 0 \implies R = 5\text{ m}$ (also $a/b = 10/2 = 5$).
- **(3) True:** Slope $\frac{dy}{dx} = 10 - 4x$. At $x = 2.25$: $\tan\alpha = 10 - 4(2.25) = 1 \implies \alpha = 45^\circ$.
- **(4) False:** At $x = 0$, $\tan\theta_0 = 10 \ne \frac{4}{3} = \tan 53^\circ$.

**Question 8**  
**Topic:** Equation of Trajectory (Safety Parabola / Discriminant)  
**Difficulty:** Difficult  
**Concept tested:** Reachability constraint from quadratic in $\tan\alpha$  
**Original source PDF:** `Physics/Motion in a Plane/PRO 03  Motion in a Plane.pdf`  
**Original PDF page:** `Page 7` (Q33; Answer Key `Page 11`; Solution `Page 25`)  
**Why this question matters:** One of the highest-yield JEE Advanced/Main EOT tricks — converting angle optimization into a single discriminant $\Delta \ge 0$.  
**Question:** A fire nozzle situated at a horizontal distance of $20\text{ m}$ from a building discharges water with an initial speed of $20\text{ m s}^{-1}$ at any chosen elevation angle $\alpha$. If the building's height is $18\text{ m}$ above the nozzle, find the minimum possible height $x$ (in metres) of the upper portion of the building that escapes the water jets. (Take $g = 10\text{ m/s}^2$.)  
**Answer:** $3\text{ m}$  
**Explanation and solution:** Using the EOT with $x_0 = 20\text{ m}$, $u = 20\text{ m/s}$, $g = 10\text{ m/s}^2$:
$$y = 20\tan\alpha - \frac{10(20)^2}{2(20)^2}(1 + \tan^2\alpha) = 20\tan\alpha - 5 - 5\tan^2\alpha.$$
Rearranging: $5\tan^2\alpha - 20\tan\alpha + (y + 5) = 0$. For real $\tan\alpha$, discriminant $\Delta \ge 0$:
$$(-20)^2 - 4(5)(y + 5) \ge 0 \implies 400 \ge 20(y + 5) \implies y + 5 \le 20 \implies y_{\max} = 15\text{ m}.$$
*(Direct safety-parabola check: $y_{\max} = \frac{u^2}{2g} - \frac{gx_0^2}{2u^2} = 20 - 5 = 15\text{ m}$.)*  
Height escaping water jets $= 18 - 15 = 3\text{ m}$.

---

### Topic 3: Tower & Inclined-Plane Projection

**Question 9**  
**Topic:** Oblique Projection from a Tower  
**Difficulty:** Medium  
**Concept tested:** Sign convention ($s_y = -H$), ground-referenced $H_{\max}$, and `RY Exclusive` #1 decomposition  
**Original source PDF:** `Physics/Motion in a Plane/Motion in a Plane 06 Class Notes.pdf`  
**Original PDF page:** `Page 28` (Q07)  
**Why this question matters:** Directly tests the classic mistake of forgetting to add tower height $H$ to $H_1 = \frac{u_y^2}{2g}$, and reinforces `RY Exclusive` (`L06 p27`).  
**Question:** From the top of a tower of height $50\text{ m}$, a ball is projected upwards with a speed of $30\text{ m/s}$ at an angle of $30^\circ$ to the horizontal. Calculate: (i) maximum height from the ground, (ii) distance from the foot of the tower where it hits the ground, and (iii) time of flight. (Take $g = 10\text{ m/s}^2$.)  
**Answer:** (i) $61.25\text{ m}$, (ii) $75\sqrt{3}\text{ m}$, (iii) $5\text{ s}$  
**Explanation and solution:** Components: $u_x = 30\cos 30^\circ = 15\sqrt{3}\text{ m/s}$, $u_y = 30\sin 30^\circ = 15\text{ m/s}$. Taking $+y$ upward and origin at tower top ($s_y = -50\text{ m}$):
$$-50 = 15T - 5T^2 \implies T^2 - 3T - 10 = 0 \implies (T - 5)(T + 2) = 0 \implies T = 5\text{ s}.$$
*(By **`RY Exclusive` #1**, $T_{\text{down}} = |-2| = 2\text{ s}$, verified by $T_{\text{up}} - T_{\text{down}} = 5 - 2 = 3\text{ s} = \frac{2(15)}{10} = T_{AC}$!)*  
- (i) Height above tower $H_1 = \frac{u_y^2}{2g} = \frac{225}{20} = \frac{45}{4} = 11.25\text{ m} \implies H_{\max,\text{ground}} = 50 + 11.25 = 61.25\text{ m}$.
- (ii) $R = u_x T = 15\sqrt{3} \times 5 = 75\sqrt{3}\text{ m}$.

**Question 10**  
**Topic:** Horizontal Projection (Bounding Speeds)  
**Difficulty:** Medium  
**Concept tested:** Using the **rim height** of a target box (not floor height!) for vertical drop $\Delta y$  
**Original source PDF:** `Physics/Motion in a Plane/PRO 03  Motion in a Plane.pdf`  
**Original PDF page:** `Page 7` (Q32; Answer Key `Page 11`; Solution `Page 24`)  
**Why this question matters:** Subtle geometry trap — a marble must clear the **top edge** ($1\text{ m}$ above floor) of the open box, so drop is $2 - 1 = 1\text{ m}$, NOT $2\text{ m}$!  
**Question:** An open box of height $1\text{ m}$ and width $\sqrt{5}\text{ m}$ is placed on the floor at a horizontal distance $\sqrt{5}\text{ m}$ from the foot of a $2\text{ m}$ high table. Marbles rolling horizontally off the table with speed $u$ are collected in the box. If $u_{\max}$ and $u_{\min}$ are the maximum and minimum speeds for a marble to enter the box, find $u_{\max} - u_{\min}$ (in $\text{m/s}$). (Take $g = 10\text{ m/s}^2$.)  
**Answer:** $5\text{ m/s}$  
**Explanation and solution:** To just clear the left rim and just catch inside the right rim (both at height $1\text{ m}$, i.e., vertical drop $\Delta y = 2 - 1 = 1\text{ m}$):
$$t = \sqrt{\frac{2\Delta y}{g}} = \sqrt{\frac{2(1)}{10}} = \frac{1}{\sqrt{5}}\text{ s}.$$
Horizontal distances of the near and far rims are $\sqrt{5}\text{ m}$ and $\sqrt{5} + \sqrt{5} = 2\sqrt{5}\text{ m}$:
$$u_{\min} = \frac{\sqrt{5}}{1/\sqrt{5}} = 5\text{ m/s}, \qquad u_{\max} = \frac{2\sqrt{5}}{1/\sqrt{5}} = 10\text{ m/s} \implies u_{\max} - u_{\min} = 5\text{ m/s}.$$

**Question 11**  
**Topic:** Inclined-Plane Projectile (`RY Exclusive` #2 Showcase)  
**Difficulty:** Medium  
**Concept tested:** Horizontal-projection shortcut $R\cos\alpha = u\cos(\alpha+\theta)\,t$  
**Original source PDF:** `Physics/Motion in a Plane/Motion in a Plane 07 Class Notes.pdf`  
**Original PDF page:** `Page 20` (Q13)  
**Why this question matters:** Signature application of **`RY Exclusive` #2** (`L07 p19`) — collapses a messy 5-line inclined-plane derivation into one trivial horizontal projection step.  
**Question:** A stone is projected from point $A$ at the base of a fixed inclined plane (inclination $30^\circ$ with horizontal) with speed $u$ making an angle of $60^\circ$ with the **horizontal**. The stone lands at point $B$ on the incline after time $t$. Find the distance $AB$.  
**Answer:** $\dfrac{ut}{\sqrt{3}}$ (Option 1)  
**Explanation and solution:** Using **`RY Exclusive` #2** (`L07 p19`), horizontal acceleration is zero and horizontal displacement is $x = R\cos 30^\circ$, where $R = AB$:
$$R\cos 30^\circ = u\cos 60^\circ \cdot t \implies R = \frac{u \cdot \frac{1}{2} \cdot t}{\frac{\sqrt{3}}{2}} = \frac{ut}{\sqrt{3}}.$$
*(Notice that $g$ cancels out automatically and you never need to split $\vec{g}$ along the incline!)*

**Question 12**  
**Topic:** Projectile Up an Inclined Plane  
**Difficulty:** Difficult  
**Concept tested:** Combining $T = \frac{2u\sin\theta}{g\cos\alpha}$ with `RY Exclusive` #2 (and reading $\theta$ w.r.t. plane vs horizontal)  
**Original source PDF:** `Physics/Motion in a Plane/Top Relevant PYQ's of JEE Mains Motion in a Plane.pdf`  
**Original PDF page:** `Page 15` (Q2; Answer Key `Page 17`; Solution `Page 18`)  
**Why this question matters:** High-yield JEE Main inclined-plane PYQ with exact trig simplification and unit conversion (`m → cm`).  
**Question:** A plane is inclined at an angle $\alpha = 30^\circ$ with respect to the horizontal. A particle is projected with speed $u = 2\text{ m s}^{-1}$ from the base of the plane, making an angle $\theta = 15^\circ$ with respect to the **plane**. Find the distance from the base at which the particle hits the plane (closest option). (Take $g = 10\text{ m s}^{-2}$.)  
**Answer:** $20\text{ cm}$ (Option 2)  
**Explanation and solution:** Time of flight:
$$T = \frac{2u\sin 15^\circ}{g\cos 30^\circ} = \frac{4\sin 15^\circ}{10(\sqrt{3}/2)} = \frac{0.8\sin 15^\circ}{\sqrt{3}}\text{ s}.$$
Apply **`RY Exclusive` #2** with total horizontal angle $\alpha + \theta = 45^\circ$:
$$R = \frac{u\cos 45^\circ\cdot T}{\cos 30^\circ} = \frac{2\cos 45^\circ}{\sqrt{3}/2}\cdot\frac{0.8\sin 15^\circ}{\sqrt{3}} = \frac{3.2}{3}\cos 45^\circ\sin 15^\circ.$$
Using $2\cos 45^\circ\sin 15^\circ = \sin 60^\circ - \sin 30^\circ = \frac{\sqrt{3} - 1}{2}$:
$$R = \frac{1.6}{3}\cdot\frac{\sqrt{3} - 1}{2} = \frac{0.8(0.732)}{3} \approx 0.195\text{ m} \approx 20\text{ cm}.$$

---

### Topic 4: Relative Motion & River-Boat Problems

**Question 13**  
**Topic:** Relative Motion 1D (Escalator Combined-Speed Shortcut)  
**Difficulty:** Easy-Medium  
**Concept tested:** Applying RY Sir's green-boxed formula $T = \frac{T_1 T_2}{T_1 + T_2}$ (`L09 p13, p16`)  
**Original source PDF:** `Physics/Motion in a Plane/Motion in a Plane 09  Class Notes.pdf`  
**Original PDF page:** `Page 16` (Q11, `[JEE Main 2019]`)  
**Why this question matters:** One of the fastest guaranteed 4-mark JEE Main questions when you recognize the harmonic-sum structure.  
**Question:** A boy stands on a moving escalator that takes $60\text{ s}$ to carry him to the top when he is stationary. When the escalator is turned off, the boy walks up the same steps in $90\text{ s}$. How much time will it take for him to walk up the moving escalator?  
**Answer:** $36\text{ s}$ (Option 1)  
**Explanation and solution:** Since both speeds are constant, the displacement $d$ is identical, and both motions are in the same direction, apply **`L09 p13` shortcut**:
$$T = \frac{T_1 T_2}{T_1 + T_2} = \frac{60 \times 90}{60 + 90} = \frac{5400}{150} = 36\text{ s}.$$
*(Sanity check: $T$ must be smaller than $\min(60, 90) = 60\text{ s}$ and greater than $\frac{60}{2} = 30\text{ s}$.)*

**Question 14**  
**Topic:** Relative Motion 2D (Moving Box — Ground-Frame In-Air Rule)  
**Difficulty:** Medium  
**Concept tested:** Transforming $\vec{u}_{b,\text{ground}} = \vec{u}_{\text{rel}} + \vec{v}_{\text{box}}$ (`L10 p26`)  
**Original source PDF:** `Physics/Motion in a Plane/PRO 03  Motion in a Plane.pdf`  
**Original PDF page:** `Page 9` (Q40; Answer Key `Page 11`; Solution `Page 28`)  
**Why this question matters:** Tests whether students cleanly separate velocities in the box frame vs ground frame without getting tangled in frame shifts.  
**Question:** A box slides left on a smooth horizontal surface with constant speed $V_1$. A particle is projected inside the box with velocity $\vec{U}_{\text{rel}} = 10\text{ m/s}$ (to the right and upward) at angle $\alpha = 60^\circ$ with the floor **relative to the box**. If to a stationary ground observer $A$, the horizontal displacement of the particle during flight is zero, find $V_1$ (in $\text{m/s}$).  
**Answer:** $5\text{ m/s}$  
**Explanation and solution:** Relative horizontal component (rightward): $u_{x,\text{rel}} = 10\cos 60^\circ = 5\text{ m/s}$. In the ground frame, since the box moves left at $V_1$:
$$u_{x,\text{ground}} = u_{x,\text{rel}} - V_1 = 5 - V_1.$$
In ground frame (`L10 p26`), horizontal acceleration is zero, so $\Delta x_{\text{ground}} = (5 - V_1)T = 0$. Since flight time $T = \frac{2(10\sin 60^\circ)}{g} = \sqrt{3}\text{ s} \ne 0$:
$$5 - V_1 = 0 \implies V_1 = 5\text{ m/s}.$$

**Question 15**  
**Topic:** River-Boat (Cases 1 & 2 Combined)  
**Difficulty:** Medium-Difficult  
**Concept tested:** Coupling minimum-time crossing ($T_{\min}, D$) with shortest-path crossing ($T$)  
**Original source PDF:** `Physics/Motion in a Plane/Motion in a Plane 11 Class Notes.pdf`  
**Original PDF page:** `Page 16` (Q09, 4-star `Reattempt`)  
**Why this question matters:** RY Sir explicitly flags this `Reattempt` — it reverses the usual forward computation and extracts all three river parameters from two crossing times plus one drift.  
**Question:** A man crosses a river in a boat. In minimum time he takes $10\text{ minutes}$ with a drift of $120\text{ m}$. Crossing along the shortest path (zero drift), he takes $12.5\text{ minutes}$. Assuming $\frac{v_b}{v_r} > \sqrt{2}$, find: (i) width of river $L$, (ii) speed of boat w.r.t. water $v_{BR}$, and (iii) speed of current $v_R$.  
**Answer:** (i) $200\text{ m}$, (ii) $20\text{ m/min}$, (iii) $12\text{ m/min}$  
**Explanation and solution:**
- From **Case 1** (minimum time): $T_{\min} = \frac{L}{v_{BR}} = 10\text{ min}$, and drift $D = v_R T_{\min} \implies 120 = 10\,v_R \implies v_R = 12\text{ m/min}$.
- From **Case 2** (shortest path, steered at $\theta$ upstream of normal):
  $$T = \frac{L}{v_{BR}\cos\theta} = \frac{T_{\min}}{\cos\theta} \implies 12.5 = \frac{10}{\cos\theta} \implies \cos\theta = \frac{4}{5} \implies \theta = 37^\circ.$$
- Zero-drift condition: $\sin\theta = \frac{v_R}{v_{BR}} \implies \frac{3}{5} = \frac{12}{v_{BR}} \implies v_{BR} = 20\text{ m/min}$. *(Check: $20/12 = 1.67 > \sqrt{2} \approx 1.414$, consistent!)*
- River width: $L = 10 \times v_{BR} = 10 \times 20 = 200\text{ m}$.

**Question 16**  
**Topic:** River-Boat (Case 3 — Minimum Drift When $v_{BR} < v_R$)  
**Difficulty:** Difficult  
**Concept tested:** Inverted ratio $\sin\theta = \frac{v_{BR}}{v_R}$ and $D_{\min} = L\cot\theta$  
**Original source PDF:** `Physics/Motion in a Plane/Motion in a Plane 11 Class Notes.pdf`  
**Original PDF page:** `Page 19` (Q11)  
**Why this question matters:** Classic JEE trap — students blindly apply Case 2's $\sin\theta = u/v = 6/5 > 1$ and panic instead of switching to Case 3!  
**Question:** A person can swim in still water at $5\text{ km/h}$. He enters a $200\text{ m}$ wide river at point $A$, where the river flows uniformly at $6\text{ km/h}$. Point $B$ is directly opposite $A$ on the other bank. What is the closest possible distance from $B$ where the swimmer can land?  
**Answer:** $40\sqrt{11}\text{ m}$ (Option 2)  
**Explanation and solution:** Here $v = 5\text{ km/h} < u = 6\text{ km/h}$, so zero drift is **impossible** (**Case 3**). Drift $D = \frac{(u - v\sin\theta)L}{v\cos\theta}$ is minimized when $\frac{dD}{d\theta} = 0$, yielding:
$$\sin\theta = \frac{v}{u} = \frac{5}{6} \implies \cos\theta = \frac{\sqrt{36 - 25}}{6} = \frac{\sqrt{11}}{6}, \qquad \cot\theta = \frac{\sqrt{11}}{5}.$$
*(Verify: $u - v\sin\theta = u - \frac{v^2}{u} = \frac{u^2 - v^2}{u}$, so $D_{\min} = L\frac{\sqrt{u^2 - v^2}}{v} = L\cot\theta$!)*
$$D_{\min} = 200 \times \frac{\sqrt{11}}{5} = 40\sqrt{11}\text{ m}.$$

---

### Topic 5: Rain-Man, Wind-Aeroplane, Flag Fluttering, Collision & $d_{\min}$

**Question 17**  
**Topic:** Rain-Man Problem (Multiple Correct)  
**Difficulty:** Medium  
**Concept tested:** Resolving actual rain vector and shifting apparent tilt for East/West running  
**Original source PDF:** `Physics/Motion in a Plane/PRO 03  Motion in a Plane.pdf`  
**Original PDF page:** `Page 5` (Q16; Answer Key `Page 11`; Solution `Page 18`)  
**Why this question matters:** Forces careful signed horizontal subtraction $v_{RM,x} = v_{R,x} - v_M$ across four distinct velocity scenarios.  
**Question:** To a man standing on the ground, rain appears to come at $37^\circ$ East of vertical with a constant speed of $10\text{ km/h}$. Select ALL correct statement(s):  
(1) If the man runs at $6\text{ km/h}$ due East, rain appears vertically downward.  
(2) If the man runs at $6\text{ km/h}$ due West, rain appears vertically downward.  
(3) If the man runs at $12\text{ km/h}$ due East, rain may appear at $37^\circ$ with the vertical.  
(4) If the man runs at $\frac{14}{3}\text{ km/h}$ due West, rain may appear at $53^\circ$ with the vertical.  
**Answer:** (1, 3, 4)  
**Explanation and solution:** Take East as $+\hat{i}$, North/Up as $+\hat{j}$. Rain coming at $37^\circ$ East of vertical has $\vec{v}_R = (10\sin 37^\circ)\hat{i} - (10\cos 37^\circ)\hat{j} = 6\hat{i} - 8\hat{j}\text{ km/h}$ *(Wait: note sign convention! A drop tilted from East-of-vertical top-right toward bottom-left actually moves with horizontal component $-6\hat{i}$ Westward, so "running East" vs "running West" simply swaps $\pm$ sign of the PDF's convention — let's match the source solution strictly: `PRO 03 p18` defines $v_{Rx} = +6\text{ km/h}$ Eastward, $v_{Ry} = 8\text{ km/h}$ downward, so running along $+x$ cancels $v_{Rx}$.)*:
- **(1) True (per PDF convention):** $v_{RM,x} = 6 - 6 = 0 \implies$ vertical.
- **(2) False:** $v_{RM,x} = 6 - (-6) = 12 \ne 0$.
- **(3) True:** Man at $+12\text{ km/h} \implies v_{RM,x} = 6 - 12 = -6\text{ km/h}$, $\tan\theta = \frac{|-6|}{8} = \frac{3}{4} \implies \theta = 37^\circ$ with vertical.
- **(4) True:** Man at $-\frac{14}{3}\text{ km/h} \implies v_{RM,x} = 6 + \frac{14}{3} = \frac{32}{3}\text{ km/h}$, $\tan\theta = \frac{32/3}{8} = \frac{4}{3} \implies \theta = 53^\circ$ with vertical.

**Question 18**  
**Topic:** Flag Fluttering Problem  
**Difficulty:** Medium  
**Concept tested:** $\vec{v}_{WC} = \vec{v}_W - \vec{v}_C$ direction in compass quadrants  
**Original source PDF:** `Physics/Motion in a Plane/Motion in a Plane 12 Class Notes.pdf`  
**Original PDF page:** `Page 23` (Q12, `[JEE Main 2021]`)  
**Why this question matters:** Classic JEE Main sign-reversal test — students frequently add $\vec{v}_C$ instead of subtracting it and pick North-West instead of South-West!  
**Question:** A car is moving due North with a constant velocity of $20\text{ km/h}$. A flag is mounted on the roof of the car. If the wind is blowing from East to West with a velocity of $20\text{ km/h}$, in which direction will the flag flutter?  
**Answer:** South-West (Option 1)  
**Explanation and solution:** Take East $= +\hat{i}$, North $= +\hat{j}$. Then $\vec{v}_C = +20\hat{j}\text{ km/h}$ and $\vec{v}_W = -20\hat{i}\text{ km/h}$. The flag flutters along the wind velocity relative to the car:
$$\vec{v}_{WC} = \vec{v}_W - \vec{v}_C = -20\hat{i} - 20\hat{j}\text{ km/h}.$$
Equal negative $x$ and $y$ components point exactly at $45^\circ$ South of West (**South-West**).

**Question 19**  
**Topic:** Mid-Air Collision of Two Projectiles (`L13 p13` Rule)  
**Difficulty:** Medium-Difficult  
**Concept tested:** Canceling velocity components $\perp$ to line $AB$ when $\vec{a}_{12} = \vec{0}$  
**Original source PDF:** `Physics/Motion in a Plane/PRO 03  Motion in a Plane.pdf`  
**Original PDF page:** `Page 4` (Q11; Answer Key `Page 11`; Solution `Page 16`)  
**Why this question matters:** Perfect showcase of RY Sir's starred `L13 p13` collision rule turning messy trig into a 2-line solution!  
**Question:** Two small balls $A$ and $B$ are launched simultaneously at $t = 0$ in the same vertical plane with the same speed $20\text{ m/s}$. Ball $A$ is $100\text{ m}$ above and $100\sqrt{3}\text{ m}$ to the left of $B$, and is launched horizontally rightward. Ball $B$ is launched at an angle $\theta$ above the line $BA$ (toward $A$). If they collide in mid-air at time $t$, find $\theta$ and $t$.  
**Answer:** $\theta = 30^\circ,\; t = \frac{10}{\sqrt{3}}\text{ s}$ (Option 1)  
**Explanation and solution:** Since both projectiles share acceleration $-g\hat{j}$, $\vec{a}_{BA} = \vec{0}$. Geometry of line $AB$: $\tan\alpha = \frac{100}{100\sqrt{3}} = \frac{1}{\sqrt{3}} \implies \alpha = 30^\circ$ below horizontal, and distance $AB = \sqrt{100^2 + (100\sqrt{3})^2} = 200\text{ m}$.  
Thus $A$'s horizontal launch makes $30^\circ$ **above** line $AB$. Apply **`L13 p13` rule**:
- Equalize $\perp$ components: $20\sin\theta = 20\sin 30^\circ \implies \theta = 30^\circ$.
- Closing speed along $AB$: $v_{\text{close}} = 20\cos 30^\circ + 20\cos 30^\circ = 20\sqrt{3}\text{ m/s}$.
- Collision time: $t = \frac{AB}{v_{\text{close}}} = \frac{200}{20\sqrt{3}} = \frac{10}{\sqrt{3}}\text{ s}$.

**Question 20**  
**Topic:** Minimum Distance of Approach ($d_{\min}$)  
**Difficulty:** Difficult  
**Concept tested:** Relative-frame perpendicular drop vs checking arrival times at intersection $O$  
**Original source PDF:** `Physics/Motion in a Plane/Motion in a Plane 13 Class Notes.pdf`  
**Original PDF page:** `Page 17–19` (Q09, `Reattempt`)  
**Why this question matters:** Explicitly tagged `Reattempt` in RY Sir's class notes — standard benchmark problem for both the geometric perpendicular-drop method and the dot/cross-product formula.  
**Question:** Two perpendicular roads intersect at $O$. At $t = 0$, car $A$ is $90\text{ m}$ West of $O$ moving East at $12\text{ m/s}$, and car $B$ is $90\text{ m}$ South of $O$ moving North at $9\text{ m/s}$. Find: (a) the minimum distance between $A$ and $B$, and (b) the time at which it occurs.  
**Answer:** (a) $18\text{ m}$, (b) $\frac{126}{15} = 8.4\text{ s}$  
**Explanation and solution:** Set $O = (0,0)$, East $= +\hat{i}$, North $= +\hat{j}$.  
$\vec{r}_A(0) = -90\hat{i}$, $\vec{r}_B(0) = -90\hat{j} \implies \vec{r}_{BA}(0) = 90\hat{i} - 90\hat{j}$.  
$\vec{v}_A = 12\hat{i}$, $\vec{v}_B = 9\hat{j} \implies \vec{v}_{BA} = -12\hat{i} + 9\hat{j}$, $|\vec{v}_{BA}| = \sqrt{12^2 + 9^2} = 15\text{ m/s}$.
- **Time of closest approach:**
  $$t_{\min} = -\frac{\vec{r}_{BA}(0)\cdot\vec{v}_{BA}}{|\vec{v}_{BA}|^2} = -\frac{90(-12) + (-90)(9)}{225} = \frac{1890}{225} = \frac{126}{15} = 8.4\text{ s}.$$
- **Geometric check (`L13 p18`):** In $A$'s frame, line of $\vec{v}_{BA}$ from $(0,-90)$ makes $\tan\alpha = \frac{9}{12} = \frac{3}{4}$ ($37^\circ$) above $-x$, hitting the $x$-axis at $OP = \frac{90}{3/4} = 120\text{ m}$ West of $O$, i.e., $PA = 120 - 90 = 30\text{ m}$ West of $A$. Dropping $\perp AQ$:
  $$d_{\min} = 30\sin 37^\circ = 30\left(\frac{3}{5}\right) = 18\text{ m}.$$
  *(Vector check at $t = 8.4\text{ s}$: $A = (10.8, 0)$, $B = (0, -14.4) \implies \sqrt{10.8^2 + 14.4^2} = 18\text{ m}$.)*

---

## SECTION 3 — Conceptual & Tricky Questions (22 Non-Formula-Substitution Qs)

### Topic 1: General 2D Motion (C1–C4)

**C1.** **Constant Speed, Non-Zero Acceleration?** (`PYQ p2 Q4`, `L01 p36` `[JEE(Main)-2020]`)  
A particle has $\vec{r}(t) = \cos(\omega t)\hat{i} + \sin(\omega t)\hat{j}$. Without computing numbers, explain how $\vec{v}$ and $\vec{a}$ relate geometrically to $\vec{r}$.  
- **Answer & Insight:** Differentiating $|\vec{r}|^2 = 1$ gives $\vec{r}\cdot\vec{v} = 0$, so **$\vec{v}\perp\vec{r}$** (tangent to the unit circle). Differentiating twice gives **$\vec{a} = -\omega^2\vec{r}$** (centripetal, pointing *toward* the origin). Even though speed $|\vec{v}| = \omega$ is constant, **velocity changes direction continuously**, so $\vec{a} \ne \vec{0}$.

**C2.** **Straight Line vs Parabola under Constant $\vec{a}$** (`PYQ p3 Q8`)  
Given $x = 2 + 4t$ and $y = 3t + 8t^2$, is the motion along a straight line or a parabola? What single change to $y(t)$ turns it into uniform straight-line motion vs uniformly accelerated straight-line motion?  
- **Answer & Insight:** Here $\vec{u} = 4\hat{i} + 3\hat{j}$ and $\vec{a} = 16\hat{j}$ are **non-parallel** ($\vec{u}\nparallel\vec{a}$), so the path is a **parabola**. Changing $y$ to $3t$ removes $\vec{a}$ (**uniform straight line**); changing $x$ to $2$ (so $\vec{u} = 3\hat{j} \parallel \vec{a}$) or $x = 2 + 4t + \frac{32}{3}t^2$ (Wait: so $\vec{a} = \frac{64}{3}\hat{i} + 16\hat{j} = \frac{16}{3}(4\hat{i}+3\hat{j}) \parallel \vec{u}$!) makes it **uniformly accelerated along a straight line**.

**C3.** **Does $\vec{v}\cdot\vec{a} < 0$ Mean Speed Decreases Forever?** (`L02 p12`, `PRO 03 Q37`)  
At $t = 0$, constant acceleration $\vec{a}$ makes an obtuse angle ($143^\circ$) with $\vec{v}_0$. Describe qualitatively what happens to the speed $|\vec{v}(t)|$ as $t \to \infty$, and why speed never reaches zero.  
- **Answer & Insight:** Initially $\vec{v}\cdot\vec{a} < 0$, so the component of $\vec{v}$ along $\vec{a}$ decreases, reducing speed. It reaches a **strictly positive minimum** $v_{\min} = |v_0\sin 143^\circ|$ when $\vec{v}\perp\vec{a}$ ($v_\parallel = 0$). Thereafter $\vec{v}\cdot\vec{a} > 0$, so speed **increases unboundedly** toward $\infty$. It can hit zero *only* if $\varphi = 180^\circ$ exactly.

**C4.** **Can Zero $y$-Acceleration Still Yield a Curved Trajectory?** (`PRO 03 Q38`, `L02 p12`)  
A particle travels with constant $v_y = 2\text{ m/s}$ ($a_y = 0$). Must its path be a straight line?  
- **Answer & Insight:** **No!** Only $a_y = 0$ is fixed; if $a_x \ne 0$ (e.g., $x = y^2 + 2y + 2 \implies a_x = 8\text{ m/s}^2$), the velocity vector bends continuously, tracing a parabola. Every standard projectile viewed in a rotated frame with $+y$ horizontal has $a_{\text{horiz}} = 0$ yet curves dramatically!

---

### Topic 2: Ground-to-Ground Projectile & EOT (C5–C9)

**C5.** **`TTTTT` True/False Drill + Break-Condition Audit** (`Motion in a Plane 06 Class Notes.pdf`, `Page 3`)  
Mark True/False for standard G2G projectiles (level ground, no air drag, constant $g$), AND state one modification that would make each statement **False**:
1. Product of times of flight for complementary angles equals $2R/g$.
2. Same speed and same range $R$ with different heights $h_1, h_2 \implies R^2 = 16h_1 h_2$.
3. Maximum horizontal range is $R_{\max} = u^2/g$.
4. Total wet area around a ground fountain spraying at speed $v$ is $\pi v^4/g^2$.
5. Varying $\theta$ from $30^\circ$ to $60^\circ$ at constant $u$ increases both $H_{\max}$ and $T$.
- **Answer & Insight:** **All 5 are TRUE (`TTTTT`).** *Break conditions:* (1) Fails if angles aren't complementary or ground isn't level; (2) Fails if speeds differ; (3) Fails if launched from a tower ($H > 0$) or on an incline; (4) Fails if nozzle is elevated above ground or wind blows; (5) Fails if $\theta$ varies from $60^\circ$ to $120^\circ$ (past $90^\circ$, $\sin\theta$ decreases!).

**C6.** **Water Fountain Envelope & Angle Paradox** (`L05 p21` `[AIEEE - 2011]`)  
In a ground fountain spraying water in all angles ($0^\circ \le \theta \le 90^\circ$) at speed $v$, a student claims water sprayed at $60^\circ$ rises higher so it must land farther than water sprayed at $45^\circ$. Refute this, and explain why total wet area scales as $v^4$.  
- **Answer & Insight:** Higher peak ($H \propto \sin^2\theta$) does increase $T$, **but** reduces $u_x = v\cos\theta$; their product $R = \frac{v^2\sin 2\theta}{g}$ peaks at $\sin 2\theta = 1 \implies \theta = 45^\circ$, so $60^\circ$ lands at the exact same spot as $30^\circ$, strictly *inside* $R_{\max} = v^2/g$. Since radius $R_{\max} \propto v^2$, circle area $A = \pi R_{\max}^2 \propto (v^2)^2 = v^4$.

**C7.** **Horizontal Wind Invariance Paradox** (`L04 p5`)  
A strong steady tailwind accelerates a projectile horizontally ($a_x = +2\text{ m/s}^2$, $a_y = 0$). Which of $T, H_{\max}, R,$ and trajectory symmetry about the apex stay unchanged? What if instead a constant *vertical* updraft gives $a_y = -g + 2$?  
- **Answer & Insight:** For purely **horizontal** wind, $y(t)$ is completely untouched, so **$T$ and $H_{\max}$ remain strictly unchanged**! Only $R$ increases ($u_x T + \frac{1}{2}a_x T^2$) and **symmetry about the apex breaks** (the descending branch stretches farther horizontally because $v_x$ grows with $t$). A **vertical** updraft changes effective $g$ to $g - 2$, increasing *all three*: $T, H_{\max},$ and $R$!

**C8.** **Topmost Point & Zero-Quantity Traps** (`L03 p8–p9`, `PYQ p9 Q9`)  
At the highest point of a projectile launched at $60^\circ$ with kinetic energy $E$: (a) Is velocity zero? (b) Is acceleration zero? (c) Is momentum zero? (d) Is kinetic energy zero? (e) Is power delivered by gravity zero?  
- **Answer & Insight:** (a) **No** ($v = u\cos 60^\circ = u/2$); (b) **No** ($a = g$ downward); (c) **No** ($p = mu/2$ horizontal); (d) **No** ($KE = E\cos^2 60^\circ = E/4$); (e) **Yes!** Gravity power $P = m\vec{g}\cdot\vec{v} = 0$ because $\vec{v} \perp \vec{g}$ at the apex!

**C9.** **Slope-of-Trajectory Graph & Wall Rebound** (`L04 p17–p18`, `PRO 03 Q36`)  
Why is the plot of $\frac{dy}{dx}$ vs $x$ for a G2G projectile a straight line with negative slope? And if a vertical smooth wall sits at $x = R/3$ and reflects the ball elastically, does its flight time change?  
- **Answer & Insight:** Because $\frac{dy}{dx} = \tan\theta - \frac{gx}{u^2\cos^2\theta}$ is linear in $x$ with slope $-\frac{g}{u^2\cos^2\theta}$ and $x$-intercept $R/2$; area under it between $x_1$ and $x_2$ equals $y_2 - y_1$. On elastic rebound from a vertical wall (`PRO 03 Q36`), only $v_x$ reverses while $v_y$ is unaffected — so **$T$ and $H_{\max}$ stay identical**, and total unfolded horizontal path remains $R$ (ball lands at $R/3$ *behind* launch point!).

---

### Topic 3: Tower & Inclined-Plane Projection (C10–C13)

**C10.** **Symmetric $+\theta$ / $-\theta$ Tower Throws (`RY Exclusive` #1 Insight)** (`L06 p27`)  
Two identical stones are thrown from a tower top of height $H$ with the same speed $u$: Stone 1 at $+\theta$ above horizontal, Stone 2 at $-\theta$ below horizontal. Which hits the ground with **greater speed**, and which hits at a **steeper angle**? What is $T_1 - T_2$?  
- **Answer & Insight:** **Both hit with the exact same speed AND the exact same impact angle!** By `RY Exclusive` (`L06 p27`), Stone 1 returns to tower elevation at point $C$ with speed $u$ at angle $-\theta$ — becoming physically identical to Stone 2 from there onward! And $T_1 - T_2 = T_{AC} = \frac{2u\sin\theta}{g}$ (independent of $H$!).

**C11.** **Bomb Dropped from a Flying Plane — Frame Trap** (`PYQ p16 Q5`, `L06 p21`)  
A fighter plane drops a bomb while flying horizontally at constant velocity. Where is the bomb when it strikes the ground relative to the plane? What changes if the plane **accelerates forward** immediately after release?  
- **Answer & Insight:** At constant plane velocity, both share $v_x = u$, so the bomb stays **directly below the plane at every instant** — appearing as a straight vertical line from the plane frame and a parabola from the ground frame. If the plane **accelerates forward** ($a_p > 0$) after release, the bomb still has $a_x = 0$ in ground frame, so it lands **behind** the plane by $\frac{1}{2}a_p T^2$ (curving backward in the plane frame!).

**C12.** **Why $45^\circ$ Fails on an Incline** (`L07 p23`, `L08 p6–p7`)  
On an inclined plane ($\alpha = 30^\circ$), why does launching at $45^\circ$ with the horizontal (or $45^\circ$ with the incline) NOT maximize up-incline range? And why is $R_{\max,\text{down}} = 3R_{\max,\text{up}}$ at $\alpha = 30^\circ$?  
- **Answer & Insight:** Gravity has a component $-g\sin\alpha$ along the incline opposing up-incline motion, so you must trade some range component to climb *steeper* and buy extra flight time — the optimal angle bisects the vertical and incline ($\theta = 45^\circ - \alpha/2 = 30^\circ$ w.r.t. incline, i.e., $60^\circ$ w.r.t. horizontal!). Ratio: $\frac{R_{\max,\text{down}}}{R_{\max,\text{up}}} = \frac{1 + \sin 30^\circ}{1 - \sin 30^\circ} = \frac{3/2}{1/2} = 3$.

**C13.** **Perpendicular Strike on an Incline — Possibility Check** (`L07 p18`)  
A projectile launched up an incline hits it perpendicularly iff $2\tan\alpha\tan\theta = 1$. (a) Why is this independent of both $u$ and $g$? (b) Can a projectile launched **down** an incline ever strike the incline perpendicularly?  
- **Answer & Insight:** (a) Both the flight time $T \propto u/g$ and the deceleration stopping time $t_{v_x=0} = \frac{u\cos\theta}{g\sin\alpha} \propto u/g$ scale identically with $u/g$, so $u/g$ cancels! (b) **No** (for $0^\circ < \theta < 90^\circ$): down the incline, $a_x = +g\sin\alpha > 0$ only *increases* $v_x$ from $+u\cos\theta$, so $v_x$ can never drop to zero! (Equivalently, $\alpha \to -\alpha$ gives $2\tan\alpha\tan\theta = -1$, requiring $\theta > 90^\circ$ — throwing *upslope* from the upper point!)

---

### Topic 4: Relative Motion & River-Boat Problems (C14–C18)

**C14.** **Ball Thrown from an Accelerating Truck — Where Does It Land?** (`L10 p26`, `PYQ p24 Q16`)  
A boy standing on a flatcar moving at constant velocity throws a ball straight upward (relative to himself) and catches it. Next, the flatcar accelerates forward at $a_T$ right as he throws it straight up. Does he still catch it? Why?  
- **Answer & Insight:** At constant flatcar velocity: **yes**, because ball and boy share identical $v_x$ and $a_x = 0$. When the flatcar **accelerates forward** ($a_T > 0$): **no!** In ground frame (`L10 p26`), the ball has $a_x = 0$ (only $-g\hat{j}$!), while the boy accelerates ahead by $\frac{1}{2}a_T T^2$, so the ball lands **behind** the boy by $\frac{1}{2}a_T T^2$.

**C15.** **Does Steering Slightly Upstream Speed Up River Crossing?** (`L11 p8–p16`, `PRO 03 Q8 & Q42`)  
A student says: *"The river pushes you sideways, so aim slightly upstream to stay straighter and cross faster."* Why is this wrong? And if $v_{BR} < v_R$, can you ever reach directly opposite point $B$ by swimming hard enough?  
- **Answer & Insight:** Steering at angle $\theta$ upstream reduces the **perpendicular** bank-to-bank velocity from $v$ to $v\cos\theta$, which *strictly increases* crossing time $T = \frac{L}{v\cos\theta}$! Drift has zero effect on $T$. And if $v < u$, the maximum possible upstream component is $v < u$, so net downstream velocity $u - v\sin\theta > 0$ always — reaching $B$ is **physically impossible**.

**C16.** **Crosswind Round-Trip Paradox** (`L12 p10–p11`)  
An aeroplane flies a distance $L$ and back in steady wind $u$ ($0 < u < v$). A student argues tailwind ($v+u$) and headwind ($v-u$) average out to $v$, matching still air. Explain physically why $T_\parallel > T_\perp > T_0$.  
- **Answer & Insight:** Because you spend a **longer duration** fighting the headwind ($v - u$) than riding the tailwind ($v + u$), the time-weighted average speed is strictly less than $v$ (harmonic mean $\frac{v^2 - u^2}{v} < v$)! For perpendicular flight, effective speed is $\sqrt{v^2 - u^2}$ both ways — smaller than $v$, yet strictly larger than $\frac{v^2 - u^2}{v}$ (since $\frac{v^2-u^2}{v^2} < \sqrt{\frac{v^2-u^2}{v^2}}$!).

**C17.** **Three Crossings of Two Accelerating Cars?** (`PYQ p24 Q15`)  
Car $P$ has acceleration increasing linearly with time ($a_P = kt$), while car $Q$ has constant acceleration ($a_Q = a$). Both cross at $t = 0$. Explain conceptually why up to **3 crossings** (including $t = 0$) are possible, not just 2.  
- **Answer & Insight:** Relative acceleration is $a_{QP}(t) = a - kt$, so relative velocity $v_{QP}(t) = u_0 + at - \frac{1}{2}kt^2$ (quadratic — can change sign **twice** for $t > 0$!), and relative displacement $\Delta x(t) = u_0 t + \frac{1}{2}at^2 - \frac{1}{6}kt^3$ is a **cubic** polynomial. When $u_0$ and $a_{QP}(0)$ oppose each other appropriately, $\Delta x(t) = 0$ has **3 distinct non-negative roots** (two crossings after $t = 0$, plus $t = 0$ itself).

**C18.** **When Does $T = \frac{T_1 T_2}{T_1 + T_2}$ Break?** (`L09 p13, p15–p16`, `PRO 03 Q35`)  
A passenger takes $60\text{ s}$ walking a stationary $60\text{ m}$ escalator and $15\text{ s}$ riding it stationary. Explain why a round trip returning to the ground start point (`PRO 03 Q35`) is NOT $2 \times \frac{T_1 T_2}{T_1 + T_2}$.  
- **Answer & Insight:** The shortcut assumes **same-direction** motion ($v_1 + v_2$). Going *with* the escalator takes $\frac{T_1 T_2}{T_1 + T_2} = \frac{60(15)}{75} = 12\text{ s}$ (speed $v_1+v_2 = 5\text{ m/s}$), whereas returning *against* it uses **$v_1 - v_2$**, taking $\frac{T_1 T_2}{T_2 - T_1}$ — here $\frac{60(15)}{60-15} = 20\text{ s}$ (speed $3\text{ m/s}$)! *(Note: `PRO 03 Q35` has $v_{\text{man}}=4, v_{\text{esc}}=1, L=60\text{ m} \implies T_1=15\text{ s}, T_2=60\text{ s}$, giving $12 + 20 = 32\text{ s}$, NOT $24\text{ s}$!)* Also fails if speeds aren't constant or trip lengths differ.

---

### Topic 5: Rain-Man, Wind-Aeroplane, Flag Fluttering, Collision & $d_{\min}$ (C19–C22)

**C19.** **Wind-Direction Wording & Vertical-Rain Misconception** (`L12 p9, p19`)  
(a) In weather problems, *"wind blowing from the West"* points in which vector direction? (b) If a man running East feels rain hitting his head **strictly vertically**, is the rain actually falling vertically relative to the ground?  
- **Answer & Insight:** (a) **Eastward ($+\hat{i}$)** — *"from X"* names the origin, not the destination! (b) **No!** For $v_{RM,x} = v_{R,x} - v_{M,x} = 0$, the rain itself must actually have an **Eastward** horizontal velocity component equal to the man's running speed (tilted forward relative to ground)!

**C20.** **Limp Flag on a Moving Car & Still-Air Flutter** (`L12 p22–p23`)  
(a) On a completely windless day ($\vec{v}_W = \vec{0}$), a car drives North at $40\text{ km/h}$. Which way does a roof flag flutter? (b) Can a roof flag hang completely limp (downward) during a strong wind?  
- **Answer & Insight:** (a) $\vec{v}_{WC} = \vec{0} - 40\hat{j} = -40\hat{j} \implies$ flutters **due South** (opposite the car's velocity). (b) **Yes!** Whenever the car drives in the **exact same direction and speed** as the wind ($\vec{v}_C = \vec{v}_W$), relative wind $\vec{v}_{WC} = \vec{0}$, so the flag experiences zero breeze and hangs limp!

**C21.** **Non-Simultaneous Launch & Relative-Gravity Rule** (`L13 p10–p13`)  
RY Sir's collision rule (`L13 p13`) cancels gravity ($\vec{a}_{12} = \vec{0}$) for two simultaneously launched projectiles. Does the rule still work unchanged at $t = 0$ if ball $B$ is launched $2\text{ s}$ **after** ball $A$?  
- **Answer & Insight:** **No, not from $t = 0$!** During $0 \le t < 2\text{ s}$, only $A$ is in free fall while $B$ sits on the ground ($\vec{a}_{AB} = -g\hat{j} \ne \vec{0}$). You must first advance ball $A$ to $t = 2\text{ s}$ (find $\vec{r}_A(2)$ and $\vec{v}_A(2)$). **From $t = 2\text{ s}$ onward**, both are in air so $\vec{a}_{12} = \vec{0}$, and the `L13 p13` rule applies cleanly to $\vec{r}_A(2), \vec{r}_B(2), \vec{v}_A(2), \vec{v}_B(2)$!

**C22.** **When the Perpendicular-Drop Formula Lies for $d_{\min}$** (`L13 p17–p19`)  
Two particles move at constant velocity; at $t = 0$, $\vec{r}_{BA}(0) = 10\hat{i}\text{ m}$ and $\vec{v}_{BA} = 3\hat{i} + 4\hat{j}\text{ m/s}$. A student computes $d_{\min} = \frac{|\vec{r}_{BA}\times\vec{v}_{BA}|}{|\vec{v}_{BA}|} = \frac{40}{5} = 8\text{ m}$. Why is $8\text{ m}$ **WRONG** for $t \ge 0$?  
- **Answer & Insight:** Check the dot product: $\vec{r}_{BA}(0)\cdot\vec{v}_{BA} = 10(3) + 0 = +30 > 0 \implies t_{\min} = -\frac{30}{25} = -1.2\text{ s} < 0$! The particles are **already moving apart** at $t = 0$; $8\text{ m}$ occurred $1.2\text{ s}$ in the **past**. For physical future motion ($t \ge 0$), the true minimum distance is **$|\vec{r}_{BA}(0)| = 10\text{ m}$ at $t = 0$**!

---

## SECTION 4 — Answer Key, Recap & Revision Checklist

### Section 2 Complete Answer Key

| Q# | Topic | Source PDF | Page | Difficulty | Answer |
|---|---|---|---|---|---|
| Q1 | General 2D Motion | `Top Relevant PYQ's of JEE Mains Motion in a Plane.pdf` | `Page 2` (Q5) | Medium | $60$ (Option 3) |
| Q2 | General 2D Motion | `Top Relevant PYQ's of JEE Mains Motion in a Plane.pdf` | `Page 3` (Q9) | Medium | $673$ |
| Q3 | General 2D Motion | `PRO 03  Motion in a Plane.pdf` | `Page 3` (Q10) | Med-Diff | $2\hat{i} + \frac{3}{2}\hat{j}\text{ m/s}$ (Option 2) |
| Q4 | General 2D Motion | `PRO 03  Motion in a Plane.pdf` | `Page 8` (Q37) | Difficult | $8\text{ s}$ |
| Q5 | G2G Projectile | `PRO 03  Motion in a Plane.pdf` | `Page 2` (Q1) | Medium | $1.0\text{ s}$ (Option 3) |
| Q6 | G2G Projectile | `Top Relevant PYQ's of JEE Mains Motion in a Plane.pdf` | `Page 8` (Q1) | Medium | $1:16$ (Option 4) |
| Q7 | Equation of Trajectory | `PRO 03  Motion in a Plane.pdf` | `Page 4` (Q14) | Med-Diff | **(1, 2, 3)** |
| Q8 | Equation of Trajectory | `PRO 03  Motion in a Plane.pdf` | `Page 7` (Q33) | Difficult | $3\text{ m}$ |
| Q9 | Tower Projection | `Motion in a Plane 06 Class Notes.pdf` | `Page 28` (Q07) | Medium | $61.25\text{ m},\; 75\sqrt{3}\text{ m},\; 5\text{ s}$ |
| Q10 | Horizontal Projection | `PRO 03  Motion in a Plane.pdf` | `Page 7` (Q32) | Medium | $5\text{ m/s}$ |
| Q11 | Inclined Plane | `Motion in a Plane 07 Class Notes.pdf` | `Page 20` (Q13) | Medium | $\frac{ut}{\sqrt{3}}$ (Option 1) |
| Q12 | Inclined Plane | `Top Relevant PYQ's of JEE Mains Motion in a Plane.pdf` | `Page 15` (Q2) | Difficult | $20\text{ cm}$ (Option 2) |
| Q13 | Relative Motion 1D | `Motion in a Plane 09  Class Notes.pdf` | `Page 16` (Q11) | Easy-Med | $36\text{ s}$ (Option 1) |
| Q14 | Relative Motion 2D | `PRO 03  Motion in a Plane.pdf` | `Page 9` (Q40) | Medium | $5\text{ m/s}$ |
| Q15 | River-Boat (Cases 1&2) | `Motion in a Plane 11 Class Notes.pdf` | `Page 16` (Q09) | Med-Diff | $200\text{ m},\; 20\text{ m/min},\; 12\text{ m/min}$ |
| Q16 | River-Boat (Case 3) | `Motion in a Plane 11 Class Notes.pdf` | `Page 19` (Q11) | Difficult | $40\sqrt{11}\text{ m}$ (Option 2) |
| Q17 | Rain-Man (Multi-correct) | `PRO 03  Motion in a Plane.pdf` | `Page 5` (Q16) | Medium | **(1, 3, 4)** |
| Q18 | Flag Fluttering | `Motion in a Plane 12 Class Notes.pdf` | `Page 23` (Q12) | Medium | South-West (Option 1) |
| Q19 | Collision (`L13 p13`) | `PRO 03  Motion in a Plane.pdf` | `Page 4` (Q11) | Med-Diff | $30^\circ,\; \frac{10}{\sqrt{3}}\text{ s}$ (Option 1) |
| Q20 | Min Distance ($d_{\min}$) | `Motion in a Plane 13 Class Notes.pdf` | `Page 17–19` (Q09) | Difficult | $18\text{ m},\; \frac{126}{15}\text{ s}\;(8.4\text{ s})$ |

### Top Formula Recap
- **G2G:** $T = \frac{2u\sin\theta}{g}$, $H = \frac{u^2\sin^2\theta}{2g}$, $R = \frac{u^2\sin 2\theta}{g}$, $A_{\text{wet}} = \frac{\pi u^4}{g^2}$, $\vec{v}\perp\vec{u}: t = \frac{u}{g\sin\theta}$ ($\theta \ge 45^\circ$).
- **Complementary:** $T_1 T_2 = \frac{2R}{g}$, $R^2 = 16H_1 H_2$, $H_1 + H_2 = \frac{u^2}{2g}$, $\frac{T_1}{T_2} = \tan\alpha$, $\frac{H_1}{H_2} = \tan^2\alpha$.
- **EOT / Reachability:** $y = x\tan\theta\left(1 - \frac{x}{R}\right) = ax - bx^2$; $y \le \frac{u^2}{2g} - \frac{gx^2}{2u^2}$.
- **Incline:** $T = \frac{2u\sin\theta}{g\cos\alpha}$, $R_{\max,\text{up/down}} = \frac{u^2}{g(1\pm\sin\alpha)}$, perp. strike $2\tan\alpha\tan\theta = 1$.
- **River-Boat:** Min $T = \frac{L}{v}$; zero drift ($v>u$): $\sin\theta = \frac{u}{v}$; min drift ($v<u$): $\sin\theta = \frac{v}{u}$, $D_{\min} = L\cot\theta$.
- **Wind Loop / $d_{\min}$:** $T_\parallel = \frac{2vL}{v^2-u^2} > T_\perp = \frac{2L}{\sqrt{v^2-u^2}} > \frac{2L}{v}$; $d_{\min} = \frac{|\vec{r}\times\vec{v}|}{|\vec{v}|}$ (check $t_{\min} \ge 0$!).

### Top 7 Conceptual Traps to Never Fall For
1. Measuring $\theta$ from the **vertical** instead of the horizontal (`Q5`).
2. Using $R = u^2\sin 2\theta/g$ on towers, inclines, or with horizontal wind.
3. Forgetting to add tower height $H$ to $H_1$ (`Q9`), or using floor height instead of box rim height (`Q10`).
4. Reporting angle $\theta$ from the **normal** instead of $90^\circ + \theta$ from the **river flow** (`L11 p14`).
5. Confusing Case 2 ($\sin\theta = u/v$) vs Case 3 ($\sin\theta = v/u$) (`Q16`).
6. Adding $\vec{v}_C$ instead of subtracting ($\vec{v}_{WC} = \vec{v}_W - \vec{v}_C$) in Flag/Rain-Man (`Q18`), or misreading *"wind from West"* as Westward.
7. Blindly computing perpendicular drop $d_{\min}$ when $\vec{r}_{BA}\cdot\vec{v}_{BA} > 0$ (`C22`).

### `RY Exclusive` & Starred Shortcuts Recap

| Label | Source | Shortcut |
|---|---|---|
| **`RY: Exclusive.`** #1 | `L06 p27` | Decompose tower throw into G2G ($T_{AC}$) + downward throw ($T_{CB}$); $T_{\text{up}} - T_{\text{down}} = \frac{2u_y}{g}$, $T_{\text{up}} T_{\text{down}} = \frac{2H}{g}$. |
| **`# RY Exclusive.`** #2 | `L07 p19` | Inclined range via horizontal projection: $R = \frac{u\cos(\alpha+\theta)\cdot T}{\cos\alpha}$. |
| Starred Heuristic | `L02 p12` | Select one axis along $\vec{a}$ $\implies a_y = 0$, $v_{\min} = |u_y|$ at $v_x = 0$. |
| Boxed Rule | `L07 p23` | Max range on incline = **angle bisector** of vertical and incline. |
| Starred Trick | `L08 p6` | Up $\to$ Down incline: substitute $\alpha \to -\alpha$. |
| Green Box | `L09 p13/15/16` | Same-direction moving medium: $T = \frac{T_1 T_2}{T_1 + T_2}$. |
| Green Box | `L10 p26` | In air, ground-frame acceleration is strictly $-g\hat{j}$. |
| Starred Rule | `L13 p13` | Collision ($\vec{a}_{12} = \vec{0}$): cancel $\perp$ velocity components; $\vec{v}_{BA}$ toward $A$ along $AB$. |

### Priority Questions to Revisit Before the Exam
- **Must-Reattempt (`Reattempt` / 4-star class tags):** **Q15** (`L11 p16` river-boat inverse), **Q20** (`L13 p17–19` intersection $d_{\min}$).
- **Speed-Trick Drills:** **Q4** (`L02 p12` rotated axis), **Q8** (safety parabola), **Q11 & Q12** (`RY Exclusive` #2), **Q13** ($T_1 T_2/(T_1+T_2)$), **Q19** (`L13 p13` collision).
- **Trap Checkers:** **Q5** (vertical angle), **Q10** (box rim), **Q16** ($v < u$ min drift), **Q18** (SW flag sign), **C5** (`TTTTT` drill), **C22** ($t_{\min} < 0$ edge case).
