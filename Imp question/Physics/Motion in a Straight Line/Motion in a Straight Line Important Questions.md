# Motion in a Straight Line — Important Questions

> **Subject:** Physics (Class 11 / JEE — Arjuna JEE 2.0 2027, Rahul Yadav / RY Sir)  
> **Primary Source PDFs:**
> - `Physics/Motion in a Straight Line/Motion in a Straight Line 01 Class Notes.pdf` through `Motion in a Straight Line 15 _ Class Notes.pdf` (15 lectures, 453 pages)
> - `Physics/Motion in a Straight Line/PRO 02  Motion in a Straight Line.pdf` (24 pages)
> - `Physics/Motion in a Straight Line/Top Relevant PYQ's of JEE Mains  Motion in a Straight Line.pdf` (34 pages)
> - Cross-chapter graph source: `Physics/Scalars and Vectors/Scalars and Vectors 01 _ Class Notes.pdf` (`p3–p14, p20–p29`)
>
> **Branded Method Audit:** Literal `"RY Explosive"` = **0 occurrences** across all 453 class-note pages. RY Sir's branded shortcuts are **`RY Exclusive`** (`L11 p9`, `L12 p24`) and **`Billu method`** (`L10 p22`) — all three are featured below.  
> **Structure:** Section 1 (Quick Revision Sheet) · Section 2 (**16** unique representative questions — 4 per topic) · Section 3 (**19** distinct conceptual/tricky questions — 4–5 per topic) · Section 4 (Answer Key, Recap & Revisit List).  
> **Page Numbering Convention:** Physical **1-indexed PDF page** (`Page N`).

---

## SECTION 1 — Topic-Wise Quick Revision Sheet

### Topic 1: Uniform Motion, Distance/Displacement & Avg Speed/Velocity
- **Distance ($s$) vs Displacement ($\vec{s}$):** $s$ is scalar, path-dependent, $\ge 0$, **never decreases** for a moving body. $\vec{s}$ is vector, path-independent, can be $+/-/0$. Always $|\langle\vec{v}\rangle| \le \langle v\rangle$ and $|\vec{s}| \le s$ (equality **only** for straight-line motion without reversal).
- **Speedometer** reads **instantaneous speed** ($|d\vec{r}/dt| = ds/dt$).
- **Red-Heart Shortcuts (`L04 p18`):**
  - Equal **time** intervals: $\langle v \rangle = \dfrac{v_1 + v_2}{2}$ (AM).
  - Equal **distance** intervals: $\langle v \rangle = \dfrac{2v_1 v_2}{v_1 + v_2}$ (HM; 3 equal parts: $\dfrac{3v_1 v_2 v_3}{v_1 v_2 + v_2 v_3 + v_3 v_1}$).
  - Always $\langle v \rangle_{\text{eq-d}} < \langle v \rangle_{\text{eq-t}}$ for $v_1 \ne v_2$ (spends longer at lower speed).
- **Uniform motion** $\iff \vec{v} = \text{const}$ ($\vec{a} = \vec{0}$, straight line). Constant speed on a circle has $\vec{a} \ne \vec{0}$; $|\Delta\vec{v}| = 2v\sin(\theta/2)$.
- **General calculus average:** $\langle \vec{v} \rangle = \dfrac{1}{t_2 - t_1}\int_{t_1}^{t_2} \vec{v}(t)\,dt$.

### Topic 2: Uniformly Accelerated Motion (UAM) & Motion Under Gravity
- **5 Equations (constant $\vec{a}$ ONLY, `L06 p17`):** $\vec{v}=\vec{u}+\vec{a}t$, $\vec{s}=\vec{u}t+\frac{1}{2}\vec{a}t^2 = \vec{v}t-\frac{1}{2}\vec{a}t^2 = \frac{\vec{u}+\vec{v}}{2}t$, $v^2 = u^2 + 2\vec{a}\cdot\vec{s}$.
- **Speeding up vs Slowing down:** $\vec{v}\cdot\vec{a} > 0$ speeds up; $\vec{v}\cdot\vec{a} < 0$ slows down. **$a < 0$ alone does NOT mean slowing down!**
- **High-yield boxes:**
  - Galileo ($u=0$): $S_1:S_2:S_3 = 1:3:5$ (`L06 p25`).
  - $n^{\text{th}}$ second displacement: $S_{n\text{th}} = u + \frac{a}{2}(2n-1)$ (`L09 p20`).
  - Stopping distance/time: $S_{\text{stop}} = \frac{u^2}{2|a|}$, $t_{\text{stop}} = \frac{u}{|a|}$ (**check $t \le t_{\text{stop}}$ before plugging in $t$!** `L08 p5`).
  - Mid-distance speed $\sqrt{\frac{u^2+v^2}{2}}$ vs Mid-time speed $\frac{u+v}{2}$ (`L07 p21`).
  - Rest $\xrightarrow{a_1}$ peak $\xrightarrow{-a_2}$ rest: $\frac{x_1}{x_2} = \frac{t_1}{t_2} = \frac{a_2}{a_1}$ (`L08 p11`).
  - Bullet planks: round $N = \frac{k^2}{2k-1}$ **UP** to next integer (`L08 p6`).
  - Free-fall ground-to-ground: $T = \frac{2u}{g}$, $H_{\max} = \frac{u^2}{2g}$; same-height crossing $t_1+t_2 = T$, $t_1 t_2 = \frac{2h}{g}$ (`L10 p6–p7`).
  - With constant air drag $F_{\text{air}}$: $a_a = g + F_{\text{air}}/m$, $a_d = g - F_{\text{air}}/m \implies t_a/t_d = \sqrt{a_d/a_a} < 1$ (`PYQ p7 Q9`).
  - Moving-frame release (`L11 p14`): $\vec{u}_{\text{body}} = \vec{v}_{\text{frame}}$, $\vec{a}_{\text{air}} = -g\,\hat{j}$.
- **Branded Shortcuts:**
  - **`RY Exclusive` #1 (`L11 p9`):** Same speed $u$ up ($T_1$), down ($T_2$), dropped ($T_3$) from height $H$: **$T_1 T_2 = \frac{2H}{g} = T_3^2$**.
  - **`Billu method` (`L10 p22`):** Upward tower throw: $T_{OA} = u/g$, $H_{\text{total}} = H + u^2/(2g)$, $T_{AB} = \sqrt{2H_{\text{total}}/g}$, $T = T_{OA}+T_{AB}$.

### Topic 3: Variable Acceleration & Calculus
- **Never apply UAM equations** when $a$ varies with $t$, $x$, or $v$ (`L13 p6`)!
- **Core relations (`L12 p21, p28`):** $v = \frac{dx}{dt}$, $a = \frac{dv}{dt} = \mathbf{v\frac{dv}{dx}}$ (NOT $\frac{dv}{dx}$!), $\Delta v = \int a\,dt$, $\Delta x = \int v\,dt$, $\frac{v_2^2-v_1^2}{2} = \int a\,dx$.
- **`RY Exclusive` #2 (`L12 p24`):** $v = K_1\sqrt{K_2 + K_3 x} \implies \mathbf{a = \frac{K_1^2 K_3}{2}}$ (const), $u = K_1\sqrt{K_2}$. Avoids $0\times\infty$ trap at $x=0$!
- **Reciprocal trick (`L13 p13`):** Given $t = \alpha x^2 + \beta x$, use $\frac{dt}{dx} = \frac{1}{v} \implies v(2\alpha x+\beta)=1 \implies a = -2\alpha v^3$.
- **Distance in calculus:** Split integral at all roots of $v(t) = 0$ inside the interval.
- **Drag ODEs:** $a = -kv \implies v = v_0 e^{-kt}$ (stops at $t \to \infty$, finite distance $v_0/k$); $\frac{dv}{dt} = A - Bv \implies v = \frac{A}{B}(1 - e^{-Bt})$.

### Topic 4: Graphs of 1D Motion
- **$x\text{–}t$:** Slope $= v$; concavity $= \text{sign of } a$ only (NOT magnitude!). Vertical-line test must hold.
- **$v\text{–}t$:** Slope $= a$; signed area $= \Delta x$; **total $|$area$|$ $= $ distance**. Crossing $t$-axis = reversal ($v=0, a$ can be $\ne 0$). Extremum = $a=0$ (NOT reversal!).
- **$a\text{–}t$:** Signed area $= \Delta v = v_2 - v_1$ (remember $+v_0$!). Positive decreasing $a$ with $v>0$ **still speeds up** (`L15 p18`).
- **$a\text{–}x$ (`L15 p20, p22`):** Area $= \frac{v_2^2 - v_1^2}{2}$. Slope $= da/dx$ (**unit $\text{s}^{-2}$**, NOT jerk $da/dt$!).
- **$v\text{–}x$ (`L15 p25`):** Slope $= dv/dx$ (NOT $a$!); **$a_A = v_A (dv/dx)_A$**. Linear $v\text{–}x \implies$ linear $a\text{–}x$.
- **Elastic bounce (`PRO 02 Q12`, `Vec L01 p25`):** $v\text{–}t$ has vertical jumps $-v_1 \to +v_1$ with parallel slopes $-g$; $y\text{–}t$ has identical parabolic arches with V-cusps.

---

## SECTION 2 — Four Unique Important Questions per Topic (16 Questions)

### Topic 1: Uniform Motion & Average Speed/Velocity

