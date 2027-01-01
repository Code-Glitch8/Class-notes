# Circular Motion — Short Notes

> **Subject:** Physics (Class 11 / JEE — Arjuna JEE 2.0 2027, Rahul Yadav / RY Sir)  
> **Primary Source PDFs:**
> - `Physics/Circular Motion/Circular Motion 1  Class Notes.pdf` (43 pages; `p35–p41` Circular Motion intro)
> - `Physics/Circular Motion/Circular Motion 2 Class Notes.pdf` (19 pages)
> - `Physics/Circular Motion/Circular Motion 3 Class Notes.pdf` (45 pages; `p25–p42` Circular Motion kinematics)
> - `Physics/Circular Motion/Circular motion 04 class notes.pdf` (34 pages)
> - `Physics/Circular Motion/Circular Motion 5 _ Class Notes.pdf` (27 pages)
> - `Physics/Circular Motion/Circular Motion 6  Class Notes.pdf` (22 pages)
> - `Physics/Circular Motion/Circular Motion 7 Class Notes.pdf` (37 pages)
> - `Physics/Circular Motion/Circular Motion 8 _ Class Notes.pdf` (37 pages)
> - `Physics/Circular Motion/Circular Motion 9 Class Notes.pdf` (22 pages)
> - `Physics/Circular Motion/PRO 05 Circular Motion.pdf` (15 pages)
> - `Physics/Circular Motion/Top Relevant PYQ's of JEE Mains  Circular Motion.pdf` (17 pages)
>
> **Cross-Chapter Coverage Warnings:**
> - `Circular Motion 1  Class Notes.pdf` (`p1–p34`) and `Circular Motion 3 Class Notes.pdf` (`p1–p24`) cover **Friction / Block-on-block / Inclined-plane friction** (continuation from NLM/Friction, not Circular Motion).
> - `Physics/Work, Energy and Power/Work, Energy and Power 1 Class Notes .pdf` (`p3–p21`, `p24`) is heavily **Circular Motion** (curvilinear $a_t/a_n$, projectile ROC, JEE Main 2019/2021 Circular Motion PYQs, and the **`M II RY Explosive`** ROC shortcut on **`p17`**).
> - **Vertical Circular Motion (VCM)** is taught inside `Work, Energy and Power 08 Class Notes.pdf` and `Work, Energy and Power 9 Class Notes.pdf` — see `Work, Energy and Power Short Notes.md`.
>
> **RY Explosive / Exclusive Scan:** **0 occurrences** inside `Physics/Circular Motion/*.pdf`. **1 cross-chapter occurrence** found in `Physics/Work, Energy and Power/Work, Energy and Power 1 Class Notes .pdf` (**`p17`** — reproduced concisely in Section 3 below and documented in full in `Work, Energy and Power Short Notes.md`).

---

## 1. Kinematics of Circular Motion (Angular Variables & Graphs)

**Sources:** `Circular Motion 1  Class Notes.pdf` (`p35–p41`), `Circular Motion 2 Class Notes.pdf` (`p1–p19`), `Circular Motion 3 Class Notes.pdf` (`p25–p42`)

### Core Variables & Axial Vector Nature
- **Angular position / displacement ($\theta$, $\Delta\vec{\theta}$):** Ratio of arc length to radius; **dimensionless** (`[M⁰L⁰T⁰]`), SI unit **radian (`rad`)**. Infinitesimal angular displacement $d\vec{\theta}$ is an **axial vector** (direction by Right-Hand Thumb Rule along axis of rotation). *Note: finite angular displacement is NOT a vector because it fails commutative addition.*
  $$\theta = \frac{\ell}{R} \qquad (1\text{ rev} = 2\pi\text{ rad} = 360^\circ)$$
- **Angular velocity ($\vec{\omega}$):** Axial vector along axis of rotation; SI unit **`rad/s`**, dimension `[T⁻¹]`.
  $$\omega_{\text{avg}} = \frac{\Delta\theta}{\Delta t}, \qquad \omega = \frac{d\theta}{dt}, \qquad \omega = 2\pi f = \frac{2\pi}{T}$$
  - **Clock Hands Reference (`Circ 02 p13`):**
    | Hand | Time Period $T$ | Angular Speed $\omega = 2\pi/T$ |
    |---|---|---|
    | Second hand | $60\text{ s}$ | $\frac{\pi}{30}\text{ rad/s}$ |
    | Minute hand | $3600\text{ s}$ | $\frac{\pi}{1800}\text{ rad/s}$ |
    | Hour hand | $43200\text{ s}$ | $\frac{\pi}{21600}\text{ rad/s}$ |
