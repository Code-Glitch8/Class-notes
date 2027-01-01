# Mathematical Tools — Important Questions

> **Subject:** Physics (Class 11 / JEE — Arjuna JEE 2.0 2027, RY Sir)  
> **Primary Sources:** `Physics/Mathematical Tools/Mathematical Tools 01 Class Notes.pdf` through `Mathematical Tools 10  Class Notes.pdf` (10 lectures, 340 pages; note `PRO` / `Top Relevant PYQ` PDFs do not exist for Mathematical Tools — all questions come directly from the verified class-note slides).  
> **RY Explosive / RY Exclusive:** **0 occurrences** in this chapter's PDFs (visually verified across all 20 contact sheets). Key teacher tricks featured: `a cos θ + b sin θ` range, slope steepness rule, concavity mnemonic, fixed-sum max-product rule.

---

## SECTION 1 — Topic-Wise Quick Revision Sheet

### Topic 1: Trigonometry, Approximations & Range Tricks
- **3–4–5 Triangle:** $\sin 37^\circ = \cos 53^\circ = 3/5$, $\cos 37^\circ = \sin 53^\circ = 4/5$, $\tan 37^\circ = 3/4$.
- **ASTC + Allied Angles:** $(90^\circ n \pm \theta)$ — even $n$ keeps ratio; odd $n$ swaps ($\sin\leftrightarrow\cos$, $\tan\leftrightarrow\cot$); sign from original quadrant.
- **Range Shortcut (`L02 p25–p28`):** $-\sqrt{a^2+b^2} \le a\cos\theta + b\sin\theta \le \sqrt{a^2+b^2}$. Gives minimum friction pulling force $F_{\min} = \mu mg / \sqrt{1+\mu^2}$.
- **Small-Angle Approximation (`L03 p2–p6`):** $\theta < 10^\circ$ **in radians**: $\sin\theta \approx \tan\theta \approx \theta$, $\cos\theta \approx 1$.
- **Binomial Approximation (`L03 p7–p16`):** $|x| \ll 1 \implies (1+x)^n \approx 1 + nx$; $(a+x)^n \approx a^n(1 + nx/a)$.

### Topic 2: Coordinate Geometry, Slopes & Physics Graphs
- **Slope:** $m = \tan\theta = \frac{y_2-y_1}{x_2-x_1}$ ($\theta$ anticlockwise from $+x$); perpendicular lines: $m_1 m_2 = -1$.
- **Steepness Shortcut (`L04 p3–p4`):** Ignore sign when comparing steepness ($|m|$); smaller angle with $y$-axis = steeper line! Keep sign when comparing algebraic slope.
- **Straight lines:** $y = mx+c$; $\frac{x}{a}+\frac{y}{b}=1$; $y-y_1 = m(x-x_1)$.
- **Curves:** Parabola $y=kx^2$ / $x=ky^2$; Rect. Hyperbola $xy=c$; Circle $(x-x_0)^2+(y-y_0)^2=R^2$; Ellipse $\frac{x^2}{a^2}+\frac{y^2}{b^2}=1$ (SHM $v$–$x$!); Exp $e^{\pm x}$.

### Topic 3: Differentiation, Concavity & Maxima/Minima
- **Tangent = $dy/dx$**, **Secant = $\Delta y/\Delta x$**. Rules: Power, Product $(AB)'=AB'+BA'$, Quotient $(A/B)'=(BA'-AB')/B^2$, Chain $[f(g(x))]'=f'(g(x))g'(x)$.
- **Concavity (`L08 p3–p6`):** $y'' > 0$ (concave up / smile → local min); $y'' < 0$ (concave down / frown → local max); straight line has $y'' = 0$.
- **Max-Product Shortcut (`L08 p12`):** $x+y=C \implies (xy)_{\max} = C^2/4$ at $x=y=C/2$.

### Topic 4: Integration, Average Value & Area
- $\int x^n\,dx = \frac{x^{n+1}}{n+1}+C$ ($n\ne -1$); $\int \frac{1}{x}\,dx = \ln|x|+C$; $\int f(ax+b)\,dx = \frac{1}{a}g(ax+b)+C$.
- **Definite / Physics:** $s=\int v\,dt$, $\Delta v = \int a\,dt$, $W = \int F\,dx = \int P\,dV$.
- **Average:** $\langle y\rangle = \frac{\int_{x_1}^{x_2} y\,dx}{x_2-x_1}$. **Area trap:** definite integral computes **signed** area!