**Question 1**  
**Topic:** Uniform Motion & Average Speed  
**Difficulty:** Easy  
**Concept tested:** Generalized harmonic mean for three equal distance segments  
**Original source PDF:** `Physics/Motion in a Straight Line/Top Relevant PYQ's of JEE Mains  Motion in a Straight Line.pdf`  
**Original PDF page:** `Page 2` (Q3; Answer Key `Page 3`, Solution `Page 4`)  
**Why this question matters:** Core JEE Main template — tests whether students drop the harmonic mean and mistakenly write $(v_1+v_2+v_3)/3$.  
**Question:** An object moves in a straight line along consecutive segments $AB$, $BC$, and $CD$ with constant speeds $v_1$, $v_2$, and $v_3$, respectively. Given that $AB = BC$ and $AD = 3\,AB$, find the average speed of the object over the entire journey $AD$.  
**Answer:** $\dfrac{3v_1 v_2 v_3}{v_1 v_2 + v_2 v_3 + v_3 v_1}$ (Option 3)  
**Explanation and solution:** Since $AB = BC = d$ and $AD = AB + BC + CD = 3d$, we get $CD = d$. Total distance $= 3d$, total time $= \frac{d}{v_1} + \frac{d}{v_2} + \frac{d}{v_3} = d\left(\frac{v_2 v_3 + v_3 v_1 + v_1 v_2}{v_1 v_2 v_3}\right)$. Therefore,
$$\langle v \rangle = \frac{3d}{d\left(\frac{v_1 v_2 + v_2 v_3 + v_3 v_1}{v_1 v_2 v_3}\right)} = \frac{3v_1 v_2 v_3}{v_1 v_2 + v_2 v_3 + v_3 v_1}$$