- **Angular acceleration ($\vec{\alpha}$):** Axial vector; SI unit **`rad/s²`**, dimension `[T⁻²]`.
  $$\alpha_{\text{avg}} = \frac{\Delta\omega}{\Delta t}, \qquad \alpha = \frac{d\omega}{dt} = \frac{d^2\theta}{dt^2} = \omega\frac{d\omega}{d\theta}$$
  - **Speeding up vs Slowing down (`Circ 02 p15`):** $\vec{\omega} \parallel \vec{\alpha}$ ($\vec{\omega}\cdot\vec{\alpha} > 0$) → **speeding up**; $\vec{\omega}$ antiparallel to $\vec{\alpha}$ ($\vec{\omega}\cdot\vec{\alpha} < 0$) → **slowing down**.

### Equations of Circular Motion: Constant vs Variable $\alpha$ (`Circ 02 p17`, `Circ 03 p28–p29`)

| Linear (Constant $a$) | Angular (Constant $\alpha$) | Variable $\alpha$ (Calculus) |
|---|---|---|
| $v = u + at$ | $\omega_f = \omega_i + \alpha t$ | $\omega_2 - \omega_1 = \int_{t_1}^{t_2} \alpha\,dt$ |
| $s = ut + \frac{1}{2}at^2$ | $\theta = \omega_i t + \frac{1}{2}\alpha t^2$ | $\theta_2 - \theta_1 = \int_{t_1}^{t_2} \omega\,dt$ |
| $v^2 = u^2 + 2as$ | $\omega_f^2 = \omega_i^2 + 2\alpha\theta$ | $\dfrac{\omega_2^2 - \omega_1^2}{2} = \int_{\theta_1}^{\theta_2} \alpha\,d\theta$ |
| $s = \left(\frac{u+v}{2}\right)t$ | $\theta = \left(\frac{\omega_i+\omega_f}{2}\right)t$ | $N_{\text{rev}} = \dfrac{\text{angular distance}}{2\pi}$ |

- **RPM conversion:** $N\text{ rpm} \implies f = \frac{N}{60}\text{ rps} \implies \omega = \frac{2\pi N}{60}\text{ rad/s}$. For uniform $\alpha$, $N_{\text{total}} = \left(\frac{n_1 + n_2}{2}\right) t_{\text{min}}$.

### Angular Graphs (`Circ 03 p41–p42`)
- **$\omega$-$t$ graph:** Slope $= \alpha = d\omega/dt$; signed **area** $= \Delta\theta = \int \omega\,dt$.
- **$\alpha$-$t$ graph:** Signed **area** $= \Delta\omega = \omega_2 - \omega_1$.
- **$\alpha$-$\theta$ graph:** Signed **area** $= \dfrac{\omega_2^2 - \omega_1^2}{2}$ *(do NOT forget the factor of $2$!)*.

### Common Mistake / Trap
- **Turning-Point Trap (`Circ 03 p35`):** When $\omega_i$ and $\alpha$ have opposite signs, the body momentarily stops at $t_0 = -\omega_i/\alpha$ and **reverses sense of rotation**. Constant-$\alpha$ formula gives **angular displacement** $\theta$, NOT total angular distance or revolutions! Split at $t_0$: $\theta_{\text{dist}} = |\theta_{0\to t_0}| + |\theta_{t_0\to t}|$.

---

## 2. Linear–Angular Relations, UCM & Non-Uniform Circular Motion (NUCM)

**Sources:** `Circular motion 04 class notes.pdf` (`p6–p27`), `Circular Motion 5 _ Class Notes.pdf` (`p5–p18`), `Circular Motion 6  Class Notes.pdf` (`p1–p12`), `Work, Energy and Power 1 Class Notes .pdf` (`p6–p11`)

### Linear–Angular Relations (`Circ 04 p6`)
$$\vec{v} = \vec{\omega} \times \vec{r}, \qquad \vec{a}_t = \vec{\alpha} \times \vec{r}, \qquad \vec{a}_c = \vec{\omega} \times \vec{v} = \vec{\omega} \times (\vec{\omega} \times \vec{r})$$
- For a particle moving in a circle of radius $R$ (so $\vec{\omega} \perp \vec{r}$):
  $$v = R\omega, \qquad a_t = R\alpha = \frac{dv}{dt}, \qquad a_c = \frac{v^2}{R} = \omega^2 R = v\omega$$
- **Mutual Orthogonality:** $\vec{v} \perp \vec{r}$, $\vec{v} \perp \vec{\omega}$, $\vec{r} \perp \vec{\omega}$, $\vec{v} \perp \vec{a}_c$, and $\vec{\omega} \perp \vec{a}_{\text{net}}$ (for planar motion). *In NUCM, $\vec{v}$ is **NOT** perpendicular to total $\vec{a}_{\text{net}}$!*