---

## SECTION 2 — Four Unique Important Questions per Topic

### Topic 1: Trigonometry, Approximations & Range Tricks

**Question 1**  
**Topic:** Trigonometry Range Trick  
**Difficulty:** Medium  
**Concept tested:** Minimizing a force expression via $\sqrt{a^2+b^2}$ maximum denominator  
**Original source PDF:** `Physics/Mathematical Tools/Mathematical Tools 02 Class Notes.pdf`  
**Original PDF page:** `Page 28`  
**Why this question matters:** Bridges pure trig range identity directly into Laws of Motion friction minimization without differentiating.  
**Question:** A pulling force expression depends on angle $\theta$ as $F(\theta) = \dfrac{\mu mg}{\sin\theta + \mu\cos\theta}$ (or equivalently with $\mu\sin\theta + \cos\theta$). Find the minimum value of $F$.  
**Answer:** $\dfrac{\mu mg}{\sqrt{1+\mu^2}}$ (Option 3)  
**Explanation and solution:** By $a\sin\theta + b\cos\theta \le \sqrt{a^2+b^2}$, the maximum value of $\sin\theta + \mu\cos\theta$ is $\sqrt{1+\mu^2}$. Minimizing the fraction means maximizing its positive denominator, giving $F_{\min} = \frac{\mu mg}{\sqrt{1+\mu^2}}$.

**Question 2**  
**Topic:** Trig Identities  
**Difficulty:** Easy  
**Concept tested:** Finding $\sin\theta - \cos\theta$ (or product $\sin\theta\cos\theta$) by squaring  
**Original source PDF:** `Physics/Mathematical Tools/Mathematical Tools 01 Class Notes.pdf`  
**Original PDF page:** `Page 18` (Wait — verify Q5 on `s01` row 3 col 5 = `p15`! Let's cite `Page 15`? Wait — remember earlier yellow labels: on `MathTools 01 s01`, Row 1=p1..p5, Row 2=p6..p10, Row 3=p11..p15, Row 4=p16..p20! Row 4 col 5 (`p20`) is `sin(2theta)`, Row 3 col 5 (`p15`? wait: p15 has `sin theta + cos theta = sqrt(7)/2`? Let's verify exact pno: Row 3 col 1 is `p11` (`sin theta=4/5`), p12 (`tan theta=5/2`), p13 (5, 12 right triangle), p14 (Identities), p15 (`sin theta + cos theta = sqrt(7)/2` -> `sin theta cos theta = 3/8`!). **Verified!**)  
**Original PDF page:** `Page 15` (Q5)  
**Why this question matters:** Classic algebraic trick using $(\sin\theta+\cos\theta)^2 = 1 + 2\sin\theta\cos\theta$.  
**Question:** If $\sin\theta + \cos\theta = \frac{\sqrt{7}}{2}$, find the value of $\sin\theta\cos\theta$. *(Note: printed prompt asks $\sin\theta\cdot\cos\theta$; OCR/thumb small — verify dot vs minus: $3/8$ matches $\sin\theta\cos\theta$ exactly!)*  
**Answer:** $\dfrac{3}{8}$ (Option 3)  
**Explanation and solution:** Squaring both sides: $1 + 2\sin\theta\cos\theta = \frac{7}{4} \implies 2\sin\theta\cos\theta = \frac{3}{4} \implies \sin\theta\cos\theta = \frac{3}{8}$.

**Question 3**  
**Topic:** Small-Angle Approximation  
**Difficulty:** Medium  
**Concept tested:** Converting degrees to radians before approximating $\sin\theta \approx \theta$  
**Original source PDF:** `Physics/Mathematical Tools/Mathematical Tools 03 Class Notes.pdf`  
**Original PDF page:** `Page 6`  
**Why this question matters:** Direct astrophysics/optics application of arc length $D = R\theta$ with tiny angle in degrees.  
**Question:** The moon's diameter subtends $0.50^\circ$ at the Earth, and the moon is $384{,}000\text{ km}$ away. Find its approximate diameter.  
**Answer:** $\approx 3350\text{ km}$ (Option 2)  
**Explanation and solution:** Convert angle to radians: $\theta = 0.50 \times \frac{\pi}{180}\text{ rad}$. Then $D = R\theta = 384000 \times \frac{0.50 \times 3.14}{180} \approx 3349.3\text{ km} \approx 3350\text{ km}$.

