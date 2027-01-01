# Laws of Motion - Friction — Short Notes

> **Subject:** Physics (Class 11 / JEE — Arjuna JEE 2.0 2027, Rahul Yadav / RY Sir)  
> **Primary Source PDFs:**
> - `Physics/Laws of Motion - Friction/Laws of Motion   Friction 01 Class Notes.pdf` through `18 Class Notes.pdf` (18 lectures, 541 pages)
> - `Physics/Laws of Motion - Friction/PRO 04  Laws of Motion   Friction.pdf` (29 pages)
> - `Physics/Top Relevant PYQs/Top Relevant PYQ's of JEE Mains - Law of Motion .pdf` (35 pages — stored under `Top Relevant PYQs/`)
> - **Cross-Chapter Sources:** `Physics/Circular Motion/Circular Motion 1  Class Notes.pdf` (`p4–p34`) and `Circular Motion 3 Class Notes.pdf` (`p5–p24`) contain solved Friction, block-on-block, inclined-plane, and hanging-chain problems (including JEE Main 2022 chain `Circ 01 p9` / `L18 p39`).
>
> **Brand Shortcut Alert:** **6 confirmed literal `"RY Explosive"` tricks across 5 slides** (`L02 p8`, `L04 p21`, `L08 p26`, `L12 p17`, `L13 p11 [I & II]`) — ALL verified at `dpi=120` full resolution and documented step-by-step below!

---

## 1. Newton's Laws, Reference Frames, FBD & Contact Forces

**Sources:** `L01 p5–p14`, `L02 p4–p25`, `L03 p4–p20`, `L04 p4–p25`