### Uniform Circular Motion (UCM) (`Circ 04 p11–p15`, `p24–p25`)
- Speed $|\vec{v}| = \text{const}$, $\omega = \text{const}$, $\alpha = 0$, $a_t = 0$, $a_{\text{net}} = a_c = v^2/R$ always directed **towards the center**.
- **Constant vs Variable Checklist (`Circ 04 p15`):**
  - **Constant:** Speed $v$, $|\vec{a}_c|$, kinetic energy, $\vec{\omega}$ (both mag & dir), $\vec{\alpha}$ ($= \vec{0}$), radius $R$.
  - **Variable (direction changes continuously):** Velocity $\vec{v}$, linear momentum $\vec{p}$, centripetal acceleration $\vec{a}_c$, position vector $\vec{r}$.
- **Magnitude of Change in Velocity & Average Acceleration (`Circ 04 p24–p25`):** When turning through angle $\theta$ at constant speed $v$:
  $$|\Delta \vec{v}| = |\vec{v}_f - \vec{v}_i| = 2v\sin\left(\frac{\theta}{2}\right), \qquad |\langle\vec{a}\rangle| = \frac{|\Delta\vec{v}|}{\Delta t} = \frac{2v\sin(\theta/2)}{R\theta/v} = \frac{v^2}{R}\frac{\sin(\theta/2)}{\theta/2}$$
  *(Over $1$ full rev $\theta = 2\pi$: $|\Delta\vec{v}| = 0$, $\langle\vec{a}\rangle = \vec{0}$. Over half rev $\theta = \pi$: $|\Delta\vec{v}| = 2v$, $|\langle\vec{a}\rangle| = \frac{2v^2}{\pi R} = \frac{2\omega^2 R}{\pi}$.)*

### Non-Uniform Circular Motion (NUCM) & General Curvilinear Motion
- **Total acceleration:**
  $$\vec{a}_{\text{net}} = \vec{a}_c + \vec{a}_t, \qquad a_{\text{net}} = \sqrt{a_c^2 + a_t^2} = \sqrt{\left(\frac{v^2}{R}\right)^2 + \left(\frac{dv}{dt}\right)^2}$$
- **Angle $\phi$ of $\vec{a}_{\text{net}}$ with radius (inward) / tangent:** $\tan\phi_{\text{from } a_c} = \dfrac{a_t}{a_c}$ (and $\tan\phi_{\text{from } v} = \dfrac{a_c}{a_t}$).
- **Vector Projection Decomposition (`WEP L01 p6`):** Given arbitrary $\vec{a}$ and $\vec{v}$:
  $$a_t = \frac{\vec{a}\cdot\vec{v}}{v}, \qquad \vec{a}_t = \left(\frac{\vec{a}\cdot\vec{v}}{v^2}\right)\vec{v}, \qquad \vec{a}_n = \vec{a} - \vec{a}_t, \qquad a_n = \sqrt{a^2 - a_t^2}$$
  - $\vec{a}\cdot\vec{v} > 0$ (or $\vec{a}\cdot\vec{p} > 0$) → **accelerated** (speeding up); $< 0$ → **retarded** (slowing down); $= 0$ → **instantaneously uniform speed**.
- **Signature Calculus Result — When $a_c = a_t$ (`Circ 06 p2, p6`; `Circ PYQ Kin Q8, Q10`):**
  - Speed vs time ($dv/dt = v^2/R$): $v(t) = \dfrac{R v_0}{R - v_0 t}$.
  - Speed vs distance ($v\,dv/ds = v^2/R$): $v(s) = v_0 e^{s/R}$.
  - Time to cover arc length $s$: $t = \dfrac{R}{v_0}\left(1 - e^{-s/R}\right)$ *(quarter rev $s=\pi R/2$; 1 full rev $s=2\pi R$)*.

### Common Mistakes / Confusable Pairs
- **Derivative Magnitude Trap (`Circ 06 p8`):**
  - $\left|\dfrac{d\vec{v}}{dt}\right| = a_{\text{net}} = \sqrt{a_c^2 + a_t^2}$ (magnitude of rate of change of velocity).
  - $\dfrac{d|\vec{v}|}{dt} = a_t$ (rate of change of speed).
  - In UCM, $\frac{d|\vec{v}|}{dt} = 0$ while $\left|\frac{d\vec{v}}{dt}\right| = \frac{v^2}{R} \ne 0$! Conversely, $\frac{d|\vec{v}|}{dt} \ne 0 \implies \left|\frac{d\vec{v}}{dt}\right| \ne 0$ always.