**Question 2**  
**Topic:** Uniform Motion & Average Speed  
**Difficulty:** Medium  
**Concept tested:** Combining equal-time arithmetic mean with equal-distance harmonic mean  
**Original source PDF:** `Physics/Motion in a Straight Line/Top Relevant PYQ's of JEE Mains  Motion in a Straight Line.pdf`  
**Original PDF page:** `Page 2` (Q6; Answer Key `Page 3`, Solution `Page 5`; also `Motion in a Straight Line 05 Class Notes.pdf`, `Page 9`, tagged `[JEE Main 2023]` & `I·E·IRODOV`)  
**Why this question matters:** High-frequency JEE Main numeric-entry problem adapted from Irodov; tests nested AM-inside-HM decomposition.  
**Question:** A horse rider covers the first half of the total distance at $5\text{ m/s}$. The remaining half is covered at $10\text{ m/s}$ for half the remaining time and $15\text{ m/s}$ for the other half of the remaining time. If the mean speed over the whole motion is $x/7\text{ m/s}$, find $x$.  
**Answer:** $50$  
**Explanation and solution:** Over the second half (two equal time intervals $t'/2$ each), the average speed is the arithmetic mean: $v_2 = \frac{10 + 15}{2} = 12.5\text{ m/s}$. Now the two equal half-distances are covered at $v_1 = 5\text{ m/s}$ and $v_2 = 12.5\text{ m/s}$, so the overall average speed is the harmonic mean:
$$\langle v \rangle = \frac{2(5)(12.5)}{5 + 12.5} = \frac{125}{17.5} = \frac{50}{7}\text{ m/s} \implies x = 50$$

**Question 3**  
**Topic:** Uniform Motion & Average Velocity (2D Square Path)  
**Difficulty:** Medium  
**Concept tested:** First-meeting position, displacement magnitude, and average velocity vector  
**Original source PDF:** `Physics/Motion in a Straight Line/PRO 02  Motion in a Straight Line.pdf`  
**Original PDF page:** `Page 5` (Q15, Multiple Correct; Answer Key `Page 10`, Solution `Page 16`)  
**Why this question matters:** Separates constant-speed distance traveled from net displacement vector when two walkers take opposite sides of a square.  
**Question:** Two people, A and B, start simultaneously from the corner $O(0,0)$ of a $30\text{ m} \times 30\text{ m}$ square in the horizontal $xy$-plane and walk along its perimeter in opposite directions at constant speeds of $2\text{ m/s}$ (A) and $1\text{ m/s}$ (B). Which of the following statement(s) is/are correct?  
(1) They first meet at $(10, 30)$.  
(2) Their displacement upon first meeting has magnitude $10\sqrt{10}\text{ m}$.  
(3) $\langle\vec{v}_A\rangle = \frac{\hat{i}+3\hat{j}}{4}\text{ m/s}$.  
(4) $\langle\vec{v}_B\rangle = \frac{\hat{i}+3\hat{j}}{4}\text{ m/s}$.  
**Answer:** Options (1), (2), (3), and (4)  
**Explanation and solution:** Total perimeter $= 4 \times 30 = 120\text{ m}$. Moving in opposite directions, they close at $2 + 1 = 3\text{ m/s}$, so first meeting occurs at $t = 120/3 = 40\text{ s}$. Walking counter-clockwise from $(0,0)$, A covers $80\text{ m}$: $(0,0) \to (30,0) \to (30,30) \to (10,30)$. Walking clockwise, B covers $40\text{ m}$: $(0,0) \to (0,30) \to (10,30)$. Both share the same displacement $\vec{s} = 10\hat{i} + 30\hat{j}\text{ m}$, so $|\vec{s}| = \sqrt{100 + 900} = 10\sqrt{10}\text{ m}$, and both share the exact same average velocity $\langle\vec{v}_A\rangle = \langle\vec{v}_B\rangle = \frac{10\hat{i}+30\hat{j}}{40} = \frac{\hat{i}+3\hat{j}}{4}\text{ m/s}$ (despite having different speeds!).

**Question 4**  
**Topic:** Average Velocity of Non-Uniform Rectilinear Motion  
**Difficulty:** Difficult  
**Concept tested:** Definite time-average integral of a sinusoidal velocity function  
**Original source PDF:** `Physics/Motion in a Straight Line/PRO 02  Motion in a Straight Line.pdf`  
**Original PDF page:** `Page 3` (Q8; Answer Key `Page 10`, Solution `Page 14`)  
**Why this question matters:** Traps students who guess "zero" for any integral of a sine wave over a multi-cycle interval without checking whether the endpoint is an even or odd half-period.  
**Question:** A particle moves along a straight line with velocity $v(t) = 4\sin\!\left(\dfrac{\pi t}{2}\right)\text{ m/s}$. Find its average velocity over the time interval $t = 0$ to $t = 2(2n - 1)\text{ s}$, where $n$ is any positive integer.  
**Answer:** $\dfrac{8}{\pi(2n - 1)}\text{ m/s}$ (Option 1)  
**Explanation and solution:** Compute the net displacement via integration:
$$\Delta x = \int_0^{2(2n-1)} 4\sin\!\left(\frac{\pi t}{2}\right) dt = \left[-\frac{8}{\pi}\cos\!\left(\frac{\pi t}{2}\right)\right]_0^{2(2n-1)} = -\frac{8}{\pi}\bigl[\cos((2n-1)\pi) - \cos 0\bigr]$$
Since $(2n-1)$ is always **odd**, $\cos((2n-1)\pi) = -1$ and $\cos 0 = 1$, giving $\Delta x = -\frac{8}{\pi}(-2) = \frac{16}{\pi}\text{ m}$. Dividing by total time $2(2n-1)$ gives $\langle v \rangle = \frac{16}{\pi \cdot 2(2n-1)} = \frac{8}{\pi(2n-1)}\text{ m/s}$.

---

### Topic 2: Uniformly Accelerated Motion & Motion Under Gravity

**Question 5**  
**Topic:** Motion Under Gravity (Tower Projection)  
**Difficulty:** Easy  
**Concept tested:** Three-throw tower time identity (`RY Exclusive`: $T_1 T_2 = T_3^2$)  
**Original source PDF:** `Physics/Motion in a Straight Line/Top Relevant PYQ's of JEE Mains  Motion in a Straight Line.pdf`  
**Original PDF page:** `Page 8` (Q15; Answer Key `Page 9`, Solution `Page 16`)  
**Why this question matters:** Classic JEE Main benchmark where `RY Exclusive` replaces a two-equation system with a 2-second mental square root.  
**Question:** From the top of a tower, a ball thrown vertically upward takes $6\text{ s}$ to hit the ground. A second ball thrown vertically downward from the same point with the same speed takes $1.5\text{ s}$ to hit the ground. How long will a third ball take to reach the ground if released from rest from the same location?  
**Answer:** $3\text{ s}$  
**Explanation and solution:** Using the `RY Exclusive` tower identity (`L11 p9`), $T_1$ and $-T_2$ are the roots of $\frac{1}{2}gt^2 - ut - H = 0$, so $T_1 T_2 = \frac{2H}{g} = T_3^2$. Thus $T_3 = \sqrt{T_1 T_2} = \sqrt{6 \times 1.5} = \sqrt{9} = 3\text{ s}$.

**Question 6**  
**Topic:** Uniformly Accelerated Motion (Bullet Penetration)  
**Difficulty:** Medium  
**Concept tested:** Constant retardation across identical planks + ceiling-integer rounding trap  
**Original source PDF:** `Physics/Motion in a Straight Line/Motion in a Straight Line 08 Class Notes.pdf`  
**Original PDF page:** `Page 6` (Q3)  
**Why this question matters:** Extremely common rounding trap — students obtain $N = 10.25$ and wrongly pick `10` instead of `11`.  
**Question:** A bullet loses $\frac{1}{20}$ of its velocity while passing through a single wooden plank. Assuming uniform retardation, what is the least number of identical planks required to stop the bullet completely?  
**Answer:** $11$ planks (Option 1)  
**Explanation and solution:** Let each plank have thickness $d$ and initial speed be $v_0$. After 1 plank, $v = v_0 - \frac{v_0}{20} = \frac{19}{20}v_0$. From $v^2 = v_0^2 - 2ad$:
$$2ad = v_0^2\left(1 - \frac{361}{400}\right) = \frac{39}{400}v_0^2$$
To stop completely in $N$ planks (thickness $Nd$): $0 = v_0^2 - 2a(Nd) \implies N = \frac{v_0^2}{2ad} = \frac{400}{39} \approx 10.25$. After 10 planks the bullet is still moving, so the **least integer number** required to stop it is $\mathbf{11}$.

**Question 7**  
**Topic:** Uniformly Accelerated Motion (Optimal Time with Speed Limit)  
**Difficulty:** Medium  
**Concept tested:** Rest-to-rest trapezoidal vs triangular $v\text{–}t$ area optimization  
**Original source PDF:** `Physics/Motion in a Straight Line/PRO 02  Motion in a Straight Line.pdf`  
**Original PDF page:** `Page 7` (Q27, Integer Type; Answer Key `Page 10`, Solution `Page 20`)  
**Why this question matters:** Combines unit conversion ($72\text{ km/h} = 20\text{ m/s}$), inverted time ratio ($t_a/t_b = b/a$), and speed-cap cruise analysis.  
**Question:** A car capable of constant acceleration $4\text{ m/s}^2$ and constant retardation $8\text{ m/s}^2$ must travel $300\text{ m}$ starting from rest and ending at rest. Its minimum time is $t_1$ on a highway with a speed limit of $72\text{ km/h}$, and $t_2$ with no speed limit. Find the value of $\dfrac{4t_1}{t_2}$.  
**Answer:** $5$  
**Explanation and solution:** Speed cap $v_{\max} = 72 \times \frac{5}{18} = 20\text{ m/s}$.  
- *Case 1 (speed-limited):* Time to reach $20\text{ m/s}$ is $t_a = 20/4 = 5\text{ s}$ ($s_a = \frac{1}{2}\cdot 4 \cdot 5^2 = 50\text{ m}$). Time to brake from $20\text{ m/s}$ to $0$ is $t_b = 20/8 = 2.5\text{ s}$ ($s_b = \frac{1}{2}\cdot 8 \cdot 2.5^2 = 25\text{ m}$). Remaining distance $= 300 - 75 = 225\text{ m}$, covered at constant $20\text{ m/s}$ in $225/20 = 11.25\text{ s}$. Thus $t_1 = 5 + 11.25 + 2.5 = 18.75\text{ s}$.  
- *Case 2 (no speed limit):* Using $t_a/t_b = a_2/a_1 = 8/4 = 2$, let $t_a = 2\tau$, $t_b = \tau$ ($t_2 = 3\tau$), peak speed $= 4(2\tau) = 8\tau$. Total distance = triangle area: $\frac{1}{2}(3\tau)(8\tau) = 12\tau^2 = 300 \implies \tau = 5\text{ s} \implies t_2 = 15\text{ s}$.  
- Ratio: $\dfrac{4t_1}{t_2} = \dfrac{4 \times 18.75}{15} = \dfrac{75}{15} = \mathbf{5}$.

**Question 8**  
**Topic:** Motion Under Gravity with Constant Air Resistance  
**Difficulty:** Difficult  
**Concept tested:** Asymmetric ascent vs descent accelerations under constant drag force  
**Original source PDF:** `Physics/Motion in a Straight Line/Top Relevant PYQ's of JEE Mains  Motion in a Straight Line.pdf`  
**Original PDF page:** `Page 7` (Q9; Answer Key `Page 9`, Solution `Page 14`; also unsolved slide `Motion in a Straight Line 10 Class Notes.pdf`, `Page 21`)  
**Why this question matters:** Directly tests whether students blindly answer `1:1` out of free-fall habit instead of flipping the drag force direction on descent.  
**Question:** A $5\text{ kg}$ object is thrown vertically upward from the ground. Air resistance exerts a constant retarding force of $10\text{ N}$ opposing the motion throughout. Taking $g = 10\text{ m/s}^2$, find the ratio of the time of ascent ($t_a$) to the time of descent ($t_d$).  
**Answer:** $\sqrt{2} : \sqrt{3}$ (Option 2)  
**Explanation and solution:** Drag deceleration magnitude is $a_{\text{air}} = \frac{10}{5} = 2\text{ m/s}^2$.  
- *Ascent:* both gravity and drag act **downward**, so $a_a = 10 + 2 = 12\text{ m/s}^2$.  
- *Descent:* gravity acts downward while drag acts **upward**, so $a_d = 10 - 2 = 8\text{ m/s}^2$.  
Since the object traverses the same vertical height $H$ going up (ending at $v=0$) and coming down (starting from $v=0$), $H = \frac{1}{2}a_a t_a^2 = \frac{1}{2}a_d t_d^2$. Hence:
$$\frac{t_a}{t_d} = \sqrt{\frac{a_d}{a_a}} = \sqrt{\frac{8}{12}} = \sqrt{\frac{2}{3}} = \sqrt{2} : \sqrt{3}$$

---

### Topic 3: Variable Acceleration & Calculus

**Question 9**  
**Topic:** Variable Acceleration ($v$ as a function of $x$)  
**Difficulty:** Easy  
**Concept tested:** `RY Exclusive` #2 square-root constant-acceleration shortcut  
**Original source PDF:** `Physics/Motion in a Straight Line/Top Relevant PYQ's of JEE Mains  Motion in a Straight Line.pdf`  
**Original PDF page:** `Page 20` (Q14; Answer Key `Page 21`; also `Motion in a Straight Line 12 Class Notes.pdf`, `Page 25`, tagged `[JEE Main 2021]`)  
**Why this question matters:** One of the fastest score-getters in JEE Main when solved via `RY Exclusive` (`L12 p24`).  
**Question:** If the velocity of a body moving along a straight line depends on displacement $x$ as $v = \sqrt{5000 + 24x}\text{ m/s}$ (with $x$ in metres), find the acceleration of the body (in $\text{m/s}^2$).  
**Answer:** $12\text{ m/s}^2$  
**Explanation and solution:** Using `RY Exclusive` ($v = K_1\sqrt{K_2 + K_3 x} \Rightarrow a = \frac{K_1^2 K_3}{2}$): square both sides to get $v^2 = 5000 + 24x$. Comparing directly with $v^2 = u^2 + 2ax$ gives $2a = 24 \implies a = 12\text{ m/s}^2$ (constant everywhere).

**Question 10**  
**Topic:** Variable Acceleration (Implicit Relation $t = f(x)$)  
**Difficulty:** Medium  
**Concept tested:** Reciprocal-derivative trick ($\frac{dt}{dx} = \frac{1}{v}$) + sign of retardation  
**Original source PDF:** `Physics/Motion in a Straight Line/Motion in a Straight Line 13 Class Notes.pdf`  
**Original PDF page:** `Page 13` (Q8, `★★★ REATTEMPT`; also `Top Relevant PYQ's...pdf`, `Page 19`, Q6/Q10)  
**Why this question matters:** Standard JEE Main & Advanced calculus classic — solving $x(t)$ via quadratic formula wastes minutes, while $\frac{dt}{dx} = \frac{1}{v}$ solves it cleanly in 4 lines.  
**Question:** The relation between time $t$ and distance $x$ for a particle moving in a straight line is $t = \alpha x^2 + \beta x$, where $\alpha$ and $\beta$ are positive constants. If $v$ is the velocity at any instant, find the **retardation** of the particle.  
**Answer:** $2\alpha v^3$ (Option 1)  
**Explanation and solution:** Differentiate $t = \alpha x^2 + \beta x$ w.r.t. $x$:
$$\frac{dt}{dx} = \frac{1}{v} = 2\alpha x + \beta \implies v(2\alpha x + \beta) = 1$$
Differentiate $v(2\alpha x + \beta) = 1$ w.r.t. $t$ using the product rule (noting $dx/dt = v$ and $dv/dt = a$):
$$a(2\alpha x + \beta) + v(2\alpha v) = 0 \implies a\left(\frac{1}{v}\right) = -2\alpha v^2 \implies a = -2\alpha v^3$$
Since the question asks for **retardation** (magnitude of deceleration), the answer is $2\alpha v^3$. *(Dimensional check: $[\alpha] = [\text{TL}^{-2}] \implies [\alpha v^3] = [\text{LT}^{-2}] = [a]$!)*

**Question 11**  
**Topic:** Variable Acceleration ($a$ as a function of $x$)  
**Difficulty:** Medium  
**Concept tested:** Integrating $v\,dv = f(x)\,dx$ to find stopping position and maximum speed  
**Original source PDF:** `Physics/Motion in a Straight Line/PRO 02  Motion in a Straight Line.pdf`  
**Original PDF page:** `Page 4` (Q11; Answer Key `Page 10`, Solution `Pages 14–15`)  
**Why this question matters:** Distinguishes the point where **acceleration is zero** ($v_{\max}$) from the point where **velocity returns to zero** (next station B).  
**Question:** A streetcar moves rectilinearly from rest at station A and stops at the next station B. Its acceleration varies with distance $x$ from A as $f = a - bx$, where $a$ and $b$ are positive constants. Find (i) the distance between stations A and B, and (ii) the maximum velocity attained.  
**Answer:** $x = \dfrac{2a}{b}$, $\;v_{\max} = \dfrac{a}{\sqrt{b}}$ (Option 1)  
**Explanation and solution:** Since $f = v\frac{dv}{dx} = a - bx$, integrate from $(x=0, v=0)$ to $(x, v)$:
$$\int_0^v v\,dv = \int_0^x (a - bx)\,dx \implies \frac{v^2}{2} = ax - \frac{bx^2}{2} \implies v^2 = x(2a - bx)$$
- (i) The car stops again ($v = 0$, $x > 0$) when $2a - bx = 0 \implies x = \dfrac{2a}{b}$.  
- (ii) Speed is maximum when $f = \frac{d(v^2/2)}{dx} = a - bx = 0 \implies x = \dfrac{a}{b}$ (halfway between stations!). Substituting $x = a/b$ gives $v_{\max}^2 = \frac{a}{b}(2a - a) = \frac{a^2}{b} \implies v_{\max} = \dfrac{a}{\sqrt{b}}$.

**Question 12**  
**Topic:** Variable Acceleration (Velocity-Dependent Drag Force)  
**Difficulty:** Difficult  
**Concept tested:** Separating $v\,dv / f(v) = dh$ with quadratic air resistance  
**Original source PDF:** `Physics/Motion in a Straight Line/Top Relevant PYQ's of JEE Mains  Motion in a Straight Line.pdf`  
**Original PDF page:** `Page 18` (Q3; Answer Key `Page 21`, Solution `Page 22`)  
**Why this question matters:** Bridges 1D calculus directly to Laws of Motion / Work-Energy drag problems; tests exact logarithmic integration limits.  
**Question:** A small ball of mass $m$ is thrown vertically upward from the ground with velocity $u$. Throughout its ascent, it experiences a resistive force $mkv^2$ (where $v$ is its speed and $k > 0$ is a constant) in addition to gravity. Find the maximum height $H$ attained by the ball.  
**Answer:** $\dfrac{1}{2k}\ln\!\left(1 + \dfrac{ku^2}{g}\right)$ (Option B / 2)  
**Explanation and solution:** Taking upward positive, both weight $mg$ and drag $mkv^2$ act downward during ascent, so $a = -(g + kv^2)$. Using $a = v\frac{dv}{dh}$:
$$v\frac{dv}{dh} = -(kv^2 + g) \implies \int_u^0 \frac{v\,dv}{kv^2 + g} = -\int_0^H dh$$
Substitute $w = kv^2 + g \implies dw = 2kv\,dv$:
$$\frac{1}{2k}\bigl[\ln(kv^2 + g)\bigr]_u^0 = -H \implies \frac{1}{2k}\ln\!\left(\frac{g}{ku^2 + g}\right) = -H \implies H = \frac{1}{2k}\ln\!\left(1 + \frac{ku^2}{g}\right)$$

---

### Topic 4: Graphs of 1D Motion

**Question 13**  
**Topic:** Graphs of 1D Motion ($x\text{–}t$ Graph Reading)  
**Difficulty:** Easy  
**Concept tested:** Average velocity vs instantaneous velocity from a piecewise-linear $x\text{–}t$ graph  
**Original source PDF:** `Physics/Motion in a Straight Line/Top Relevant PYQ's of JEE Mains  Motion in a Straight Line.pdf`  
**Original PDF page:** `Page 30` (Q10; Answer Key `Page 31`; also `Motion in a Straight Line 15 _ Class Notes.pdf`, `Page 11`, solving `L14 p32`, tagged `[04 April, 2025 (Shift-II)]`)  
**Why this question matters:** Recent JEE Main 2025 PYQ that tests every basic $x\text{–}t$ rule at once (zero average velocity, slope at a point, secant vs tangent across a sharp peak).  
**Question:** A piecewise-linear displacement–time graph passes through $(0,0) \to A(1,-5) \to B(2,0) \to C(3,5) \to D(5,5) \to E(6,10) \to F(7,0) \to G(8,-5) \to H(9,0)$ (with $t$ in seconds, $x$ in metres). Evaluate statements (A)–(E):  
(A) Average velocity during $0$ to $3\text{ s}$ is $10\text{ m/s}$.  
(B) Average velocity during $3$ to $5\text{ s}$ is $0\text{ m/s}$.  
(C) Instantaneous velocity at $t = 2\text{ s}$ is $5\text{ m/s}$.  
(D) Average velocity during $5$ to $7\text{ s}$ equals instantaneous velocity at $t = 6.5\text{ s}$.  
(E) Average velocity from $t = 0$ to $t = 9\text{ s}$ is zero.  
**Answer:** (B), (C), (E) only (Option 3 in PYQ PDF; Option 4 on `L15 p11`)  
**Explanation and solution:**  
- (A) **False:** $\langle v \rangle_{0\to 3} = \frac{x(3) - x(0)}{3} = \frac{5 - 0}{3} = \frac{5}{3}\text{ m/s} \ne 10\text{ m/s}$.  
- (B) **True:** From $t=3$ to $5\text{ s}$, $x$ stays constant at $5\text{ m}$, so $\langle v \rangle = 0$.  
- (C) **True:** Segment $ABC$ is straight from $(1,-5)$ to $(3,5)$, slope $= \frac{5 - (-5)}{3 - 1} = 5\text{ m/s}$ at $t = 2\text{ s}$.  
- (D) **False:** $\langle v \rangle_{5\to 7} = \frac{0 - 5}{2} = -2.5\text{ m/s}$, whereas at $t=6.5\text{ s}$ on segment $EF$ slope $= \frac{0 - 10}{1} = -10\text{ m/s}$.  
- (E) **True:** $x(9) = x(0) = 0 \implies \langle v \rangle_{0\to 9} = 0$.

**Question 14**  
**Topic:** Graphs of 1D Motion ($a\text{–}x$ Graph Area)  
**Difficulty:** Medium  
**Concept tested:** Using $A_{a\text{–}x} = \frac{v^2 - u^2}{2}$ for a piecewise $a\text{–}x$ curve  
**Original source PDF:** `Physics/Motion in a Straight Line/PRO 02  Motion in a Straight Line.pdf`  
**Original PDF page:** `Page 2` (Q1; Answer Key `Page 10`, Solution `Page 11`)  
**Why this question matters:** Tests whether students remember the factor of $2$ and $v^2$ (instead of writing $v = u + \text{Area}$!).  
**Question:** A particle moving along the $+x$-axis has acceleration $a$ (in $\text{m/s}^2$) varying with position $x$ (in $\text{m}$) as a piecewise-linear graph through $(0, 0.4) \to (0.4, 0.4) \to (0.8, 0.2) \to (1.4, 0.2)$. If its velocity at $x = 0$ is $0.8\text{ m/s}$, find its velocity at $x = 1.4\text{ m}$.  
**Answer:** $1.2\text{ m/s}$ (Option 2)  
**Explanation and solution:** Total area under $a\text{–}x$ from $x=0$ to $1.4\text{ m}$:
- Rectangle $[0, 0.4]$: $0.4 \times 0.4 = 0.16$  
- Trapezium $[0.4, 0.8]$: $\frac{0.4 + 0.2}{2} \times 0.4 = 0.12$  
- Rectangle $[0.8, 1.4]$: $0.2 \times 0.6 = 0.12$  
- Total area $= 0.16 + 0.12 + 0.12 = 0.40\text{ m}^2/\text{s}^2$.  
Using $\frac{v^2 - u^2}{2} = \text{Area}$: $v^2 = (0.8)^2 + 2(0.40) = 0.64 + 0.80 = 1.44 \implies v = \mathbf{1.2\text{ m/s}}$.

**Question 15**  
**Topic:** Graphs of 1D Motion ($v\text{–}t$ Graph Distance)  
**Difficulty:** Medium  
**Concept tested:** Summing unsigned areas $|A_+| + |A_-|$ for total distance after direction reversal  
**Original source PDF:** `Physics/Motion in a Straight Line/Top Relevant PYQ's of JEE Mains  Motion in a Straight Line.pdf`  
**Original PDF page:** `Page 27` (Q4; Answer Key `Page 31`, Solution `Page 33`)  
**Why this question matters:** Classic JEE trap where subtracting $A_2$ gives displacement ($9\text{ m}$) instead of distance ($37/3\text{ m}$).  
**Question:** The $v\text{–}t$ graph of a body moving in a straight line joins $(0,0) \to A(2,4) \to B(3,4) \to S\!\left(\frac{13}{3}, 0\right) \to C(5,-2) \to D(6,0)$ (with $t$ in $\text{s}$, $v$ in $\text{m/s}$; point $S$ is given as $4.333\text{ s}$). Find the total **distance** covered in $6\text{ s}$.  
**Answer:** $\dfrac{37}{3}\text{ m}$ (Option 4)  
**Explanation and solution:**  
- Positive trapezium $[0, 13/3]$: top base $= 3 - 2 = 1\text{ s}$, bottom base $= \frac{13}{3}\text{ s}$, height $= 4\text{ m/s} \implies A_1 = \frac{1}{2}\left(1 + \frac{13}{3}\right)(4) = \frac{32}{3}\text{ m}$.  
- Negative triangle $[13/3, 6]$: base $= 6 - \frac{13}{3} = \frac{5}{3}\text{ s}$, depth $= 2\text{ m/s} \implies |A_2| = \frac{1}{2}\left(\frac{5}{3}\right)(2) = \frac{5}{3}\text{ m}$.  
- **Total distance** $= A_1 + |A_2| = \frac{32}{3} + \frac{5}{3} = \mathbf{\frac{37}{3}\text{ m}}$. *(Trap: displacement would be $\frac{32}{3} - \frac{5}{3} = 9\text{ m}$.)*

**Question 16**  
**Topic:** Graphs of 1D Motion (Parabolic $a\text{–}x$ Graph + Tangent Slope)  
**Difficulty:** Difficult  
**Concept tested:** Reconstructing $a(x) = kx^2$ from tangent angle, then integrating for $v(x)$  
**Original source PDF:** `Physics/Motion in a Straight Line/Motion in a Straight Line 15 _ Class Notes.pdf`  
**Original PDF page:** `Page 23` (Q10, Multiple Correct, `★★★ Reattempt`; continued on `Page 24`)  
**Why this question matters:** Combines coordinate geometry (vertex-at-origin parabola), calculus slope ($da/dx = \tan 45^\circ$), and the $a\text{–}x$ area theorem in a single JEE Advanced-style problem.  
**Question:** A particle starts from the origin along the $+x$-axis with initial velocity $3\text{ m/s}$. Its acceleration varies with position as a parabola passing through the origin ($a = kx^2$). At $x = 1\text{ m}$, the tangent to the $a\text{–}x$ curve makes an angle of $45^\circ$ with the $+x$-axis. Which of the following hold at $x = 3\text{ m}$?  
(1) Velocity is $3\sqrt{2}\text{ m/s}$.  
(2) Velocity is $3\sqrt{3}\text{ m/s}$.  
(3) Acceleration is $4.5\text{ m/s}^2$.  
(4) Acceleration is $9\text{ m/s}^2$.  
**Answer:** Options (1) and (3)  
**Explanation and solution:** Since $a = kx^2$, the slope is $\frac{da}{dx} = 2kx$. At $x = 1\text{ m}$, $\tan 45^\circ = 1 = 2k(1) \implies k = \frac{1}{2}$, so $a(x) = \frac{x^2}{2}$.  
- At $x = 3\text{ m}$: $a(3) = \frac{3^2}{2} = \mathbf{4.5\text{ m/s}^2}$ (Option 3 true).  
- Area under $a\text{–}x$ from $0$ to $3\text{ m}$: $\int_0^3 \frac{x^2}{2}\,dx = \left[\frac{x^3}{6}\right]_0^3 = \frac{27}{6} = 4.5$. Thus $\frac{v^2 - 3^2}{2} = 4.5 \implies v^2 = 9 + 9 = 18 \implies v = \mathbf{3\sqrt{2}\text{ m/s}}$ (Option 1 true).

---

## SECTION 3 — Conceptual & Tricky Questions (19 Questions, 4–5 per Topic)

### Topic 1: Uniform Motion, Distance/Displacement & Speed/Velocity

**C1 — The `FFFTT` True/False Core Drill**  
- **Source PDF:** `Physics/Motion in a Straight Line/Motion in a Straight Line 05 Class Notes.pdf` | **Page:** `Page 5`  
- **Concept tested:** Fundamental properties of distance, displacement, average speed, and speedometer.  
- **Statements:** Mark True (T) or False (F):  
  1. Distance traveled by a moving object can decrease with time if it reverses direction.  
  2. Magnitude of displacement can be greater than total distance traveled.  
  3. Average speed of a moving object can be zero even if it covers nonzero distance in a given time interval.  
  4. For a particle moving in a straight line without changing direction, $|\text{displacement}| = \text{distance}$.  
  5. Instantaneous speed is measured by the speedometer of a moving vehicle.  
- **Why students get it wrong:** They confuse **distance** with **displacement** (which *can* decrease and yield zero average velocity) or forget that speedometers read instantaneous speed, not velocity/average speed.  
- **Correct Answer:** **`F, F, F, T, T`** (`FFFTT`)  
- **Reasoning:** (1) **F** — distance accumulates positively even on reversal; (2) **F** — the straight segment is always the shortest path, so $|\vec{s}| \le s$; (3) **F** — $\langle v \rangle = \text{dist}/\Delta t > 0$ whenever $\text{dist} > 0$; (4) **T** — no direction reversal on a line means zero path folding; (5) **T** — speedometer gives instantaneous magnitude of velocity (no direction).

**C2 — Allowed vs Forbidden Distance–Time vs Displacement–Time Graphs**  
- **Source PDF:** `Physics/Motion in a Straight Line/Motion in a Straight Line 01 Class Notes.pdf` | **Page:** `Page 10` (Q1) & `Page 13` (Q2)  
- **Concept tested:** Physical constraints on $s\text{–}t$ vs $\vec{s}\text{–}t$ curves.  
- **Question:** Among (a) rising line, (b) rising upward curve, (c) inverted arch rising then falling, (d) falling line crossing below $t$-axis, and (e) C-shaped curve doubling back in time — which are possible for **distance–time** vs **displacement–time**?  
- **Why students get it wrong:** Treating distance and displacement identically, forgetting distance cannot bend downward or cross into negative quadrants, or missing the vertical-line failure on (e).  
- **Correct Answer:** Distance–time: **(a) and (b) only** (`p10`). Displacement–time: **arch, falling curve, falling line allowed; C-shaped curve rejected** (`p13`: `a, b, d` of its 4 options).  
- **Reasoning:** A C-shaped curve assigns two positions/distances to the same instant $t$ (impossible for a single particle). Distance–time additionally forbids negative values (d) and negative slopes (c), whereas displacement–time allows both.

**C3 — Uniform Speed on a Circle vs Uniform Velocity**  
- **Source PDF:** `Physics/Motion in a Straight Line/Motion in a Straight Line 05 Class Notes.pdf` | **Page:** `Pages 18–22` (Q8 & Uniform Motion rules)  
- **Concept tested:** Difference between constant **speed** and constant **velocity**; $\Delta\vec{v} \ne \vec{0}$ even when $|\vec{v}|$ is unchanged.  
- **Question:** A car moves around a circular track at a constant $10\text{ m/s}$. Is it in uniform motion? Is its acceleration zero? What is $\Delta\vec{v}$ after half a revolution and after a quarter revolution?  
- **Why students get it wrong:** Saying "constant speed $\implies \Delta v = 0 \implies a = 0$" by doing scalar subtraction $10 - 10 = 0$ instead of vector subtraction $\vec{v}_f - \vec{v}_i$.  
- **Correct Answer:** **NOT** uniform motion; acceleration is **nonzero**; $|\Delta\vec{v}_{\text{half}}| = 2v = 20\text{ m/s}$ (opposite initial direction); $|\Delta\vec{v}_{\text{quarter}}| = v\sqrt{2} = 10\sqrt{2}\text{ m/s}$ (at $45^\circ$ back toward $-\vec{v}_i$).  
- **Reasoning:** Velocity is a vector. Changing direction changes $\vec{v}$, requiring centripetal acceleration $\vec{a} \perp \vec{v}$. Uniform motion strictly requires constant magnitude **and** constant direction (straight line).

**C4 — Why Equal-Distance Average Speed Is Always Smaller Than Equal-Time Average Speed**  
- **Source PDF:** `Physics/Motion in a Straight Line/Motion in a Straight Line 04 Class Notes.pdf` | **Page:** `Page 18` (Q7/Q8)  
- **Concept tested:** Physical intuition behind $\text{HM} < \text{AM}$.  
- **Question:** Without calculating exact numbers, if a car drives outbound at $v_1$ and returns along the same road at $v_2$ ($v_1 < v_2$), is its round-trip average speed greater than, equal to, or less than $\frac{v_1 + v_2}{2}$?  
- **Why students get it wrong:** Reflexively guessing the midpoint $\frac{v_1+v_2}{2}$ for any "two speeds" wording.  
- **Correct Answer:** **Strictly less than** $\dfrac{v_1 + v_2}{2}$ (specifically $\frac{2v_1 v_2}{v_1+v_2}$).  
- **Reasoning:** Over equal distances, the car spends **more time** traveling at the slower speed $v_1$ than at the faster speed $v_2$, pulling the time-weighted average velocity down toward $v_1$. (Algebraically: $\frac{v_1+v_2}{2} - \frac{2v_1 v_2}{v_1+v_2} = \frac{(v_1-v_2)^2}{2(v_1+v_2)} > 0$.)

**C5 — Zero Average Velocity with Non-Zero Average Speed**  
- **Source PDF:** `Physics/Motion in a Straight Line/Motion in a Straight Line 09 Class Notes.pdf` | **Page:** `Page 15` (Q1: $m=5\text{ kg}, F=-40\text{ N}, u=20\text{ m/s}$, $0\to 5\text{ s}$)  
- **Concept tested:** Can average velocity vanish over an interval while average speed is large?  
- **Question:** A particle starts from the origin with $u = +20\text{ m/s}$ and experiences constant deceleration $a = -8\text{ m/s}^2$. Compare its average velocity and average speed from $t = 0$ to $t = 5\text{ s}$.  
- **Why students get it wrong:** Assuming $\langle\vec{v}\rangle = 0$ implies the particle stayed at rest or moved slowly, or forgetting to fold the path at $t_{\text{turn}} = 2.5\text{ s}$.  
- **Correct Answer:** **Average velocity $= 0\text{ m/s}$**, while **average speed $= 10\text{ m/s}$**.  
- **Reasoning:** It goes $+25\text{ m}$ forward in $[0, 2.5\text{ s}]$, instantaneously stops at $t=2.5\text{ s}$, and returns $-25\text{ m}$ back to the origin at $t=5\text{ s}$. Net displacement $= 0$, total distance $= 50\text{ m}$, so $\langle v\rangle = 50/5 = 10\text{ m/s}$ while $\langle\vec{v}\rangle = 0/5 = 0$.

---

### Topic 2: Uniformly Accelerated Motion & Motion Under Gravity

**C6 — Negative Acceleration $\ne$ Slowing Down**  
- **Source PDF:** `Physics/Motion in a Straight Line/Motion in a Straight Line 06 Class Notes.pdf` | **Page:** `Page 12` (Q4, MCQ)  
- **Concept tested:** Vector sign relation between $\vec{v}$ and $\vec{a}$ for speeding up vs slowing down.  
- **Question:** For 1D motion, which statement(s) is/are always true? (1) $|\vec{v}|$ must decrease when $\vec{a} < 0$. (2) Speed must increase when $\vec{a} > 0$. (3) Speed increases when both $\vec{v}$ and $\vec{a}$ are $< 0$. (4) Speed decreases when $\vec{v} < 0$ and $\vec{a} > 0$.  
- **Why students get it wrong:** Equating the algebraic minus sign of $a$ with the English word "deceleration" without checking the sign of $v$.  
- **Correct Answer:** **Options (3) and (4) only.**  
- **Reasoning:** Speed changes according to $\frac{d|\vec{v}|}{dt} \propto \vec{v}\cdot\vec{a}$. Statements (1) and (2) omit the sign of $\vec{v}$: a falling ball with upward positive has $a = -g < 0$ and $v < 0$, yet it **speeds up**! Only opposite signs ($\vec{v}$ and $\vec{a}$ opposing) cause slowing down.

**C7 — The Traffic-Light Stopping-Time Trap**  
- **Source PDF:** `Physics/Motion in a Straight Line/Motion in a Straight Line 08 Class Notes.pdf` | **Page:** `Page 5` (Q2, `★★★`)  
- **Concept tested:** Physical boundary of braking — friction stops motion and never reverses it.  
- **Question:** Brakes are applied to a car $600\text{ m}$ from a traffic light moving at $15\text{ m/s}$ with retardation $0.3\text{ m/s}^2$. Where is the car relative to the traffic light **$75\text{ s}$** later?  
- **Why students get it wrong:** Blindly plugging $t = 75\text{ s}$ into $s = 15(75) - \frac{1}{2}(0.3)(75)^2 = 1125 - 843.75 = 281.25\text{ m}$, giving $600 - 281.25 = 318.75\text{ m}$ (nonsense — implies the car backed up!).  
- **Correct Answer:** **$225\text{ m}$** from the traffic light (Option 3).  
- **Reasoning:** First check stopping time: $t_{\text{stop}} = \frac{u}{|a|} = \frac{15}{0.3} = 50\text{ s} < 75\text{ s}$. The car stops after covering $S_{\text{stop}} = \frac{15^2}{2(0.3)} = 375\text{ m}$ and remains stationary for the remaining $25\text{ s}$ at distance $600 - 375 = 225\text{ m}$ from the light.

**C8 — Turning-Point Trap: Distance vs Displacement**  
- **Source PDF:** `Physics/Motion in a Straight Line/Motion in a Straight Line 08 Class Notes.pdf` | **Page:** `Page 19` (Q15)  
- **Concept tested:** Detecting velocity reversal before using $s = ut + \frac{1}{2}at^2$ for distance.  
- **Question:** A particle starts with $u = +10\text{ m/s}$ and constant $a = -2\text{ m/s}^2$. Is the distance traveled in $6\text{ s}$ equal to the displacement in $6\text{ s}$? Find both.  
- **Why students get it wrong:** Assuming $s = ut + \frac{1}{2}at^2$ gives distance directly, yielding $24\text{ m}$ for both.  
- **Correct Answer:** **No** — Displacement $= \mathbf{24\text{ m}}$, Distance $= \mathbf{26\text{ m}}$.  
- **Reasoning:** $v = 0$ at $t_{\text{turn}} = 10/2 = 5\text{ s} < 6\text{ s}$. It moves $+25\text{ m}$ from $t=0$ to $5\text{ s}$, reverses, and moves $-1\text{ m}$ in $[5, 6\text{ s}]$. Displacement adds algebraically ($25 - 1 = 24\text{ m}$); distance adds magnitudes ($25 + 1 = 26\text{ m}$).

**C9 — Sign Convention for a Descending Lift Stopping**  
- **Source PDF:** `Physics/Motion in a Straight Line/Motion in a Straight Line 06 Class Notes.pdf` | **Page:** `Page 21` (Q7)  
- **Concept tested:** Separating the signs of position ($x$), velocity ($v$), and acceleration ($a$) using a fixed origin.  
- **Question:** A lift descends from the 8th floor and is just about to stop at the 4th floor. Taking the **ground floor as origin** and **upward as positive**, determine the signs of $x$, $v$, and $a$.  
- **Why students get it wrong:** Confusing "moving down" with $x < 0$ (forgetting 4th floor is still *above* ground!) or confusing "stopping" with $a < 0$ (forgetting slowing down while moving downward requires *upward* acceleration!).  
- **Correct Answer:** **$x > 0,\; v < 0,\; a > 0$** (Option 3).  
- **Reasoning:** Above ground $\implies x > 0$; moving downward $\implies v < 0$; slowing down $\implies \vec{a}$ must oppose $\vec{v}$, so $\vec{a}$ points upward $\implies a > 0$.

**C10 — Highest Point of Throw & Moving-Frame Release Inertia**  
- **Source PDF:** `Physics/Motion in a Straight Line/Motion in a Straight Line 09 Class Notes.pdf`, `Page 28` (Q10) & `Motion in a Straight Line 11 Class Notes.pdf`, `Pages 14 & 20`  
- **Concept tested:** (a) Acceleration when $v = 0$ at max height; (b) immediate direction of motion after release from a rising balloon or engine shut-off.  
- **Question:** (a) At the topmost point of a vertical throw, are velocity and acceleration both zero? (b) If a stone is "dropped" from a balloon rising at $10\text{ m/s}$, does it move down immediately or continue upward first? What is its acceleration just after release?  
- **Why students get it wrong:** (a) Thinking "stopped at the top means no acceleration" (if $a$ were $0$, it would float there forever!). (b) Treating "dropped" as $u = 0$ in the ground frame, or keeping the balloon's upward acceleration on the stone.  
- **Correct Answer:** (a) $v = 0$, **$a = g$ downward ($\ne 0$)** (Opt 4 on `L09 p28`). (b) It moves **upward first** (initial velocity $= +10\text{ m/s}$ matching the balloon) and has acceleration **$-g$ downward** immediately upon release.  
- **Reasoning:** Acceleration is caused by net force, not instantaneous velocity — gravity never switches off at the peak. Once released from a moving frame, the body retains the frame's velocity (*"Body us direction mai move karega jisme velocity hoga"*, `L11 p20`) while immediately switching to free-fall acceleration $\vec{a} = -g\,\hat{j}$.

---

### Topic 3: Variable Acceleration & Calculus

**C11 — Why $a \ne \frac{dv}{dx}$ and the $0 \times \infty$ Trap at $x = 0$**  
- **Source PDF:** `Physics/Motion in a Straight Line/Motion in a Straight Line 12 Class Notes.pdf` | **Pages:** `21 & 23` (Q6, MCQ)  
- **Concept tested:** Chain rule $a = v\frac{dv}{dx}$ and resolving indeterminate forms at $x = 0$.  
- **Question:** A particle starts from $x = 0$ at $t = 0$ with velocity $v = 10\sqrt{x}$ (SI units). A student plugs $x = 0$ into $v = 0$ and claims "since initial velocity is zero, $a = v\frac{dv}{dx} = 0$." Is that right? Find $u$ and $a$ at $x = 0$.  
- **Why students get it wrong:** Multiplying $0$ by an un-evaluated $\frac{dv}{dx} = \frac{5}{\sqrt{0}} = \infty$ and blindly declaring $0 \times \infty = 0$!  
- **Correct Answer:** **Wrong!** Initial velocity $u = \mathbf{0}$, and acceleration $a = \mathbf{50\text{ m/s}^2}$ (Options 1 and 4).  
- **Reasoning:** $0 \times \infty$ is indeterminate. Algebraically cancel $\sqrt{x}$ first: $a = (10\sqrt{x})\left(\frac{5}{\sqrt{x}}\right) = 50\text{ m/s}^2$ (equivalently `RY Exclusive`: $v^2 = 100x \Rightarrow a = 50\text{ m/s}^2$). Thus $a = 50\text{ m/s}^2$ right from $t = 0$.

**C12 — Why UAM Equations Fail for $a = \alpha t$**  
- **Source PDF:** `Physics/Motion in a Straight Line/Motion in a Straight Line 13 Class Notes.pdf` | **Page:** `Page 6` (HW-02 from `L12 p37`)  
- **Concept tested:** Recognizing variable acceleration and refusing $v = u + at$ substitution!  
- **Question:** A particle has initial velocity $u$ at $t = 0$ and acceleration $a_{\text{inst}} = \alpha t$ (written `$at$` with constant `$a$` on the slide). A student writes $v = u + (\alpha t)t = u + \alpha t^2$. Why is this wrong, and what is the correct expression?  
- **Why students get it wrong:** Blindly plugging the instantaneous formula for $a$ into the constant-acceleration equation $v = u + at$.  
- **Correct Answer:** **$v = u + \dfrac{\alpha t^2}{2}$** (Option 2; note on slide `L13 p6`, constant symbol is written as `$a$`, giving $v = u + \frac{at^2}{2}$).  
- **Reasoning:** Substituting $a(t)$ into $u + a(t)\,t$ erroneously assumes the final acceleration acted during the **entire** interval $[0, t]$ (double the true average!). Integration yields $v - u = \int_0^t \alpha t'\,dt' = \frac{1}{2}\alpha t^2$.

**C13 — Confusing Zero Velocity ($v=0$) with Zero Acceleration ($a=0$)**  
- **Source PDF:** `Physics/Motion in a Straight Line/Top Relevant PYQ's of JEE Mains  Motion in a Straight Line.pdf` | **Page:** `Page 7` (Q12; Answer Key `Page 9`, Solution `Page 15`)  
- **Concept tested:** Differentiating properly to separate turning points ($v = 0$) from inflection points ($a = 0$).  
- **Question:** A particle moves along the $x$-axis as $x(t) = t^3 - 6t^2 + 20t + 15\text{ m}$. When its acceleration becomes zero, what is its velocity — and does it momentarily stop there?  
- **Why students get it wrong:** Either setting $v = 0$ instead of $a = 0$, or assuming $a = 0$ implies $v = 0$ (stopping!).  
- **Correct Answer:** At $a = 0$ ($t = 2\text{ s}$), **$v = 8\text{ m/s} \ne 0$** (Option 3); it does **NOT** stop (in fact $v(t) = 3(t-2)^2 + 8 \ge 8\text{ m/s}$ always, so it never reverses!).  
- **Reasoning:** $v = 3t^2 - 12t + 20$ and $a = 6t - 12$. Setting $a = 0$ gives $t = 2\text{ s}$, which minimizes speed to $8\text{ m/s}$ rather than bringing the particle to rest.

**C14 — Finite Stopping Distance in Infinite Time ($a = -3v$)**  
- **Source PDF:** `Physics/Motion in a Straight Line/Motion in a Straight Line 13 Class Notes.pdf` | **Page:** `Page 12` (Q7)  
- **Concept tested:** Asymptotic velocity decay vs finite total path length.  
- **Question:** A particle moves with $a = -3v$ (SI units); at $t = 0$, $v = 2\text{ m/s}$ and $x = 4\text{ m}$. Does it come to rest in finite time? Is its total distance traveled before stopping finite or infinite?  
- **Why students get it wrong:** Concluding "if it never stops in finite time, it must travel infinite distance!" (confusing $\int_0^\infty e^{-3t}\,dt$ with a divergent integral).  
- **Correct Answer:** **Never stops in finite time** ($v = 2e^{-3t} > 0$ for all finite $t$), **YET total distance is strictly finite: $s = \dfrac{2}{3}\text{ m}$!**  
- **Reasoning:** From $\frac{dv}{dt} = -3v$, we get $v(t) = 2e^{-3t}$ (reaches $0$ only as $t \to \infty$). However, from $v\frac{dv}{dx} = -3v \implies \frac{dv}{dx} = -3$, we get $v = -3x + 14$. Setting $v = 0$ gives $x = \frac{14}{3}\text{ m}$, so total distance $= \frac{14}{3} - 4 = \frac{2}{3}\text{ m}$ (also equals $\int_0^\infty 2e^{-3t}\,dt = \frac{2}{3}\text{ m}$!).

---

### Topic 4: Graphs of 1D Motion

**C15 — The $a\text{–}v$ Graph Quadrant Trap (Statement-1 / Statement-2)**  
- **Source PDF:** `Physics/Motion in a Straight Line/Motion in a Straight Line 06 Class Notes.pdf` | **Page:** `Page 14`  
- **Concept tested:** Reading signs of both axes simultaneously in a phase-space $a\text{–}v$ plot.  
- **Question:** In an $a\text{–}v$ graph ($a$ vertical, $v$ horizontal), point $P$ lies in the **2nd quadrant** ($v < 0$, $a > 0$).  
  - Statement-1: At point $P$, the object is speeding down.  
  - Statement-2: If acceleration is positive, the object must speed up.  
- **Why students get it wrong:** Seeing the curve rising upward through $P$ ($da/dv > 0$) and $a > 0$, students falsely claim it is speeding up!  
- **Correct Answer:** **Statement-1 is True, Statement-2 is False** (Option 3).  
- **Reasoning:** In the 2nd quadrant, $v < 0$ while $a > 0$ (opposite signs $\implies \vec{v}\cdot\vec{a} < 0$), so speed is **decreasing**. The slope of an $a\text{–}v$ curve does not dictate speeding up — only the quadrant signs of $v$ and $a$ do.

**C16 — Positive *Decreasing* Acceleration on an $a\text{–}t$ Graph**  
- **Source PDF:** `Physics/Motion in a Straight Line/Motion in a Straight Line 15 _ Class Notes.pdf` | **Page:** `Page 18` (Q6; also see Q5 on `Page 17`)  
- **Concept tested:** Distinguishing *decreasing acceleration* from *decreasing speed*!  
- **Question:** Three $a\text{–}t$ graphs over $[t_1, t_2]$ all lie **entirely above the $t$-axis** ($a > 0$): (I) $a$ increases linearly, (II) $a$ stays constant, (III) $a$ decreases linearly (still $> 0$). If the object already has **positive velocity** at $t_1$, which graph(s) show speed **increasing throughout** $[t_1, t_2]$?  
- **Why students get it wrong:** Picking "I and II only" because graph III slopes downward — confusing "getting less positive in acceleration" with "slowing down."  
- **Correct Answer:** **Graphs I, II, and III** (Option 4).  
- **Reasoning:** Since $a > 0$ everywhere on $[t_1, t_2]$ and $v(t_1) > 0$, velocity receives positive increments $\Delta v = \int a\,dt > 0$ at every moment in all three graphs! In III, velocity increases at a **slower and slower rate**, but it **strictly keeps increasing**.

**C17 — Zero-Crossing vs Extremum Trap on a Curved $v\text{–}t$ Graph**  
- **Source PDF:** `Physics/Motion in a Straight Line/Motion in a Straight Line 14 Class Notes.pdf` | **Page:** `Page 23` (Q13)  
- **Concept tested:** Identifying turning points ($v=0$) vs zero-acceleration points ($dv/dt = 0$) on a sinusoidal $v\text{–}t$ graph.  
- **Question:** A $v\text{–}t$ curve starts at $(0,0)$, rises to a positive peak, falls past point **1** (still $v > 0$, downward slope), crosses the $t$-axis at point **2** ($v = 0$, steep negative slope), reaches its negative trough at point **3** ($v = -10\text{ m/s}$, horizontal tangent), and returns to $0$. Which statement is correct?  
  (1) $v$ and $a$ have same sign at 1.  
  (2) Direction reverses at 3.  
  (3) $v = 0$ but $a \ne 0$ at 2.  
  (4) Speed decreases continuously from 1 to 3.  
- **Why students get it wrong:** Treating trough 3 as a reversal point (confusing $v\text{–}t$ with $x\text{–}t$!), or thinking speed decreases from 1 to 3 because $v$ keeps going more negative.  
- **Correct Answer:** **Option (3)** ($v = 0$ and $a \ne 0$ at point 2).  
- **Reasoning:** At 1, $v > 0$ and $a < 0$ (opposite signs). Direction reverses **only when $v$ changes sign** — at point **2**, where the slope is clearly obtuse ($a < 0 \ne 0$). From 2 to 3, $v$ goes from $0$ to $-10\text{ m/s}$, so **speed rises from $0$ to $10\text{ m/s}$**!

**C18 — The $a\text{–}x$ Graph Slope Unit Trap ($da/dx$ vs $da/dt$)**  
- **Source PDF:** `Physics/Motion in a Straight Line/Motion in a Straight Line 15 _ Class Notes.pdf` | **Page:** `Page 22` (Q9, MCQ)  
- **Concept tested:** Units and physical meaning of slope on an $a\text{–}x$ graph.  
- **Question:** A body starts from rest at $x = 0$ with a triangular $a\text{–}x$ graph peaking at $(0.5\text{ m}, 1\text{ m/s}^2)$ and returning to $(1\text{ m}, 0)$. Which statement(s) is/are true? (1) Max speed $= 1\text{ m/s}$. (2) Max speed $= 6\text{ m/s}$. (3) Max acceleration $= 1\text{ m/s}^2$. (4) The **rate of change of acceleration** at $x = 0.2\text{ m}$ is $2\text{ m/s}^3$.  
- **Why students get it wrong:** Computing the slope $\frac{1}{0.5} = 2$ and ticking Option 4 blindly, forgetting that the horizontal axis is **$x$ (not $t$)**!  
- **Correct Answer:** **Options (1) and (3) only** (Option 4 is **FALSE**).  
- **Reasoning:** Area $= \frac{1}{2}(1)(1) = 0.5 \implies v_{\max}^2 = 2(0.5) = 1 \implies v_{\max} = 1\text{ m/s}$ (Opt 1 true). Peak $a = 1\text{ m/s}^2$ (Opt 3 true). Slope $= \frac{da}{dx} = 2\text{ s}^{-2}$, whereas *"rate of change of acceleration"* means **jerk** $\frac{da}{dt} = v\frac{da}{dx}$ (in $\text{m/s}^3$)! At $x = 0.2\text{ m}$, $a = 0.4$, $v = \sqrt{2(\frac{1}{2}\cdot 0.2\cdot 0.4)} = \sqrt{0.08} \approx 0.283\text{ m/s}$, so $da/dt \approx 0.566\text{ m/s}^3 \ne 2\text{ m/s}^3$!

**C19 — Obtuse Tangent on a $v\text{–}s$ Graph & Speeding-Down Trap**  
- **Source PDF:** `Physics/Motion in a Straight Line/PRO 02  Motion in a Straight Line.pdf` | **Page:** `Page 5` (Q13; Answer Key `Page 10`, Solution `Page 15`)  
- **Concept tested:** Using $a = v\frac{dv}{ds}$ with an **obtuse** tangent angle and comparing $|a|$ vs $|v|$.  
- **Question:** On a decreasing curved $v\text{–}s$ graph (both $v, s > 0$), point $P$ is at $(3\text{ m}, 4\text{ m/s})$. The tangent at $P$ slopes downward and makes an angle of $60^\circ$ with the $+s$-axis (inside the triangle — i.e., $120^\circ$ counter-clockwise from $+s$). Which is true at $P$?  
  (1) Particle is speeding up.  
  (2) $|v| = |a|$.  
  (3) $|v| > |a|$.  
  (4) $|a| > |v|$.  
- **Why students get it wrong:** Plugging $\tan 60^\circ = +\sqrt{3}$ (ignoring the downward slope!), or taking $|a| = |\text{slope}| = \sqrt{3} \approx 1.73 < 4$ and wrongly picking Option (3)!  
- **Correct Answer:** **Option (4)** ($|a| = 4\sqrt{3} \approx 6.93\text{ m/s}^2 > 4\text{ m/s} = |v|$).  
- **Reasoning:** Slope $\frac{dv}{ds} = \tan 120^\circ = -\sqrt{3}\text{ s}^{-1}$. Multiply by $v = 4\text{ m/s}$: $a = v\frac{dv}{ds} = -4\sqrt{3}\text{ m/s}^2$. Since $v > 0$ and $a < 0$, the particle is **slowing down** (Opt 1 false), and numerically $|a| = 4\sqrt{3} > 4 = |v|$.

---

## SECTION 4 — Final Answer Key, Formula Recap & Revisit Guide

### Master Answer Key

| Section 2 (Q1–Q16) | Answer | Key Source | Section 3 (C1–C19) | Answer |
|---|---|---|---|---|
| **Q1** | $\frac{3v_1 v_2 v_3}{v_1 v_2 + v_2 v_3 + v_3 v_1}$ (Opt 3) | `PYQ p2 Q3` | **C1** | `F, F, F, T, T` (`FFFTT`) |
| **Q2** | $x = 50$ | `PYQ p2 Q6` / `L05 p9` | **C2** | $s\text{–}t$: (a),(b); $\vec{s}\text{–}t$: a,b,d |
| **Q3** | (1), (2), (3), (4) | `PRO 02 p5 Q15` | **C3** | Not uniform; $a\ne 0$; $20$ & $10\sqrt{2}\text{ m/s}$ |
| **Q4** | $\frac{8}{\pi(2n-1)}\text{ m/s}$ (Opt 1) | `PRO 02 p3 Q8` | **C4** | Strictly less than $\frac{v_1+v_2}{2}$ |
| **Q5** | $3\text{ s}$ | `PYQ p8 Q15` (`RY Excl.`) | **C5** | Avg vel $= 0$; avg speed $= 10\text{ m/s}$ |
| **Q6** | $11$ planks (Opt 1) | `L08 p6 Q3` | **C6** | Options (3) and (4) only |
| **Q7** | $5$ | `PRO 02 p7 Q27` | **C7** | $225\text{ m}$ (Opt 3) |
| **Q8** | $\sqrt{2}:\sqrt{3}$ (Opt 2) | `PYQ p7 Q9` / `L10 p21` | **C8** | No; disp $= 24\text{ m}$, dist $= 26\text{ m}$ |
| **Q9** | $12\text{ m/s}^2$ | `PYQ p20 Q14` / `L12 p25` | **C9** | $x > 0,\; v < 0,\; a > 0$ (Opt 3) |
| **Q10** | $2\alpha v^3$ (Opt 1) | `L13 p13 Q8` (`★★★`) | **C10** | (a) $v=0, a=g\downarrow$; (b) moves up, $a=-g$ |
| **Q11** | $x=\frac{2a}{b},\; v_{\max}=\frac{a}{\sqrt{b}}$ (Opt 1) | `PRO 02 p4 Q11` | **C11** | $u=0,\; a=50\text{ m/s}^2$ (Opt 1, 4) |
| **Q12** | $\frac{1}{2k}\ln\!\left(1+\frac{ku^2}{g}\right)$ (Opt B/2) | `PYQ p18 Q3` | **C12** | $v = u + \frac{\alpha t^2}{2}$ (Opt 2) |
| **Q13** | (B), (C), (E) only (Opt 3/4) | `PYQ p30 Q10` / `L15 p11` | **C13** | $v = 8\text{ m/s} \ne 0$ (Opt 3); never stops |
| **Q14** | $1.2\text{ m/s}$ (Opt 2) | `PRO 02 p2 Q1` | **C14** | Infinite time, finite dist $= \frac{2}{3}\text{ m}$ |
| **Q15** | $\frac{37}{3}\text{ m}$ (Opt 4) | `PYQ p27 Q4` | **C15** | S1 True, S2 False (Opt 3) |
| **Q16** | Options (1) and (3) | `L15 p23 Q10` (`★★★`) | **C16** | Graphs I, II, and III (Opt 4) |
| — | — | — | **C17** | Option (3) ($v=0, a\ne 0$ at pt 2) |
| — | — | — | **C18** | Options (1) and (3) only |
| — | — | — | **C19** | Option (4) ($\|a\| = 4\sqrt{3} > 4 = \|v\|$) |

### Top 8 Conceptual Traps to Check Before Submitting Any JEE Answer
1. **Braking past $t_{\text{stop}}$:** Always check $t \le u/|a|$ (`C7`).
2. **Distance past $t_{\text{turn}}$:** Always solve $v = 0$ first and split the path (`C8`, `Q15`).
3. **Sign of $a$ vs slowing down:** Speed changes only by $\text{sign}(\vec{v}\cdot\vec{a})$ (`C6`, `C9`, `C15`, `C16`).
4. **Speed vs velocity:** $|\langle\vec{v}\rangle| \le \langle v\rangle$; uniform speed on a circle has $a \ne 0$ (`C1`, `C3`, `C5`).
5. **Planks to stop:** Round UP (`ceil`), never round down (`Q6`: $10.25 \to 11$).
6. **Air drag asymmetry:** Ascent $a_a = g + a_{\text{air}}$, descent $a_d = g - a_{\text{air}} \implies t_a < t_d$ (`Q8`).
7. **Calculus trap:** $a = v\,dv/dx$ (NOT $dv/dx$); watch $0\times\infty$ (`C11`) and never plug $a(t)$ into UAM equations (`C12`).
8. **Graph axis check:** $A_{a\text{–}x} = \Delta(v^2)/2$ (`Q14`, `Q16`); slope of $a\text{–}x$ is $da/dx$ ($\text{s}^{-2}$), NOT jerk (`C18`); slope of $v\text{–}x$ must be multiplied by $v$ (`C19`).

### `RY Exclusive` & `Billu method` Flash Recap
- **`RY Exclusive` #1 (`L11 p9`):** Same speed $u$ up ($T_1$), down ($T_2$), drop ($T_3$) from height $H \implies \mathbf{T_1 T_2 = \dfrac{2H}{g} = T_3^2}$.
- **`RY Exclusive` #2 (`L12 p24`):** $v = K_1\sqrt{K_2 + K_3 x} \implies \mathbf{a = \dfrac{K_1^2 K_3}{2}}$ (constant!), $u = K_1\sqrt{K_2}$.
- **`Billu method` (`L10 p22`):** Upward tower throw $\implies T_{OA} = \frac{u}{g}$, $H_{\text{total}} = H + \frac{u^2}{2g}$, $T_{AB} = \sqrt{\frac{2H_{\text{total}}}{g}}$, $T = T_{OA} + T_{AB}$.

### Questions to Revisit Before Exam (Starred / High-Yield)
- **Must reattempt from scratch:** **Q8** (air drag asymmetry, `PYQ p7 Q9` / unsolved `L10 p21`), **Q10** (`★★★ REATTEMPT` $t = \alpha x^2 + \beta x$, `L13 p13`), **Q12** (quadratic drag integral, `PYQ p18 Q3`), **Q16** (`★★★ Reattempt` parabolic $a\text{–}x$, `L15 p23`), **C14** (asymptotic drag finite distance, `L13 p12`), **C18** ($a\text{–}x$ slope unit trap, `L15 p22`), **C19** ($v\text{–}s$ obtuse tangent, `PRO 02 p5`).
- **Additional cross-chapter graph check:** `Scalars and Vectors 01 _ Class Notes.pdf` `p24–p29` (especially `p25` elastic bounce $v\text{–}t$, `p27` `[4 Sep 2020]` rebound $v\text{–}h$ parabola, and `p28` `[16 Mar 2021]` $v\text{–}x \to a\text{–}x$ — note printed peak label `18` vs calculated `10`).
