# Work, Energy and Power — Short Notes

> **Subject:** Physics (Class 11 / JEE — Arjuna JEE 2.0 2027, Rahul Yadav / RY Sir)  
> **Primary Source PDFs:**
> - `Physics/Work, Energy and Power/Work, Energy and Power 1 Class Notes .pdf` (26 pages — **note trailing space before `.pdf`!**)
> - `Physics/Work, Energy and Power/Work, Energy and Power 2 Class Notes.pdf` (22 pages)
> - `Physics/Work, Energy and Power/Work, Energy and Power 3 _ Class Notes.pdf` (16 pages)
> - `Physics/Work, Energy and Power/Work, Energy and Power 4 Class Notes.pdf` (21 pages)
> - `Physics/Work, Energy and Power/Work, Energy and Power 5 Class Notes.pdf` (24 pages)
> - `Physics/Work, Energy and Power/Work, Energy and Power 6 _ Class Notes.pdf` (32 pages)
> - `Physics/Work, Energy and Power/Work, Energy and Power 7 _ Class Notes.pdf` (29 pages)
> - `Physics/Work, Energy and Power/Work, Energy and Power 08 Class Notes.pdf` (35 pages)
> - `Physics/Work, Energy and Power/Work, Energy and Power 9 Class Notes.pdf` (39 pages)
> - `Physics/Work, Energy and Power/Work, Energy and Power 10 Class Notes.pdf` (27 pages)
> - `Physics/Work, Energy and Power/Work, Energy and Power 11 Class Notes.pdf` (33 pages)
> - `Physics/Work, Energy and Power/Work, Energy and Power 12 Class Notes.pdf` (29 pages)
> - `Physics/Work, Energy and Power/PRO 06  Work, Energy and Power.pdf` (30 pages — double space after `06`)
> - `Physics/Work, Energy and Power/Top Relevant PYQ's of JEE Mains  Work, Energy and Power.pdf` (36 pages — double space after `Mains`)
>
> **Cross-Chapter Links:**
> - `Work, Energy and Power 1 Class Notes .pdf` (`p3–p21`, `p24`): Heavily **Circular Motion** (curvilinear $a_t/a_n$, projectile ROC, and **`M II RY Explosive`** on **`p17`**!). Work formally begins on `p22`.
> - `Work, Energy and Power 3 _ Class Notes.pdf` (`p7`): Cross-chapter **Friction** pulling-angle shortcut $F_{\min} = \mu mg / \sqrt{1+\mu^2}$.
> - `Work, Energy and Power 10 Class Notes.pdf` (`p11`): Uses **Centre of Mass (COM)** of hanging uniform chain.
> - `Physics/Center of Mass and System of Particles/Centre of Mass And System of Particles 1 _ Class Notes.pdf` (`p1–p6`): **WEP potential-energy graph review** ($U = 15 + (x-3)^2$, circular orbit $U = -k/(2r^2)$ JEE Main 2018 — solving `WEP L11 HW01–HW03`).
>
> **RY Explosive / Exclusive Scan:** **Exactly 1 explicit `RY Explosive` slide** across all 12 lectures (333 pages): **`Work, Energy and Power 1 Class Notes .pdf`, `p17` (`(M II) RY Explosive`)**. Also **1 explicit pink-cloud `V.V.I.`** (`L07 p18`) and **1 red-hearts banner rule** (`L03 p09`).

---

## 1. ⚡ `RY EXPLOSIVE — TEACHER'S SHORTCUT` (Curvilinear Motion & Radius of Curvature)

**Sources:** `Work, Energy and Power 1 Class Notes .pdf` (`p6–p21`, specifically **`p16–p17`**)  
*(Cross-chapter to Circular Motion — see cross-reference in `Circular Motion Short Notes.md`.)*

### Curvilinear Decomposition & ROC Fundamentals (`L01 p6, p12–p15`)
- For arbitrary $\vec{a}$ and $\vec{v}$:
  $$a_t = a\cos\theta = \frac{\vec{a}\cdot\vec{v}}{v}, \qquad \vec{a}_t = \left(\frac{\vec{a}\cdot\vec{v}}{v^2}\right)\vec{v}, \qquad a_n = a\sin\theta = \sqrt{a^2 - a_t^2}, \qquad \vec{a}_n = \vec{a} - \vec{a}_t$$