- **Confusable Pair:** `Circ 04 p14` (`FFTTT` drill) — "uniform" in UCM means constant **speed**, NOT constant velocity and NOT zero acceleration.

---

## 3. Radius of Curvature (ROC) & Cross-Chapter `RY EXPLOSIVE` Shortcut

**Sources:** `Circular Motion 5 _ Class Notes.pdf` (`p14`), `Circular Motion 9 Class Notes.pdf` (`p15–p16`), `Work, Energy and Power 1 Class Notes .pdf` (`p12–p17`, `p20`)

### Definitions & Formulas
- At any point on a smooth planar curve, the **radius of curvature** ($R$ or $\rho$) is the radius of the osculating circle locally fitting the path (a **purely geometric property** of the curve; $R = \infty$ for a straight line, smaller for sharper bends):
  $$\text{ROC} = \frac{v^2}{a_\perp} = \frac{v^2}{a_N} \qquad \text{(Unit: }\text{m}\text{)}$$
- **Cartesian Curve Formula** for $y = f(x)$ (`WEP L01 p16` — note absolute value bars added for concave-down curves):
  $$\text{ROC} = \frac{\left[1 + \left(\dfrac{dy}{dx}\right)^2\right]^{3/2}}{\left|\dfrac{d^2y}{dx^2}\right|}$$
- **Projectile Motion ROC (`WEP L01 p13, p15`; `PRO 05 Q4`):**
  - At highest point (minimum ROC, since $v$ is smallest and $a_\perp = g$ is largest):
    $$R_{\min} = \frac{v_x^2}{g} = \frac{u^2\cos^2\theta}{g}$$
  - At any point where velocity makes angle $\alpha$ with horizontal ($v = u\cos\theta/\cos\alpha$, $a_\perp = g\cos\alpha$):
    $$\text{ROC} = \frac{u^2\cos^2\theta}{g\cos^3\alpha} = \frac{R_{\min}}{\cos^3\alpha}$$
- **Relative ROC (`Circ 09 p15`; `WEP L01 p20`):** Radius of curvature of $A$ w.r.t. $B$: $\rho_{AB} = \dfrac{v_{AB}^2}{(a_{AB})_\perp}$. For two particles on the same circle of radius $R$ at speed $v_0$ at opposite ends of a diameter: $v_{AB} = 2v_0$, $(a_{AB})_\perp = 2v_0^2/R \implies \rho_{AB} = 2R$.

> ### ⚡ `RY EXPLOSIVE` — Cross-Chapter Teacher's Shortcut (`Work, Energy and Power 1 Class Notes .pdf`, `p17`)
> *(See full side-by-side derivation in `Work, Energy and Power Short Notes.md`.)*  
> **Problem (`WEP L01 p16`, Q.9):** An insect moves along $y = 2x^2$ with **constant speed** $20\text{ m/s}$. Find (a) acceleration and (b) ROC at the origin $(0,0)$.
> - **Method I (Slow — time derivatives, `p16`):** Differentiate $y = 2x^2$ twice w.r.t. $t$ → $v_y = 4xv_x$, $a_y = 4(xa_x + v_x^2) = 1600\text{ m/s}^2$, then $\text{ROC} = v^2/a_N = \frac{400}{1600} = \frac{1}{4}\text{ m}$.
> - **`(M II) RY Explosive` (Fast — geometry first, `p17`):**
>   1. Compute spatial derivatives at $(0,0)$: $\frac{dy}{dx} = 4x = 0$, $\frac{d^2y}{dx^2} = 4$.
>   2. Get ROC directly: $\text{ROC} = \frac{[1 + 0^2]^{3/2}}{4} = \frac{1}{4}\text{ m}$.
>   3. **Reverse-solve normal acceleration:** $a_N = \dfrac{v^2}{\text{ROC}} = \dfrac{20\times 20}{1/4} = 1600\text{ m/s}^2$.
> - **Validity:** Gives $a_N$ for *any* trajectory $y = f(x)$ at known speed $v$; gives **total** $a = a_N$ specifically when speed is **constant** ($a_t = 0$) or at a speed extremum.

---

## 4. Dynamics of Circular Motion, Conical Pendulum, Death Well & Turntable

**Sources:** `Circular Motion 6  Class Notes.pdf` (`p13–p20`), `Circular Motion 7 Class Notes.pdf` (`p1–p25`), `Circular Motion 8 _ Class Notes.pdf` (`p2–p10`), `Circular Motion 9 Class Notes.pdf` (`p18–p21`)

