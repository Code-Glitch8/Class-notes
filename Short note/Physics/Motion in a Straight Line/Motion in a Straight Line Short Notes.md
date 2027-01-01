# Motion in a Straight Line — Short Notes

> **Subject:** Physics (Class 11 / JEE — Arjuna JEE 2.0 2027, Rahul Yadav / RY Sir)  
> **Primary Source PDFs:**
> - `Physics/Motion in a Straight Line/Motion in a Straight Line 01 Class Notes.pdf` through `Motion in a Straight Line 15 _ Class Notes.pdf` (15 lectures, 453 pages)
> - `Physics/Motion in a Straight Line/PRO 02  Motion in a Straight Line.pdf` (24 pages)
> - `Physics/Motion in a Straight Line/Top Relevant PYQ's of JEE Mains  Motion in a Straight Line.pdf` (34 pages)
> - **Cross-Chapter Sources:**
>   - `Physics/Scalars and Vectors/Scalars and Vectors 01 _ Class Notes.pdf` (`p3–p14` and HW `p20–p29` — **1D Graph Conversion & PYQ graph drills**, explicitly flagged on `p2` as *"Chapter No 3 -> L-02, L-03"*)
>   - `Motion in a Straight Line 12 Class Notes.pdf` (`p18–p20`) briefly previews 2D motion (`Motion in a Plane`).
>
> **Branded Method / Shortcut Audit (all 453 class-note pages verified):**
> - Literal `"RY Explosive"` / `"Mentos Zindagi"` / `"Aam Zindagi"`: **0 occurrences**
> - **`"RY Exclusive"` / `"R.Y: Exclusive."`**: **2 confirmed occurrences** (`L11 p9`, `L12 p24`)
> - **`"Billu method"`**: **1 confirmed occurrence** (`L10 p22`)
> *(All three are featured in dedicated callout sections below, alongside heart-boxed high-yield shortcuts.)*

---

## 1. Frame of Reference, Vectors Bridge, Distance & Displacement

**Sources:** `Motion in a Straight Line 01 Class Notes.pdf` (`p4–p15`), `02` (`p4–p17`), `03` (`p14–p22`), `04` (`p6–p13`), `05` (`p5`)

### Definitions & Core Ideas
- **Motion & Rest are Relative (`L01 p4–p6`):** Defined strictly relative to an observer's **frame of reference** (default: Earth/ground). Example: *Billu* sitting inside a moving train is at **rest** with respect to a co-passenger, but **moving** with respect to *Chintu* on the platform.
- **Kinematics (`L01 p7`):** Studies motion using distance, displacement, speed, velocity, and acceleration **without** discussing the causes of motion (forces).
- **Vector Bridge (`L01–L03`):** Lectures 01–03 introduce vector basics required for 1D/3D position and velocity — **0th/1st/2nd order tensors** (scalar, vector, tensor e.g. stress), **unit vector** $\hat{A} = \vec{A}/|\vec{A}|$ (dimensionless, $|\hat{A}| = 1$), **component resolution**, **parallel/antiparallel vectors** ($\hat{A} = \pm \hat{F}$), and **position/displacement vectors**:
  $$\vec{r} = x\hat{i} + y\hat{j} + z\hat{k}, \qquad \vec{s} = \Delta\vec{r} = \Delta x\,\hat{i} + \Delta y\,\hat{j} + \Delta z\,\hat{k}$$
  *(For complete vector algebra — addition, subtraction, dot product, polygon law — see the `Scalars and Vectors` chapter notes.)*

### Distance vs Displacement (`L01 p8–p13`)

| Property | Distance ($s$ or $d$) | Displacement ($\vec{s}$ or $\Delta\vec{r}$) |
|---|---|---|
| Type | Scalar | Vector (initial $\to$ final position) |
| SI Unit / Dimension | metre ($\text{m}$) / $[\text{L}]$ | metre ($\text{m}$) / $[\text{L}]$ |
| Path dependence | **Path dependent** | **Path independent** (depends only on endpoints) |
| Possible sign | Always $\ge 0$ (never negative) | Positive, negative, or zero |
| Change with time (moving body) | **Strictly increasing** (can never decrease) | Can increase, decrease, or return to $0$ |
| Relation | $s \ge \|\vec{s}\|$ always; equality $s = \|\vec{s}\|$ **only** for straight-line motion **without reversal** | $\|\vec{s}\| \le s$ |
| Allowed graph quadrants vs $t$ | **1st quadrant only** ($s \ge 0$, slope $\ge 0$) | **1st and 4th quadrants** ($s$ can be $+$, $-$, or $0$) |

### Allowed vs Forbidden Graphs (`L01 p10, p13`)
- **Distance–time ($s\text{–}t$):** Cannot decrease, cannot go negative, and **cannot fail the vertical-line test** (two distances at the same instant $t$ are impossible).
- **Displacement–time ($\vec{s}\text{–}t$):** *Can* decrease and *can* be negative, but still **cannot fail the vertical-line test** (one particle cannot be at two positions simultaneously).

```text
  s (Distance)                    s_vec (Displacement)
  ^     /    ^      /             ^   .-.         ^   \
  |    /     |    _/   VALID      |  /   \   VALID|    \   VALID
  |   /      |___/                +-/-----\-> t   +-----\-> t
  +--------> t                    |        \      |      \
  (1st quad, non-decreasing)      (can rise/fall, crosses t-axis)

  FORBIDDEN for BOTH s-t and s_vec-t:   )   <-- vertical line hits curve >= 2 times!
```

### Common Mistakes / Traps
- **Confusing distance with displacement on reversals:** A particle returning to its start has $\vec{s} = \vec{0}$ but distance $s > 0$ (e.g., rolling wheel of radius $R = 1\text{ m}$ after half revolution has displacement $\sqrt{(\pi R)^2 + (2R)^2} = \sqrt{\pi^2 + 4}\text{ m}$, `L01 p15`).
- **Compass wording (`L03 p18–p19`):** "$50^\circ$ N of W" is identical to "$40^\circ$ W of N" — measure angle **from the second named direction toward the first**.

---

## 2. Speed, Velocity & Uniform Motion

**Sources:** `Motion in a Straight Line 04 Class Notes.pdf` (`p14–p22`), `05` (`p5, p13–p25`), `Top Relevant PYQ's...pdf` (`p2–p5`), `PRO 02...pdf` (`p3, p5`)

### Speed vs Velocity
- **Average speed:** $\langle v \rangle = \dfrac{\text{Total Distance}}{\text{Total Time}}$ (scalar, always $> 0$ for nonzero distance).
- **Instantaneous speed:** $v = \dfrac{ds}{dt}$ — measured by a vehicle's **speedometer** (`L04 p15`, `L05 p5`). Distance from speed: $S = \int_{t_1}^{t_2} v\,dt$.
- **Average velocity:** $\langle \vec{v} \rangle = \dfrac{\Delta\vec{r}}{\Delta t} = \dfrac{\vec{s}_{\text{net}}}{\Delta t}$ (direction is always along net displacement: $\widehat{\langle\vec{v}\rangle} = \hat{s}$).
- **Instantaneous velocity:** $\vec{v} = \dfrac{d\vec{r}}{dt}$ — always **tangent to the path**. Over an infinitesimal interval, $|d\vec{r}| = ds$, so $|\vec{v}| = v$ (magnitude of instantaneous velocity **equals** instantaneous speed!).
- **Fundamental inequality (`L05 p14`):**
  $$|\langle \vec{v} \rangle| \le \langle v \rangle$$
  Equality holds **only** when the particle moves in a straight line without reversing direction.

### High-Yield Average Speed Formulas (Red-Heart Box, `L04 p18`)