- **Radius of Curvature (ROC):** Purely geometric curve property ($\infty$ for straight line, smaller for sharper turn; SI unit: **`m`**):
  $$\text{ROC} = \frac{v^2}{a_N} = \frac{\left[1 + \left(\dfrac{dy}{dx}\right)^2\right]^{3/2}}{\left|\dfrac{d^2y}{dx^2}\right|}$$
  *(Note: slide `L01 p16` omits absolute-value bars around $d^2y/dx^2$ — **always take $|d^2y/dx^2|$** for concave-down curves!)*
- **Projectile ROC (`L01 p13, p15`):**
  - Topmost point (minimum ROC): $R_{\min} = \dfrac{v_x^2}{g} = \dfrac{u^2\cos^2\theta}{g}$.
  - General point where velocity makes angle $\alpha$ with horizontal: $\text{ROC} = \dfrac{u^2\cos^2\theta}{g\cos^3\alpha} = \dfrac{R_{\min}}{\cos^3\alpha}$.

### **`M II RY Explosive` — Geometry-First Reverse-Solve Shortcut (`Work, Energy and Power 1 Class Notes .pdf`, `p17`)**

**Worked Problem (`L01 p16`, Q.9):** *"An insect is moving on parabolic path $y = 2x^2$ with constant speed of $20\text{ m/s}$. Find: (a) Acceleration when particle crosses origin, (b) ROC."*

| Step | Conventional Method I (`L01 p16` — Time Derivatives) | **`(M II) RY Explosive`** (`L01 p17` — Geometry First!) |
|---|---|---|
| **1** | Differentiate $y = 2x^2$ w.r.t. time $t$: $\frac{dy}{dt} = 4x\frac{dx}{dt} \implies v_y = 4xv_x$ | Compute **spatial** derivatives directly (no time!): $\frac{dy}{dx} = 4x \xrightarrow{x=0} 0$, $\frac{d^2y}{dx^2} = 4$ |
| **2** | Differentiate again w.r.t. $t$: $a_y = 4\left(x a_x + v_x^2\right)$; at $(0,0)$ with $v_x = 20\text{ m/s}$: $a_y = 4(20)^2 = 1600\text{ m/s}^2$ | Plug into geometric ROC formula: $\text{ROC} = \dfrac{[1 + 0^2]^{3/2}}{4} = \dfrac{1}{4}\text{ m}$ |
| **3** | Compute $\text{ROC} = \dfrac{v^2}{a_N} = \dfrac{20\times 20}{1600} = \dfrac{1}{4}\text{ m}$ | **Reverse-solve $a_N$ directly:** $a_N = \dfrac{v^2}{\text{ROC}} = \dfrac{20\times 20}{1/4} = 1600\text{ m/s}^2$ |

- **Conditions & Validity:**
  - Instantly finds **normal acceleration $a_N$** for *any* trajectory $y = f(x)$ at known speed $v$ without differentiating w.r.t. time.
  - Gives **total acceleration $a = a_N$** specifically when **speed is constant** ($a_t = 0$) or at a speed extremum.

---

## 2. Calculation of Work (Constant, Variable, Spring, Friction, Tension & Graphs)

**Sources:** `Work, Energy and Power 1 Class Notes .pdf` (`p22–p23`), `L02` (`p3–p16`), `L03` (`p3–p14`), `L04` (`p4–p19`), `L05` (`p4–p18`), `L06` (`p15–p18`), `L10` (`p11`)

### Core Definition & Zero-Work Traps
$$dW = \vec{F}\cdot d\vec{s} = F\,ds\cos\theta, \qquad W = \int \vec{F}\cdot d\vec{s}$$
- **$d\vec{s}$** = displacement of the **point of application of force** (NOT necessarily center of mass!).
- Scalar; SI unit **Joule (`J = N·m`)**, CGS **erg** ($1\text{ J} = 10^7\text{ erg}$), dimension `[ML²T⁻²]`.
- Acute $\theta \implies W > 0$ (*system ko energy dai raha hai*); obtuse $\theta \implies W < 0$ (*system sai energy lai raha hai*); $\theta = 90^\circ \implies W = 0$ (`L02 p4, p12`).
- **Zero-Work Conceptual Traps (`L01 p23`, `L02 p3, p5`):**
  - Billu walking 5 km (`L02 p3`): $W_{\text{friction on Billu}} = 0$ (foot point of application instantaneously at rest!). Tiredness comes from **internal muscle work**.
  - Pushing rigid wall / climbing stairs (`W_stairs on Billu = 0`) / hinged pivot reaction: $d\vec{s} = 0 \implies W = 0$.
  - **Centripetal force:** $\vec{F}_c \perp d\vec{s}$ always $\implies W_{F_c} = 0$ (`L02 p5`).