### Core Principle & 4-Step Procedure (`Circ 06 p16`)
- **Centripetal force ($F_c = mv^2/R = m\omega^2 R$) is NOT a separate force!** It is the **net sum of real forces** directed towards the center of the circle (tension, normal, friction, gravity, etc.). Never draw $F_c$ as an extra force in an inertial-frame FBD!
- **4-Step Recipe:** (1) Identify plane, center, and radius $R$; (2) Draw FBD with real forces only; (3) Set axes along **radial inward**, **tangential**, and **normal to plane**; (4) Apply $\sum F_{\text{radial}} = mv^2/R$, $\sum F_{\text{tangential}} = ma_t$, $\sum F_\perp = 0$.

### Standard Configurations Summary

| System | Key Equations & Formulas | Condition / Notes |
|---|---|---|
| **Conical Pendulum** (`Circ 07 p3–p4`) | $T = \dfrac{mg}{\cos\theta}$, $v = \sqrt{Rg\tan\theta}$, $\omega = \sqrt{\dfrac{g}{L\cos\theta}} = \sqrt{\dfrac{g}{H}}$, $T_0 = 2\pi\sqrt{\dfrac{H}{g}}$ | $H = L\cos\theta$ = vertical depth below suspension; $\omega$ and $T_0$ depend **only on $H$** (same for coplanar pendulums!). |
| **Death Well / Rotor** (`Circ 07 p2`) | $N = \dfrac{mv^2}{R}$, $f_s = mg \le \mu_s N \implies \mu_s \ge \dfrac{Rg}{v^2}$ ($v_{\min} = \sqrt{\dfrac{Rg}{\mu_s}}$) | Independent of mass $m$! Rolling friction note (`Circ 07 p2`): if friction acts in rolling, its nature is **static**. |
| **Horizontal Turntable (const $\omega$)** (`Circ 07 p15`, `Circ 08 p9`) | $f_s = m\omega^2 r \le \mu_s mg \implies \omega_{\max} = \sqrt{\dfrac{\mu_s g}{r}}$ | JEE Main 2024 coin problem (`Circ 08 p9`). |
| **Horizontal Turntable (const $\alpha$ from rest)** (`Circ 07 p16–p17`) | $a_t = R\alpha$, $a_c = R\alpha^2 t^2$, $f_s = m\sqrt{(R\alpha)^2 + (R\alpha^2 t^2)^2}$ | Slipping starts at $t = \left[\dfrac{\mu_s^2 g^2 - R^2\alpha^2}{R^2\alpha^4}\right]^{1/4}$ (valid if $\mu_s g > R\alpha$). |
| **Curved Hill (convex top) vs Valley (concave bottom)** (`Circ 08 p10`) | Convex: $N = mg - \dfrac{mv^2}{R}$; Concave: $N = mg + \dfrac{mv^2}{R}$ | Leaves convex hill when $N = 0 \implies v = \sqrt{Rg}$. |
| **Rotating Uniform Ring** (`Circ 09 p18`) | $T = \rho\omega^2 r^2 = \dfrac{m\omega^2 r}{2\pi}$ | $\rho = m/(2\pi r)$ = linear mass density (`kg/m`). |
| **Rotating Uniform Rod** (`Circ 09 p21`; `Circ PYQ Dyn Q2`) | $T(x) = \dfrac{M\omega^2}{2L}(L^2 - x^2)$ | $x$ from pivot. **Concave-down parabola**: max $\frac{M\omega^2 L}{2}$ at $x=0$, $0$ at $x=L$! |
| **Rotating Spring (mass $m$, nat. len. $\ell_0$)** (`Circ PYQ Dyn Q3–Q4`) | $k\Delta\ell = m\omega^2(\ell_0 + \Delta\ell) \implies \Delta\ell = \dfrac{m\omega^2\ell_0}{k - m\omega^2}$ | Requires $k > m\omega^2$ (otherwise unbounded stretch!). If $k \gg m\omega^2$, $\Delta\ell/\ell_0 \approx m\omega^2/k$. |

- **Modified Two-String Conical Pendulum (`Circ 07 p11–p13`):** Lower string slack limit ($T_2 = 0$) sets minimum $\omega = \sqrt{g / H_{\text{upper}}}$.
- **Rotating String/Spring with Multiple Masses (`Circ 06 p18–p19`):** Work **outside-in**! Inner tension supports ALL outer masses' centripetal forces ($T_1 - T_2 = m_1 \omega^2 r_1$, $T_2 = m_2 \omega^2 r_2$).

---

