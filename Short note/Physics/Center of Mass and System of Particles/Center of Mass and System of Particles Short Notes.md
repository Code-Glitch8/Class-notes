# Center of Mass and System of Particles — Short Notes

> **Subject:** Physics (Class 11 / JEE — Arjuna JEE 2.0 2027, Rahul Yadav / RY Sir)  
> **Primary Source PDFs (all under `Physics/Center of Mass and System of Particles/`):**
> - **Class Notes (15 lectures, verified visually across all contact sheets & key full-res slides):**
>   - `Centre of Mass And System of Particles 1 _ Class Notes.pdf` (21 pp) — *pp. 1–6 are cross-chapter WEP potential-energy review; COM begins at p. 7.*
>   - `Centre of Mass And System of Particles 2 Class Notes.pdf` (27 pp)
>   - `Centre of Mass And System of Particles 3  Class Notes.pdf` (24 pp)
>   - `Centre of Mass And System of Particles 4 Class Notes.pdf` (23 pp)
>   - `Center of Mass and System of Particle 05 Class Notes.pdf` (16 pp)
>   - `Centre of Mass And System of Particles 6 _ Class Notes.pdf` (21 pp)
>   - `Centre of Mass And System of Particles 7 Class Notes.pdf` (33 pp)
>   - `Centre of Mass And System of Particles 8 Class Notes.pdf` (29 pp)
>   - `_Centre of Mass And System of Particles 9 _ Class Notes.pdf` (19 pp) *(note leading underscore in filename)*
>   - `Centre of Mass And System of Particles 10 Class Notes.pdf` (51 pp)
>   - `Centre of Mass And System of Particles 11 _ Class Notes.pdf` (37 pp)
>   - `Centre of Mass And System of Particles 12 Class Notes.pdf` (43 pp)
>   - `Centre of Mass And System of Particles 13 Class Notes.pdf` (29 pp)
>   - `Centre of Mass And System of Particles 14 Class Notes.pdf` (23 pp)
>   - `Centre of Mass And System of Particles 15 _ Class Notes.pdf` (16 pp)
> - **Practice & PYQ PDFs:**
>   - `PRO 07  Centre of Mass And System of Particles.pdf` (44 pp, 50 curated Qs with full solutions & key)
>   - `Top Relevant PYQ's of JEE Mains  Centre of Mass And System of Particles.pdf` (45 pp, 2019–2025 PYQs across 5 topics)
>
> **RY Explosive Scan Summary:** **4 confirmed hits** (all verified on full-resolution slides!):
> 1. `COM 7 p13` — **Fix-base, move-part, shift-system** displacement shortcut (+ Q10 `p14`)
> 2. `COM 9 p13` — **Reduced-mass $\Delta KE$** shortcut for spring compression/elongation, stopping, & wedge height (`p14–p15`, `COM 10 p12`)
> 3. `COM 11 p34` — **`Mentos Zindagi` head-on elastic collision** ($\vec{v}_1 = 2\vec{v}_{\text{com}} - \vec{u}_1$, $\vec{v}_2 = 2\vec{v}_{\text{com}} - \vec{u}_2$; compared with `Aam Zindagi` on `COM 12 p4`)
> 4. `COM 12 p17` — **`Mentos Zindagi` head-on inelastic collision** ($\vec{v}_1 = (1+e)\vec{v}_{\text{com}} - e\vec{u}_1$, $\vec{v}_2 = (1+e)\vec{v}_{\text{com}} - e\vec{u}_2$)

---

## 1. Center of Mass of Discrete Particles & Composite Bodies

**Sources:** `Centre of Mass And System of Particles 1 _ Class Notes.pdf` (`p7–p15`), `Centre of Mass And System of Particles 2 Class Notes.pdf`

### Core Definitions & Formulas
- **Center of Mass (COM):** An imaginary point representing the mass-weighted average position of a system where the entire mass can be considered concentrated for translational analysis. It **need not lie inside the material** of the body (e.g., ring, hollow sphere, L-shape).
- **Discrete $n$-particle system:**
  $$\vec{r}_{\text{cm}} = \frac{\sum_{i=1}^n m_i \vec{r}_i}{\sum_{i=1}^n m_i} = \frac{m_1 \vec{r}_1 + m_2 \vec{r}_2 + \dots + m_n \vec{r}_n}{M_T}$$
  $$x_{\text{cm}} = \frac{\sum m_i x_i}{M_T}, \qquad y_{\text{cm}} = \frac{\sum m_i y_i}{M_T}, \qquad z_{\text{cm}} = \frac{\sum m_i z_i}{M_T}$$
- **Two-Particle System (`COM 02`):** COM always lies on the line joining $m_1$ and $m_2$, dividing the separation $d$ in the **inverse ratio of masses**:
  $$r_1 = \frac{m_2 d}{m_1 + m_2}, \qquad r_2 = \frac{m_1 d}{m_1 + m_2} \implies m_1 r_1 = m_2 r_2 \implies \frac{r_1}{r_2} = \frac{m_2}{m_1}$$
  *(COM lies closer to the heavier mass.)*