### Constant Force & Key System Rules
- **Vector / Projection Shortcut (`L02 p10`):** $W = \vec{F}\cdot(\vec{r}_f - \vec{r}_i) = F_\parallel s = F s_\parallel$. Constant forces are **path-independent** and do **zero work on any closed path** ($\oint \vec{F}\cdot d\vec{s} = 0$, `L04 p4`).
- **Gravity:** $W_g = \pm mg\,d_v$ (down $+\text{ve}$, up $-\text{ve}$; depends only on vertical drop/rise $d_v$).
  - Uniform cable $(M, L)$ with $1/n$ hanging lifted to table (`WEP PYQ Work Q2`): $W_{\text{ext}} = \left(\frac{M}{n}\right)g\left(\frac{L}{2n}\right) = \dfrac{MgL}{2n^2}$.
  - Uniform chain $(M, L)$ with $L/3$ hanging sliding completely off smooth table (`L10 p11`, **COM used!**): COM drops from $L/6$ to $L/2$ below table $\implies W_g = -\Delta U = \dfrac{4}{9}mgL$, $v^2 = \dfrac{8}{9}gL$.
- **Cross-Chapter Friction Shortcut (`L03 p07`, JEE Mains):** Minimum force to pull mass $m$ on rough flat surface ($\mu$):
  $$F_{\min} = \frac{\mu mg}{\sqrt{1 + \mu^2}} \quad \text{at } \tan\theta = \mu \qquad (\text{NOT } \mu mg!)$$
- **❤️ Red-Hearts Banner Rule (`L03 p09` — *"Dharti maa (chor), Tension (chor)"*):**
  $$\text{\textbf{Work done by Tension force on whole system is always zero: }} \sum \vec{T}\cdot\vec{x} = 0$$
  *(e.g., 2 kg & 3 kg Atwood: $W_{T(A)} = +96\text{ J}$, $W_{T(B)} = -96\text{ J} \implies W_{T,\text{net}} = 0$!)*
- **Static vs Kinetic Friction on Whole System (`L03 p12, p14`, `L12 p21`):**
  - **Static friction:** Total work on **whole system = 0 always** (on a *single* body it can be $+\text{ve}$, $-\text{ve}$, or $0$!).
  - **Kinetic friction:** Total work on **whole system = $-f_k L_{\text{rel}} < 0$ always** (where $L_{\text{rel}}$ is relative slip distance — energy dissipated as heat!).

### Variable Force, Spring, Rough Curve & Graphs
- **Variable force:** $W = \int_{x_i}^{x_f} F_x\,dx + \int_{y_i}^{y_f} F_y\,dy + \int_{z_i}^{z_f} F_z\,dz$.
  - **Trap (`L04 p13`):** Never write $\int y\,dx = y^2/2$! Substitute path relation (e.g. $y = x^2$) first.
  - **Exact-Differential Shortcut (`L05 p05`, `L11 p10`):** $\int (y\,dx + x\,dy) = \int d(xy) = [xy]_{x_i y_i}^{x_f y_f}$ (no path needed!).
- **Spring force:** $F_s = -kx \implies W_{sp} = -\dfrac{k}{2}(x_f^2 - x_i^2) = \dfrac{k}{2}(x_i^2 - x_f^2)$, where $x_i, x_f$ are measured strictly from **Natural Length Position (NLP)** (`L05 p7`).
- **Tangential force (const mag):** $W = \pm F L$ ($L =$ arc/path length, `L05 p12`).
- **Rough Incline & General Rough Curved Track (`L05 p13`, `L06 p15`):** Moving **slowly** with tangential pulling force:
  $$W_{fr} = -\mu_k mg H\cot\theta = -\mu_k mg B = -\mu_k mg L_{\text{horizontal}}$$
- **Graph Area Trap (`L05 p17`):**
  - Area under **$F$-$x$** graph $= W = \Delta KE$.
  - Area under **$F$-$t$** graph $= \Delta p = m(v_f - v_i)$ (impulse — then compute $\Delta KE = \frac{p_f^2 - p_i^2}{2m}$!).

---