## 5. Turning on Roads, Banking of Roads, Aircraft & Railway Tracks

**Sources:** `Circular Motion 8 _ Class Notes.pdf` (`p11–p33`), `Top Relevant PYQ's of JEE Mains  Circular Motion.pdf` (`p9–p10`, `p14–p17`)

### Level (Unbanked) Rough Road (`Circ 08 p11–p13`)
- Friction alone turns the car: $f_s = \frac{mv^2}{R} \le \mu_s mg \implies v_{\max} = \sqrt{\mu_s Rg}$.
- **Smooth horizontal road:** $f_s = 0 \implies$ turning in a circle is **impossible** without banking!
- **Negative Aerodynamic Lift ($F_L$, downward)** (`Circ 08 p33`, `WEP L01 p3`, JEE Main 2021): $N = mg + F_L \implies \mu_s(mg + F_L) = \frac{mv^2}{R} \implies F_L = m\left(\frac{v^2}{\mu_s R} - g\right)$.

### Banked Road (`Circ 08 p14–p29`)
- **Smooth Banked Road (optimum / design speed $v_0$):**
  $$N\sin\theta = \frac{mv_0^2}{R}, \qquad N\cos\theta = mg \implies \tan\theta = \frac{v_0^2}{Rg} \implies v_0 = \sqrt{Rg\tan\theta}$$
- **Rough Banked Road — $\mu$-Form & Angle-of-Friction Form (`Circ 08 p22–p24`, `p28`):**
  Let **angle of friction** $\alpha$ satisfy $\tan\alpha = \dfrac{f_{\max}}{N} = \mu_s$:
  $$v_{\max} = \sqrt{Rg\left(\frac{\tan\theta + \mu_s}{1 - \mu_s\tan\theta}\right)} = \sqrt{Rg\tan(\theta + \alpha)}$$
  $$v_{\min} = \sqrt{Rg\left(\frac{\tan\theta - \mu_s}{1 + \mu_s\tan\theta}\right)} = \sqrt{Rg\tan(\theta - \alpha)}$$
  - **Validity conditions:**
    - $v_{\max}$ formula requires $1 - \mu_s\tan\theta > 0$ (i.e., $\theta + \alpha < 90^\circ$); otherwise friction prevents outward skidding at *any* speed!
    - $v_{\min}$ formula holds only if **$\theta > \alpha$** (i.e., $\tan\theta > \mu_s$); if $\theta \le \alpha$, the vehicle can stop ($v_{\min} = 0$) without sliding down!
  - **Inverted form (`Circ PYQ Dyn Q15`):** $\mu_s = \dfrac{v_{\max}^2 - Rg\tan\theta}{Rg + v_{\max}^2\tan\theta}$.

### Direction of Static Friction on a Rough Banked Road (`Circ 08 p24, p27, p29`)

| Vehicle Speed $v$ | Tendency to Slip | Direction of Static Friction $f_s$ |
|---|---|---|
| $v = v_0 = \sqrt{Rg\tan\theta}$ | None | **$f_s = 0$** (zero wear on tyres!) |
| $v > v_0$ | Outward / **up** the incline | **Down** the incline (towards inner/lower edge) |
| $v < v_0$ | Inward / **down** the incline | **Up** the incline (towards outer/upper edge) |

### Aircraft Banking & Railway Track Banking (`Circ 08 p30, p32`)
- **Aircraft Banking (`Circ 08 p30`):** Lift force $F_L$ perpendicular to tilted wings replaces normal reaction: $F_L\sin\theta = mv^2/R$, $F_L\cos\theta = mg \implies \tan\theta = v^2/(Rg)$ and $F_L = mg/\cos\theta$.
- **Railway Track Banking (`Circ 08 p32`, `Circ PYQ Dyn Q11`):** Outer rail raised by $h$ relative to inner rail with track gauge (rail separation) $d$:
  $$\sin\theta = \frac{h}{d} \implies \tan\left(\sin^{-1}\frac{h}{d}\right) = \frac{v^2}{Rg}$$
  - **Trap:** $\tan\theta \approx h/d$ (i.e. $h = \frac{v^2 d}{Rg}$) is valid **ONLY for small $\theta$** ($h \ll d$)!

---

## 6. Angular Velocity About a Point, Relative $\omega$ & Centrifugal Force

**Sources:** `Circular Motion 9 Class Notes.pdf` (`p3–p14`), `Circular Motion 8 _ Class Notes.pdf` (`p5`)

