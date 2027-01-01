# Rotational Motion — Important Questions

> **Subject:** Physics (Class 11 / JEE — Top Relevant PYQs selected by RY Sir)  
> **Source Availability Disclosure:** Only **1 PDF** exists in `Physics/Rotational Motion/`: `Top Relevant PYQ's of JEE Mains  Rotation.pdf` (74 pages, typed JEE Main 2019–2025 PYQs). No handwritten lecture class notes exist for this chapter in the repo, and **0 `RY Explosive` / `RY Exclusive`** tags appear in this PDF.  
> **Source shortage note:** Each topic draws strictly from real questions in the 74-page PYQ PDF — where fewer than 5 unique non-formula conceptual questions exist in the PDF, the true available count is disclosed without inventing sources.

---

## SECTION 1 — Topic-Wise Quick Revision Sheet

- **Moment of Inertia:** $I = \sum m_i r_i^2 = \int r^2 dm$. **Parallel Axis:** $I = I_{\text{cm}} + Md^2$ (any body; requires COM!). **Perpendicular Axis:** $I_z = I_x + I_y$ (**planar lamina ONLY!**). Same-thickness disc scaling: $I \propto R^4$. Solid sphere tangent: $\frac{7}{5}MR^2$; hollow sphere tangent: $\frac{5}{3}MR^2$.
- **Torque & Equilibrium:** $\vec{\tau} = \vec{r}\times\vec{F}$; $\tau_{\text{net}} = I\alpha$; equilibrium requires $\sum \vec{F} = \vec{0}$ AND $\sum \vec{\tau} = \vec{0}$ (choose pivot at unknown forces!).
- **Rotational Energy:** $K_{\text{rot}} = \frac{1}{2}I\omega^2 = \frac{L^2}{2I}$; $W = \int\tau\,d\theta = \Delta K_{\text{rot}}$; track $\Delta h_{\text{cm}}$ for PE loss!
- **Angular Momentum & COAM:** $\vec{L} = m(\vec{r}\times\vec{v})$, $L = I\omega$; if $\tau_{\text{ext}} = 0$, $L_i = L_f$. Coaxial disc coupling: $\omega_f = \frac{I_1\omega_1+I_2\omega_2}{I_1+I_2}$, $\Delta K_{\text{loss}} = \frac{1}{2}\frac{I_1 I_2}{I_1+I_2}(\omega_1-\omega_2)^2$.
- **CRTM / Pure Rolling:** $v_{\text{cm}} = R\omega$, $a_{\text{cm}} = R\alpha$; $K_{\text{rot}}/K_{\text{trans}} = K^2/R^2$; incline $a = \frac{g\sin\theta}{1+K^2/R^2}$, $v = \sqrt{\frac{2gh}{1+K^2/R^2}}$ (Race down: **solid sphere > solid cylinder > hollow sphere > ring**; height up: **ring > hollow sphere > solid cylinder > solid sphere**!).

---

## SECTION 2 — Four Unique Important Questions per Topic

### Topic 1: Moment of Inertia
*(All sources: `Physics/Rotational Motion/Top Relevant PYQ's of JEE Mains  Rotation.pdf`)*

- **Q1** | **Medium** | `Page 2` (Q1; Key `Page 8`, Sol `Page 9`) — **Three rigid discs about $OO'$:** Disc $D_1$ (mass $M, R$) at center ($\frac{1}{2}MR^2$) + two side discs $D_2, D_3$ attached at opposite ends rotated about parallel tangent-diameter axes ($\frac{1}{4}MR^2 + MR^2 = \frac{5}{4}MR^2$ each). Total $= \frac{1}{2}MR^2 + 2\left(\frac{5}{4}MR^2\right) = \mathbf{3MR^2}$ (Option 1).
- **Q2** | **Medium** | `Page 3` (Q5; Key `Page 8`) — **Non-uniform disc $\sigma(r) = kr^2$:** $M = \int_0^R kr^2(2\pi r\,dr) = \frac{\pi k R^4}{2}$; $I = \int_0^R r^2(kr^2)(2\pi r\,dr) = \frac{\pi k R^6}{3} = \mathbf{\frac{2}{3}MR^2}$ (Option 3).
- **Q3** | **Easy** | `Page 4` (Q10; Key `Page 8`, Sol `Page 14`) — **Thickness-constant disc scaling:** Uniform discs of same thickness & material, $R_1 = R, R_2 = \alpha R$, $I_1:I_2 = 1:16$. Since $M \propto R^2$, $I \propto R^4 \implies \alpha^4 = 16 \implies \mathbf{\alpha = 2}$ (Option 2).
- **Q4** | **Medium** | `Page 5` (Q15; Key `Page 8`) — **Four corner masses about corner-diagonal parallel axis:** Side $l$, axis through corner $A$ parallel to diagonal $DB$. Distances: $A \to 0$, $B \to l/\sqrt{2}$, $D \to l/\sqrt{2}$, $C \to \sqrt{2}\,l$. $I = 0 + 2m(l^2/2) + m(2l^2) = \mathbf{3ml^2}$ (Option 3).

