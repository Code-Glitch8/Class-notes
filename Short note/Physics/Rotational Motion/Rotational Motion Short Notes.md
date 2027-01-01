# Rotational Motion — Short Notes

> **Subject:** Physics (Class 11 / JEE — Top Relevant PYQs selected by Rahul Yadav / RY Sir)  
> **Source Availability Disclosure:** No handwritten lecture class-note PDFs exist for Rotational Motion in `Physics/Rotational Motion/`. The **sole source PDF** in the repository is:
> - `Physics/Rotational Motion/Top Relevant PYQ's of JEE Mains  Rotation.pdf` (74 pages, typed JEE Main 2019–2025 PYQs with Answer Keys & Detailed Solutions across 5 topics).
>
> **RY Explosive / RY Exclusive Scan:** **0 occurrences** (no handwritten class-note slides present in this folder).

---

## Topic Map in Source PDF (`Page 1`)
1. **Moment of Inertia** (`Pages 2–17`; Answer Key `Page 8`, Solutions `Pages 9–17`, 28 PYQs)
2. **Torque Calculation and Equilibrium of Rigid Body** (`Pages 18–32`; Answer Key `Page 28`, Solutions `Pages 29–32`)
3. **Energy in Rotation** (`Pages 33–45`; Answer Key `Page 39`, Solutions `Pages 40–45`)
4. **Angular Momentum and its Conservation Principle** (`Pages 46–60`; Answer Key `Page 50`, Solutions `Pages 51–60`, 20 PYQs)
5. **Combined Rotational and Translation Motion (CRTM / Rolling)** (`Pages 61–74`; Answer Key `Page 65`, Solutions `Pages 66–74`, 18 PYQs)

---

## 1. Moment of Inertia (MOI)

**Sources:** `Top Relevant PYQ's of JEE Mains  Rotation.pdf` (`Pages 2–17`)

### Concepts & Theorems
- Rotational analog of mass: depends on **mass distribution** AND the **chosen axis of rotation**.
  $$I = \sum_i m_i r_i^2 = \int r^2\,dm, \qquad \text{SI unit: }\text{kg}\cdot\text{m}^2, \qquad [\text{I}] = [\text{ML}^2]$$
- **Radius of Gyration ($K$):** $I = MK^2 \implies K = \sqrt{I/M}$.
- **Parallel Axis Theorem (any body, 2D or 3D):** $I_{\text{axis}} = I_{\text{cm}} + Md^2$ *(requires the parallel axis through the **COM**!)*.
- **Perpendicular Axis Theorem (LAMINAR / planar bodies only!):** $I_z = I_x + I_y$ *(cannot be applied directly to 3D spheres/cylinders!)*.

### Standard Uniform Rigid Bodies Table (Verified from `Rotation PYQ p6, p9–p10, p68–p69`)

| Body | Axis | $I$ | $K^2/R^2$ |
|---|---|---|---|
| Thin ring / hollow cylinder | Central $\perp$ axis / diameter | $MR^2$ / $\frac{1}{2}MR^2$ | $1$ |
| Uniform disc / solid cylinder | Central $\perp$ axis / diameter | $\frac{1}{2}MR^2$ / $\frac{1}{4}MR^2$ | $1/2$ |
| Solid sphere | Diameter / **tangent** | $\frac{2}{5}MR^2$ / **$\frac{7}{5}MR^2$** | $2/5$ |
| Hollow sphere (thin shell) | Diameter / **tangent** | $\frac{2}{3}MR^2$ / **$\frac{5}{3}MR^2$** | $2/3$ |
| Uniform thin rod (length $L$) | Center $\perp$ / end $\perp$ | $\frac{1}{12}ML^2$ / $\frac{1}{3}ML^2$ | — |

- **Non-uniform disc ($\sigma(r) = kr^n$):** $dm = \sigma(r)(2\pi r\,dr)$, $M = \int_0^R dm$, $I = \int_0^R r^2 dm$ (e.g., $\sigma = kr^2 \implies I = \frac{2}{3}MR^2$, `p3, p8` Q5).
- **Same-thickness, same-material disc scaling (`p4` Q10):** $M \propto R^2 \implies I \propto R^4$! So $I_1/I_2 = 1/16 \implies R_2/R_1 = 2$.
- **Cutout / Cavity Method:** $I_{\text{remaining}} = I_{\text{whole}} - I_{\text{removed}}$ **both about the SAME axis** (use Parallel Axis Theorem on the removed part if off-center!).

---

## 2. Torque Calculation & Equilibrium of Rigid Body

**Sources:** `Top Relevant PYQ's of JEE Mains  Rotation.pdf` (`Pages 18–32`)

- **Torque (Moment of Force):** $\vec{\tau} = \vec{r} \times \vec{F}$, magnitude $\tau = rF\sin\theta = r_\perp F = r F_\perp$ (SI: $\text{N}\cdot\text{m}$).
- **Equilibrium Conditions:** Translational ($\sum \vec{F} = \vec{0}$) AND Rotational ($\sum \vec{\tau}_{\text{about any point}} = \vec{0}$).
  - *Strategic pivot trick:* Take torque about the point where the most **unknown** forces pass (hinge, wall contact) so their lever arms vanish!