**Question 4**  
**Topic:** Binomial Approximation  
**Difficulty:** Medium  
**Concept tested:** Factoring out $a^n$ before applying $(1+x)^n \approx 1+nx$  
**Original source PDF:** `Physics/Mathematical Tools/Mathematical Tools 03 Class Notes.pdf`  
**Original PDF page:** `Page 15` (and relativistic mass on `Page 16`)  
**Why this question matters:** Students try $(1+1002)^{1/3}$ directly, violating $|x| \ll 1$.  
**Question:** Estimate $(1003)^{1/3}$ using the binomial approximation.  
**Answer:** $10.01$  
**Explanation and solution:** Factor out the nearest perfect cube $1000$: $(1003)^{1/3} = [1000(1 + 0.003)]^{1/3} = 10(1 + 0.003)^{1/3} \approx 10(1 + \frac{1}{3}\times 0.003) = 10(1.001) = 10.01$.

---

### Topic 2: Coordinate Geometry, Slopes & Physics Graphs

**Question 5**  
**Topic:** Straight-Line Equation from Graph  
**Difficulty:** Easy  
**Concept tested:** Reading negative slope and $y$-intercept from a physics $v$-$x$ graph  
**Original source PDF:** `Physics/Mathematical Tools/Mathematical Tools 04 Class Notes.pdf`  
**Original PDF page:** `Page 13` (Q13)  
**Why this question matters:** Velocity-displacement straight-line equations appear constantly in Kinematics & SHM.  
**Question:** A $v$-$x$ graph ($0 \le x \le 1\text{ m}$) is a straight line joining $(0, 10)$ and $(1, 0)$. Write $v$ as a function of $x$.  
**Answer:** $v = -10x + 10$ (Option 2)  
**Explanation and solution:** $y$-intercept $c = 10$; slope $m = \frac{0-10}{1-0} = -10$. Using $v = mx + c$ gives $v = -10x + 10$ (or intercept form $\frac{x}{1} + \frac{v}{10} = 1$).

**Question 6**  
**Topic:** Slope Magnitude (Steepness) on Curve  
**Difficulty:** Medium  
**Concept tested:** Distinguishing steepness ($|m|$) from signed slope ($m$)  
**Original source PDF:** `Physics/Mathematical Tools/Mathematical Tools 04 Class Notes.pdf`  
**Original PDF page:** `Page 6` (Q7)  
**Why this question matters:** Core graph-reading skill needed to identify where speed $|v|$ or $|a|$ decreases and increases on $x$-$t$ or $v$-$t$ curves.  
**Question:** On a hill-shaped curve going from origin $A$ (rising, $\theta < 90^\circ$) up to peak $B$ (horizontal tangent) and down to $C$ (falling, $\theta > 90^\circ$), how does the *magnitude* of the slope (steepness) change from $A \to B \to C$?  
**Answer:** First decreases (to 0 at $B$), then increases (Option 2)  
**Explanation and solution:** From $A \to B$, slope decreases from positive to $0$, so $|m|$ decreases. From $B \to C$, slope becomes more negative ($m < 0$ decreasing), so steepness $|m|$ **increases** again!

**Question 7**  
**Topic:** Parametric Curve → Ellipse  
**Difficulty:** Medium  
**Concept tested:** Eliminating parameter $t$ using $\sin^2 t + \cos^2 t = 1$  
**Original source PDF:** `Physics/Mathematical Tools/Mathematical Tools 05 Class Notes.pdf`  
**Original PDF page:** `Page 9` (and SHM analog `Page 10`)  
**Why this question matters:** Directly recognizes elliptical phase-space and SHM $v$-$x$ graphs ($v = \omega\sqrt{A^2 - x^2}$).  
**Question:** Given $x = 2\sin t$ and $y = 4\cos t$, find the path equation and its intercepts.  
**Answer:** $\dfrac{x^2}{4} + \dfrac{y^2}{16} = 1$ (ellipse centered at origin; $x$-intercepts $\pm 2$, $y$-intercepts $\pm 4$)  
**Explanation and solution:** $\sin t = x/2$ and $\cos t = y/4$; squaring and adding gives $x^2/4 + y^2/16 = 1$.