1. **Equal time intervals** ($t_1 = t_2 = \cdots = t$): **Arithmetic Mean**
   $$\langle v \rangle = \frac{v_1 + v_2}{2} \qquad \left(\text{general: } \frac{v_1 + v_2 + \dots + v_n}{n}\right)$$
   *Example (`L04 p18`):* $6\text{ m/s}$ for $2\text{ s}$ and $12\text{ m/s}$ for $2\text{ s} \implies \langle v \rangle = 9\text{ m/s}$.

2. **Equal distances** ($d_1 = d_2 = d$): **Harmonic Mean**
   $$\langle v \rangle = \frac{2v_1 v_2}{v_1 + v_2} \qquad \left(\text{3 equal parts, } \texttt{PYQ p2 Q3}: \frac{3v_1 v_2 v_3}{v_1 v_2 + v_2 v_3 + v_3 v_1}\right)$$
   *Example (`L04 p18`):* $6\text{ m/s}$ for $60\text{ m}$ and $12\text{ m/s}$ for $60\text{ m} \implies \langle v \rangle = \frac{2(6)(12)}{18} = 8\text{ m/s}$.
   > **AM–HM Check:** For $v_1 \ne v_2$ (positive), **equal-distance average speed $<$ equal-time average speed** always (e.g., $8 < 9$), because the particle spends **more time** at the slower speed!

3. **Mixed segments (`L04 p21`, `L05 p9`, `PYQ p2 Q4/Q6`):** Never blindly average averages — find the average of the equal-time sub-interval first ($v_{\text{AM}} = \frac{v_2+v_3}{2}$), then apply harmonic mean with $v_1$ over the two equal half-distances!

### Uniform Motion & Change in Velocity (`L05 p18–p22`)
- **Uniform Motion:** $\vec{v} = \text{constant}$ (both magnitude **and** direction fixed) $\implies \vec{a} = \vec{0}$, path must be a **straight line**.
- **Trap — Uniform speed $\ne$ Uniform motion:** A particle moving at constant speed $v$ on a circular path has $\vec{a} \ne \vec{0}$ because direction changes (`L05 p18–p22`):
  - After half revolution: $|\Delta\vec{v}| = 2v$ (opposite direction).
  - After quarter revolution: $|\Delta\vec{v}| = v\sqrt{2}$ (at $45^\circ$ to $-\vec{v}_i$).
  - General turn angle $\theta$: $|\Delta\vec{v}| = 2v\sin(\theta/2)$.

### Cross-Concept Link
- In **Uniform Motion** along $x$, $x(t) = x_0 + vt$ (linear $x\text{–}t$, horizontal $v\text{–}t$, zero $a\text{–}t$). Compare with `Motion in a Plane` where horizontal motion of a projectile ($a_x = 0$) is uniform motion!

---

## 3. Acceleration & Speeding Up vs Slowing Down

**Sources:** `Motion in a Straight Line 06 Class Notes.pdf` (`p5–p14`)

### Definitions
- **Average acceleration:** $\langle \vec{a} \rangle = \dfrac{\Delta\vec{v}}{\Delta t} = \dfrac{\vec{v}_f - \vec{v}_i}{t_f - t_i}$ (SI unit: $\text{m/s}^2$, dimension: $[\text{LT}^{-2}]$).
- **Instantaneous acceleration:** $\vec{a} = \dfrac{d\vec{v}}{dt} = \dfrac{d^2\vec{r}}{dt^2}$ (always along the net force $\vec{F}_{\text{net}}$).
- **Tangential vs Normal components (`L06 p9`):** If $\theta$ is the angle between $\vec{a}$ and $\vec{v}$:
  $$a_T = a\cos\theta = \frac{d|\vec{v}|}{dt} \quad (\text{changes speed}), \qquad a_N = a\sin\theta = \frac{v^2}{R} \quad (\text{changes direction})$$
  In **1D (straight-line) motion**, $\theta = 0^\circ$ or $180^\circ$, so $a_N = 0$ always!

### The Golden Sign Rule for Speeding Up / Slowing Down (`L06 p10–p14`)
- **Speeding up** (magnitude $|\vec{v}|$ increases): $\vec{v}$ and $\vec{a}$ have the **same sign** ($\vec{v}\cdot\vec{a} > 0$, i.e., both $+$ or both $-$).
- **Slowing down / Retardation** (magnitude $|\vec{v}|$ decreases): $\vec{v}$ and $\vec{a}$ have **opposite signs** ($\vec{v}\cdot\vec{a} < 0$).

| $\vec{v}$ sign | $\vec{a}$ sign | Result | Classic Example |
|---|---|---|---|
| $+$ | $+$ | **Speeding up** | Car moving $+x$, pressing gas |
| $-$ | $-$ | **Speeding up** | Ball falling downward (up = $+$) |
| $+$ | $-$ | **Slowing down** (retardation) | Ball rising upward (up = $+$) |
| $-$ | $+$ | **Slowing down** (retardation) | Lift descending to 4th floor & stopping (`L06 p21`) |

### Common Mistake / Trap
- **"$a < 0$ means slowing down" is FALSE (`L06 p12 Q4`):** Negative acceleration just points in the negative axis direction. If $v < 0$ too, the particle **speeds up** in the negative direction! Similarly, $a > 0$ does **not** guarantee speeding up (if $v < 0$, it slows down — `L06 p14` Statement Q).

---

## 4. Uniformly Accelerated Motion (UAM) & Special Cases

**Sources:** `Motion in a Straight Line 06` (`p15–p25`), `07` (`p5–p23`), `08` (`p4–p20`), `09` (`p14–p25`), `PRO 02...pdf` (`p3, p7`), `Top Relevant PYQ's...pdf` (`p6–p9`)

### The 5 Vector Equations of Motion (`L06 p17`, Pink Cloud)
> **Strict Condition:** Valid **ONLY** when acceleration vector $\vec{a}$ is **constant** (both magnitude and direction).

1. $\vec{v} = \vec{u} + \vec{a}t$ *(missing: $\vec{s}$)*
2. $\vec{s} = \vec{u}t + \frac{1}{2}\vec{a}t^2$ *(missing: $\vec{v}$)*
3. $\vec{s} = \vec{v}t - \frac{1}{2}\vec{a}t^2$ *(missing: $\vec{u}$)*
4. $\vec{s} = \left(\dfrac{\vec{u} + \vec{v}}{2}\right)t$ *(missing: $\vec{a}$ — note $\langle\vec{v}\rangle = \frac{\vec{u}+\vec{v}}{2}$ for UAM **only**!)*
5. $v^2 = u^2 + 2\vec{a}\cdot\vec{s}$ *(missing: $t$)*

> **Sign Convention (`L06 p19`):** Pick one positive axis direction (e.g., right or upward) and assign consistent signs to $\vec{x}_0, \vec{u}, \vec{v}, \vec{a}, \vec{s}$ (note $\vec{s} = \vec{x}_f - \vec{x}_i$, **NOT** distance!).

### Displacement in the $n^{\text{th}}$ Second (`L09 p20`)
- **Derivation:** $S_{n\text{th}} = S(n) - S(n-1) = \left[un + \frac{1}{2}an^2\right] - \left[u(n-1) + \frac{1}{2}a(n-1)^2\right]$:
  $$S_{n\text{th}} = u + \frac{a}{2}(2n - 1)$$
- **Dimensional note:** Here the hidden factor $(1\text{ s})$ multiplies $a/2$ and $(2n-1)$ actually represents $(2n-1)\text{ s}$, so units still come out in metres (`L09 p20`).
- **Trap — "in $n$ s" vs "in $n^{\text{th}}$ s" (`L07 p14`):** "In 4 s" means $t \in [0, 4]$ ($S = ut + \frac{1}{2}at^2$); "in the 4th s" means $t \in [3, 4]$ ($S_{4\text{th}} = u + \frac{7}{2}a$). Also watch **turning points** inside the $n^{\text{th}}$ second — $S_{n\text{th}}$ gives *displacement*, not distance!