- **Composite Rigid Bodies:** Replace each uniform sub-body by a point mass $m_i$ placed at its own geometric center/COM, then apply the discrete formula.
  - For uniform thickness & material: $m_i \propto L_i$ (1D wires/rods), $m_i \propto A_i$ (2D laminae), $m_i \propto V_i$ (3D solids).

---

## 2. Continuous Bodies, Standard Uniform Shapes & Cavity Method

**Sources:** `Centre of Mass And System of Particles 3  Class Notes.pdf` (`p12–p22`), `Centre of Mass And System of Particles 4 Class Notes.pdf` (`p11–p19`)

### Mass Densities & Integration Formula (`COM 03 p12`)
- **Linear** ($\lambda = \frac{dm}{dL}$, kg/m), **Surface** ($\sigma = \frac{dm}{dA}$, kg/m²), **Volume** ($\rho = \frac{dm}{dV}$, kg/m³).
  $$x_{\text{cm}} = \frac{\int x\,dm}{\int dm}, \qquad y_{\text{cm}} = \frac{\int y\,dm}{\int dm}, \qquad z_{\text{cm}} = \frac{\int z\,dm}{\int dm}$$
  *(Here $x, y, z$ are the coordinates of the **COM of the differential element** $dm$, NOT an arbitrary edge!)*

### High-Yield Non-Uniform Rod Formula (`COM 03 p14`)
For a rod of length $L$ along $[0, L]$ with linear mass density $\lambda(x) = \lambda_0 x^n$ ($n \ne -1$):
$$x_{\text{cm}} = \frac{\int_0^L x(\lambda_0 x^n\,dx)}{\int_0^L \lambda_0 x^n\,dx} = \frac{\left[\dfrac{x^{n+2}}{n+2}\right]_0^L}{\left[\dfrac{x^{n+1}}{n+1}\right]_0^L} = L\left(\frac{n+1}{n+2}\right)$$
- Quick values (`COM 03 p14`): $n=0$ (uniform) $\to L/2$; $n=1$ ($\lambda \propto x$) $\to 2L/3$; $n=2$ ($\lambda \propto x^2$) $\to 3L/4$; $n=3 \to 4L/5$; $n=4 \to 5L/6$.

### Circular Arc & Circular Sector (`COM 03 p16–p19`)
- **Uniform circular arc** of radius $R$ subtending total angle $\theta$ (**$\theta$ MUST be in radians!**; COM lies on the angle bisector):
  $$y_{\text{cm}} = \frac{R\sin(\theta/2)}{\theta/2}$$
  - Semicircle ($\theta = \pi$): $y_{\text{cm}} = \frac{2R}{\pi}$
  - Quarter circle ($\theta = \pi/2$): $r_{\text{cm}} = \frac{2\sqrt{2}R}{\pi} \implies (x_{\text{cm}}, y_{\text{cm}}) = \left(\frac{2R}{\pi}, \frac{2R}{\pi}\right)$
- **Uniform circular sector (disc slice)** of radius $R$ and angle $\theta$ (radians): treat as elemental arcs $\implies$ radial scaling factor is $\frac{2}{3}$ (`COM 03 p18`, `COM 04 p19`):
  $$y_{\text{cm}} = \frac{2}{3}\left(\frac{R\sin(\theta/2)}{\theta/2}\right) = \frac{4R\sin(\theta/2)}{3\theta}$$
  - Semicircular disc ($\theta = \pi$): $y_{\text{cm}} = \frac{4R}{3\pi}$
  - Quarter disc ($\theta = \pi/2$): $(x_{\text{cm}}, y_{\text{cm}}) = \left(\frac{4R}{3\pi}, \frac{4R}{3\pi}\right)$

### Standard Uniform Shapes Table (`COM 03 p22` — Verified)

| Uniform Shape | Key Dimensions | COM Location |
|---|---|---|
| Rectangular plate | Sides $a \times b$ (corner at origin) | $\left(\dfrac{a}{2},\ \dfrac{b}{2}\right)$ |
| Triangular plate | Height $H$ from base | $\dfrac{H}{3}$ from the base (centroid) |
| Semicircular arc (ring) | Radius $R$, base on $x$-axis | $y_{\text{cm}} = \dfrac{2R}{\pi}$ from center |
| Semicircular disc (lamina) | Radius $R$, base on $x$-axis | $y_{\text{cm}} = \dfrac{4R}{3\pi}$ from center |
| Hemispherical shell (hollow) | Radius $R$, flat rim in $xz$-plane | $y_{\text{cm}} = \dfrac{R}{2}$ from center |
| Solid hemisphere | Radius $R$, flat face in $xz$-plane | $y_{\text{cm}} = \dfrac{3R}{8}$ from center |
| Hollow cone | Height $H$ | $\dfrac{H}{3}$ from the base ($\dfrac{2H}{3}$ from apex) |
| Solid cone | Height $H$ | $\dfrac{H}{4}$ from the base ($\dfrac{3H}{4}$ from apex) |