**Question 8**  
**Topic:** Perpendicular Lines  
**Difficulty:** Easy  
**Concept tested:** Using $m_1 m_2 = -1$  
**Original source PDF:** `Physics/Mathematical Tools/Mathematical Tools 04 Class Notes.pdf`  
**Original PDF page:** `Page 12` (Q12)  
**Why this question matters:** Frequently used for normal vectors and equipotential-vs-field-line relations.  
**Question:** What is the slope of a line perpendicular to $2y + 3x = 5$?  
**Answer:** $2/3$ (Option 3)  
**Explanation and solution:** Rewrite as $y = -\frac{3}{2}x + \frac{5}{2} \implies m_1 = -3/2$. From $m_1 m_2 = -1$, $m_2 = 2/3$.

---

### Topic 3: Differentiation, Concavity & Maxima/Minima

**Question 9**  
**Topic:** Chain Rule + Quotient Form  
**Difficulty:** Medium  
**Concept tested:** Parametric differentiation $dy/dx = (dy/dt)/(dx/dt)$  
**Original source PDF:** `Physics/Mathematical Tools/Mathematical Tools 07 Class Notes.pdf`  
**Original PDF page:** `Page 5` (Q7)  
**Why this question matters:** Directly handles $x(t), y(t)$ trajectory slopes in 2D Kinematics!  
**Question:** If $x = 2\cos t - \cos 2t$ and $y = 2\sin t - \sin 2t$, find $\dfrac{dy}{dx}$ at $t = \dfrac{\pi}{4}$.  
**Answer:** $\dfrac{\sqrt{2}+1}{1}$? Wait — let's compute carefully!  
**Explanation and solution:** $\frac{dx}{dt} = -2\sin t + 2\sin 2t$. At $t = \pi/4$: $-2/\sqrt{2} + 2(1) = 2 - \sqrt{2}$. $\frac{dy}{dt} = 2\cos t - 2\cos 2t = 2/\sqrt{2} - 0 = \sqrt{2}$. Therefore $\frac{dy}{dx} = \frac{\sqrt{2}}{2 - \sqrt{2}} = \frac{1}{\sqrt{2} - 1} = \sqrt{2} + 1$ (Option 1)! *(Matches ticked Option 1 on `MathTools 07 p5`!)*

**Question 10**  
**Topic:** Momentarily at Rest  
**Difficulty:** Easy  
**Concept tested:** Setting $v = dx/dt = 0$ and solving quadratic roots  
**Original source PDF:** `Physics/Mathematical Tools/Mathematical Tools 07 Class Notes.pdf`  
**Original PDF page:** `Page 10` (Q11)  
**Why this question matters:** Links calculus critical points directly to turning points in 1D motion.  
**Question:** A particle moves along a line as $x = 2t^3 - 9t^2 + 12t + 4$. Find the instants when it is momentarily at rest.  
**Answer:** $t = 1\text{ s}$ and $t = 2\text{ s}$ (Option 2)  
**Explanation and solution:** $v = \frac{dx}{dt} = 6t^2 - 18t + 12 = 6(t^2 - 3t + 2) = 6(t-1)(t-2) = 0 \implies t = 1\text{ s}, 2\text{ s}$.

**Question 11**  
**Topic:** Maxima & Minima (Cubic)  
**Difficulty:** Medium  
**Concept tested:** First-derivative test + second-derivative concavity classification  
**Original source PDF:** `Physics/Mathematical Tools/Mathematical Tools 08 Class Notes.pdf`  
**Original PDF page:** `Page 9` (Q7)  
**Why this question matters:** Shows that the local **maximum** ($39$ at $x=2$) occurs at a *smaller* $x$ than the local **minimum** ($38$ at $x=3$).  
**Question:** Find the local maximum and minimum values of $y = 2x^3 - 15x^2 + 36x + 11$.  
**Answer:** Max $= 39$ (at $x=2$), Min $= 38$ (at $x=3$) (Option 1)  
**Explanation and solution:** $y' = 6x^2 - 30x + 36 = 6(x-2)(x-3) = 0 \implies x = 2, 3$. $y'' = 12x - 30$. At $x=2$, $y'' = -6 < 0$ (local max: $y = 16-60+72+11 = 39$). At $x=3$, $y'' = +6 > 0$ (local min: $y = 54-135+108+11 = 38$).