- **Rotational Dynamics:** $\tau_{\text{net}} = I\alpha$ (about a fixed axis or about the moving **COM**!).

---

## 3. Energy in Rotation & Power

**Sources:** `Top Relevant PYQ's of JEE Mains  Rotation.pdf` (`Pages 33–45`)

- **Rotational Kinetic Energy:** $K_{\text{rot}} = \frac{1}{2}I\omega^2 = \frac{L^2}{2I}$.
- **Work-Energy Theorem:** $W_\tau = \int \tau\,d\theta = \Delta K_{\text{rot}}$; Rotational power $P = \tau\omega$.
- **Falling/pivoted rigid body (`p44` Q10):** Always track the vertical drop $\Delta h_{\text{cm}}$ of the **center of mass** (e.g., particle attached to rim drops $2R$, uniform rod pivoted at end drops $L/2$!).

---

## 4. Angular Momentum & Conservation Principle (COAM)

**Sources:** `Top Relevant PYQ's of JEE Mains  Rotation.pdf` (`Pages 46–60`)

- **Point particle:** $\vec{L} = \vec{r} \times \vec{p} = m(\vec{r}\times\vec{v})$; magnitude $L = mvr_\perp$.
- **Rigid body (fixed symmetric axis):** $L = I\omega$.
- **Conservation of Angular Momentum (COAM):** $\vec{\tau}_{\text{ext}} = \frac{d\vec{L}}{dt} \implies \vec{\tau}_{\text{ext}} = \vec{0} \implies \vec{L}_i = \vec{L}_f$.
- **Two coaxially coupled discs (`p46` Q1, `p51` Sol 1, `p58` Sol 17):**
  $$\omega_f = \frac{I_1\omega_1 + I_2\omega_2}{I_1 + I_2}, \qquad \Delta K_{\text{loss}} = \frac{1}{2}\frac{I_1 I_2}{I_1 + I_2}(\omega_1 - \omega_2)^2$$
  *(Exact rotational analog of the **reduced-mass** inelastic collision loss in COM! Remember opposite spin directions require opposite signs for $\omega_1, \omega_2$!)*

---

## 5. Combined Rotational & Translational Motion (CRTM / Pure Rolling)

**Sources:** `Top Relevant PYQ's of JEE Mains  Rotation.pdf` (`Pages 61–74`)

### Pure Rolling Conditions (No Slipping on Stationary Surface)
$$v_{\text{cm}} = R\omega, \qquad a_{\text{cm}} = R\alpha$$
- **Instantaneous velocity of rim point at angle $\theta$ from bottom (`p71` Q12):**
  - Bottom contact point: $v = 0$.
  - Top point: $v = 2v_{\text{cm}}$.
  - Horizontal diameter points (left/right): $v = \sqrt{2}\,v_{\text{cm}}$!

### Total Kinetic Energy & Partition (`p69` Q8, `p72` Q14)
$$K_{\text{total}} = \frac{1}{2}mv_{\text{cm}}^2 + \frac{1}{2}I_{\text{cm}}\omega^2 = \frac{1}{2}mv_{\text{cm}}^2\!\left(1 + \frac{K^2}{R^2}\right), \qquad \frac{K_{\text{rot}}}{K_{\text{trans}}} = \frac{K^2}{R^2}$$
- **Solid sphere:** $K_{\text{rot}}/K_{\text{trans}} = 2/5$ ($K_{\text{total}} = \frac{7}{10}mv^2$).
- **Solid cylinder / disc:** $K_{\text{rot}}/K_{\text{trans}} = 1/2$ ($K_{\text{total}} = \frac{3}{4}mv^2$).
- **Ring / hollow cylinder:** $K_{\text{rot}}/K_{\text{trans}} = 1$ ($K_{\text{total}} = mv^2$).

### Pure Rolling on an Inclined Plane (Angle $\theta$, `p67–p69`, `p73`)
$$a_{\text{cm}} = \frac{g\sin\theta}{1 + K^2/R^2}, \qquad v_{\text{bottom}} = \sqrt{\frac{2gh}{1 + K^2/R^2}}, \qquad t = \sqrt{\frac{2\ell(1+K^2/R^2)}{g\sin\theta}}$$
- **Race order down an incline (fastest → slowest):** Solid sphere ($K^2/R^2=0.4$) > Hollow sphere ($0.67$) > Solid cylinder/disc ($0.5$ — wait: **solid cylinder beats hollow sphere!** Correct order: **Solid sphere ($0.4$) > Solid cylinder/disc ($0.5$) > Hollow sphere ($0.67$) > Ring/hollow cylinder ($1.0$)**!).
- **Rolling up an incline (`p73` Q16):** Max height $h = \frac{v^2}{2g}\left(1 + \frac{K^2}{R^2}\right)$ — **ring climbs highest** for same initial $v_{\text{cm}}$!
- **Static friction on horizontal pull (`p66` Q1):** When a force $F$ pulls horizontally at height $y$ above center, **do NOT guess friction direction** — assume forward $f$, solve $F + f = ma$ and $Fy - fR = I\alpha$ with $a = R\alpha$; sign of $f$ tells you the true direction!