### Core Laws & Definitions
- **First Law (Inertia):** In an inertial frame, $\vec{F}_{\text{net}} = 0 \iff \vec{a} = 0$ (rest or uniform velocity).
- **Second Law (`L01 p8–p9`):** $\vec{F}_{\text{ext}} = \frac{d\vec{p}}{dt} = m\vec{a}$ (constant mass). *"Jis-jis ne force lagaya hai"* = external forces; **$m\vec{a}$ is the effect, NOT a force to draw on an FBD!** Valid in **inertial frames only** (*"jo dekh raha hai"*).
- **Third Law (`L02 p12–p15`):** Action–reaction forces are equal, opposite, **same fundamental nature**, and act on **two different bodies** (so they never cancel each other on one body's FBD).
- **Fundamental Forces (`L02 p16–p17`):** Gravitational, Electromagnetic (normal, tension, friction, spring), Strong Nuclear, Weak Nuclear.
- **Weight:** $\vec{F}_G = m\vec{g}$, vertically toward Earth's center (non-contact).
- **Normal Reaction ($N$):** Electromagnetic, **pushing**, perpendicular to contact surface; line of action for a sphere passes through its center (`L02 p23`).
- **Tension ($T$):** Electromagnetic, **pulling**, along the string away from the body. For an **ideal string** (massless, inextensible), $T$ is uniform throughout unless a tangential force acts (`L03 p9`).
- **4-Step Force Analysis (`L03 p16–p20`, `L04 p6–p7`):** (1) Choose system (all parts must share same $\vec{a}$ for standard $\sum \vec{F} = M\vec{a}$), (2) identify surroundings (= number of contact forces + gravity), (3) draw FBD, (4) pick axes (one axis along $\vec{a}$).

### Common Traps
- **$mg$ and $N$ on a book resting on a table are NOT an action–reaction pair** (`L02 p14`) — different natures (gravitational vs EM) and act on the same body!
- **Negative $N$ or negative $T$ (`L06 p6–p7, p10`):** Unphysical! Negative $N \implies$ bodies **lose contact** ($N=0$); negative $T \implies$ string goes **slack** ($T=0$, labeled **`ILLUSION`** on `L06 p10`).
- **Atwood machine (`L03 p17`):** Cannot treat $M_1 + M_2$ as a single rigid system with one $\vec{a}$ because $\vec{a}_1 = -\vec{a}_2$ (opposite directions!).

---

### **RY EXPLOSIVE — TEACHER'S SHORTCUT #1 (`L02 p8`)**
- **Source:** `Physics/Laws of Motion - Friction/Laws of Motion   Friction 02 Class Notes.pdf`, **`Page 8`** *(label: `RY: Explosive.`, green box; reused `L02 p9`, `L04 p13`)*
- **Concept:** Equilibrium of a particle with **two mutually perpendicular unknown forces**.
- **Trick (Step-by-Step):**
  1. Check if the angle between the two unknown forces $F_1$ and $F_2$ is $90^\circ$ (e.g., $37^\circ$ and $53^\circ$ with horizontal).
  2. **Tilt the $x$–$y$ axes along $F_1$ and $F_2$** instead of keeping axes horizontal/vertical.
  3. Now only the single known force ($mg$) needs resolving!
- **Worked Question (`L02 p7–p8`, Q3):** A $2\text{ kg}$ block ($mg = 20\text{ N}$) is in equilibrium under $F_1$ ($37^\circ$ above horizontal) and $F_2$ ($53^\circ$ above horizontal, opposite side). Find $F_1, F_2$.
  - *Regular method (`L02 p7`):* Simultaneous equations $4F_1 = 3F_2$ and $4F_2 + 3F_1 = 100$.
  - *RY Explosive (`L02 p8`):* $\sum F_{x'} = 0 \implies F_1 = 20\sin 37^\circ = 12\text{ N}$; $\sum F_{y'} = 0 \implies F_2 = 20\cos 37^\circ = 16\text{ N}$.
- **When NOT to use:** If the two unknowns are *not* perpendicular (then tilting along one unknown still eliminates one, or use Lami's theorem / Sine rule).

---

### **RY EXPLOSIVE — TEACHER'S SHORTCUT #2 (`L04 p21`)**
- **Source:** `Physics/Laws of Motion - Friction/Laws of Motion   Friction 04 Class Notes.pdf`, **`Page 21`** *(label: `RY Explosive.`, white box; related `Combined FBD` cloud on `L04 p24`)*
- **Concept:** Connected bodies in equilibrium (eliminating internal string tensions).
- **Trick (Step-by-Step):**
  1. Draw a single dashed boundary enclosing all connected bodies `(A + B)` that are in equilibrium.
  2. Cross out every connecting tension/normal crossing *inside* the boundary — they are internal action–reaction pairs!
  3. Apply $\sum F_x = 0, \sum F_y = 0$ directly to the combined weight and external forces.
- **Worked Question (`L04 p19–p21`, Q09):** Two balls $A$ ($7\text{ N}$) and $B$ ($9\text{ N}$) hang in series from a ceiling; $B$ is pulled horizontally by $12\text{ N}$. Find the upper string angle $\alpha$ with the vertical and tension $T_2$.
  - *Regular method (`L04 p20`):* Solve FBD of $B$ first ($\beta = 53^\circ, T_1 = 15\text{ N}$), then substitute into FBD of $A$.
  - *RY Explosive (`L04 p21`):* System `(A + B)` has total weight $16\text{ N}$ and horizontal force $12\text{ N}$. Directly: $T_2\sin\alpha = 12,\ T_2\cos\alpha = 16 \implies \tan\alpha = \frac{12}{16} = \frac{3}{4} \implies \alpha = 37^\circ$, $T_2 = 20\text{ N}$!
- **Condition:** Works when all enclosed bodies are in equilibrium (or share identical vector acceleration $\vec{a}$). Do **not** use if you specifically need the internal tension $T_1$ without returning to a single-body FBD afterward.

---

## 2. Connected Bodies, Pulleys, Heavy Strings & Constrained Motion

**Sources:** `L05 p14–p27`, `L06 p10–p29`, `L07 p6–p21`, `L08 p16–p30`, `L09 p21–p34`, `L10 p4–p27`, `L11 p5–p19`

### Core Formulas
- **Masses pulled along a smooth line (`L07 p18`):** $a = \dfrac{\text{Net pulling force}}{\text{Total Mass}}$; tension in $N$ identical blocks pulled by $F$: $T_k = \frac{k}{N}F$ (`L06 p12`).
- **Ideal Atwood Machine (`L07 p6`):** $a = \dfrac{m_2 - m_1}{m_1 + m_2}g$, $T = \dfrac{2m_1 m_2}{m_1 + m_2}g$.
- **Heavy uniform string/rod (`L09 p26–p33`):** Linear mass density $\lambda = M/L$; tension varies linearly with $x$! Hanging between two supports at angle $\theta$: $T_{\text{mid}} = \dfrac{mg}{2\tan\theta}$, $T_{\text{end}} = \dfrac{mg}{2\sin\theta}$ (`L09 p34`).
- **Virtual Work Method (`L10 p6–p7`):** For any ideal inextensible string–pulley network:
  $$\sum \vec{T}\cdot\vec{x} = 0, \qquad \sum \vec{T}\cdot\vec{v} = 0, \qquad \sum \vec{T}\cdot\vec{a} = 0$$
  ($+Tv$ if $\vec{T}\parallel\vec{v}$, $-Tv$ if antiparallel, $Tv\cos\theta$ at an angle).
- **Moving Pulley Shortcut (`L10 p18`):** $\vec{v}_p = \dfrac{\vec{v}_1 + \vec{v}_2}{2}$, $\vec{a}_p = \dfrac{\vec{a}_1 + \vec{a}_2}{2}$ *(vector signs mandatory!)*.
- **Wedge Constraint (`L11 p11`):** Components of velocity and acceleration **perpendicular to the common contact surface** must match (assuming contact is maintained).

---

### **RY EXPLOSIVE — TEACHER'S SHORTCUT #3 (`L08 p26`)**
- **Source:** `Physics/Laws of Motion - Friction/Laws of Motion   Friction 08 Class Notes.pdf`, **`Page 26`** *(label: `RY Explosive.`, green box; reused `L08 p27`)*
- **Concept:** Generalized system Newton's 2nd Law when connected bodies have **different accelerations**!
- **Formula:**
  $$\vec{F}_{\text{ext}} = m_1 \vec{a}_1 + m_2 \vec{a}_2 + m_3 \vec{a}_3 + \dots$$
- **Why it works:** Summing $m_i \vec{a}_i = \vec{F}_{i,\text{ext}} + \vec{F}_{i,\text{int}}$ over all particles cancels every internal action–reaction pair ($\sum \vec{F}_{i,\text{int}} = \vec{0}$), *even when $\vec{a}_1 \neq \vec{a}_2 \neq \vec{a}_3$*!
- **Worked Question (`L08 p25–p26`, Q7):** A $5\text{ kg}$ monkey climbs UP at $3\text{ m/s}^2$, a $2\text{ kg}$ monkey climbs DOWN at $1\text{ m/s}^2$, and a $10\text{ kg}$ block hangs at rest ($a_3=0$) below them on the same vertical rope. Find ceiling tension $T_1$.
  - *Regular method (`L08 p25`):* Write 3 separate FBDs bottom-up ($T_3 = 100\text{ N} \to T_2 \to T_1$).
  - *RY Explosive (`L08 p26`):* Take upward positive: $T_1 - 170 = 5(+3) + 2(-1) + 10(0) \implies T_1 = 183\text{ N}$ in **one line**!
- **When NOT to use:** Accelerations must be measured in an **inertial (ground) frame**! If a monkey climbs *"relative to the rope"*, convert to ground-frame acceleration first.

---

## 3. Spring Force, Weighing/Spring Scales & Cutting Problems

**Sources:** `L11 p20–p25`, `L12 p4–p20`, `L13 p4–p16`

### Core Rules & Formulas
- **Hooke's Law (`L11 p20`):** $\vec{F}_s = -k\vec{x}$ (restoring, equal and opposite at both ends, `L12 p15`).
- **Cutting a Spring (`L12 p19`):** $kL = \text{constant} \implies k \propto \frac{1}{L}$. If cut into parts $L_1, L_2$: $k_1 = k_0 \frac{L_0}{L_1}$, $k_2 = k_0 \frac{L_0}{L_2}$.
- **Instrument Readings (`L12 p6, p10`):**
  - Spring balance reads **tension** ($R = T/g$ in kg-wt).
  - Weighing machine reads **normal reaction** ($R = N/g$ in kg-wt).
- **Cutting Mnemonic (`L13 p7`):**
  1. *"Jo cut gaya woh nipat gaya"* → cut string or cut spring has force $= 0$ instantaneously.
  2. *"Jo bach gaya"* → surviving **string tension can jump instantaneously**, whereas surviving **spring force is lazy (आलसी)** and **cannot change instantaneously** (it keeps its pre-cut value at $t = 0^+$!).

---

### **RY EXPLOSIVE — TEACHER'S SHORTCUT #4 (`L12 p17`)**
- **Source:** `Physics/Laws of Motion - Friction/Laws of Motion   Friction 12 - Class Notes.pdf`, **`Page 17`** *(label: `RY Explosive.`, blue box; reused `L12 p18`)*
- **Concept:** Generalized system N2L applied to **horizontal spring–string–block chains** with differing instantaneous accelerations.
- **Worked Question (`L12 p17`, Q13):** Smooth floor: `A (1 kg)` — spring ($F_s$) — `B (2 kg)` — string ($T_1$) — `C (3 kg)`. External force $9\text{ N}$ pulls `C` right; at an instant `C` has $a_C = 2\text{ m/s}^2\rightarrow$. Find $a_A$.
  - Since string `B–C` is inextensible, $a_B = a_C = 2\text{ m/s}^2\rightarrow$.
  - *RY Explosive:* $9 = 3(2) + 2(2) + 1(a_A) \implies a_A = -1\text{ m/s}^2$ ($1\text{ m/s}^2$ left!).
  - *(Check `L12 p17`: $T_1 = 3\text{ N}$, $F_s = 1\text{ N}$ compression pushing `A` left.)*
- **Re-applied (`L12 p18`, Q14):** `1 kg — spring — 2 kg — spring — 3 kg` with $F_{\text{ext}} = 0$, $a_A = 2\rightarrow, a_C = 3\rightarrow \implies 0 = 3(3) + 2a_B + 1(2) \implies a_B = -5.5\text{ m/s}^2$!

---

### **RY EXPLOSIVE — TEACHER'S SHORTCUTS #5 & #6 (`L13 p11`, TWO Clouds on One Slide)**
- **Source:** `Physics/Laws of Motion - Friction/Laws of Motion   Friction 13 - Class Notes.pdf`, **`Page 11`** *(Yellow cloud `RY Explosive → I` AND White cloud `RY Explosive → II`; standard solution `L13 p10`)*
- **Problem (`L13 p10`, Q7):** Vertical equilibrium chain: ceiling — top spring ($6Mg$) — `C (3M)` — string $T$ — `B (2M)` — lower spring ($Mg$) — `A (M)`. Cut the **lower spring** at $t = 0$. Find $a_A, a_B, a_C$ immediately after cut.
- **Shortcut #5 — `RY Explosive → I` (Combined System):**
  - Lower spring drops to $0$, so `A` falls freely ($a_A = g\downarrow$).
  - String holds `B` and `C` together (`5M` system); top spring is *lazy*, still pulling UP with $6Mg$.
  - Directly: $a_B = a_C = \dfrac{6Mg - 5Mg}{5M} = \dfrac{g}{5}\uparrow$.
- **Shortcut #6 — `RY Explosive → II` (Removed-Force Trick):**
  - Before cutting, `(C + B)` was in equilibrium: $\vec{F}_1 + \vec{F}_2 + \vec{F}_3 = \vec{0}$ (where $\vec{F}_3 = Mg\downarrow$ is the lower spring pull on `B`).
  - Cutting removes $\vec{F}_3$, leaving net force $-\vec{F}_3$! Thus immediately:
    $$\vec{a} = \frac{-\vec{F}_3}{M_{\text{sys}}} = \frac{Mg\uparrow}{5M} = \frac{g}{5}\uparrow$$
- **When NOT to use:** Only valid at $t = 0^+$ when surviving bodies stay taut together! Check whether the connecting string goes slack (if top spring were cut instead, as on `L13 p12`, check `C+B`: $5Mg + Mg = 6Mg\downarrow \implies a_B = a_C = 6g/5\downarrow$, while `A` keeps $a_A = 0$!).

---

## 4. Pseudo Force & Effective Gravity (Non-Inertial Frames)

**Sources:** `L13 p17–p22`, `L14 p11–p19`

- **Pseudo Force (`L13 p17–p19`):** Fictitious correction factor $\vec{F}_{\text{pseudo}} = -m\vec{a}_{\text{observer}}$ added **only** when working in a non-inertial frame (accelerating with $\vec{a}_0$); has **no reaction pair**.
- **Smooth Wedge / Pendulum (`L13 p22`, 14-star border):** Horizontal acceleration for zero slipping of block (or equilibrium angle $\theta$ of pendulum):
  $$a = g\tan\theta, \qquad N = \frac{mg}{\cos\theta}, \qquad F = (M+m)g\tan\theta$$
  *(Parabola wire `L14 p13`: $y=kx^2 \implies dy/dx = 2kx = a/g \implies x = \frac{a}{2gk}$.)*
- **Effective Gravity Shortcut (`L14 p17`):** ***"$a_0$ ko ulta karke 'g' mai add kar do"*** $\implies \vec{g}_{\text{eff}} = \vec{g} - \vec{a}_0$.
  - Lift going UP with $a_0$: $g_{\text{eff}} = g + a_0$.
  - Lift going DOWN with $a_0 < g$: $g_{\text{eff}} = g - a_0$.
  - **Trap (`L14 p15–p16`):** If a lift descends with $a_0 > g$, $N$ becomes negative $\implies$ block **loses contact** with the floor and falls freely at $g$!

---

## 5. Friction (Static, Kinetic, Incline, Contact Force & Two-Block)

**Sources:** `L14 p20–p22`, `L15 p4–p21`, `L16 p6–p27`, `L17 p5–p27`, `L18 p5–p43` · *Cross-chapter:* `Circular Motion 1  Class Notes.pdf` (`p4–p34`), `Circular Motion 3 Class Notes.pdf` (`p5–p24`)

### Core Laws & Definitions
- **Static Friction (`L15 p6–p7`):** Self-adjusting (*"utna lagta hai jitni zaroorat hai"*), opposes *tendency* of relative motion: $0 \le f_s \le (f_s)_{\max} = \mu_s N$. Independent of apparent contact area.
- **Kinetic Friction (`L15 p8–p9`):** Opposes **relative velocity** ($\vec{v}_{12}$): $f_k = \mu_k N$. Generally $\mu_s > \mu_k$ (explained by microscopic cold welding, `L15 p11`).
- **4-Step Algorithm (`L15 p19`):** Assume no slipping → find required $f_{\text{req}}$ → compare with $(f_s)_{\max} = \mu_s N$ → if $f_{\text{req}} \le \mu_s N$, stays static with $f = f_{\text{req}}$; else slips with $f_k = \mu_k N$!
- **Net Contact Force & Angle of Friction (`L18 p20`):** $R = \sqrt{N^2 + f^2}$, $R_{\max} = N\sqrt{1+\mu_s^2}$; $\tan\lambda = f/N$, $\lambda_{\max} = \tan^{-1}(\mu_s)$ (*"chalne ki kagaar par"*).
- **Angle of Repose (`L17 p21–p23`):** $\tan\theta_R = \mu_s$ (independent of mass!). $\theta \le \theta_R \implies f_s = mg\sin\theta$ (rest); $\theta > \theta_R \implies a = g(\sin\theta - \mu_k\cos\theta)$.
- **Pulling vs Pushing (`L16 p20`):** *"Pulling is easier than pushing"* — pulling reduces normal force $N = mg - F\sin\theta$, pushing increases $N = mg + F\sin\theta$.
- **Minimum Horizontal-Surface Force (`L17 p10–p11`, ★-border):**
  $$F_{\min} = \frac{\mu_s Mg}{\sqrt{1 + \mu_s^2}} \quad \text{at } \tan\theta = \mu_s$$
  *(Trap: students write $\mu_s Mg$ — e.g. $75\text{ N}$ crossed out vs true $60\text{ N}$ at $37^\circ$!)*
- **Rough Incline Force Range (`L18 p6`, ★★★★★ `Karela juice`):** For a block at rest on an incline with $\theta > \theta_R$, parallel-up force $F$ keeps it stationary iff:
  $$mg(\sin\theta - \mu_s\cos\theta) \le F \le mg(\sin\theta + \mu_s\cos\theta)$$
  At the midpoint $F = mg\sin\theta$, friction $f = 0$!
- **Hanging Chain (`L18 p13`, `Circ 01 p9` [JEE Main 2022]):** Max fraction hanging off a rough table: $\mu_s = \frac{l}{L - l} \iff \frac{l}{L} = \frac{\mu_s}{1 + \mu_s}$.
- **Two-Block Rule (`L18 p23`):** *"Friction chahta hai 2 surface saath saath rahe"* — first assume common acceleration $a_{\text{com}}$, compute internal static friction required on the *unpulled* block, compare against $\mu_s N$ between the blocks.