### Angular Velocity About Any Given Point (`Circ 09 p3–p7`)
$$\omega = \frac{v_\perp}{r} = \frac{v\sin\phi}{r}, \qquad \frac{d|\vec{r}|}{dt} = v_\parallel = v\cos\phi$$
where $v_\perp$ is the component of $\vec{v}$ **perpendicular** to the position vector $\vec{r}$ from the observation point, and $v_\parallel$ is along $\vec{r}$ (changing distance).
- **Relative Angular Velocity of 2 w.r.t. 1 (`Circ 09 p8–p10`):**
  $$\omega_{21} = \frac{(v_{21})_\perp}{r_{21}} = \frac{v_2\sin\beta + v_1\sin\alpha}{L} \quad (\text{when opposite transverse sides}), \qquad \frac{d|\vec{r}_{21}|}{dt} = v_2\cos\beta - v_1\cos\alpha$$
  - Note: $\omega_{21} = \omega_{12}$ (same sense of rotation in the plane — e.g., both clockwise/anticlockwise!).

### Centrifugal Force (`Circ 09 p11–p14`)
- **Definition:** A **fictitious / pseudo force** (correction factor) added **only in a rotating (non-inertial) frame** of angular velocity $\omega$, directed **radially outward** from the axis:
  $$F_{\text{cf}} = m\omega^2 r$$
  *(where $m$ = mass of object, $\omega$ = angular speed of **frame**, $r$ = perpendicular distance of object from rotation axis).*
- **Golden Rule:** NEVER include *both* centrifugal force AND centripetal acceleration $m\omega^2 r$! In ground frame → real forces $= m\omega^2 r$ inward. In rotating frame → real forces $+ m\omega^2 r$ outward $= 0$ (if object at rest in rotating frame).
- **Bead on Rotating Parabolic Wire (`Circ 08 p5`, JEE Main 2020):** Wire $y = 4Cx^2$ rotating about vertical y-axis: $m\omega^2 x \cos\theta = mg\sin\theta \implies \omega^2 x = g\tan\theta = g(dy/dx) = g(8Cx) \implies \omega = 2\sqrt{2gC}$ *(independent of $x$ — neutral equilibrium anywhere on the parabola!)*.

---

## 7. Confusable Pairs & High-Frequency Traps

| Pair / Trap | Correct Fact | Source |
|---|---|---|
| $\left\|\dfrac{d\vec{v}}{dt}\right\|$ vs $\dfrac{d\|\vec{v}\|}{dt}$ | Total acceleration $a_{\text{net}}$ vs tangential acceleration $a_t$ (rate of change of speed). Equal only in straight-line motion. | `Circ 06 p8` |
| Centripetal vs Centrifugal | Centripetal = net **real** inward force (inertial frame). Centrifugal = **pseudo** outward force (rotating frame only). Never draw both! | `Circ 06 p13`, `Circ 09 p12` |
| Angular displacement vs distance | Constant-$\alpha$ formula gives displacement; split at $\omega = 0$ turning point for revolutions / distance. | `Circ 03 p35` |
| $\sin\theta = h/d$ vs $\tan\theta = h/d$ | Exact rail geometry uses $\sin\theta = h/d$; $\tan\theta \approx h/d$ only when $h \ll d$. | `Circ 08 p32` |
| $T(x)$ in rotating rod | Parabolic concave-down: $\frac{M\omega^2}{2L}(L^2 - x^2)$, NOT linear! | `Circ 09 p21` |
| Friction on banked road | $f_s$ flips direction at $v_0 = \sqrt{Rg\tan\theta}$: down if $v > v_0$, up if $v < v_0$, zero if $v = v_0$. | `Circ 08 p24, p27` |
| Rolling friction nature | Whenever friction acts in rolling motion, its nature is **static**. | `Circ 07 p2` |
| Avg vs Instantaneous $a$ | Over full rev $\langle\vec{a}\rangle = \vec{0}$ (NOT $v^2/R$!). | `Circ 04 p25`, `Circ PYQ Kin Q3` |

---

## 8. Key Worked Examples (with Exact Source Attribution)