### Truncated Bodies / Cavity (Negative Mass) Method (`COM 04 p11–p16`)
Treat a removed cavity as a **negative mass** $-m_2$ superimposed on the complete original body $m_1$:
$$\vec{r}_{\text{cm, rem}} = \frac{m_1 \vec{r}_1 - m_2 \vec{r}_2}{m_1 - m_2}$$
- For uniform 2D laminae: replace $m_1, m_2$ with **areas** $A_1, A_2$.
- For uniform 3D solids: replace $m_1, m_2$ with **volumes** $V_1, V_2$.
- **Double-density / different-material cavity fill:** If the cavity of original mass $m_2$ is refilled with a material of density $k\rho$ (mass $km_2$), treat net added mass as $(k-1)m_2$: $\vec{r}_{\text{cm}} = \frac{m_1 \vec{r}_1 + (k-1)m_2 \vec{r}_2}{m_1 + (k-1)m_2}$.
- **Equivalence shortcut:** Choosing the origin at the original body's COM ($\vec{r}_1 = 0$) gives $\vec{r}_{\text{cm, rem}} = -\frac{m_2 \vec{r}_2}{m_1 - m_2}$ (COM always shifts **away** from the cavity, opposite to $\vec{r}_2$).

---

## 3. Motion of COM, Momentum, Reduced Mass & System Kinetic Energy

**Sources:** `Center of Mass and System of Particle 05 Class Notes.pdf`, `Centre of Mass And System of Particles 6 _ Class Notes.pdf` (`p4, p18–p19`), `Centre of Mass And System of Particles 7 Class Notes.pdf` (`p1–p21`)

### Kinematic & Dynamical Equations of COM
$$\vec{v}_{\text{cm}} = \frac{\sum m_i \vec{v}_i}{M_T}, \qquad \vec{a}_{\text{cm}} = \frac{\sum m_i \vec{a}_i}{M_T}, \qquad \Delta\vec{r}_{\text{cm}} = \frac{\sum m_i \Delta\vec{r}_i}{M_T}$$
- **Total linear momentum of system:** $\vec{P}_{\text{sys}} = \sum m_i \vec{v}_i = M_T \vec{v}_{\text{cm}}$
- **Newton's 2nd law for a system:**
  $$\vec{F}_{\text{ext, net}} = M_T \vec{a}_{\text{cm}} = \frac{d\vec{P}_{\text{sys}}}{dt}$$
  *(Internal forces come in equal-and-opposite action-reaction pairs, so $\sum \vec{F}_{\text{int}} = 0$ — they **cannot** accelerate COM or change $\vec{P}_{\text{sys}}$, though they **can** do net work and change $KE_{\text{sys}}$!)*