## 3. Work-Energy Theorem (WET), `V.V.I.` Spring Overshoot, Internal Forces & Non-Inertial Frame

**Sources:** `L05` (`p19–p22`), `L06` (`p3–p19`), `L07` (`p14–p27`), `L12` (`p18–p28`)

### WET Forms
- **Single particle (`L05 p19`):** $W_{\text{all (ext)}} = \Delta KE = \frac{1}{2}m(v_f^2 - v_i^2)$; $KE = \frac{p^2}{2m}$.
- **System of particles (`L05 p22`):** $W_{\text{net}} = W_{\text{ext}} + W_{\text{int}} = \Delta KE_{\text{sys}}$ (includes conservative, non-conservative, internal, external, real, pseudo forces).
- **Non-inertial frame (`L12 p28`):** Add pseudo-force work: $W_{\text{real}} + W_{\text{pseudo}} = \Delta KE_{\text{frame}}$.

### Mean vs Extreme Position & Pink-Cloud **`V.V.I.`** Shortcut (`L07 p15, p18–p19, p21`)
- **Mean Position (MP):** $F_{\text{net}} = 0 \implies a = 0 \implies$ **$v_{\max}$**. **Extreme Position (EP):** $v = 0 \implies$ **$a_{\max}$** (`L07 p15`).
- **Pink Cloud `V.V.I.` (`L07 p18`) — Horizontal spring pulled from NLP by constant $F_0$:**
  - $x_M = \dfrac{F_0}{k}$, $\quad x_E = \dfrac{2F_0}{k}$, $\quad v_C = v_{\max} = \dfrac{F_0}{\sqrt{mk}}$ *(WET from A→C)*, $\quad$ **Spring force range: $F_s \in [0, 2F_0]$!**
- **6-Star Vertical Spring Analog (`L07 p19`, released from NLP):**
  - $x_M = \dfrac{mg}{k}$, $\quad x_E = \dfrac{2mg}{k}$, $\quad v_{\max} = g\sqrt{\dfrac{m}{k}}$.
- **Lift-Off Trap — String vs Spring (`L07 p21`):** Sudden release of hanging mass $M$ to *just lift* mass $m = 10\text{ kg}$ resting on ground:
  - **String:** needs $M = m = 10\text{ kg}$ ($T = Mg = mg$).
  - **Spring:** needs **$M = m/2 = 5\text{ kg}$** (because $F_{s,\max} = 2F_0 = 2Mg = mg$!).
- **Chain Sliding on Rough Table (`L07 p27`):** Uniform chain $(M, L)$ with $2L/3$ on rough table ($\mu$): $W_{fr} = -\dfrac{2}{9}\mu mgL$.

### Work Done by Internal Forces (`L12 p18–p22`)
- For an action-reaction pair ($\vec{F}_1 = -\vec{F}_2$):
  $$dW_{\text{int}} = \vec{F}_1\cdot d\vec{s}_{12} \qquad \text{(\textbf{independent of reference frame!})}$$
  - If $(d\vec{s}_{12})_\parallel = 0 \implies dW_{\text{int}} = 0$ (e.g., inextensible string tension `L12 p20`, static friction `L12 p21`, smooth wedge-block normal reaction `L12 p22`).
  - Kinetic friction: $W_1 + W_2 = -f_k L_{\text{rel}} < 0$ always (`L12 p21`).

---

## 4. Conservative Forces, Potential Energy, Equilibrium & $U$-$x$ Graphs

**Sources:** `L09` (`p30–p36`), `L10` (`p3–p25`), `L11` (`p4–p32`), cross-chapter `Centre of Mass And System of Particles 1 _ Class Notes.pdf` (`p1–p6`)

### Conservative Forces & Curl Condition (`L09 p30–p35`)
- Closed-path work $= 0$ ($\oint \vec{F}\cdot d\vec{s} = 0$); path-independent (e.g. gravity, spring, constant force, Coulomb/central forces).
- **Curl test (necessary & sufficient in simply connected region):**
  $$\frac{\partial F_x}{\partial y} = \frac{\partial F_y}{\partial x}, \qquad \frac{\partial F_y}{\partial z} = \frac{\partial F_z}{\partial y}, \qquad \frac{\partial F_z}{\partial x} = \frac{\partial F_x}{\partial z}$$