1. **$a_c = a_t$ Quarter Revolution (`Top Relevant PYQ's of JEE Mains  Circular Motion.pdf`, `p3`, `p6`, Kin Q8):** Car on $R = 600\text{ m}$ with $v_0 = 54\text{ km/h} = 15\text{ m/s}$ and $a_c = a_t$. From $v\,dv/ds = v^2/R \implies v = v_0 e^{s/R}$, integrating $dt = e^{-s/R}ds/v_0$ from $0$ to $\pi R/2$ gives $t = \frac{R}{v_0}(1 - e^{-\pi/2}) = 40(1 - e^{-\pi/2})\text{ s}$.
2. **Turntable with Angular Acceleration (`Circular Motion 7 Class Notes.pdf`, `p16–p17`):** Table starts from rest with constant $\alpha$; block at distance $R$, static friction $\mu_s$. Tangential $a_t = R\alpha$, radial $a_c = R(\alpha t)^2$. Slipping occurs when $m\sqrt{(R\alpha)^2 + (R\alpha^2 t^2)^2} = \mu_s mg \implies t = \left[\frac{(\mu_s g)^2 - (R\alpha)^2}{R^2\alpha^4}\right]^{1/4}$.
3. **Rough Banked Road via Angle of Friction (`Circular Motion 8 _ Class Notes.pdf`, `p26`):** $R = 10\text{ m}$, $\theta = 45^\circ$, $\mu = 0.5$ ($\tan\theta = 1, \tan\alpha = 0.5$). $v_{\max} = \sqrt{100 \cdot \frac{1+0.5}{1-0.5}} = 10\sqrt{3}\text{ m/s}$; $v_{\min} = \sqrt{100 \cdot \frac{1-0.5}{1+0.5}} = \frac{10}{\sqrt{3}}\text{ m/s}$. Safe range: $\frac{10}{\sqrt{3}} \le v \le 10\sqrt{3}\text{ m/s}$.
4. **Aircraft Banking (`Circular Motion 8 _ Class Notes.pdf`, `p30`):** $m = 300\text{ kg}$, $v = 360\text{ km/h} = 100\text{ m/s}$, $R = 750\text{ m}$. $\tan\theta = \frac{100^2}{750\times 10} = \frac{4}{3} \implies \theta = 53^\circ$. Lift force $F_L = \frac{mg}{\cos 53^\circ} = \frac{3000}{3/5} = 5000\text{ N} = 5\text{ kN}$.
5. **Two Beads Connected by Vertical Rod on Rotating Wire (`PRO 05 Circular Motion.pdf`, `p6`, `p15`, Q19):** Beads $m$ and $2m$ connected by massless vertical rod of length $R$ on smooth vertical circular wire ($R = 15\text{ m}$). Equilateral triangle geometry puts each bead at $60^\circ$ from vertical ($r = R\sqrt{3}/2$). Inward normals give $N_1 = m\omega^2 R$, $N_2 = 2m\omega^2 R$. With compression $F$ in rod: upper $F = mg + N_1\cos 60^\circ = mg + \frac{1}{2}m\omega^2 R$; lower $N_2\cos 60^\circ = 2mg + F \implies \frac{1}{2}m\omega^2 R = 3mg \implies \omega = \sqrt{6g/R} = \sqrt{60/15} = 2\text{ rad/s}$.
6. **Rotating Parabolic Wire (`Circular Motion 8 _ Class Notes.pdf`, `p5`, JEE Main 2020):** Bead stays at $P(a,b)$ on $y = 4Cx^2$. $\tan\theta = dy/dx = 8Cx = \omega^2 x/g \implies \omega = 2\sqrt{2gC}$. *(Note: `Top Relevant PYQ's...Circular Motion.pdf` `p9` Dyn Q5 prints `y = 4Cx` missing exponent `2` on `x` — class note `Circ 08 p5` confirms `y = 4Cx^2`.)*
7. **Cross-Chapter `RY Explosive` ROC (`Work, Energy and Power 1 Class Notes .pdf`, `p17`):** Insect on $y = 2x^2$ at constant $20\text{ m/s}$: $\text{ROC} = \frac{[1+0^2]^{3/2}}{4} = \frac{1}{4}\text{ m} \implies a_N = \frac{v^2}{\text{ROC}} = 1600\text{ m/s}^2$.

---

## 9. Cross-Chapter Index
- **Friction / Two-Block Problems:** `Circular Motion 1  Class Notes.pdf` (`p1–p34`) and `Circular Motion 3 Class Notes.pdf` (`p1–p24`).
- **Curvilinear Motion, ROC & `RY Explosive` (`p17`):** `Work, Energy and Power 1 Class Notes .pdf` (`p3–p21`, `p24`).
- **Vertical Circular Motion (String, Rod, Tube, Track, Hemisphere):** `Work, Energy and Power 08 Class Notes.pdf` & `Work, Energy and Power 9 Class Notes.pdf` (see `Work, Energy and Power Short Notes.md`).
- **Circular Motion Tension/Energy Power Cross-Link:** `Work, Energy and Power 2 Class Notes.pdf` (`p5`: $W_{F_c} = 0$) and `Work, Energy and Power 12 Class Notes.pdf` (`p10`: JEE Main 2022, $a_c = k^2 r t^2 \implies P = mk^2 r^2 t$).