### Kinetic Energy of a System & Reduced Mass (`COM 06`, `COM 09 p13`)
- General (König's) decomposition in the ground frame:
  $$KE_{\text{sys}} = KE_{\text{cm}} + \tilde{K} = \frac{1}{2}M_T v_{\text{cm}}^2 + \frac{1}{2}\sum m_i v_{i,\text{cm}}^2$$
  where $\tilde{K}$ is the kinetic energy of the system **as seen from the COM frame**.
- **Two-particle reduced mass $\mu$:**
  $$\mu = \frac{m_1 m_2}{m_1 + m_2}, \qquad \tilde{K} = \frac{1}{2}\mu |\vec{v}_1 - \vec{v}_2|^2 = \frac{1}{2}\left(\frac{m_1 m_2}{m_1 + m_2}\right) v_{\text{rel}}^2$$
- **Conceptual Traps (`COM 06 p4, p18–p19`):**
  - $\vec{P}_{\text{sys}} = 0$ does **NOT** imply $KE_{\text{sys}} = 0$ (e.g., two equal masses moving opposite ways at speed $v$: $P = 0$, $KE = mv^2$).
  - $KE_{\text{sys}} = 0$ **DOES** imply $\vec{P}_{\text{sys}} = 0$ (every particle must be at rest).
  - $\vec{P}_{\text{sys}} = \text{const}$ does **NOT** imply $KE_{\text{sys}} = \text{const}$ (bomb explosions increase $KE$; inelastic collisions decrease $KE$!).
  - $KE = \frac{P^2}{2m} \iff P = \sqrt{2m\,KE}$: for equal $P$, lighter body has more $KE$; for equal $KE$, heavier body has more $P$.

### Zero COM Displacement Condition (`COM 07`)
If $\vec{F}_{\text{ext, }x} = 0$ and the system starts from rest ($\vec{v}_{\text{cm},x} = 0$), then $\Delta x_{\text{cm}} = 0$:
$$m_1 \Delta x_1 + m_2 \Delta x_2 + \dots + m_n \Delta x_n = 0$$

> ### RY EXPLOSIVE #1 — TEACHER'S SHORTCUT (`Centre of Mass And System of Particles 7 Class Notes.pdf`, `p13`)
> **Fix-Base → Move-Part → Shift-System Method** (for man-plank, boat-dog, two-people-swapping, and wedge-block displacement problems when $F_{\text{ext}} = 0$ and system starts from rest)
>
> **3-Step Recipe:**
> 1. **Fix the base/plank** mentally in place. Move each walking person/block by their given displacement **relative to the plank** ($\Delta x_{i/\text{plank}}$, with proper sign).
> 2. **Shift the entire system** (plank + all masses = $M_T$) together in the opposite direction by $-x$ (the plank's ground displacement).
> 3. Set $\sum m_i \Delta x_i = 0$:
>    $$\sum_{\text{moving}} m_i \Delta x_{i/\text{plank}} + M_T(-x) = 0 \implies x = \frac{\sum m_i \Delta x_{i/\text{plank}}}{M_T}$$
>
> **Verified Slide Example (`COM 7 p13`):** Man of mass $M$ walks distance $L$ along a smooth-floor plank of mass $2M$. Fix plank, move man $+L$, shift whole system ($M + 2M = 3M$) by $-x$:
> $$ML + 3M(-x) = 0 \implies x = \frac{L}{3}$$
>
> **Immediate Application — Q10 (`COM 7 p14`):** Billu ($2M$) and Chintu ($M$) stand at opposite ends of a $3M$ plank of length $2L$ on a smooth floor, and walk to meet at the midpoint (each walks $L$ relative to plank: Billu $+L$, Chintu $-L$). Total mass $= 2M + M + 3M = 6M$:
> $$2M(+L) + M(-L) + 6M(-x) = 0 \implies 2L - L = 6x \implies x = \frac{L}{6}$$
> Ground displacements: $\vec{S}_{\text{plank}} = -\dfrac{L}{6}\hat{i}$, $\vec{S}_{\text{Billu}} = \left(L - \dfrac{L}{6}\right)\hat{i} = \dfrac{5L}{6}\hat{i}$, $\vec{S}_{\text{Chintu}} = -\left(L + \dfrac{L}{6}\right)\hat{i} = -\dfrac{7L}{6}\hat{i}$.

---

## 4. Conservation of Linear Momentum & Combined Work-Energy Theorem

**Sources:** `Centre of Mass And System of Particles 8 Class Notes.pdf`, `_Centre of Mass And System of Particles 9 _ Class Notes.pdf` (`p13–p15`), `Centre of Mass And System of Particles 10 Class Notes.pdf` (`p1–p15`)

### Conservation of Linear Momentum (COLM)
- If net external force along a direction is zero ($\sum F_{\text{ext}, x} = 0$), then $P_{x,\text{initial}} = P_{x,\text{final}}$ (**valid in inertial frames**; can apply component-wise along $x$ even if $F_{\text{ext}, y} \ne 0$, e.g., smooth wedge on a smooth floor!).
- **Two-piece explosion from rest:** $m_1 v_1 = m_2 v_2$ (opposite directions), and kinetic energies split in **inverse mass ratio**:
  $$\frac{KE_1}{KE_2} = \frac{P^2/(2m_1)}{P^2/(2m_2)} = \frac{m_2}{m_1}$$
- **Common velocity at critical instant:** When two bodies interact via a spring, friction on a plank, or a movable smooth wedge (no net horizontal external force), at the instant their **relative velocity along $x$ becomes zero**, both move together at $v = v_{\text{cm},x} = \frac{m_1 u_1 + m_2 u_2}{m_1 + m_2}$.

> ### RY EXPLOSIVE #2 — TEACHER'S SHORTCUT (`_Centre of Mass And System of Particles 9 _ Class Notes.pdf`, `p13`)
> **Reduced-Mass $\Delta KE$ Shortcut** (eliminates separately solving $v_{\text{cm}}$, $KE_i$, and $KE_f$!)
>
> Since $KE = KE_{\text{cm}} + \frac{1}{2}\mu v_{\text{rel}}^2$, and $KE_{\text{cm}}$ stays **constant** (because $F_{\text{ext}} = 0 \implies v_{\text{cm}} = \text{const}$), at the critical instant when $v_{\text{rel}} = 0$, $KE_{\text{cm}}$ cancels completely!
> $$\Delta KE = KE_f - KE_i = -\frac{1}{2}\left(\frac{m_1 m_2}{m_1 + m_2}\right)(u_1 - u_2)^2 = -\frac{1}{2}\mu v_{\text{rel, }i}^2$$
> *(Remember to use **signed velocities** for $u_1, u_2$! If blocks move opposite ways, $|u_1 - u_2| = |u_1| + |u_2|$.)*
>
> **Slide Verification (`COM 9 p13`):** $m_1 = 2\text{ kg}$ at $10\text{ m/s}$, $m_2 = 3\text{ kg}$ at rest: $\Delta KE = -\frac{1}{2}\left(\frac{2\times 3}{2+3}\right)(10 - 0)^2 = -60\text{ J}$.  
> **Q9 (`COM 9 p14` — Max Compression):** $2\text{ kg}$ at $+7\text{ m/s}$, $3\text{ kg}$ at $+2\text{ m/s}$, $k = 10\text{ N/m}$: $\Delta KE = -\frac{1}{2}\cdot\frac{6}{5}\cdot(7-2)^2 = -15\text{ J}$. From $W_{\text{sp}} = \Delta KE$: $\frac{1}{2}(10)(0 - x_{\max}^2) = -15 \implies x_{\max} = \sqrt{3}\text{ m}$.  
> **Q10 (`COM 9 p15` — Max Elongation):** $2\text{ kg}$ at $-3\text{ m/s}$, $3\text{ kg}$ at $+6\text{ m/s}$, $k = 10\text{ N/m}$: $\Delta KE = -\frac{1}{2}\cdot\frac{6}{5}\cdot(6-(-3))^2 = -\frac{243}{5}\text{ J}$. Thus $-5x^2 = -\frac{243}{5} \implies x_{\max} = \frac{9}{5}\sqrt{3}\text{ m}$.
>
> **Universal 3-Case Summary (`COM 10 p12` — *"Important conclusion"*):** The exact same $\Delta KE = -\frac{1}{2}\frac{M_1 M_2}{M_1+M_2}(\vec{v}_2 - \vec{v}_1)^2$ applies to:
> 1. **Spring + two blocks:** $W_{\text{sp}} = -\frac{1}{2}kx_{\max}^2 = \Delta KE \implies$ **maximum compression or maximum elongation**
> 2. **Block on movable rough plank:** $W_{\text{fr}} = -\mu m_1 g d_{\text{rel}} = \Delta KE \implies$ **relative slipping stops**
> 3. **Block climbing movable smooth wedge:** $W_g = -m_1 g h_{\max} = \Delta KE \implies$ **maximum height reached by block**

---

## 5. Impulse, Impulsive vs Non-Impulsive Forces & Tension Rule

**Sources:** `Centre of Mass And System of Particles 10 Class Notes.pdf` (`p16–p20`), `Centre of Mass And System of Particles 11 _ Class Notes.pdf` (`p22`), `Centre of Mass And System of Particles 13 Class Notes.pdf` (`p3, p17–p21`), `Centre of Mass And System of Particles 15 _ Class Notes.pdf` (`p12–p13`)

### Impulse-Momentum Theorem
$$\vec{J} = \vec{I} = \int_{t_1}^{t_2} \vec{F}\,dt = \vec{F}_{\text{avg}}\Delta t = \Delta\vec{P} = \vec{P}_f - \vec{P}_i$$
- **SI unit:** $\text{N}\cdot\text{s} = \text{kg}\cdot\text{m/s}$; dimension $[\text{MLT}^{-1}]$.
- **Graphical meaning:**
  - **Area under $F\text{–}t$ graph** $=$ Impulse ($\Delta P$).
  - **Slope of $p\text{–}t$ graph** $= \frac{dp}{dt} =$ Instantaneous Force.
- **Note (`COM 15 p13`):** For a ball dropped/thrown vertically and bouncing symmetrically off the floor with speed $v_0$, total gravity impulse over flight $T = 2v_0/g$ is $-mgT = -2mv_0$, equal in magnitude to the wall/floor impulse $+2mv_0$ ($A_1 = A_2$ on the $F\text{–}t$ curve!).

### Impulsive vs Non-Impulsive Forces (`COM 15 p12` — Verified)

| Force Type | Behavior in Short Interval $dt$ | Can $\vec{P}$ be Conserved Across Event? |
|---|---|---|
| **Gravitational force** ($mg$) | **Always non-impulsive** (finite magnitude, $mg\,dt \to 0$) | Yes (in short interval $dt$ of collision/explosion) |
| **Spring force** ($kx$) | **Always non-impulsive** (spring length cannot jump instantaneously in $dt$) | Yes |
| **Normal reaction** ($N$) | **Can be impulsive** (e.g., collision/floor stopping a falling ball) or non-impulsive | No along $N$ if impulsive (e.g., wall/fixed floor) |
| **Tension** ($T$) in inextensible string | **Can be impulsive** (jerk when string pulls taut / stops velocity along string) or non-impulsive | Check `COM 13 p3` rule below! |
| **Friction** ($f$) | **Can be impulsive** (only if paired with impulsive normal, $f = \mu N_{\text{imp}}$) or non-impulsive (usual ground friction during horizontal collision, `COM 13 p20`) | Yes if non-impulsive |

> **Golden Rule (`COM 15 p12`):** *Even in the presence of **non-impulsive external forces**, we can conserve linear momentum of the system **just before and just after** a short-duration event ($dt$).*

### Tension as an Impulsive Force — Component Test (`COM 13 p3` — Verified)
For a block suspended by an inextensible vertical string (tension $T$ upward along $+y$):
- **If the exerted collision force has a component *away* from (opposite to) tension** (case `a`: downward + rightward blow): string resists stretching $\implies$ **$T$ becomes impulsive!** $\implies$ $P_x$ **conserved (✓)**, $P_y$ **NOT conserved (✗)**.
- **If the exerted force is horizontal** (case `b`), **upward-and-right** (case `c`), or **straight upward** (case `d`): string slacks or tension has no jerk $\implies$ **$T$ stays non-impulsive** $\implies$ both $P_x$ (**✓**) and $P_y$ (**✓**) are conserved just across the collision!

---

## 6. Collisions (Head-On, Elastic, Inelastic, Bouncing & Oblique)

**Sources:** `Centre of Mass And System of Particles 11 _ Class Notes.pdf` (`p34`), `Centre of Mass And System of Particles 12 Class Notes.pdf` (`p4, p8, p13, p17, p19`), `Centre of Mass And System of Particles 14 Class Notes.pdf` (`p7–p21`), `Centre of Mass And System of Particles 15 _ Class Notes.pdf` (`p3–p10`)

### Line of Impact (LOI) & Coefficient of Restitution ($e$)
- **LOI:** Line along the common normal at the point of contact (along which impulsive normal acts).
- **Head-on (1D) vs Oblique (2D):** Velocities along LOI vs at an angle to LOI.
- **Coefficient of restitution (`COM 12 p13`):** Defined strictly **along the LOI**:
  $$e = \frac{\text{velocity of separation along LOI}}{\text{velocity of approach along LOI}} = \frac{v_2 - v_1}{u_1 - u_2} = \frac{I_r}{I_d} \qquad (0 \le e \le 1)$$
  *(where $I_d$ = impulse of deformation, $I_r$ = impulse of reformation).*
  - **$e = 1$:** Perfectly **elastic** collision (no permanent KE loss; $KE_f = KE_i$).
  - **$0 < e < 1$:** Partially **inelastic** collision.
  - **$e = 0$:** Perfectly **inelastic** collision ($v_1 = v_2 = v_{\text{com}}$; bodies stick together; maximum possible KE loss).

### Energy Profile During Head-On Elastic Collision (`COM 12 p4` — Verified)
During contact, kinetic energy dips into elastic deformation potential energy (minimum KE at common velocity $v_{\text{com}}$), then fully recovers in reformation:
$$(KE)_{\min} = \frac{1}{2}(M_1 + M_2)v_{\text{com}}^2, \qquad (PE)_{\max} = \tilde{K} = \frac{1}{2}\mu(\vec{u}_1 - \vec{u}_2)^2 = \frac{1}{2}\frac{M_1 M_2}{M_1 + M_2}(\vec{u}_1 - \vec{u}_2)^2$$

### Loss in Kinetic Energy During Inelastic Collision (`COM 12 p19` — Verified)
$$\Delta KE_{\text{loss}} = KE_i - KE_f = \frac{1}{2}\frac{M_1 M_2}{M_1 + M_2}(u_1 - u_2)^2(1 - e^2) = \tilde{K}(1 - e^2)$$
- $e = 1 \implies \Delta KE_{\text{loss}} = 0$.
- $e = 0 \implies \Delta KE_{\text{loss}} = \frac{1}{2}\mu(u_1 - u_2)^2 = \tilde{K}$ (100% of COM-frame KE lost!).
- **Note:** Total **mechanical energy** loss can be converted to heat/sound/deformation; **linear momentum is still conserved**!

> ### RY EXPLOSIVE #3 — TEACHER'S SHORTCUT (`Centre of Mass And System of Particles 11 _ Class Notes.pdf`, `p34`; recap `COM 12 p4`)
> **`Mentos Zindagi` — Head-On ELASTIC Collision ($e = 1$)**
>
> **Aam Zindagi (`COM 12 p4`):** Solve 3 simultaneous equations: $M_1 u_1 + M_2 u_2 = M_1 v_1 + M_2 v_2$, $u_1 + v_1 = u_2 + v_2$, and $\frac{1}{2}M_1 u_1^2 + \frac{1}{2}M_2 u_2^2 = \frac{1}{2}M_1 v_1^2 + \frac{1}{2}M_2 v_2^2$.  
> **Mentos Zindagi (`COM 11 p34`, `COM 12 p4`):** Just compute $\vec{v}_{\text{com}}$ once, then reflect each velocity across $\vec{v}_{\text{com}}$!
> $$\vec{v}_1 = 2\vec{v}_{\text{com}} - \vec{u}_1, \qquad \vec{v}_2 = 2\vec{v}_{\text{com}} - \vec{u}_2$$
>
> **Verified Slide Example — Q8 (`COM 11 p34`):** $1\text{ kg}$ ($u_1 = +6\text{ m/s}$) collides elastically head-on with $2\text{ kg}$ ($u_2 = +3\text{ m/s}$):
> $$v_{\text{com}} = \frac{1(6) + 2(3)}{1 + 2} = 4\text{ m/s} \implies v_1 = 2(4) - 6 = 2\text{ m/s}, \quad v_2 = 2(4) - 3 = 5\text{ m/s}$$
> *(Zero simultaneous equations needed! Watch signs carefully when bodies move in opposite directions.)*

> ### RY EXPLOSIVE #4 — TEACHER'S SHORTCUT (`Centre of Mass And System of Particles 12 Class Notes.pdf`, `p17`)
> **`Mentos Zindagi` — Head-On INELASTIC Collision (General $0 \le e \le 1$)**
>
> Compute $\vec{v}_{\text{com}} = \dfrac{m_1\vec{u}_1 + m_2\vec{u}_2}{m_1 + m_2}$ once, then plug directly into:
> $$\vec{v}_1 = (1 + e)\vec{v}_{\text{com}} - e\vec{u}_1, \qquad \vec{v}_2 = (1 + e)\vec{v}_{\text{com}} - e\vec{u}_2$$
> *(Check the two extreme limits: $e = 1 \implies \vec{v}_i = 2\vec{v}_{\text{com}} - \vec{u}_i$ [recovers #3!]; $e = 0 \implies \vec{v}_i = \vec{v}_{\text{com}}$ [perfectly inelastic!].)*
>
> **Verified Slide Example (`COM 12 p17`):** $m_1 = 2\text{ kg}$ ($u_1 = +2\text{ m/s}$), $m_2 = 1\text{ kg}$ ($u_2 = -1\text{ m/s}$), $e = \frac{1}{2}$:
> $$v_{\text{com}} = \frac{2(2) + 1(-1)}{2 + 1} = 1\text{ m/s}$$
> $$v_1 = \left(1 + \frac{1}{2}\right)(1) - \frac{1}{2}(2) = \frac{1}{2}\text{ m/s}, \qquad v_2 = \left(1 + \frac{1}{2}\right)(1) - \frac{1}{2}(-1) = 2\text{ m/s}$$
> KE check: $KE_i = \frac{9}{2}\text{ J}$, $KE_f = \frac{1}{4} + 2 = \frac{9}{4}\text{ J}$, loss $= \frac{9}{4}\text{ J}$ ($50\%$), matching $\frac{1}{2}\left(\frac{2\times 1}{3}\right)(3)^2\left(1-\frac{1}{4}\right) = \frac{9}{4}\text{ J}$!

### Classic Special Cases
- **Identical masses ($m_1 = m_2$), elastic ($e = 1$) (`COM 12 p8`):** Bodies **exchange velocities** ($v_1 = u_2$, $v_2 = u_1$).
- **Heavy wall / platform ($m_1 \ll m_2$) (`COM 14 p7–p11`):** $v_{\text{com}} \approx u_2$, so #4 instantly gives $v_1 = (1+e)u_2 - eu_1$ (for fixed wall $u_2 = 0$: $v_1 = -eu_1$).
- **Fraction of KE transferred** (mass $m_1$ moving hits stationary $m_2$, elastic head-on): $\dfrac{\Delta KE_2}{KE_1} = \dfrac{4m_1 m_2}{(m_1 + m_2)^2}$ (maximum $100\%$ when $m_1 = m_2$).

### Bouncing Ball Infinite Geometric Series (`COM 14 p18–p19` — Verified)
Ball dropped from height $H_1$ (impact speed $u_0 = \sqrt{2gH_1}$) or projected up at $u_0$ on a fixed floor with restitution $e$:

| Quantity | After $n$-th Bounce / Total Infinite Series |
|---|---|
| Rebound speed after $n$-th hit | $v_n = e^n u_0$ |
| Max height after $n$-th hit | $H_{n+1} = e^{2n} H_1$ *(from drop $H_0$: after $n$ hits, $H_n = e^{2n}H_0$)* |
| Time of flight of bounce | $T_{n+1} = e^n T_1$ (where $T_1 = \frac{2u_0}{g}$) |
| Total distance (dropped from $H_0$) | $S = H_0 + 2e^2 H_0 + 2e^4 H_0 + \dots = H_0\left(\dfrac{1 + e^2}{1 - e^2}\right)$ |
| Total time (dropped from $H_0$) | $T = \sqrt{\dfrac{2H_0}{g}}\left(\dfrac{1 + e}{1 - e}\right)$ |
| Total distance (thrown **up** from ground at $u_0$, `COM 14 p19`) | $S = 2H_1(1 + e^2 + e^4 + \dots) = \dfrac{2H_1}{1 - e^2} = \dfrac{u_0^2}{g(1 - e^2)}$ |
| Total time (thrown **up** from ground at $u_0$, `COM 14 p19`) | $T = \dfrac{2u_0}{g}(1 + e + e^2 + \dots) = \dfrac{2u_0}{g(1 - e)}$ |
| Avg speed (thrown up from ground, `COM 14 p19`) | $\langle v \rangle = \dfrac{S}{T} = \dfrac{u_0}{2(1 + e)}$ |

### Oblique Collision (`COM 14 p20`, `COM 15 p8–p10`)
- **Component perpendicular to LOI (tangent to smooth surface):** **NO impulsive force $\implies$ velocity component unchanged** ($v\sin\beta = u\sin\alpha$ for fixed surface).
- **Component along LOI:** Same rules as head-on collision ($v\cos\beta = eu\cos\alpha$ for fixed surface, angles $\alpha, \beta$ measured from the **normal / LOI**!).
- **Angle relation (fixed smooth surface, `COM 14 p20`):**
  $$\tan\beta = \frac{\tan\alpha}{e} \qquad (e = 1 \implies \alpha = \beta;\quad 0 < e < 1 \implies \beta > \alpha)$$
  *(Note: `COM 14 p20` accidentally wrote $\alpha < \beta$ in the box — verify: $e < 1 \implies \tan\beta > \tan\alpha \implies \beta > \alpha$, so the ball bounces **closer to the surface / farther from the normal**!)*
- **Oblique elastic collision of two equal masses ($m_1 = m_2$, one initially at rest):** After collision they fly off **mutually perpendicular** ($\theta_1 + \theta_2 = 90^\circ$)!

---

## 7. Variable Mass System & Rocket Equation

**Sources:** `Centre of Mass And System of Particles 13 Class Notes.pdf` (`p22–p27`), `Top Relevant PYQ's of JEE Mains  Centre of Mass And System of Particles.pdf` (`p43–p45`)

### Thrust Force Formula (`COM 13 p22`)
By impulse-momentum on the instantaneous system $m + dm$ over $dt$:
$$m\frac{d\vec{v}}{dt} = \vec{F}_{\text{ext}} + \vec{F}_{\text{thrust}}, \qquad \vec{F}_{\text{thrust}} = \vec{v}_{\text{rel}}\left(\frac{dm}{dt}\right)$$
where $\vec{v}_{\text{rel}} = \vec{v}_{\text{mass entering/leaving}} - \vec{v}_{\text{body}}$ is the velocity of the transferred mass **relative to the variable-mass body**.
- **If mass is *leaving* (rocket exhaust, water jet out):** $dm/dt < 0$, thrust pushes **opposite** to exhaust velocity ($\vec{F}_{\text{th}}$ forward!).
- **If mass is *entering* (stationary sand dropping onto moving flatcar, dust sweeping):** $\vec{v}_{\text{rel}} = 0 - \vec{v} = -\vec{v}$ and $dm/dt > 0$, so thrust **retards** the body: $F_{\text{th}} = -v\frac{dm}{dt}$.

### Key Standard Cases (`COM 13 p23–p27`, `COM PYQ p43–p45`)
1. **Rocket in free space ($F_{\text{ext}} = 0$, constant exhaust speed $u$ relative to rocket) (`COM 13 p25`):**
   $$m\frac{dv}{dt} = -u\frac{dm}{dt} \implies v = v_0 + u\ln\left(\frac{m_0}{m}\right) \qquad \left(\text{if } v_0 = 0:\ v = u\ln\frac{m_0}{m}\right)$$
2. **Vertical rocket near Earth (`COM 13 p23`):**
   $$v_r\left|\frac{dm}{dt}\right| - mg = ma \implies a = \frac{v_r}{m}\left|\frac{dm}{dt}\right| - g$$
3. **Machine gun firing bullets (`COM 13 p24`):** $n$ bullets/s of mass $m_b$ at muzzle speed $v_b \implies F_{\text{avg}} = v_b(n m_b)$.
4. **Conveyor belt / flatcar with stationary sand dropping at rate $\mu\text{ kg/s}$ (`COM 13 p26`, `COM PYQ T5 Q2`):**
   - To maintain constant speed $v$: external force $F = v\frac{dm}{dt} = \mu v$, power required $P = Fv = \mu v^2$ *(notice half goes to KE, half dissipates as heat in friction!)*.
   - Under constant horizontal pull $F$ from rest (`COM 13 p26`): $Ft = (m_0 + \mu t)v \implies v = \dfrac{Ft}{m_0(1 + \mu t/m_0)}$.
5. **Leaking water container in Atwood machine (`COM 13 p27`):** Mass $m_1$ on left, leaking container mass $(m_0 - bt)$ on right ejecting water downward at rate $b$ with speed $v_0$ relative to container (so thrust on container is **upward** $= v_0 b$):
   $$a = \frac{m_1 g - (m_0 - bt)g + v_0 b}{m_1 + (m_0 - bt)}$$

---

## 8. High-Yield Worked Summary List (Exact Source Attribution)

1. **Standard Shapes Table:** `Centre of Mass And System of Particles 3  Class Notes.pdf`, `p22` (8 shapes verified).
2. **Non-uniform rod $\lambda = \lambda_0 x^n$:** `COM 03 p14` ($x_{\text{cm}} = L\frac{n+1}{n+2}$).
3. **Man on plank & Billu-Chintu meeting:** `COM 7 p13` (`RY Explosive #1`: $x = L/3$) & `p14` ($x = L/6$).
4. **Spring max compression / elongation:** `_Centre of Mass And System of Particles 9 _ Class Notes.pdf`, `p13–p15` (`RY Explosive #2`: $\Delta KE = -60\text{ J}$, $x_{\max} = \sqrt{3}\text{ m}$, $x_{\max} = \frac{9}{5}\sqrt{3}\text{ m}$).
5. **Three-case universal $\Delta KE$ conclusion:** `COM 10 p12` (spring, rough plank, movable wedge).
6. **Elastic & inelastic velocity shortcuts:** `COM 11 p34` (`RY Explosive #3`), `COM 12 p4` (`Aam vs Mentos`), `COM 12 p17` (`RY Explosive #4`).
7. **Three-ball simultaneous collision (`COM 13 p18–p19`):** Smaller ball ($M, R/2$) drops vertically at $v_0$ onto two touching balls ($M, R$) on smooth floor and stops. $\sin\theta = \frac{R}{3R/2} = \frac{2}{3} \implies \tan\theta = \frac{2}{\sqrt{5}}$. Horizontal impulse on one big ball $J\sin\theta = Mv_1$; vertical on small ball $2J\cos\theta = Mv_0 \implies v_1 = \frac{v_0}{2}\tan\theta = \frac{v_0}{\sqrt{5}}$.
8. **Vertical rocket & leaking Atwood:** `COM 13 p23` ($\frac{dm}{dt} = 120\text{ kg/s}$), `p27` (upward thrust $+v_0 b$).