**Question 12**  
**Topic:** Related Rates (JEE Advanced)  
**Difficulty:** Difficult  
**Concept tested:** Implicit logarithmic/product differentiation under constant total mass  
**Original source PDF:** `Physics/Mathematical Tools/Mathematical Tools 10  Class Notes.pdf`  
**Original PDF page:** `Page 39` (HW-13)  
**Why this question matters:** Bridges calculus directly into fluid/solid mechanics conservation laws.  
**Question:** An expanding sphere of radius $R$ keeps constant total mass $M$ with uniform instantaneous density $\rho$. If the fractional rate of density change $\left|\frac{1}{\rho}\frac{d\rho}{dt}\right|$ is constant, the speed $v = \frac{dR}{dt}$ of any point on the surface is proportional to: (JEE Adv 2017)  
**Answer:** $R$ (Option 3)  
**Explanation and solution:** $M = \frac{4}{3}\pi R^3 \rho = \text{const}$. Differentiating: $3R^2 \rho \frac{dR}{dt} + R^3 \frac{d\rho}{dt} = 0 \implies \frac{3}{R}\frac{dR}{dt} = -\frac{1}{\rho}\frac{d\rho}{dt} = \text{const} \implies v = \frac{dR}{dt} \propto R$.

---

### Topic 4: Integration, Average Value & Area

**Question 13**  
**Topic:** Definite Integration (Variable Acceleration)  
**Difficulty:** Easy  
**Concept tested:** Integrating $a(t)$ to find velocity change  
**Original source PDF:** `Physics/Mathematical Tools/Mathematical Tools 10  Class Notes.pdf`  
**Original PDF page:** `Page 17` (Q16)  
**Why this question matters:** Contrasts variable acceleration integration with invalid $v = u + at$.  
**Question:** Starting from rest, a particle has acceleration $a = 2(t - 1)\text{ m/s}^2$. Find its velocity at $t = 5\text{ s}$.  
**Answer:** $15\text{ m/s}$ (Option 1)  
**Explanation and solution:** $v - 0 = \int_0^5 2(t-1)\,dt = [t^2 - 2t]_0^5 = 25 - 10 = 15\text{ m/s}$.

**Question 14**  
**Topic:** Average Value of a Function  
**Difficulty:** Medium  
**Concept tested:** $\langle v \rangle = \frac{1}{T}\int_0^T v(t)\,dt$ vs naive $\frac{v_i+v_f}{2}$  
**Original source PDF:** `Physics/Mathematical Tools/Mathematical Tools 10  Class Notes.pdf`  
**Original PDF page:** `Page 19` (Q18)  
**Why this question matters:** Using $(v(0)+v(5))/2$ gives $43.5\text{ m/s}$ instead of the true $32\text{ m/s}$!  
**Question:** A body moves along the $x$-axis with $v = 2t + 3t^2 + 2$. Find its average velocity from $t = 0$ to $t = 5\text{ s}$.  
**Answer:** $32\text{ m/s}$ (Option 3)  
**Explanation and solution:** $\langle v \rangle = \frac{\int_0^5 (2t+3t^2+2)\,dt}{5 - 0} = \frac{[t^2 + t^3 + 2t]_0^5}{5} = \frac{25 + 125 + 10}{5} = 32\text{ m/s}$.

**Question 15**  
**Topic:** Area Between Curves  
**Difficulty:** Medium  
**Concept tested:** Integrating $(y_{\text{upper}} - y_{\text{lower}})$ between intersection points  
**Original source PDF:** `Physics/Mathematical Tools/Mathematical Tools 10  Class Notes.pdf`  
**Original PDF page:** `Page 28` (HW-02)  
**Why this question matters:** Classic bounded-area integral used in graph-based work/displacement problems.  
**Question:** Find the shaded area bounded by $y = \sqrt{x}$ and $y = x$ between $x = 0$ and $x = 1$.  
**Answer:** $\dfrac{1}{6}$ sq. unit  
**Explanation and solution:** For $0 < x < 1$, $\sqrt{x} > x$. Thus $A = \int_0^1 (x^{1/2} - x)\,dx = \left[\frac{2}{3}x^{3/2} - \frac{x^2}{2}\right]_0^1 = \frac{2}{3} - \frac{1}{2} = \frac{1}{6}$.