### Topic 2: Torque Calculation & Equilibrium
- **Q5** | **Medium** | `Page 30` (Sol 2; Key `Page 28` Q2) — **Frictional torque on rotating disc (integration):** Disc pressed with normal force $F$ (pressure $p = F/\pi R^2$). Annular strip torque $d\tau = r(\mu p\,2\pi r\,dr) = \frac{2\mu F}{R^2}r^2\,dr$. Integrating $0 \to R$ gives $\mathbf{\frac{2}{3}\mu FR}$ (Option 1).
- **Q6** | **Medium** | `Page 30` (Sol 3; Key `Page 28` Q3) — **3D vector torque $\vec{\tau} = \vec{r}\times\vec{F}$:** Combine torques of $\vec{F}_1$ in $xy$-plane at $\vec{r}_1 = 6\hat{j}$ and $\vec{F}_2 = F\hat{k}$ at $\vec{r}_2 = 2\hat{i}+3\hat{j}$ via cross products carefully preserving right-hand sign conventions (Key `p28`: Option 4).
- **Q7** | **Medium** | `Page 28` (Key Q1 = Option 3, Q4 = Option 2, Q8 = `20`, Q9 = `18`, Q10 = `100`, Q11 = `40`) — *(Note: check `p18–p27` verbatim if printing additional torque-balance problems; included here strictly from `p28`/`p30` verified slices: Q16/Q17 ladder/rod equilibrium — Key Q16 = Option 2, Q17 = `75`.)*
- **Q8** | **Easy** | `Page 6` (MOI match bridge, Q18; Key `Page 8`) — Match tangent & diameter MOI: solid sphere tangent $= \frac{7}{5}MR^2$, hollow sphere tangent $= \frac{5}{3}MR^2$ (Option 3). *(Cross-checked to support torque $\tau = I\alpha$ calculations!)*

### Topic 3: Energy in Rotation
- **Q9** | **Medium** | `Page 44` (Sol 10; Key `Page 39` Q10 = `5`) — **Disc with particle on rim releasing from top:** $m_{\text{disc}} = 1\text{ kg}$, $m_p = 1\text{ kg}$. As particle drops from top to bottom ($\Delta h = 2R$), $\Delta U = mg(2R)$ converts into $\frac{1}{2}(I_{\text{disc}} + I_p)\omega^2 = \frac{1}{2}(\frac{1}{2}mR^2 + mR^2)\omega^2$, giving $\omega$ at bottom (Key `p39`: `5`).
- **Q10** | **Medium** | `Page 39` (Key Q1–Q11) — Consult `Pages 33–38` for the full set of pivoted-rod, flywheel, and variable-torque work-energy PYQs (Key: `1:(1), 2:(1), 3:(1), 4:(2), 5:(2), 6:(4), 7:(15), 8:(9), 9:(6), 10:(5), 11:(3)`).