### Potential Energy ($U$) & Force Relation (`L10 p5–p21`)
- Defined **ONLY for conservative forces**; **system property** (not single-particle!); scalar (`J`, `[ML²T⁻²]`).
- $\Delta U = U_f - U_i = -W_{CF}$ *(positive $W_{CF} \implies PE \downarrow$; negative $W_{CF} \implies PE \uparrow$)*.
- **Standard PEs:** Uniform vertical rod on ground $U = \frac{mgL}{2}$ (`L10 p10`); Spring $U = \frac{1}{2}kx^2$ (ref NLP, `L10 p12`).
- **Gradient relation (`L10 p15, p21`):**
  $$\vec{F} = -\frac{\partial U}{\partial x}\hat{i} - \frac{\partial U}{\partial y}\hat{j} - \frac{\partial U}{\partial z}\hat{k}, \qquad F_x = -\frac{dU}{dx} = -(\text{slope of } U\text{-}x\text{ curve})$$
- **Molecular / Lennard-Jones Potential (`L10 p23`, `L11 p4`, `WEP PYQ PE Q1`):** $U(r) = \frac{B}{r^{12}} - \frac{A}{r^6} \implies$ equilibrium at $r_0 = \left(\frac{2B}{A}\right)^{1/6}$, minimum $U(r_0) = -\frac{A^2}{4B}$.

### Equilibrium Summary Table (`L11 p11–p16`)

| Quantity | **Stable** (Bowl / Valley) | **Unstable** (Hilltop) | **Neutral** (Flat) |
|---|---|---|---|
| $F$ | $0$ | $0$ | $0$ |
| $dF/dx$ | $< 0$ | $> 0$ | $0$ |
| $dU/dx$ (slope) | $0$ | $0$ | $0$ |
| $d^2U/dx^2$ (concavity) | $> 0$ (**local min** of $U$, happy `U`) | $< 0$ (**local max** of $U$, sad `∩`) | $0$ (flat $U$) |

### Mechanical Energy Conservation & Allowed / Forbidden Regions (`L11 p24–p29`, `COM 01 p1–p6`)
- $ME = KE + PE$; $\Delta ME = W_{\text{ext}} + W_{\text{int (NC)}}$. Conserved when non-conservative & external work $= 0$.
- **Graph Rules (`L11 p27` boxed):**
  - **$ME = PE \implies KE = 0 \implies$ Turning Point (instantaneous rest)**.
  - **$ME \ge PE \implies KE \ge 0 \implies$ Allowed Region** ($ME < PE$ is **Forbidden** since $KE$ cannot be negative!).
  - Particle has **max $KE$ / max speed** at the **minimum of $U(x)$**.
- **Cross-Chapter Link:** `Centre of Mass And System of Particles 1 _ Class Notes.pdf` (`p1–p6`) solves `L11 HW01–HW03`, including circular orbit $U = -\frac{k}{2r^2}$ (JEE Main 2018) and $U = 15 + (x-3)^2$.

---

## 5. Power & Constant-Power Scaling

**Sources:** `Work, Energy and Power 12 Class Notes.pdf` (`p3–p17`), `Top Relevant PYQ's of JEE Mains  Work, Energy and Power.pdf` (`p23–p29`)

- Scalar; SI unit **Watt (`W = J/s`)**, dimension `[ML²T⁻³]`, **`1 HP = 746 W`**.
- **Average vs Instantaneous:** $\langle P\rangle = \dfrac{W_{\text{total}}}{t_{\text{total}}}$; $\quad P = \dfrac{dW}{dt} = \vec{F}\cdot\vec{v} = Fv\cos\theta = F_\parallel v = F v_\parallel$.
- **3-Star Constant-Power $P_0$ Scaling (`L12 p11–p13`, JEE Main 2021):** From rest ($P_0 = mv\,dv/dt = mv^2\,dv/dx$):
  $$v = \sqrt{\frac{2P_0}{m}}\,t^{1/2} \;\;(v \propto t^{1/2}), \qquad v = \left(\frac{3P_0}{m}\right)^{1/3} x^{1/3} \;\;(v \propto x^{1/3}), \qquad x = \sqrt{\frac{8P_0}{9m}}\,t^{3/2} \;\;(x \propto t^{3/2})$$
  *(Note: acceleration decreases as $a = P_0/(mv) \propto t^{-1/2}$!)*
- **Graph-Area Shortcuts (`L12 p15`):**
  $$\text{Area under } P\text{-}t = W = \frac{1}{2}m\left(v_2^2 - v_1^2\right), \qquad \text{Area under } P\text{-}x = \int P\,dx = \frac{1}{3}m\left(v_2^3 - v_1^3\right)$$