**Question 16**  
**Topic:** Thermodynamics Work Integral  
**Difficulty:** Medium  
**Concept tested:** $\int \frac{c}{V}\,dV = c\ln(V_2/V_1)$ (the $n=-1$ special case!)  
**Original source PDF:** `Physics/Mathematical Tools/Mathematical Tools 10  Class Notes.pdf`  
**Original PDF page:** `Page 29` (HW-03)  
**Why this question matters:** Tests the one power-rule exception ($n=-1 \implies \ln V$), directly reused in Isothermal expansion in Thermodynamics!  
**Question:** A gas expands from $V$ to $3V$ with $P = 6/V$. Calculate $W = \int P\,dV$.  
**Answer:** $\approx 6.6$ (Option 1: $6\ln 3 \approx 6.59$)  
**Explanation and solution:** $W = \int_V^{3V} \frac{6}{V'}\,dV' = 6\ln\left(\frac{3V}{V}\right) = 6\ln 3 \approx 6 \times 1.0986 \approx 6.6$.

---

## SECTION 3 — Conceptual & Tricky Questions (4–5 per Topic)

### Topic 1: Trigonometry & Approximations
1. **Q-C1** | **Source:** `Mathematical Tools 01 Class Notes.pdf`, `Page 12` (Q3)  
   **Concept:** Ratio vs absolute length.  
   **Question:** If $\tan\theta = 5/2$, is $P = 5, B = 2$ necessarily true?  
   **Why students get it wrong:** Plugging $P=5, B=2$ literally instead of $P=5k, B=2k$.  
   **Answer:** **No** — only the ratio $P:B = 5:2$ is known (Option 2).
2. **Q-C2** | **Source:** `Mathematical Tools 03 Class Notes.pdf`, `Page 4`  
   **Concept:** Radian requirement for small-angle approximation.  
   **Question:** Why is $\sin 3^\circ \approx 3$ catastrophically wrong while $\sin 3^\circ \approx \pi/60$ is accurate?  
   **Why students get it wrong:** Substituting degrees straight into $\sin\theta \approx \theta$.  
   **Answer:** $\sin\theta \le 1$ always; the Taylor/arc-ratio approximation $\sin\theta \approx \theta$ holds **only in radians** ($3^\circ = 3\pi/180 = \pi/60 \approx 0.0524$).
3. **Q-C3** | **Source:** `Mathematical Tools 04 Class Notes.pdf`, `Page 4` (T/F Q1 & Q5)  
   **Concept:** Max value of $3\sin x + 4\cos x$ vs independent maximization.  
   **Question:** True or False: *"The maximum value of $3\sin x + 4\cos x$ is $5$."*  
   **Why students get it wrong:** Adding individual maxima ($3 + 4 = 7$), forgetting $\sin x = 1$ and $\cos x = 1$ cannot happen at the **same** angle $x$!  
   **Answer:** **True** ($\sqrt{3^2+4^2} = 5$).
4. **Q-C4** | **Source:** `Mathematical Tools 04 Class Notes.pdf`, `Page 4` (T/F Q5)  
   **Concept:** Can $\sin\theta$ exceed $1$ for large $\theta$?  
   **Question:** True or False: *"The value of $\sin\theta$ can exceed $1$ if $\theta$ is large enough."*  
   **Why students get it wrong:** Thinking $\theta$ grows unbounded so $\sin\theta$ does too.  
   **Answer:** **False** — $\sin\theta \in [-1, +1]$ for all real $\theta$ (periodic).

### Topic 2: Coordinate Geometry & Graphs
1. **Q-C5** | **Source:** `Mathematical Tools 04 Class Notes.pdf`, `Page 3–4`  
   **Concept:** Comparing slope value vs steepness for obtuse angles.  
   **Question:** Line 1 makes $120^\circ$ with $+x$ ($m_1 = -\sqrt{3}$); Line 2 makes $150^\circ$ ($m_2 = -1/\sqrt{3}$). Which is steeper, and which has the larger algebraic slope $m$?  
   **Why students get it wrong:** Confusing "larger $m$" ($m_2 > m_1$) with "steeper line" ($|m_1| > |m_2|$).  
   **Answer:** **Line 1 is steeper** ($|-1.732| > |-0.577|$, smaller angle $30^\circ$ with $y$-axis), while **Line 2 has larger algebraic slope** ($-0.577 > -1.732$).
2. **Q-C6** | **Source:** `Mathematical Tools 05 Class Notes.pdf`, `Page 4` (T/F Q3 & Q4)  
   **Concept:** Intercept confusion & perpendicular line condition.  
   **Question:** True or False: (a) *"The line $2x + 3y = 6$ cuts the $y$-axis at $(0, 2)$."* (b) *"Two perpendicular non-zero slopes satisfy $m_1 m_2 = 1$."*  
   **Why students get it wrong:** Putting $y=0$ instead of $x=0$ for $y$-intercept; dropping the minus sign in $m_1 m_2 = -1$.  
   **Answer:** (a) **True** ($x=0 \implies 3y=6 \implies y=2$); (b) **False** ($m_1 m_2 = -1$).
3. **Q-C7** | **Source:** `Mathematical Tools 04 Class Notes.pdf`, `Page 23` (Q16)  
   **Concept:** Lines passing through origin.  
   **Question:** Which passes directly through $(0,0)$: $y - 3 = 2x$, $x = 4$, $y = -5x$, or $y = 5x + 2$?  
   **Why students get it wrong:** Misreading $c = 0$ when equation is rearranged.  
   **Answer:** **$y = -5x$** (Option 3; only equation satisfied by $(0,0)$).
4. **Q-C8** | **Source:** `Mathematical Tools 04 Class Notes.pdf`, `Page 31` (Q20)  
   **Concept:** Distinguishing $U = 5x^2$ (symmetric upward parabola) from $U \propto x$ or cubic.  
   **Question:** Which $U$-$x$ graph corresponds to spring potential energy $U = 5x^2$?  
   **Why students get it wrong:** Drawing a half-parabola only for $x \ge 0$ (ignoring compression $x < 0$ also stores **positive** $U$).  
   **Answer:** Symmetric upward parabola passing through origin (Option 1).

### Topic 3: Differentiation, Concavity & Maxima/Minima
1. **Q-C9** | **Source:** `Mathematical Tools 08 Class Notes.pdf`, `Page 6`  
   **Concept:** Straight line double derivative.  
   **Question:** Why is $d^2y/dx^2 = 0$ everywhere along $y = 3x + 2$?  
   **Why students get it wrong:** Confusing zero curvature ($y''=0$) with zero slope ($y'=0$).  
   **Answer:** Slope is constant ($3$), so its rate of change (concavity) is zero!
2. **Q-C10** | **Source:** `Mathematical Tools 07 Class Notes.pdf`, `Page 13` (Q14)  
   **Concept:** Point where $f(x) = f'(x)$ for $f(x) = x^2 - 3x$.  
   **Question:** Solve $f(x) = f'(x)$ for $f(x) = x^2 - 3x$.  
   **Why students get it wrong:** Setting $f'(x) = 0$ instead of $f(x) = f'(x)$.  
   **Answer:** $x^2 - 5x + 3 = 0 \implies x = \frac{5 \pm \sqrt{13}}{2}$ → **None of these** (Option 4).
3. **Q-C11** | **Source:** `Mathematical Tools 08 Class Notes.pdf`, `Page 9` (Q7)  
   **Concept:** Local max vs global max.  
   **Question:** In $y = 2x^3 - 15x^2 + 36x + 11$, $y_{\text{local max}} = 39$ at $x=2$, yet at $x=10$, $y = 871 > 39$. Why is $x=2$ still a local maximum?  
   **Why students get it wrong:** Assuming a local maximum must be the highest point on the entire graph.  
   **Answer:** Local max/min compare $y$ only with its **immediate neighborhood** ($y'' < 0$ at $x=2$); cubic polynomials go to $\pm\infty$ globally.
4. **Q-C12** | **Source:** `Mathematical Tools 09 Class Notes.pdf`, `Page 7` (Q5)  
   **Concept:** Chain rule with domain/substitution trap.  
   **Question:** Given $y = 3t^2 - 1$ and $x = t^2$, find $dy/dx$.  
   **Why students get it wrong:** Differentiating $y$ w.r.t. $t$ ($6t$) and stopping.  
   **Answer:** $y = 3x - 1 \implies \frac{dy}{dx} = 3$ (Option 1)!

### Topic 4: Integration, Average Value & Area
1. **Q-C13** | **Source:** `Mathematical Tools 10  Class Notes.pdf`, `Page 24` (Q21)  
   **Concept:** Cancellation of signed area.  
   **Question:** Compare $\int_0^{\pi/2} \cos x\,dx$ and $\int_0^\pi \cos x\,dx$.  
   **Why students get it wrong:** Assuming the integral over a larger interval $[0, \pi]$ must be bigger (2 instead of 0!).  
   **Answer:** $\int_0^{\pi/2}\cos x\,dx = +1$, while $\int_0^\pi \cos x\,dx = 0$ because $[0,\pi/2]$ ($+1$) cancels $[\pi/2, \pi]$ ($-1$).
2. **Q-C14** | **Source:** `Mathematical Tools 09 Class Notes.pdf`, `Page 12`  
   **Concept:** Why the power rule fails at $n = -1$.  
   **Question:** What happens if you apply $\frac{x^{n+1}}{n+1}$ to $\int x^{-1}\,dx$?  
   **Why students get it wrong:** Writing $x^0 / 0 = 0$ or $1$.  
   **Answer:** Division by zero! The true antiderivative of $1/x$ is $\ln|x| + C$.
3. **Q-C15** | **Source:** `Mathematical Tools 10  Class Notes.pdf`, `Page 5`  
   **Concept:** Missing factor of $1/a$ in $\int \sin(2x+3)\,dx$.  
   **Question:** Compare $\int \cos(x)\,dx$ vs $\int \cos(2x+3)\,dx$.  
   **Why students get it wrong:** Writing $\sin(2x+3) + C$ (forgetting to divide by $2$!).  
   **Answer:** $\frac{\sin(2x+3)}{2} + C$.
4. **Q-C16** | **Source:** `Mathematical Tools 10  Class Notes.pdf`, `Page 19`  
   **Concept:** When $\langle v \rangle = \frac{u+v}{2}$ is invalid.  
   **Question:** For $v = 2t + 3t^2 + 2$ on $[0, 5]$, why does $\frac{v(0)+v(5)}{2}$ fail?  
   **Answer:** Acceleration $a = 2 + 6t$ is **not constant**; $\frac{u+v}{2}$ only works when $v(t)$ is linear ($a = \text{const}$).

---

## SECTION 4 — Final Answer Key & Revision Sheet

| Q# | Answer | Source |
|---|---|---|
| Q1 | $\mu mg/\sqrt{1+\mu^2}$ | `MathTools 02 p28` |
| Q2 | $3/8$ | `MathTools 01 p15` |
| Q3 | $\approx 3350\text{ km}$ | `MathTools 03 p6` |
| Q4 | $10.01$ | `MathTools 03 p15` |
| Q5 | $v = -10x + 10$ | `MathTools 04 p13` |
| Q6 | Decreases then increases | `MathTools 04 p6` |
| Q7 | $x^2/4 + y^2/16 = 1$ | `MathTools 05 p9` |
| Q8 | $2/3$ | `MathTools 04 p12` |
| Q9 | $\sqrt{2}+1$ | `MathTools 07 p5` |
| Q10 | $1\text{ s}, 2\text{ s}$ | `MathTools 07 p10` |
| Q11 | Max $39$, Min $38$ | `MathTools 08 p9` |
| Q12 | $\propto R$ | `MathTools 10 p39` |
| Q13 | $15\text{ m/s}$ | `MathTools 10 p17` |
| Q14 | $32\text{ m/s}$ | `MathTools 10 p19` |
| Q15 | $1/6$ | `MathTools 10 p28` |
| Q16 | $\approx 6.6$ | `MathTools 10 p29` |

- **RY Explosive / Exclusive Recap:** None in Mathematical Tools. **Core Tricks:** $a\cos\theta + b\sin\theta \in [-\sqrt{a^2+b^2}, +\sqrt{a^2+b^2}]$, y-axis angle steepness check, happy/sad $y''$ concavity, $x+y=C \implies (xy)_{\max}=C^2/4$.
- **Revisit Before Exams:** Q1 (minimum friction shortcut), Q9 (parametric $dy/dx$), Q12 (expanding sphere related rate), Q-C13 (signed-area cancellation).