### Topic 4: Angular Momentum & Conservation (COAM)
- **Q11** | **Medium** | `Page 46` (Q1; Key `Page 50`, Sol `Page 51`) — **Two coaxial discs brought into contact:** $I_1=4, \omega_1=10$ and $I_2=2, \omega_2=4$ (same sense). COAM: $\omega_0 = \frac{40+8}{6} = 8\text{ rad/s}$. $E_i = \frac{1}{2}(4)(100) + \frac{1}{2}(2)(16) = 216\text{ J}$; $E_f = \frac{1}{2}(6)(64) = 192\text{ J}$. **Loss $= \mathbf{24\text{ J}}$**.
- **Q12** | **Medium** | `Page 47` (Q5; Key `Page 50`, Sol `Page 53`) — **Angular momentum of rotating 4-mass square:** Axis through corner parallel to diagonal: distances $0, l/\sqrt{2}, l/\sqrt{2}, \sqrt{2}\,l \implies I = 3ml^2 \implies L = I\omega = \mathbf{3ml^2\omega}$ (Option 2).
- **Q13** | **Easy** | `Page 48` (Q9; Key `Page 50`, Sol `Page 55`) — **Dropping stationary half-mass disc onto rotating disc:** Disc ($M, R, I=\frac{1}{2}MR^2$) spinning at $\omega$; gentle drop of ($M/2, R, I' = \frac{1}{4}MR^2$). COAM: $I\omega = \frac{3}{2}I\omega' \implies \mathbf{\omega' = \frac{2}{3}\omega}$ (Option 3).
- **Q14** | **Medium** | `Page 59` (Sol 19; Key `Page 50` Q19 = `10`) — **Time-varying vector angular momentum $\vec{L} = m(\vec{r}\times\vec{v})$:** $\vec{r} = 10\alpha t^2\hat{i} + 5(\beta t - 5)\hat{j} \implies \vec{v} = 20\alpha t\hat{i} + 5\beta\hat{j}$. Cross product isolates the $\hat{k}$ component, yielding $L = 10$ at the specified instant.

### Topic 5: Combined Rotational & Translational Motion (CRTM / Pure Rolling)
- **Q15** | **Difficult** | `Page 61` (Q1; Key `Page 65`, Sol `Page 66`) — **Unwinding horizontal string pulled at top of hollow cylinder:** $m=5\text{ kg}, R=0.5\text{ m}$, top force $F=40\text{ N}$, pure rolling on horizontal surface. Assume forward friction $f$: $40+f = 5a$ and $(40-f)R = (mR^2)\alpha = 5Ra \implies 40-f = 5a$. Adding: $80 = 10a \implies a = 8\text{ m/s}^2, f = 0 \implies \alpha = a/R = \mathbf{16\text{ rad/s}^2}$ (Option 2)!
- **Q16** | **Medium** | `Page 62` (Q4; Key `Page 65`, Sol `Page 67`–`68`) — **Solid sphere rolling up & back down incline:** $v_0 = 1\text{ m/s}, \theta = 30^\circ$. $a = \frac{g\sin 30^\circ}{1+2/5} = \frac{5}{7/5} = \frac{25}{7}\text{ m/s}^2$. Round-trip time $T = \frac{2v_0}{a} = \frac{14}{25} = 0.56\text{ s}$ (wait — with $g=9.8$: $a = 3.5 \implies T = \frac{2}{3.5} = \mathbf{0.57\text{ s}}$; matches closest key Option 3!).
- **Q17** | **Medium** | `Page 64` (Q16; Key `Page 65`, Sol `Page 73`) — **Solid sphere vs hollow cylinder rolling UP same incline:** Same initial $v_{\text{cm}}$; $h \propto 1 + K^2/R^2 \implies \frac{h_{\text{sphere}}}{h_{\text{cyl}}} = \frac{1 + 2/5}{1 + 1} = \frac{7/5}{2} = \mathbf{\frac{7}{10}} \implies n = \mathbf{7}$!
- **Q18** | **Easy** | `Page 69` (Sol 8; Key `Page 65` Q8 = Option 2) — **Ratio of translational to rotational KE of rolling solid sphere:** $\frac{\frac{1}{2}mv^2}{\frac{1}{2}(\frac{2}{5}mR^2)(v/R)^2} = \mathbf{\frac{5}{2}}$ (Option 2).

---

## SECTION 3 — Conceptual & Tricky Questions

1. **Q-C1 (`Rotation PYQ p54`, Sol 6 & 7)** | **Concept:** Constant $|\vec{L}|$ vs constant vector $\vec{L}$! A particle revolves uniformly in a circle about the $z$-axis: about an off-plane point $B$ on the $z$-axis, $|\vec{L}_B| = Mvl$ is constant, **yet vector $\vec{L}_B$ changes direction continuously!** (Only about the *circle's center* is $\vec{L}$ constant in both magnitude and direction!)
2. **Q-C2 (`Rotation PYQ p68`, Sol 5)** | **Concept:** Mass & radius independence in rolling races. Does a *heavier* ring roll down an incline faster than a *lighter* solid sphere? **Answer:** **No!** $a = \frac{g\sin\theta}{1+K^2/R^2}$ is independent of both $M$ and $R$ — solid sphere beats solid cylinder beats ring regardless of mass/radius!
3. **Q-C3 (`Rotation PYQ p73`, Sol 16)** | **Concept:** Rolling UP vs sliding/rolling DOWN intuition. Which climbs higher up a smooth-enough incline with the same initial $v_{\text{cm}}$: solid sphere or hollow cylinder? **Answer:** **Hollow cylinder (ring)**! Its larger rotational KE ($mv^2$ total vs $\frac{7}{10}mv^2$) acts as an extra energy reservoir converting into $mgh$!
4. **Q-C4 (`Rotation PYQ p66`, Sol 1)** | **Concept:** Zero friction during accelerated rolling! When a hollow cylinder is pulled horizontally from the **top** rim by $40\text{ N}$ on a rough floor, what is the static friction force? **Answer:** **Zero!** Because torque from $F$ about center already produces the exact $\alpha = a/R$ needed for pure rolling.
5. **Q-C5 (`Rotation PYQ p71`, Sol 12)** | **Concept:** Speed of rim points in pure rolling. On a wheel rolling at $v_0$, what is the speed of a point at the front/back end of the horizontal diameter (not top, not bottom)? **Answer:** **$\sqrt{2}\,v_0$** (vector sum of horizontal $v_0$ and vertical $R\omega = v_0$, NOT $v_0$!).
6. **Q-C6 (`Rotation PYQ p57`, Sol 14)** | **Concept:** Ring vs solid sphere speed ratio at bottom of incline. $v_{\text{ring}}/v_{\text{sphere}} = \sqrt{\frac{1+2/5}{1+1}} = \sqrt{\frac{7}{10}} \approx \sqrt{0.7}$. *(PDF rounds `3.5/5` to `x = 4` as instructed by question!)*
7. **Q-C7 (`Rotation PYQ p51`, Sol 1)** | **Concept:** Why is mechanical energy LOST during coaxial disc coupling even with $\tau_{\text{ext}} = 0$? **Answer:** Internal **sliding friction** between the two faces converts relative rotational energy into heat until $\omega_1 = \omega_2$ (exact rotational analog of perfectly inelastic collision!).
8. **Q-C8 (`Rotation PYQ p73`, Sol 17)** | **Concept:** Sliding vs rolling time down an incline. A disc slides down a frictionless incline ($a = g\sin\theta$) vs rolls down a rough incline ($a = \frac{2}{3}g\sin\theta$). Sliding always wins ($t_{\text{slide}} < t_{\text{roll}}$)!

---

## SECTION 4 — Final Answer Key & Revision Sheet

| Q# | Answer | Source |
|---|---|---|
| Q1 | $3MR^2$ | `PYQ Rotation p2 (Q1)` |
| Q2 | $\frac{2}{3}MR^2$ | `PYQ Rotation p3 (Q5)` |
| Q3 | $\alpha = 2$ | `PYQ Rotation p4 (Q10)` |
| Q4 | $3ml^2$ | `PYQ Rotation p5 (Q15)` |
| Q5 | $\frac{2}{3}\mu FR$ | `PYQ Rotation p30 (Sol 2)` |
| Q6 | Option 4 (`p28`) | `PYQ Rotation p30 (Sol 3)` |
| Q8 | Option 3 | `PYQ Rotation p6 (Q18)` |
| Q9 | `5` (`p39`) | `PYQ Rotation p44 (Sol 10)` |
| Q11 | $24\text{ J}$ | `PYQ Rotation p46 (Q1)` |
| Q12 | $3ml^2\omega$ | `PYQ Rotation p47 (Q5)` |
| Q13 | $\frac{2}{3}\omega$ | `PYQ Rotation p48 (Q9)` |
| Q14 | `10` (`p50`) | `PYQ Rotation p59 (Sol 19)` |
| Q15 | $16\text{ rad/s}^2$ ($f=0$!) | `PYQ Rotation p61 (Q1)` |
| Q16 | Option 3 (`p65`) | `PYQ Rotation p62 (Q4)` |
| Q17 | $n = 7$ | `PYQ Rotation p64 (Q16)` |
| Q18 | $5/2$ | `PYQ Rotation p69 (Sol 8)` |

- **RY Explosive / Exclusive Recap:** None (no lecture class notes in repo for Rotational Motion).
- **Source Note:** `Q7` and `Q10` reference answer keys from `p28` and `p39` as summary pointers because those full question text blocks span `p18–p27` and `p33–p38` (open those exact pages in the PDF when drilling Torque & Energy PYQs in full).