### High-Yield UAM Results & Boxed Shortcuts
1. **Galileo's Law of Odd Numbers (`L06 p25`, Gold Box):** Starting from rest ($u = 0$) with constant $a$, displacements in successive **equal** time intervals follow:
   $$S_1 : S_2 : S_3 : \dots : S_n = 1 : 3 : 5 : \dots : (2n-1)$$
   Applied in `[JEE Main 2024]` (`L07 p5`: $S_2 = 3S_1$) and `[JEE Main 2019]` (`L07 p7`: $y = 3x$).
2. **Stopping Distance & Time (`L07 p13`, Red Box):** Uniform retardation $|a|$ to rest from speed $u$:
   $$S_{\text{stop}} = \frac{u^2}{2|a|} \propto u^2, \qquad t_{\text{stop}} = \frac{u}{|a|} \propto u$$
   With **reaction time** $t_r$ (`L08 p8`): $S_{\text{total}} = u\,t_r + \dfrac{u^2}{2|a|}$.
3. **Stopping-Time Trap (`L08 p5`, `★★★`):** Before substituting a large $t$ into $s = ut + \frac{1}{2}at^2$ for a braking vehicle, **ALWAYS check $t_{\text{stop}} = u/|a|$ first!** Friction/brakes cannot make a car reverse backward after stopping. If $t > t_{\text{stop}}$, the car sits at rest at $S_{\text{stop}}$.
4. **Turning-Point Protocol (`L08 p19–p20`, `L09 p15`):** For distance (vs displacement) when $u$ and $a$ have opposite signs:
   - Step 1: Set $v = 0 \implies t_{\text{turn}} = |u/a|$.
   - Step 2: If $t \le t_{\text{turn}}$, distance $= |s(t)|$.
   - Step 3: If $t > t_{\text{turn}}$, split into $[0, t_{\text{turn}}]$ and $[t_{\text{turn}}, t]$:
     $$\text{Distance} = |s_1| + |s_2| = \frac{u^2}{2|a|} + \frac{1}{2}|a|(t - t_{\text{turn}})^2, \qquad \text{Displacement} = ut + \frac{1}{2}at^2$$
5. **Midpoint of Distance vs Midpoint of Time (`L07 p21`, Magenta Boxes):** For UAM from speed $u$ to $v$:
   - At **midpoint of distance** ($s/2$): $v_{\text{mid-dist}} = \sqrt{\dfrac{u^2 + v^2}{2}}$ *(RMS velocity; applied in `[JEE Main 2021]` train problem, `L07 p22`, `PYQ p6 Q3`)*
   - At **midpoint of time** ($T/2$): $v_{\text{mid-time}} = \dfrac{u + v}{2}$ *(Arithmetic mean)*
   - Always note: $v_{\text{mid-dist}} \ge v_{\text{mid-time}}$ (equality iff $u = v$).
6. **Accelerate-then-Retard Rest-to-Rest (`L08 p11`, Red-Heart Box):** Start from rest, accelerate at $a_1$ for $(t_1, x_1)$, then retard at $a_2$ for $(t_2, x_2)$ to rest (peak speed $v_{\max} = a_1 t_1 = a_2 t_2$):
   $$\frac{x_1}{x_2} = \frac{t_1}{t_2} = \frac{a_2}{a_1}, \qquad v_{\max} = \frac{a_1 a_2}{a_1 + a_2} T, \qquad x_{\text{total}} = \frac{1}{2} v_{\max} T = \frac{a_1 a_2 T^2}{2(a_1 + a_2)}$$
   Applied in `[JEE Main 2021]` (`L08 p10`), `PYQ p6 Q4 & Q5`, and `PRO 02 Q2/Q27` (minimum time with/without speed cap).
7. **Bullet-Plank Penetration (`L08 p6–p7`):**
   - If a bullet loses fraction $1/k$ of its speed in 1 plank of thickness $d$, least planks to stop: $N = \left\lceil \dfrac{k^2}{2k - 1} \right\rceil$ (from $v^2 = u^2 - 2ad$, e.g., $k=20 \implies N = \frac{400}{39} = 10.25 \implies \mathbf{11}$ planks!). Always round **UP** (ceiling), never to nearest integer!

---

## 5. Motion Under Gravity (Free Fall & Vertical Projection)

**Sources:** `Motion in a Straight Line 09` (`p26–p36`), `10` (`p5–p24`), `11` (`p8–p20`), `Top Relevant PYQ's...pdf` (`p6–p9`), `PRO 02...pdf` (`p3, p5–p7`)

### Fundamental Rule (`L09 p26`)
> *"Agar sirf earth kaa force lag raha hai $\to a = g$"* — Near Earth's surface ($H \ll R_e$, neglecting air resistance), **all bodies** regardless of mass experience constant downward acceleration $\vec{a} = -g\,\hat{j}$ ($g \approx 9.8\text{ m/s}^2$ or $10\text{ m/s}^2$ as specified). At the **highest point**, $v = 0$ **instantaneously**, but $a = -g \ne 0$ (`L09 p28 Q10`).

### Case A: Vertical Projection Upward from Ground (speed $u$)
- **Time of ascent** = **Time of descent** = $\dfrac{u}{g}$; **Total time of flight:** $T = \dfrac{2u}{g}$.
- **Maximum height:** $H_{\max} = \dfrac{u^2}{2g}$.
- **Symmetry (`L09 p32`, White Box):**
  - Speed at same height going up and going down is equal in magnitude, opposite in sign ($v_{\text{up}} = -v_{\text{down}}$).
  - For $u = 30\text{ m/s}, g = 10\text{ m/s}^2$: distances in consecutive $1\text{ s}$ intervals are **$5 : 15 : 25\text{ m} = 1 : 3 : 5$** (going down, reversed going up).
  - **Same-height crossing times** $t_1$ (going up) and $t_2$ (coming down) from $h = ut - \frac{1}{2}gt^2$ (`L10 p6–p7`):
    $$t_1 + t_2 = \frac{2u}{g} = T, \qquad t_1 t_2 = \frac{2h}{g} \implies h = \frac{1}{2} g t_1 t_2, \qquad u = \frac{g(t_1 + t_2)}{2}$$
    *(Also note `L10 p7 Q3`: if $t_1$ is A$\to$B and $t_2$ is B$\to$top$\to$A, by symmetry $t_{B\to A}=t_1$ and $t_2$ is the remaining flight time, so $t_1, t_2$ are still the two roots and $h = \frac{1}{2}gt_1 t_2$!)*

### Case B: Body Dropped from Rest from Height $H$ (`L10 p12`, Red-Heart Box)
- $T = \sqrt{\dfrac{2H}{g}}$, impact velocity $\vec{v}_B = -\sqrt{2gH}$ (speed $\sqrt{2gH}$).
- Time to reach **half height** ($H/2$): $T_{AC} = \dfrac{T}{\sqrt{2}} \approx 0.707\,T$ (NOT $T/2$!).
- Regular water drops from a tap (`L10 p19`, `PYQ p7 Q6`): heights fallen follow $1^2 : 2^2 : 3^2 = 1 : 4 : 9$, so **gaps between consecutive drops** follow **$1 : 3 : 5 : 7$**!

### Case C: Effect of Constant Air Resistance (`L10 p21`, `PYQ p7 Q9`)
- Let constant air drag magnitude be $F_{\text{air}}$, so $a_{\text{air}} = F_{\text{air}}/m$.
  - **Ascent** (both $mg$ and $F_{\text{air}}$ act downward): $a_a = g + \dfrac{F_{\text{air}}}{m}$.
  - **Descent** ($mg$ downward, $F_{\text{air}}$ upward): $a_d = g - \dfrac{F_{\text{air}}}{m}$.