---

## 6. Vertical Circular Motion (VCM)

**Sources:** `Work, Energy and Power 08 Class Notes.pdf` (`p4–p20`), `Work, Energy and Power 9 Class Notes.pdf` (`p4–p29`)

### Core Equations ($\theta$ measured from **lowest point** unless stated)
$$T_\theta - mg\cos\theta = \frac{mv_\theta^2}{L}, \qquad a_t = g\sin\theta, \qquad a_c = \frac{v_\theta^2}{L}, \qquad v_\theta^2 = v_A^2 - 2gL(1 - \cos\theta)$$
- **Tension Difference Rule (`L08 p08`, pink box):** For *any* complete vertical circle ($v_A \ge \sqrt{5gL}$):
  $$T_{\max} - T_{\min} = T_{\text{bottom}} - T_{\text{top}} = 6mg \qquad (\text{independent of } L \text{ and } v_A!)$$
  *(Contrast: if whirled at **uniform speed**, $T_{\text{bottom}} - T_{\text{top}} = 2mg$ — `WEP PYQ VCM Q4`!)*

### Complete 4-Case Minimum Speed Comparison (`L08 p12, p16–p17`)

| Constraint | Top Condition | Minimum Speed at Bottom $v_{\min}$ | Min Drop Height (from rest) |
|---|---|---|---|
| **String** (massless) | $T_{\text{top}} \ge 0 \implies v_{\text{top}} = \sqrt{gL}$ | $\sqrt{5gL}$ | $H_{\min} = \dfrac{5R}{2}$ (track) |
| **Smooth Circular Track** | $N_{\text{top}} \ge 0 \implies v_{\text{top}} = \sqrt{gR}$ | $\sqrt{5gR}$ | $H_{\min} = \dfrac{5R}{2}$ |
| **Massless Rigid Rod** | $v_{\text{top}} = 0$ (rod pushes!) | $\sqrt{4gL} = 2\sqrt{gL}$ | — |
| **Thin Tube / Thin Wire (Ring/Bead)** | $v_{\text{top}} = 0$ (outer wall / wire holds!) | $\sqrt{4gR} = 2\sqrt{gR}$ | $H_{\min} = 2R$ |

- **String Motion Regimes (`L08 p13–p14`):**
  1. $v_A \le \sqrt{2gL}$: **Oscillates** (never crosses horizontal level).
  2. $v_A \ge \sqrt{5gL}$: **Complete vertical circle**.
  3. $\sqrt{2gL} < v_A < \sqrt{5gL}$: **Leaves circle (slacks)** in upper half and becomes projectile! Angle $\theta$ **from upward vertical** where $T = 0$:
     $$\cos\theta = \frac{v_A^2 - 2gL}{3gL}$$
- **Normal Contact Switch (`L09 p29`):** Inside a thin tube/wire with $v_A = \sqrt{4gR}$, normal force switches from **inner surface** to **outer surface** at $\cos\theta = 2/3$ (from upward vertical).
- **Smooth Hemisphere Break-Contact (`L09 p22–p23`, height $H$ above center):**
  - Slight push ($v_0 \approx 0$): **$\cos\theta = \dfrac{2}{3}$, $H = \dfrac{2R}{3}$**.
  - Finite launch speed $v_0$ at top: $\cos\theta = \dfrac{2}{3} + \dfrac{v_0^2}{3gR}$ (e.g., $v_0 = \sqrt{Rg/2} \implies \cos\theta = 5/6, H = 5R/6$).
- **Pendulum Cut Max Horizontal Distance (`L09 p17–p18`, `★★★`):** $R = 4L\sin\theta\cos^2\theta \implies$ maximized at $\tan\theta = \dfrac{1}{\sqrt{2}}$.

---

## 7. Confusable Pairs & High-Frequency Traps

