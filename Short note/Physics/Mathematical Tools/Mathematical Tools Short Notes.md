# Mathematical Tools — Short Notes

> **Subject:** Physics (Class 11 / JEE — Arjuna JEE 2.0 2027, Rahul Yadav / RY Sir)  
> **Primary Source PDFs:** `Physics/Mathematical Tools/Mathematical Tools 01 Class Notes.pdf` through `Mathematical Tools 10  Class Notes.pdf` (10 lectures, 340 pages)  
> **Cross-Chapter Note:** `Mathematical Tools 01 Class Notes.pdf` (`p4–p13`) solves Error Propagation homework questions from `Units and Measurements 13` (documented in Units & Measurements notes).  
> **RY Explosive / RY Exclusive Scan:** **0 occurrences** found across all 10 class-note PDFs (visually verified across all 20 contact sheets). Key teacher heuristics & comparison tricks are highlighted below.

---

## 1. Trigonometry for Physics

**Sources:** `Mathematical Tools 01 Class Notes.pdf` (`p14–p38`), `Mathematical Tools 02 Class Notes.pdf` (`p4–p28`)

### Core Definitions & Standard Triangles (`L01 p14–p22`)
- $\sin\theta = P/H$, $\cos\theta = B/H$, $\tan\theta = P/B = \sin\theta/\cos\theta$, reciprocals $\csc, \sec, \cot$.
- **Essential 3–4–5 Physics Triangle (`L01 p21`):**
  - $\sin 37^\circ = \cos 53^\circ = \dfrac{3}{5}$, $\cos 37^\circ = \sin 53^\circ = \dfrac{4}{5}$, $\tan 37^\circ = \dfrac{3}{4}$, $\tan 53^\circ = \dfrac{4}{3}$.
- **Identities (`L01 p19, p24–p26`):**
  - $\sin^2\theta + \cos^2\theta = 1$, $1 + \tan^2\theta = \sec^2\theta$, $1 + \cot^2\theta = \csc^2\theta$
  - $\sin(A \pm B) = \sin A\cos B \pm \cos A\sin B$
  - $\cos(A \pm B) = \cos A\cos B \mp \sin A\sin B$
  - $\tan(A \pm B) = \dfrac{\tan A \pm \tan B}{1 \mp \tan A\tan B}$
  - $\sin 2\theta = 2\sin\theta\cos\theta$, $\cos 2\theta = \cos^2\theta - \sin^2\theta = 2\cos^2\theta - 1 = 1 - 2\sin^2\theta$
  - Power reduction (essential for integration!): $\sin^2\theta = \dfrac{1 - \cos 2\theta}{2}$, $\cos^2\theta = \dfrac{1 + \cos 2\theta}{2}$ (`L01 p25`, `L10 p6–p7`).

### ASTC Rule & Allied Angles (`L01 p29–p35`, `L02 p6–p8`)
- **Quadrant Signs ("All School To College"):** Q1: All $+$; Q2: $\sin, \csc\ +$; Q3: $\tan, \cot\ +$; Q4: $\cos, \sec\ +$.
- Write angle as $(90^\circ \times n \pm \theta)$: **even $n$** → ratio unchanged; **odd $n$** → co-ratio ($\sin \leftrightarrow \cos$, $\tan \leftrightarrow \cot$). Sign comes from the quadrant of the **original** angle.
- Negative angles: $\sin(-\theta) = -\sin\theta$, $\cos(-\theta) = +\cos\theta$, $\tan(-\theta) = -\tan\theta$ (`L02 p6`).