- Since $a_a > a_d$ over the same $H_{\max} = \frac{1}{2}a_a t_a^2 = \frac{1}{2}a_d t_d^2$:
  $$\frac{t_a}{t_d} = \sqrt{\frac{a_d}{a_a}} = \sqrt{\frac{g - F_{\text{air}}/m}{g + F_{\text{air}}/m}} < 1 \quad (t_a < t_d)$$
  and landing speed is **less than** launch speed ($v_{\text{land}} < u$).

### Case D: Projection from a Tower & Moving-Frame Release (`L11 p14–p20`)
- **Moving-Frame Release Rule (`L11 p14`):** When a body is *dropped/released* from a moving frame (rising balloon, helicopter, rocket):
  1. Its **initial velocity** in ground frame equals the **frame's velocity** at the instant of release ($\vec{u}_{\text{body}} = \vec{v}_{\text{frame}}$).
  2. Immediately after release in air, its acceleration in ground frame is **$\vec{a} = -g\,\hat{j}$** (it no longer shares the engine/buoyancy acceleration of the frame!).
  3. **Velocity-Direction Inertia Rule (`L11 p20`):** *"Body us direction mai move karegaa jisme velocity hoga"* — e.g., a stone dropped from a rising balloon (or a rocket after engine shut-off at $1000\text{ m}$) **keeps moving upward** until $v = 0$, gaining extra height $v_{\text{rel}}^2 / (2g)$ before falling down!
  *(See `RY Exclusive` #1 and `Billu method` below for instant tower-time calculations!)*

---

## 6. Variable Acceleration & Kinematics Calculus

**Sources:** `Motion in a Straight Line 11` (`p21–p29`), `12` (`p21–p35`), `13` (`p5–p14`), `Top Relevant PYQ's...pdf` (`p18–p26`), `PRO 02...pdf` (`p2–p4, p7–p8`)

### Kinematics Calculus Cycle
```mermaid
flowchart LR
    X["Position x(t)"] -- "d/dt (differentiate)" --> V["Velocity v(t)"]
    V -- "d/dt (differentiate)" --> A["Acceleration a(t)"]
    A -- "∫ dt (integrate, + v₀)" --> V
    V -- "∫ dt (integrate, + x₀)" --> X
```

### Core Differential & Integral Relations (`L12 p21, p28` — Red-Heart Boxes)
- **Time-form:** $v = \dfrac{dx}{dt}, \qquad a = \dfrac{dv}{dt} = \dfrac{d^2x}{dt^2}$
- **Position-form (chain rule):**
  $$a = v\frac{dv}{dx} = \frac{d}{dx}\!\left(\frac{v^2}{2}\right) \qquad \text{(Trap: } a \ne \frac{dv}{dx}\text{!)}$$
- **Definite integrals** (use whenever $a$ is NOT constant — *"Equation of motion does not hold!"*, `L13 p6`):
  $$v_2 - v_1 = \int_{t_1}^{t_2} a(t)\,dt, \qquad x_2 - x_1 = \int_{t_1}^{t_2} v(t)\,dt, \qquad \frac{v_2^2 - v_1^2}{2} = \int_{x_1}^{x_2} a(x)\,dx$$

### Solving Strategy by Functional Form
| Given | Method | Key Formula / Example |
|---|---|---|
| $a = f(t)$ | Separate $dv = f(t)\,dt$ and integrate | $a = \alpha t \implies v = u + \frac{1}{2}\alpha t^2$ (`L13 p6`, NOT $u+\alpha t^2$!) |
| $a = f(x)$ | Use $v\,dv = f(x)\,dx$ and integrate | $a = -bx \implies \frac{v^2-u^2}{2} = -\frac{b}{2}(x^2-x_0^2)$ (`PRO 02 Q11`) |
| $a = f(v)$ — find $v(t)$ | Separate $\dfrac{dv}{f(v)} = dt$ | $a = -kv \implies v = v_0 e^{-kt}$ (`L13 p12`); $\frac{dv}{dt}=A-Bv \implies v=\frac{A}{B}(1-e^{-Bt})$ (`L13 p11`) |
| $a = f(v)$ — find $v(x)$ | Separate $\dfrac{v\,dv}{f(v)} = dx$ | $a = -kv \implies v - v_0 = -k(x - x_0)$ (`L13 p12`); $a = -(g+kv^2) \implies H = \frac{1}{2k}\ln(1+\frac{ku^2}{g})$ (`PYQ p18 Q3`) |
| **$t = f(x)$** (`L13 p13`, `★★★`) | **Reciprocal-derivative trick:** $\dfrac{dt}{dx} = \dfrac{1}{v}$ | $t = \alpha x^2 + \beta x \implies v = (2\alpha x + \beta)^{-1}$. Rewrite $v(2\alpha x+\beta)=1$, differentiate w.r.t. $t$: $a(2\alpha x+\beta) + 2\alpha v^2 = 0 \implies a = -2\alpha v^3$! |
| $x^2 = at^2 + 2bt + c$ (`PYQ p20 Q13`) | Implicit differentiation twice | $x v = at + b \implies x a + v^2 = a \implies a = \dfrac{ac - b^2}{x^3} \propto x^{-3}$ |

### Common Mistakes / Traps
- **Distance vs Displacement in Calculus (`L11 p28`):** $\int_{t_1}^{t_2} v(t)\,dt$ gives **displacement**. To get **distance**, find roots of $v(t) = 0$ inside $(t_1, t_2)$ and sum $\int |v(t)|\,dt$ over each sub-interval!
- **$a = -kv$ finite distance, infinite time (`L13 p12`):** $v = 2e^{-3t}$ reaches $0$ only as $t \to \infty$, yet total distance before stopping is **finite**: from $v = -3x + 14$ with $x_0 = 4\text{ m}$, stopping occurs at $x = 14/3\text{ m} \implies s = 2/3\text{ m}$.
- **Indeterminate $0 \times \infty$ trap (`L12 p23`):** For $v = 10\sqrt{x}$, at $x = 0$, $v = 0$ and $dv/dx = 5/\sqrt{x} \to \infty$. Do **not** conclude $a = 0$! Cancel $\sqrt{x}$ first (or use `RY Exclusive` #2 below) to get $a = 50\text{ m/s}^2$.
- **Dimensional shortcut for $a = -2\alpha v^3$ (`L13 p13`):** Checking units of $\alpha$ from $t = \alpha x^2 \implies [\alpha] = [\text{T L}^{-2}]$, so $[\alpha v^3] = [\text{T L}^{-2} \cdot \text{L}^3 \text{T}^{-3}] = [\text{L T}^{-2}] = [a]$! Instantly eliminates options 2, 3, 4 on sight!

---

## 7. Graphs of 1D Motion & Graph Conversion

**Sources:** `Motion in a Straight Line 13` (`p15–p19`), `14` (`p1–p32`), `15 _` (`p1–p29`), `Scalars and Vectors 01 _ Class Notes.pdf` (`p3–p14, p20–p29`), `Top Relevant PYQ's...pdf` (`p27–p34`), `PRO 02...pdf` (`p2–p6`)

### Master Slope & Area Table

| Graph | Slope ($\tan\theta$) | Signed Area ($\int y\,dx$) | Key Visual Rule / Trap |
|---|---|---|---|
| **$x\text{–}t$** (position–time) | Instantaneous velocity $v = dx/dt$ | No physical meaning | **Concave up** ($\cup$) $\implies a > 0$; **concave down** ($\cap$) $\implies a < 0$; gives **sign** of $a$ only, **NOT** magnitude (`L14 p6`). Sharp corner = undefined $v$ (idealized bounce). |
| **$v\text{–}t$** (velocity–time) | Instantaneous acceleration $a = dv/dt$ | **Displacement** $\Delta x = A_+ - A_-$ | **Distance** $= |A_+| + |A_-|$. Crossing the $t$-axis = **direction reversal** ($v=0$, NOT necessarily $a=0$!). Local extremum = $a=0$ (NOT reversal!). |
| **$\text{speed–}t$** | Rate of change of speed | **Distance** (always $+$) | Obtained by reflecting the negative part of $v\text{–}t$ upward into the 1st quadrant. |
| **$a\text{–}t$** (accel–time) | Jerk $j = da/dt$ ($\text{m/s}^3$) | **Change in velocity** $\Delta v = v_2 - v_1$ | Area gives **$\Delta v$**, **NOT** $v$! Always add $v_0$: $v = v_0 + \text{Area}$. Decreasing *positive* $a$ still **speeds up** a particle with $v > 0$ (`L15 p18`)! |
| **$a\text{–}x$** (accel–pos) | $da/dx$ (**unit: $\text{s}^{-2}$**, NOT jerk!) | **$\dfrac{v_2^2 - v_1^2}{2}$** (`L15 p20`, Magenta Box) | $v_2 = \sqrt{v_1^2 + 2\cdot\text{Area}}$. Trap: never write $da/dt$ units ($\text{m/s}^3$) for slope of $a\text{–}x$ (`L15 p22 Q9`)! |
| **$v\text{–}x$** (vel–pos) | $dv/dx$ (unit: $\text{s}^{-1}$, **NOT** $a$!) | No standard kinematic quantity | **$a_A = v_A \left(\dfrac{dv}{dx}\right)_A$** (`L15 p25`, Yellow Box). Obtuse tangent angle $\theta > 90^\circ \implies dv/dx < 0$ (slowing down if $v > 0$). |

### Key Graph Conversions (`L15 p28–p29`, `Scalars and Vectors 01 p3–p5, p11–p14, p24–p29`)

1. **Case I: $a = 0$ (Uniform Motion)** — $a\text{–}t$ on $t$-axis; $v\text{–}t$ horizontal ($+$, $0$, or $-$); $x\text{–}t$ straight line (acute slope if $v>0$, horizontal if $v=0$, obtuse if $v<0$).
2. **Case II: $a = +c$ (Constant Positive)** — $a\text{–}t$ horizontal above axis; $v\text{–}t$ rising straight line; $x\text{–}t$ **concave-up parabola** ($\cup$).
3. **Case III: $a = -c$ (Constant Negative)** — $a\text{–}t$ horizontal below axis; $v\text{–}t$ falling straight line; $x\text{–}t$ **concave-down parabola** ($\cap$).
4. **Vertical Throw Upward (`Scalars and Vectors 01 p11–p12`, `p24`):**
   - $a\text{–}t$: constant negative line at $-g$.
   - $v\text{–}t$: straight line starting at $+u$, crossing $t$-axis at $T/2$ ($v=0$), ending at $-u$ at $T$.
   - $\text{speed–}t$: V-shape ($+u \to 0 \to +u$).
   - $x\text{–}t$: inverted parabola ($0 \to H_{\max} \to 0$).
   - $s\text{–}t$ (distance): monotonically rising curve ($0 \to H_{\max}$ concave down, then $H_{\max} \to 2H_{\max}$ concave up, **smooth slope $= 0$ at $T/2$**).
5. **Elastic Bouncing Ball dropped from $h$ (`PRO 02 Q12`, `Scalars and Vectors 01 p25`):**
   - $v\text{–}t$: sawtooth with **vertical jump discontinuities** from $-v_1$ straight up to $+v_1$ on each bounce (all slanted segments parallel, slope $= -g$).
   - $y\text{–}t$: repeating inverted arches of equal height $h$ with sharp V-cusps at $y = 0$.
6. **Non-linear Conversion: Straight-line $v\text{–}x \to a\text{–}x$ (`PYQ p28 Q7`, `PRO 02 Q10`):**
   - If $v = mx + c$, then $a = v\frac{dv}{dx} = m(mx + c) = m^2 x + mc$ — **still linear in $x$**!
   - *Example (`PYQ p28 Q7`):* $v$ drops linearly from $(0, v_0)$ to $(x_0, 0) \implies v = v_0(1 - x/x_0)$, $dv/dx = -v_0/x_0 \implies a = -\frac{v_0^2}{x_0}(1 - x/x_0)$ (straight line starting at $-v_0^2/x_0$ and rising linearly to $0$ at $x_0$!).
   - *Note on `Scalars and Vectors 01 p28` (`[16 March, 2021 Shift-I]`):* Same rule applies ($v$ linear from $10$ to $50$ over $200\text{ m}$ gives $dv/dx = 0.2$, so $a$ rises linearly from $2$ to $10\text{ m/s}^2$, then drops instantaneously to $0$ for $x > 200\text{ m}$ where $v = \text{const}$). *Flag: The printed PW slide labels the peak axis value `18` instead of `10` (likely a slide typo — conceptually Option 4's drop to $a=0$ after $x=200\text{ m}$ is the distinguishing feature).*

```text
  x-t Concavity (sign of a)          v-t Sawtooth (Elastic Bounce)
    \   /    a > 0 (cup up)          +v1 |    /|    /|
     \_/                             ----+---/-+---/-+--> t
      _                              -v1 |  /  |  /  |
     / \     a < 0 (cap down)            | /   | /   |
    /   \                            (slope = -g; vertical jump at floor)
```

---

## 8. Organized Formula Collection

| # | Formula | Variables & SI Units | Conditions / Validity | Confusable Formula / Trap |
|---|---|---|---|---|
| 1 | $\langle v \rangle = \dfrac{\text{dist}}{\Delta t}$, $\langle \vec{v} \rangle = \dfrac{\Delta\vec{r}}{\Delta t}$ | $\text{dist}, \Delta r$ ($\text{m}$); $\Delta t$ ($\text{s}$); $v$ ($\text{m/s}$) | Always valid | $\|\langle\vec{v}\rangle\| \le \langle v\rangle$; equal only without reversal |
| 2 | $\langle v \rangle_{\text{eq-t}} = \dfrac{v_1+v_2}{2}$ | $v_1, v_2$ ($\text{m/s}$) | Equal **time** intervals | Don't use for equal **distance**! |
| 3 | $\langle v \rangle_{\text{eq-d}} = \dfrac{2v_1 v_2}{v_1+v_2}$ | $v_1, v_2$ ($\text{m/s}$) | Equal **distance** segments | Always $< \frac{v_1+v_2}{2}$ for $v_1\ne v_2$ |
| 4 | $\vec{v} = \vec{u} + \vec{a}t$ | $u,v$ ($\text{m/s}$); $a$ ($\text{m/s}^2$); $t$ ($\text{s}$) | **Constant $\vec{a}$ only** | Fails for $a = \alpha t$ (`L13 p6`) |
| 5 | $\vec{s} = \vec{u}t + \frac{1}{2}\vec{a}t^2 = \vec{v}t - \frac{1}{2}\vec{a}t^2$ | $\vec{s}$ = **displacement** ($\text{m}$) | Constant $\vec{a}$ only | Gives $\vec{s}$, NOT distance if particle turns |
| 6 | $\vec{s} = \left(\dfrac{\vec{u}+\vec{v}}{2}\right)t$ | $u, v$ ($\text{m/s}$); $t$ ($\text{s}$) | Constant $\vec{a}$ only | $\langle\vec{v}\rangle = \frac{u+v}{2}$ fails for non-UAM |
| 7 | $v^2 = u^2 + 2\vec{a}\cdot\vec{s}$ | $u, v$ ($\text{m/s}$); $a$ ($\text{m/s}^2$); $s$ ($\text{m}$) | Constant $\vec{a}$ only | Check sign of $\vec{a}\cdot\vec{s}$ |
| 8 | $S_{n\text{th}} = u + \dfrac{a}{2}(2n - 1)$ | $u$ ($\text{m/s}$); $a$ ($\text{m/s}^2$); $n$ (integer s) | Constant $a$, $1\text{ s}$ interval $[n-1, n]$ | "in $n$ s" $\ne$ "in $n^{\text{th}}$ s" |
| 9 | $S_{\text{stop}} = \dfrac{u^2}{2\|a\|}$, $t_{\text{stop}} = \dfrac{u}{\|a\|}$ | $u$ ($\text{m/s}$); $\|a\|$ ($\text{m/s}^2$) | Uniform braking to rest | Don't plug $t > t_{\text{stop}}$ into UAM eq. |
| 10 | $v_{\text{mid-dist}} = \sqrt{\dfrac{u^2+v^2}{2}}$ | $u, v$ ($\text{m/s}$) | Constant $a$, midpoint of **distance** | Compare: $v_{\text{mid-time}} = \frac{u+v}{2}$ |
| 11 | $\dfrac{x_1}{x_2} = \dfrac{t_1}{t_2} = \dfrac{a_2}{a_1}$ | $x$ ($\text{m}$); $t$ ($\text{s}$); $a_1, a_2 > 0$ ($\text{m/s}^2$) | Rest $\xrightarrow{a_1}$ peak $\xrightarrow{-a_2}$ rest | Ratio is **inverted**: $t_1/t_2 = a_2/a_1$ |
| 12 | $T = \dfrac{2u}{g}$, $H_{\max} = \dfrac{u^2}{2g}$ | $u$ ($\text{m/s}$); $g$ ($\text{m/s}^2$) | Ground-to-ground vertical, no drag | Not valid from tower top! |
| 13 | $t_1 + t_2 = \dfrac{2u}{g}$, $t_1 t_2 = \dfrac{2h}{g}$ | $t_1, t_2$ ($\text{s}$); $h$ ($\text{m}$) | Same height $h$ **above** launch level | Compare with tower `RY Exclusive`: $T_1 T_2 = 2H/g$ (up vs down throws) |
| 14 | $T_1 T_2 = \dfrac{2H}{g} = T_3^2$ | $T_1, T_2, T_3$ ($\text{s}$); $H$ ($\text{m}$) | Tower top, **same speed $u$** up/down/drop | `RY Exclusive` (`L11 p9`) — no drag |
| 15 | $a = v\dfrac{dv}{dx}$ | $v$ ($\text{m/s}$); $x$ ($\text{m}$); $a$ ($\text{m/s}^2$) | Any 1D motion where $v = f(x)$ | **NOT** $a = dv/dx$! |
| 16 | $v = K_1\sqrt{K_2+K_3 x} \Rightarrow a = \dfrac{K_1^2 K_3}{2}$ | $K_1, K_2, K_3$ matching SI units | Linear inside $\sqrt{\cdot}$ $\implies$ const $a$ | `RY Exclusive` (`L12 p24`); fails for $x^2$ inside $\sqrt{\cdot}$ |
| 17 | $A_{a\text{–}t} = v_2 - v_1$; $A_{a\text{–}x} = \dfrac{v_2^2-v_1^2}{2}$ | $A_{a\text{–}t}$ ($\text{m/s}$); $A_{a\text{–}x}$ ($\text{m}^2/\text{s}^2$) | Definite integral under curve | $A_{a\text{–}t}$ is $\Delta v$ (not $v$); $A_{a\text{–}x}$ is $\Delta(v^2)/2$ |
| 18 | $\dfrac{t_a}{t_d} = \sqrt{\dfrac{a_d}{a_a}} = \sqrt{\dfrac{g - F_{\text{air}}/m}{g + F_{\text{air}}/m}}$ | $t$ ($\text{s}$); $F_{\text{air}}$ ($\text{N}$); $m$ ($\text{kg}$) | Constant air drag magnitude | Always $t_a < t_d$ (NOT $1:1$!) |

---

## 9. RY EXPLOSIVE / RY EXCLUSIVE — TEACHER'S SHORTCUTS

> **Audit Transparency:** Across all 15 lecture PDFs (453 pages), the exact literal phrase *"RY Explosive"* does **not** appear. RY Sir's branded shortcuts appear as **`RY Exclusive`** (`L11 p9`, `L12 p24`) and **`Billu method`** (`L10 p22`). All three are given below with complete proofs, guardrails, and speed comparisons.

### Shortcut 1 — `RY Exclusive`: Tower 3-Throw Product Identity (`L11 p9`)
- **Formula:**
  $$\boxed{T_1 T_2 = \frac{2H}{g} = T_3^2 \qquad \Longleftrightarrow \qquad T_3 = \sqrt{T_1 T_2}, \quad H = \frac{1}{2}g T_1 T_2}$$
- **Setup:** From the top of a tower of height $H$ (no air resistance, constant $g$):
  - $T_1$ = time to hit ground when thrown **vertically upward** with speed $u$.
  - $T_2$ = time to hit ground when thrown **vertically downward** with the **same speed $u$**.
  - $T_3 = \sqrt{2H/g}$ = time to hit ground when **dropped from rest** ($u = 0$).
- **Step-by-Step Trick:**
  1. Confirm both throws start from the **same height $H$** with the **same speed $u$** (one up, one down).
  2. Multiply $T_1 T_2$ directly: geometric mean $\sqrt{T_1 T_2}$ gives the free-drop time $T_3$, and $\frac{1}{2}g T_1 T_2$ gives tower height $H$.
  3. Bonus speed formula (subtracting the two roots): $T_1 - T_2 = \dfrac{2u}{g} \implies u = \dfrac{g(T_1 - T_2)}{2}$!
- **Mathematical Proof (`L11 p9`):** Taking upward positive and origin at tower top, the upward throw obeys:
  $$-H = ut - \frac{1}{2}gt^2 \implies \frac{1}{2}gt^2 - ut - H = 0$$
  Its positive root is $+T_1$. Replace $t \to -t'$: $\frac{1}{2}gt'^2 + ut' - H = 0$, which is **precisely** the equation for a **downward** throw ($u \to -u$)! Hence the negative root of the first quadratic is $-T_2$. By Vieta's product-of-roots formula:
  $$T_1(-T_2) = \frac{-H}{g/2} = -\frac{2H}{g} \implies T_1 T_2 = \frac{2H}{g} = T_3^2 \quad \blacksquare$$
- **When to Use / When NOT to Use:**
  - ✅ Use: Any vertical tower throw comparing $+u$, $-u$, and $u=0$ with negligible air drag.
  - ❌ Do NOT use: If upward and downward launch **speeds differ**, if launch heights differ, or if **air resistance** acts ($a_{\text{up}} \ne a_{\text{down}}$).
- **Applied Questions & Regular-Method Comparison:**
  - *Example A (`L11 p10`, Q2):* $T_1 = 5\text{ s}$, $T_2 = 3.2\text{ s}$, $g = 10\text{ m/s}^2$. Find tower height $H$.
    - **`RY Exclusive` (3 seconds):** $H = \frac{1}{2}(10)(5)(3.2) = \mathbf{80\text{ m}}$ (Opt 2).
    - *Regular method (45–60 seconds):* Solve two simultaneous equations $H = 5u - 125$ and $H = 3.2u + 51.2$ (Wait: $-H = 5u - 125 \Rightarrow H = 125 - 5u$ and $H = 3.2u + 51.2$), equate $8.2u = 73.8 \implies u = 9\text{ m/s}$, then plug back to get $H = 125 - 45 = 80\text{ m}$.
  - *Example B (`L11 p11`, Q3):* $T_1 = 8\text{ s}$, $T_2 = 2\text{ s} \implies T_3 = \sqrt{8 \times 2} = \mathbf{4\text{ s}}$. (Also `PYQ p8 Q15`: $T_1 = 6\text{ s}$, $T_2 = 1.5\text{ s} \implies T_3 = \sqrt{9} = \mathbf{3\text{ s}}$!)

### Shortcut 2 — `RY Exclusive`: Square-Root Velocity Constant-Acceleration Trick (`L12 p24`)
- **Formula:**
  $$\boxed{v = K_1\sqrt{K_2 + K_3 x} \quad \Longrightarrow \quad a = \frac{K_1^2 K_3}{2} = \text{constant}, \qquad u = K_1\sqrt{K_2}}$$
- **Step-by-Step Trick:**
  1. Verify the expression has **only a linear polynomial in $x$** inside the square root.
  2. **Square both sides immediately:** $v^2 = K_1^2 K_2 + K_1^2 K_3 x$.
  3. Match term-by-term with $v^2 = u^2 + 2ax$:
     - Constant term $= u^2 \implies u = K_1\sqrt{K_2}$ (at $x = 0$).
     - Coefficient of $x = 2a \implies a = \dfrac{K_1^2 K_3}{2}$.
- **Mathematical Proof (`L12 p24`):** Differentiating $v^2 = K_1^2(K_2 + K_3 x)$ w.r.t. $x$ yields $2v\dfrac{dv}{dx} = K_1^2 K_3$. Since $a = v\dfrac{dv}{dx}$, dividing by $2$ gives $a = \dfrac{K_1^2 K_3}{2}$ — valid **everywhere**, including at $x = 0$ where $v\,dv/dx$ gives $0 \times \infty$!
- **When to Use / When NOT to Use:**
  - ✅ Use: Any $v = K_1\sqrt{K_2 + K_3 x}$ (including $K_2 = 0$, e.g. $v = b\sqrt{x}$, or $K_3 < 0$ giving constant retardation!).
  - ❌ Do NOT use: If $x$ has any power other than $1$ inside the root (e.g., $v = \sqrt{4 + x^2}$ — there $a = x$, NOT constant!), or if $v = K_1\sqrt{K_2 + K_3 t}$ (that's a function of **$t$**, NOT $x$!).
- **Applied Questions & Regular-Method Comparison:**
  - *Example A (`L12 p25`, Q7 / `PYQ p20 Q14`, **[JEE Main 2021]**):* $v = \sqrt{5000 + 24x}\text{ m/s}$. Find $a$.
    - **`RY Exclusive` (2 seconds):** $v^2 = 5000 + 24x \implies 2a = 24 \implies \mathbf{a = 12\text{ m/s}^2}$!
    - *Regular method (25–30 seconds):* Compute $\frac{dv}{dx} = \frac{1}{2}(5000+24x)^{-1/2}\cdot 24 = \frac{12}{\sqrt{5000+24x}}$, then multiply by $v = \sqrt{5000+24x}$, cancel square roots, get $12\text{ m/s}^2$.
  - *Example B (`L12 p24` & `p23`, Q6):* $v = 10\sqrt{x} \implies v^2 = 100x \implies u = 0$, $a = 100/2 = \mathbf{50\text{ m/s}^2}$ — completely sidesteps the $0 \times \infty$ indeterminate-form trap at $x = 0$!
  - *Example C (`L12 p26`, Q8 / `PYQ p18 Q2`):* $v = b\sqrt{x}$, starts at $x=0 \implies a = b^2/2 = \text{const} \implies v(\tau) = 0 + a\tau = \mathbf{\frac{b^2\tau}{2}}$ (instant, vs integrating $\frac{dx}{\sqrt{x}} = b\,dt$!).
  - *Example D (`L12 p27`, Q9):* $v = 5\sqrt{1+x} \implies v^2 = 25 + 25x \implies u = 5\text{ m/s}$, $a = \mathbf{12.5\text{ m/s}^2}$ (Opt 2).

### Shortcut 3 — `Billu method`: Two-Stage Upward Tower Throw (`L10 p22`)
- **Formula:** For upward projection with speed $u$ from tower height $H$:
  $$T_{OA} = \frac{u}{g}, \qquad H_{\text{total}} = H + \frac{u^2}{2g}, \qquad T_{AB} = \sqrt{\frac{2H_{\text{total}}}{g}}, \qquad T = T_{OA} + T_{AB}$$
- **Step-by-Step Trick:**
  1. Time to reach peak $A$ above launch point $O$: $T_{OA} = u/g$.
  2. Extra height above tower top: $h_{\text{extra}} = u^2/(2g)$, so total height above ground $= H_{\text{total}} = H + h_{\text{extra}}$.
  3. Free fall from rest at peak $A$ to ground $B$: $T_{AB} = \sqrt{2H_{\text{total}}/g}$, impact speed $v_B = \sqrt{2gH_{\text{total}}}$ (downward).
  4. Total flight time: $T = T_{OA} + T_{AB}$.
- **Mathematical Proof:** Solving the standard quadratic $\frac{1}{2}gt^2 - ut - H = 0$ gives the positive root:
  $$t = \frac{u + \sqrt{u^2 + 2gH}}{g} = \frac{u}{g} + \sqrt{\frac{2}{g}\!\left(H + \frac{u^2}{2g}\right)} = T_{OA} + T_{AB} \quad \blacksquare$$
- **When to Use / When NOT to Use:**
  - ✅ Use: Whenever $\frac{u^2}{2g} + H$ gives a clean square (like $45\text{ m}$ with $g=10 \to 2\times 45/10 = 9 \to 3\text{ s}$) — zero quadratic factoring!
  - ❌ Do NOT use: For **downward** throws from the tower (there is no upward peak $A$; solve directly or use $v^2 = u^2 + 2gH$ then $v = u + gt$).
- **Applied Question & Regular-Method Comparison (`L10 p22`, Q16):**
  - *Problem:* Tower height $H = 40\text{ m}$, stone thrown upward at $u = 10\text{ m/s}$ ($g = 10\text{ m/s}^2$). Find time of flight $T$ and impact velocity $\vec{v}_B$.
  - **`Billu method` (10 seconds):** $T_{OA} = 10/10 = 1\text{ s}$, extra height $= 10^2/20 = 5\text{ m}$, $H_{\text{total}} = 45\text{ m}$, $T_{AB} = \sqrt{2\times 45/10} = 3\text{ s} \implies \mathbf{T = 4\text{ s}}$, $v_B = -g T_{AB} = \mathbf{-30\text{ m/s}}$.
  - *Regular quadratic method (35 seconds):* $-40 = 10t - 5t^2 \implies t^2 - 2t - 8 = 0 \implies (t-4)(t+2)=0 \implies T = 4\text{ s}$ (reject $-2\text{ s}$); then $\vec{v}_B = 10 - 10(4) = -30\text{ m/s}$.

### Bonus Boxed High-Yield Shortcuts Summary
- **`L04 p18` (Red-Heart):** Equal time $\to \frac{v_1+v_2}{2}$; equal distance $\to \frac{2v_1 v_2}{v_1+v_2}$.
- **`L06 p25` (Gold Box):** $u=0$, const $a \implies S_1:S_2:S_3 = 1:3:5$.
- **`L07 p21` (Magenta):** Mid-distance speed $\sqrt{\frac{u^2+v^2}{2}}$ vs Mid-time speed $\frac{u+v}{2}$.
- **`L08 p11` (Red-Heart):** Rest $\xrightarrow{a_1}$ peak $\xrightarrow{-a_2}$ rest $\implies \frac{x_1}{x_2} = \frac{t_1}{t_2} = \frac{a_2}{a_1}$.
- **`L13 p13` (`★★★`):** $t = \alpha x^2 + \beta x \implies \frac{dt}{dx} = \frac{1}{v} \implies a = -2\alpha v^3$.
- **`L15 p20` / `p25`:** $A_{a\text{–}x} = \frac{v_2^2-v_1^2}{2}$ and $a_A = v_A(dv/dx)_A$.

---

## 10. High-Yield Worked Examples

1. **Equal-Distance + Equal-Time Hybrid (`L05 p9`, `PYQ p2 Q6` — `[JEE Main 2023]` / `I·E·IRODOV` tag):**  
   A horse rider covers half the distance at $5\text{ m/s}$, and the remaining half in two equal time intervals at $10\text{ m/s}$ and $15\text{ m/s}$. Find mean speed ($x/7\text{ m/s}$).  
   - *Solution:* Second half mean speed $= \frac{10+15}{2} = 12.5\text{ m/s}$. Now harmonic mean of $5$ and $12.5$: $\langle v \rangle = \frac{2(5)(12.5)}{5 + 12.5} = \frac{125}{17.5} = \frac{50}{7}\text{ m/s} \implies x = \mathbf{50}$.  
   - *Source:* `Physics/Motion in a Straight Line/Motion in a Straight Line 05 Class Notes.pdf`, `Page 9`; `Top Relevant PYQ's of JEE Mains  Motion in a Straight Line.pdf`, `Page 2` (Q6; Answer Key `Page 3`, Solution `Page 5`).

2. **Paragraph: Accelerate then Retard (`L08 p17–p18`, Q12–Q14):**  
   Particle starts from rest, accelerates at $4\text{ m/s}^2$ for $4\text{ s}$, then retards uniformly for $8\text{ s}$ to rest.  
   - *Solution:* Peak speed at $t=4\text{ s}$ is $v = 16\text{ m/s}$; $a_2 = 16/8 = 2\text{ m/s}^2$ (retardation). $x_1 = \frac{1}{2}(4)(16) = 32\text{ m}$; $x_2 = \frac{1}{2}(16)(8) = 64\text{ m}$.  
     - (Q12) Average speed ($0\to 12\text{ s}$) $= 96/12 = \mathbf{8\text{ m/s}}$ (Opt 2).  
     - (Q13) $0\to 8\text{ s}$: distance in $4\to 8\text{ s}$ is $16(4) - \frac{1}{2}(2)(16) = 48\text{ m} \implies \langle v \rangle = (32+48)/8 = \mathbf{10\text{ m/s}}$ (Opt 1).  
     - (Q14) $|\langle \vec{a} \rangle|$ over $0\to 8\text{ s}$: $v(8) = 16 - 2(4) = 8\text{ m/s} \implies |\langle\vec{a}\rangle| = (8-0)/8 = \mathbf{1\text{ m/s}^2}$ (Opt 1).  
   - *Source:* `Physics/Motion in a Straight Line/Motion in a Straight Line 08 Class Notes.pdf`, `Pages 17–18`.

3. **Rising Balloon Stone Drop (`L11 p15`, Q5):**  
   Balloon rises from a $15\text{ m}$ building with $a = 2\text{ m/s}^2$ from rest at $t=0$. At $t = 5\text{ s}$, a stone is dropped. Find height of balloon when stone hits ground ($g=10\text{ m/s}^2$).  
   - *Solution:* At $t = 5\text{ s}$, balloon rises $\frac{1}{2}(2)(25) = 25\text{ m}$ (total height $= 40\text{ m}$ above ground), speed $v_B = 2(5) = 10\text{ m/s}$ upward. Stone obeys $-40 = 10t - 5t^2 \implies t^2 - 2t - 8 = 0 \implies t = 4\text{ s}$ (`Billu method`: $1 + \sqrt{2(45)/10} = 4\text{ s}$!). Total time for balloon $= 5 + 4 = 9\text{ s}$. Balloon height $= 15 + \frac{1}{2}(2)(9^2) = 15 + 81 = \mathbf{96\text{ m}}$ (Opt 4).  
   - *Source:* `Physics/Motion in a Straight Line/Motion in a Straight Line 11 Class Notes.pdf`, `Page 15`.

4. **Rocket Engine Shut-Off (`L11 p19–p20`, Q9):**  
   Rocket fired upward from ground at $u = 40\text{ m/s}$ with net upward $a = 2\text{ m/s}^2$ until height $1000\text{ m}$, where engine shuts off. Impact speed $= 40\alpha\text{ m/s}$; find $\alpha$ ($g = 10\text{ m/s}^2$).  
   - *Solution:* From $A\to B$ ($0\to 1000\text{ m}$, $a = +2$): $v_B^2 - 40^2 = 2(2)(1000) = 4000$. From $B\to C$ (displacement $-1000\text{ m}$, $a = -10$): $v_C^2 - v_B^2 = 2(-10)(-1000) = 20000$. **Add both equations** ($v_B^2$ cancels!): $v_C^2 = 1600 + 24000 = 25600 \implies v_C = 160\text{ m/s} = 40\alpha \implies \alpha = \mathbf{4}$.  
   - *Source:* `Physics/Motion in a Straight Line/Motion in a Straight Line 11 Class Notes.pdf`, `Pages 19–20`.

5. **Viscous Drag Velocity Law (`L13 p11`, Q6 `★★★`):**  
   Body falls from rest with $\frac{dv}{dt} = A - Bv$. Find $v(t)$.  
   - *Solution:* $\int_0^v \frac{dv}{A-Bv} = \int_0^t dt \implies -\frac{1}{B}\ln\!\left(\frac{A-Bv}{A}\right) = t \implies \frac{A-Bv}{A} = e^{-Bt} \implies v(t) = \mathbf{\dfrac{A}{B}\left(1 - e^{-Bt}\right)}$ (Opt 1). Note terminal velocity $v_T = A/B$ as $t \to \infty$!  
   - *Source:* `Physics/Motion in a Straight Line/Motion in a Straight Line 13 Class Notes.pdf`, `Page 11`.

6. **$v\text{–}x$ Graph to Acceleration (`L15 p25`):**  
   Piecewise-linear $v\text{–}x$ graph rises from $(0, 1\text{ m/s})$ to $(2\text{ m}, 5\text{ m/s})$, then drops linearly to $(6\text{ m}, 0)$. Find acceleration at $x = 1\text{ m}$ (and HW $x = 3\text{ m}$).  
   - *Solution:* On $[0, 2]$, slope $= \frac{5-1}{2} = 2\text{ s}^{-1}$. At $x = 1\text{ m}$, $v = 1 + 2(1) = 3\text{ m/s}$, so $a = v(dv/dx) = 3 \times 2 = \mathbf{6\text{ m/s}^2}$. *(HW check at $x=3\text{ m}$: slope $= \frac{0-5}{6-2} = -\frac{5}{4}\text{ s}^{-1}$, $v(3) = 5 - \frac{5}{4} = \frac{15}{4}\text{ m/s} \implies a = -\frac{75}{16}\text{ m/s}^2$.)*  
   - *Source:* `Physics/Motion in a Straight Line/Motion in a Straight Line 15 _ Class Notes.pdf`, `Page 25`.

---

## 11. Source Verification & Slide-Check Notes
- **`L05 p7` (Q2, `[JEE Main 2022]`)** — Verified directly at full resolution: the slide cleanly prints $v_3 = 3v_1$, $v_2 = 2v_1$, $v_1 = 11\text{ m/s}$, giving $v_2 = 22$, $v_3 = 33$, and harmonic mean $\mathbf{18\text{ m/s}}$ (consistent with `PYQ p2 Q5`).
- **`L09 p21` (Q5)** — Verified directly at full resolution: board writes $a = \frac{240}{11}\text{ cm/s}^2 = \frac{2.4}{11}\text{ m/s}^2 = 0.218\text{ m/s}^2$, matching checked **Option 3** exactly.
- **`L10 p21` (Q16, air resistance)** — Unsolved on the class-note slide; fully solved in `Top Relevant PYQ's...pdf`, `Page 7` (Q9) & `Page 14` (Solution): $\sqrt{2}:\sqrt{3}$ (Opt 2).
- **`Scalars and Vectors 01 _ Class Notes.pdf`, `p28` (`[16 March, 2021 Shift-I]`)** — Axis tick label shows `18` instead of `10` for $a(200\text{ m}^-) = 50 \times \frac{50-10}{200} = 10\text{ m/s}^2$; likely a slide-printing typo (the key qualitative feature is the drop to $a = 0$ after $x = 200\text{ m}$).