| Pair / Trap | Correct Fact | Source |
|---|---|---|
| $F$-$x$ area vs $F$-$t$ area | $F$-$x$ = Work ($\Delta KE$); $F$-$t$ = Impulse ($\Delta p$). | `L05 p17` |
| $P$-$t$ area vs $P$-$x$ area | $P$-$t$ = $\frac{1}{2}m(v_2^2 - v_1^2)$; $P$-$x$ = $\frac{1}{3}m(v_2^3 - v_1^3)$. | `L12 p15` |
| String vs Spring lift-off | Sudden release of $M$ to lift $m$: String $M = m$; Spring $M = m/2$ ($F_{s,\max} = 2Mg$). | `L07 p21` |
| $W_{f_s,\text{sys}}$ vs $W_{f_k,\text{sys}}$ | Static $= 0$ (whole sys); Kinetic $= -f_k L_{\text{rel}} < 0$ (whole sys). Single body $W_{f_s}$ can be $+/-/0$! | `L03 p12, p14`, `L12 p19` |
| $\int y\,dx$ trap | NEVER $= y^2/2$! Substitute curve equation $y(x)$ first. | `L04 p13` |
| Track/String vs Tube/Wire/Rod | $\sqrt{5gR}$ (cannot push) vs $\sqrt{4gR}$ (can support from zero speed!). | `L08 p16–p17` |
| $T_{\max}-T_{\min}$: free vs uniform VCM | Free under gravity $= 6mg$; constant speed $= 2mg$. | `L08 p08`, `PYQ VCM Q4` |
| $dU/dx = 0$ equilibrium | Zero slope only guarantees $F = 0$. Check $d^2U/dx^2 > 0$ for **stable**! | `L11 p16` |
| Constant power acceleration | $v \propto t^{1/2}$, $x \propto t^{3/2}$, $a \propto t^{-1/2}$ (NOT constant $a$!). | `L12 p11` |

---

## 8. Key Worked Examples (with Exact Source Attribution)

1. **`M II RY Explosive` ROC (`Work, Energy and Power 1 Class Notes .pdf`, `p16–p17`):** $y = 2x^2$, constant $v = 20\text{ m/s}$ → at origin $y'=0, y''=4 \implies \text{ROC} = 1/4\text{ m} \implies a_N = v^2/\text{ROC} = 1600\text{ m/s}^2$.
2. **Exact-Differential Work (`Work, Energy and Power 5 Class Notes.pdf`, `p5`, Q.2):** $\vec{F} = y\hat{i} + x\hat{j}$ from $(2,3) \to (3,4)$: $W = \int d(xy) = [xy]_6^{12} = 6\text{ J}$.
3. **Pulling Force on Rough Floor (`Work, Energy and Power 3 _ Class Notes.pdf`, `p7`, Q.5, JEE Mains):** $m = 1/3\text{ kg}$, $\mu = 0.75 = 3/4$, $d = 5\text{ m}$. $F_{\min} = \frac{\mu mg}{\sqrt{1+\mu^2}} = \frac{(3/4)(10/3)}{5/4} = 2\text{ N}$ at $\theta = 37^\circ \implies W = 2\times 5\cos 37^\circ = 8\text{ J}$ (trap $\mu mg \to 12.5\text{ J}$!).
4. **`V.V.I.` Horizontal Spring Overshoot (`Work, Energy and Power 7 _ Class Notes.pdf`, `p18`, Q.2):** Constant $F_0$ pulls block from rest at NLP: $x_M = F_0/k$, $x_E = 2F_0/k$, $v_{\max} = F_0/\sqrt{mk}$, $F_s \in [0, 2F_0]$.
5. **$P$-$x$ Trapezium Shortcut (`Work, Energy and Power 12 Class Notes.pdf`, `p15`, Q.11):** $m = 10/7\text{ kg}$, $v_1 = 1\text{ m/s}$, area $= 30 \implies 30 = \frac{1}{3}\cdot\frac{10}{7}(v_2^3 - 1) \implies v_2^3 = 64 \implies v_2 = 4\text{ m/s}$.
6. **String Slacking & Projectile Apex (`Work, Energy and Power 9 Class Notes.pdf`, `p27`, Q.7):** $v_A = \sqrt{4gL} \implies$ slacks at $\cos\theta = \frac{4-2}{3} = \frac{2}{3}$, $v_B = \sqrt{\frac{2}{3}gL}$, $v_y = v_B\sin\theta = \sqrt{\frac{10}{27}gL}$, max height above $O = \frac{2L}{3} + \frac{5L}{27} = \frac{23L}{27}$.
7. **Non-Inertial Frame WET (`Work, Energy and Power 12 Class Notes.pdf`, `p28`, Q.20):** Smooth semicircular track radius $R$ on wedge accelerating at $a_0$; pseudo force gives $-mgR + ma_0 R = 0 \implies a_0 = g$.