### Sine Rule & Angle Conversion (`L02 p12–p24`)
- **Sine Law:** $\dfrac{\sin A}{a} = \dfrac{\sin B}{b} = \dfrac{\sin C}{c}$ (useful for Lami's theorem & triangle geometry in Mechanics).
- **Degree ↔ Radian:** $180^\circ = \pi\text{ rad}$; multiply by $\pi/180$ for deg → rad, and by $180/\pi$ for rad → deg. Arc length: $s = R\theta$ (**$\theta$ MUST be in radians!**).

### Key Physics Shortcut — Range of $a\cos\theta + b\sin\theta$ (`L02 p25–p28`)
$$-\sqrt{a^2 + b^2} \le a\cos\theta + b\sin\theta \le +\sqrt{a^2 + b^2}$$
- **Direct Physics Application (`L02 p28`):** Minimum pulling force to slide a block on a rough horizontal floor, $F(\theta) = \dfrac{\mu mg}{\sin\theta\cdot\mu + \cos\theta}$: maximize the denominator $\mu\sin\theta + \cos\theta \to \sqrt{1+\mu^2}$, giving immediately:
  $$F_{\min} = \frac{\mu mg}{\sqrt{1 + \mu^2}}$$
  *(Note: `L02 p28` writes $\frac{\mu mg}{\sin\theta + \mu\cos\theta}$, which yields the exact same $\sqrt{1+\mu^2}$ denominator maximum!)*

### Common Mistake
- Forgetting the **ratio trap** (`L01 p17`): $\tan\theta = 5/2$ implies $P:B = 5:2$, **NOT** necessarily $P = 5, B = 2$!

---

## 2. Approximations (Small-Angle & Binomial)

**Sources:** `Mathematical Tools 03 Class Notes.pdf` (`p2–p16`)

### Small-Angle Approximation (`L03 p2–p6`)
Valid when **$\theta < 10^\circ$ ($\approx 0.17\text{ rad}$)** and **$\theta$ MUST be converted to radians first**:
$$\sin\theta \approx \theta, \qquad \tan\theta \approx \theta, \qquad \cos\theta \approx 1$$
- **Trap:** Writing $\sin 2^\circ \approx 2$ is **wrong**! Convert first: $\sin 2^\circ \approx 2 \times \frac{\pi}{180} = \frac{\pi}{90}$ (`L03 p4`).
- **Application (`L03 p6`):** Moon diameter from Earth: $D = R\theta = 384000\text{ km} \times \left(0.50^\circ \times \frac{\pi}{180^\circ}\right) \approx 3350\text{ km}$.

### Binomial Approximation (`L03 p7–p16`)
Valid when **$|x| \ll 1$** (typically $|x| \le 0.1$):
$$(1 + x)^n \approx 1 + nx, \qquad (1 + x)^{-n} \approx 1 - nx, \qquad (1 - x)^n \approx 1 - nx, \qquad (1 - x)^{-n} \approx 1 + nx$$
- **General form (`L03 p11`):** For $x \ll a$, $(a + x)^n = a^n\left(1 + \frac{x}{a}\right)^n \approx a^n\left(1 + \frac{nx}{a}\right)$ — e.g., $(1003)^{1/3} = 10\left(1 + \frac{3}{1000}\right)^{1/3} \approx 10.01$ (`L03 p15`).
- **Physics example (`L03 p16`):** Relativistic mass $m = m_0(1 - v^2/c^2)^{-1/2} \approx m_0\left(1 + \frac{v^2}{2c^2}\right)$ for $v \ll c$.

---

## 3. Coordinate Geometry & Standard Physics Graphs

**Sources:** `Mathematical Tools 03 Class Notes.pdf` (`p17–p27`), `Mathematical Tools 04 Class Notes.pdf` (`p1–p31`), `Mathematical Tools 05 Class Notes.pdf` (`p2–p13`)

### Slope ($m$)
$$m = \tan\theta = \frac{y_2 - y_1}{x_2 - x_1}$$
where $\theta$ is measured **anticlockwise from the $+x$-axis** (`L03 p17`).
- $0^\circ < \theta < 90^\circ \implies m > 0$; $90^\circ < \theta < 180^\circ \implies m < 0$; horizontal $\implies m = 0$; vertical $\implies m = \infty$.
- Perpendicular lines: $m_1 m_2 = -1$ (`L04 p1`).
- **Teacher Visual Trick — Slope Steepness Comparison (`L04 p3–p4`):** *"Jo line y-axis ke saath small angle banaye uska slope [magnitude] jada hoga; steepness compare karte waqt sign ko consider nahi karte."* (When comparing *steepness*, compare $|m|$ — closer to vertical = steeper; when comparing *algebraic value* of $m$, keep the sign, so $+1/2 > -3$ even though $-3$ is steeper!)

### Straight Line Forms (`L04 p8–p27`)
- **Slope-intercept:** $y = mx + c$ ($c$ = $y$-intercept)
- **Intercept form:** $\dfrac{x}{a} + \dfrac{y}{b} = 1$ ($a$ = $x$-intercept, $b$ = $y$-intercept)
- **Point-slope:** $y - y_1 = m(x - x_1)$

### Standard Curves Library (`L04 p28–p31`, `L05 p2–p13`)

| Curve | Equation | Shape & Physics Appearance |
|---|---|---|
| Parabola (vertical) | $y = kx^2$ (or $ax^2+bx+c$) | Opens up ($k>0$) / down ($k<0$); e.g. $KE = \frac{1}{2}mv^2$, $U = \frac{1}{2}kx^2$, $y(t)$ |
| Parabola (horizontal) | $x = ky^2$ | Opens right ($k>0$) / left ($k<0$); e.g. $s$ vs $v$ |
| Rectangular hyperbola | $xy = c$ | Q1 & Q3 if $c>0$; Q2 & Q4 if $c<0$; e.g. Boyle's law $PV = c$ |
| Circle | $(x - x_0)^2 + (y - y_0)^2 = R^2$ | Center $(x_0, y_0)$, radius $R$ |
| Ellipse | $\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1$ | Semi-axes $a, b$; e.g. SHM $v = \omega\sqrt{A^2 - x^2}$ (`L05 p10`!) |
| Sine / Cosine | $y = \sin x, \cos x$ | Oscillates in $[-1, +1]$; period $2\pi$ |
| Exponential | $y = e^x, e^{-x}$ | Grows / decays; $e^{-x}$ decays asymptotically to $0$ |

---

## 4. Differentiation, Concavity & Maxima/Minima

**Sources:** `Mathematical Tools 05 Class Notes.pdf` (`p14–p24`), `Mathematical Tools 06 Class Notes.pdf` (`p1–p23`), `Mathematical Tools 07 Class Notes.pdf` (`p4–p26`), `Mathematical Tools 08 Class Notes.pdf` (`p1–p33`), `Mathematical Tools 09 Class Notes.pdf` (`p2–p7`)

### Rate of Change & Standard Derivatives
- **Average rate:** $\dfrac{\Delta y}{\Delta x}$ = **slope of secant** line between two points.
- **Instantaneous rate:** $\dfrac{dy}{dx} = \lim_{\Delta x\to 0}\dfrac{\Delta y}{\Delta x}$ = **slope of tangent** line (`L07 p14–p16`).
  - Kinematics: $v = \frac{dx}{dt}$, $a = \frac{dv}{dt} = \frac{d^2x}{dt^2}$, $I = \frac{dQ}{dt}$, $F = \frac{dP}{dt}$.
- **Rules (`L06 p1–p16`, `L08 p15–p22`):**
  - $\frac{d}{dx}(c) = 0$; $\frac{d}{dx}(x^n) = nx^{n-1}$; $\frac{d}{dx}(e^x) = e^x$; $\frac{d}{dx}(\ln x) = \frac{1}{x}$
  - $\frac{d}{dx}(\sin x) = \cos x$; $\frac{d}{dx}(\cos x) = -\sin x$; $\frac{d}{dx}(\tan x) = \sec^2 x$; $\frac{d}{dx}(\cot x) = -\csc^2 x$; $\frac{d}{dx}(\sec x) = \sec x\tan x$; $\frac{d}{dx}(\csc x) = -\csc x\cot x$
  - **Product rule:** $(AB)' = AB' + BA'$
  - **Quotient rule:** $(A/B)' = \dfrac{BA' - AB'}{B^2}$
  - **Chain rule:** $\dfrac{d}{dx}[f(g(x))] = f'(g(x))\cdot g'(x)$; power form: $\frac{d}{dx}[F(x)]^n = n[F(x)]^{n-1} F'(x)$ (`L09 p2`).

### Double Derivative, Concavity & Maxima/Minima (`L08 p3–p14`)
- **Happy / Sad Mnemonic (`L08 p3–p4`):**
  - $\dfrac{d^2y}{dx^2} > 0 \implies$ **concave upward** (😊 smile) $\implies$ stationary point ($\frac{dy}{dx}=0$) is a **local minimum**.
  - $\dfrac{d^2y}{dx^2} < 0 \implies$ **concave downward** (☹ frown) $\implies$ stationary point ($\frac{dy}{dx}=0$) is a **local maximum**.
  - Straight line has $\dfrac{d^2y}{dx^2} = 0$ (no concavity) (`L08 p6`).

### Quick Optimization Shortcut (`L08 p12–p14`)
- **Fixed sum → maximum product:** If $x + y = C$ (constant), $P = xy$ is **maximum at $x = y = C/2$**, giving $P_{\max} = C^2/4$.
  - *Physics application (`L08 p12`):* Splitting charge $Q = Q_1 + Q_2$ maximizes Coulomb force $F = kQ_1 Q_2/r^2$ when $Q_1 = Q_2 = Q/2 \implies F_{\max} = \frac{kQ^2}{4r^2}$.
  - *Area application (`L08 p14`):* Fixed perimeter $2(a+b) = 24 \implies$ max area is a square $a=b=6$, $A_{\max} = 36$.

---

## 5. Integration (Indefinite, Definite, Average Value & Area)

**Sources:** `Mathematical Tools 09 Class Notes.pdf` (`p8–p28`), `Mathematical Tools 10  Class Notes.pdf` (`p4–p41`)

### Intuition (`L09 p8–p11`)
- Tomato analogy (`L09 p8`): `+` adds a few big pieces, `Σ` sums finite discrete pieces, `∫` sums **infinitely many infinitesimally small pieces**.
- Reverse process of differentiation (antiderivative): $x \xrightarrow{d/dt} v \xrightarrow{d/dt} a$ and $a \xrightarrow{\int dt} v \xrightarrow{\int dt} x$.

### Standard Integrals & Linear Substitution (`L09 p12`, `L10 p5–p7`)
- $\int x^n\,dx = \dfrac{x^{n+1}}{n+1} + C$ (**valid only for $n \ne -1$!**)
- $\int \dfrac{1}{x}\,dx = \ln|x| + C$ *(special case $n = -1$!)*
- $\int \sin x\,dx = -\cos x + C$, $\int \cos x\,dx = \sin x + C$, $\int \sec^2 x\,dx = \tan x + C$, $\int e^x\,dx = e^x + C$
- **Linear substitution (`L10 p5`):** $\int f(ax+b)\,dx = \dfrac{1}{a}g(ax+b) + C$ (always divide by coefficient $a$ of $x$!).
- **Definite Integral (`L10 p8–p16`):** $\int_a^b f(x)\,dx = g(b) - g(a)$ (constant $C$ cancels).
  - Kinematics/Work applications: $s = \int_{t_1}^{t_2} v\,dt$, $\Delta v = \int_{t_1}^{t_2} a\,dt$, $W = \int_{x_1}^{x_2} F\,dx$, $W_{\text{gas}} = \int P\,dV$.

### Average Value & Signed Area (`L10 p18–p24`)
$$\langle y \rangle = \frac{\int_{x_1}^{x_2} y\,dx}{x_2 - x_1}, \qquad \text{Signed Area} = \int_{x_1}^{x_2} y\,dx$$
- **Trap (`L10 p24`):** $\int_0^\pi \cos x\,dx = [\sin x]_0^\pi = 0$ because the positive area on $[0,\pi/2]$ and negative area on $[\pi/2, \pi]$ cancel! For **total geometric area** (or *distance* from $v$-$t$), integrate $|y|$ by splitting at roots.

---

## 6. Key Worked Examples (with Source Attribution)

1. **Parametric Elimination to Ellipse (`Mathematical Tools 05 Class Notes.pdf`, `p9–p10`):** Given $x = 2\sin t$, $y = 4\cos t \implies \frac{x^2}{4} + \frac{y^2}{16} = 1$ (ellipse). SHM relation $v = \omega\sqrt{A^2 - x^2}$ gives $\frac{x^2}{A^2} + \frac{v^2}{(A\omega)^2} = 1$.
2. **Product Rule + Maxima (`Mathematical Tools 08 Class Notes.pdf`, `p10`):** Sum of two numbers is $3$; maximize $z = x y^2$. Set $x = 3 - y \implies z = 3y^2 - y^3$; $dz/dy = 6y - 3y^2 = 0 \implies y = 0$ ($z''=+6$, min) or $y = 2$ ($z''=-6$, max), giving $z_{\max} = 1(2)^2 = 4$.
3. **Average Velocity vs Average Force (`Mathematical Tools 10 Class Notes.pdf`, `p19–p20`):** For $v = 2t + 3t^2 + 2$ on $[0, 5]\text{ s}$, $\langle v \rangle = \frac{1}{5}\int_0^5 (2t+3t^2+2)\,dt = \frac{25+125+10}{5} = 32\text{ m/s}$ (do NOT average initial and final velocities because $a$ is non-uniform!).
4. **Expanding Sphere Related Rate (`Mathematical Tools 10 Class Notes.pdf`, `p39`, JEE Adv 2017):** Mass $M = \frac{4}{3}\pi R^3 \rho = \text{const} \implies \frac{3}{R}\frac{dR}{dt} + \frac{1}{\rho}\frac{d\rho}{dt} = 0$. Since $\frac{1}{\rho}\frac{d\rho}{dt}$ is constant, surface velocity $v = \frac{dR}{dt} \propto R$.
5. **Slope of $v$-$x$ Graph Trap (`Mathematical Tools 04 Class Notes.pdf`, `p13`):** Line from $(0, 10)$ to $(1, 0)$ gives $m = -10$, $c = 10 \implies v = -10x + 10$. (Easy to drop the minus sign or swap intercepts.)
