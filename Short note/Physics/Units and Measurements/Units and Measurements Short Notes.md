# Units and Measurements — Short Notes

> **Subject:** Physics (Class 11 / JEE — Arjuna JEE 2.0 2027, Rahul Yadav / RY Sir)  
> **Primary Source PDFs:**
> - `Physics/Units and Measurements/Units and Measurements 01 Class Notes.pdf` through `Units and Measurements 13 Class Notes.pdf` (13 lectures, 373 pages)
> - `Physics/Units and Measurements/PRO 01  Units and Measurements.pdf` (11 pages)
> - **Cross-Chapter Source:** `Physics/Mathematical Tools/Mathematical Tools 01 Class Notes.pdf` (`p4–p13`, solving error-propagation HW from Lecture 13)
>
> **Coverage Note:** `Units and Measurements 13 Class Notes.pdf` (`p2`) explicitly notes *"Baad mei cover: Vernier Calliper, Screw Gauge"* — those two measuring instruments are **not** included in the current PDF collection.
> **RY Explosive / RY Exclusive Scan:** **0 occurrences** found across all 13 class-note PDFs (visually verified across all 23 contact sheets) and PRO 01.

---

## 1. Physical Quantities, Measurement & Systems of Units

**Sources:** `Units and Measurements 01 Class Notes.pdf` (`p14–p22`), `Units and Measurements 02 Class Notes.pdf` (`p3–p17`)

### Concepts & Definitions
- **Physical Quantity:** Any quantity that can be measured and used to express laws of nature and physical phenomena (e.g., length, mass, time, speed, force).
- **Measurement:** Comparison of a physical quantity with a well-defined standard reference (called a **unit**) of the same kind.
- **Characteristics of a Standard Unit** (`L02 p7`): (1) Well-defined, (2) Invariable (independent of external factors like temperature/pressure), (3) Reproducible (easily available), (4) Universally accepted.
- **Classification:**
  - *By dependency:* **Fundamental (Base)** quantities (7 SI base quantities, independent of each other) vs **Derived** quantities (expressed using fundamental quantities).
  - *By directionality:* **Scalar** (magnitude only; obeys ordinary algebra) vs **Vector** (magnitude + direction + **must obey laws of vector algebra**).

### Core Formula & SI Base Units
$$Q = n u \implies n_1 u_1 = n_2 u_2 = \text{constant} \qquad \left(n \propto \frac{1}{u}\right)$$

| # | Fundamental Quantity | SI Unit | Symbol | Dimension |
|---|---|---|---|---|
| 1 | Length | metre | $\text{m}$ | $[\text{L}]$ |
| 2 | Mass | kilogram | $\text{kg}$ | $[\text{M}]$ |
| 3 | Time | second | $\text{s}$ | $[\text{T}]$ |
| 4 | Thermodynamic Temperature | kelvin | $\text{K}$ | $[\text{K}]$ or $[\Theta]$ |
| 5 | Electric Current | ampere | $\text{A}$ | $[\text{A}]$ or $[\text{I}]$ |
| 6 | Amount of Substance | mole | $\text{mol}$ | $[\text{mol}]$ |
| 7 | Luminous Intensity | candela | $\text{cd}$ | $[\text{cd}]$ |

- **Systems of Units** (`L02 p5–p7`): **FPS** (foot, pound, second — British Engineering), **CGS** (cm, g, s — Gaussian), **MKS** (m, kg, s).

### Common Mistake / Trap
- **Electric current is a scalar, NOT a vector** (`L02 p14`, `L03 p5`): Even though it has magnitude and direction in a wire, two currents of $3\text{ A}$ and $2\text{ A}$ meeting at a junction give $5\text{ A}$ regardless of angle — it fails vector addition.

---

## 2. Dimensions & Dimensional Formulae

**Sources:** `Units and Measurements 03 Class Notes.pdf` (`p6–p18`), `Units and Measurements 04 Class Notes.pdf` (`p7–p24`), `Units and Measurements 05 Class Notes.pdf` (`p2–p3`), `Units and Measurements 09 Class Notes.pdf` (`p1–p2`)

### Concepts & Key Rules
- **Dimensions** are the exponents to which the fundamental quantities are raised to represent a derived quantity.
- **Dimensionless vs Unitless** (`L07 p13–p15`):
  - Every **unitless** quantity (refractive index $\mu$, strain $\Delta L/L$, relative density, Reynolds number, mole fraction, coefficient of friction) is **always dimensionless** ($[\text{M}^0\text{L}^0\text{T}^0]$).
  - A **dimensionless** quantity **may still have a unit** — specifically the two **supplementary units** (`L06 p14–p18`):
    - Plane angle $\theta = \frac{\text{arc}}{R}$ (SI unit: **radian**, $[\text{M}^0\text{L}^0\text{T}^0]$)
    - Solid angle $\Omega = \frac{A}{R^2} = 2\pi(1 - \cos\theta)$ for a cone of semi-vertical angle $\theta$ (SI unit: **steradian**, $[\text{M}^0\text{L}^0\text{T}^0]$; full sphere $= 4\pi\text{ sr}$, hemisphere $= 2\pi\text{ sr}$).

### High-Yield Same-Dimension Groups (`L03 p13–p18`, `L04 p12–p13`, `L09 p1–p2`)

| Dimensional Formula | Physical Quantities Sharing It |
|---|---|
| $[\text{L}]$ | Distance, displacement, radius, radius of gyration, light year, parsec, AU |
| $[\text{LT}^{-1}]$ | Speed, velocity, average/escape/orbital/terminal/critical velocity |
| $[\text{LT}^{-2}]$ | Acceleration, $g$, centripetal/centrifugal acceleration, gravitational field intensity |
| $[\text{MLT}^{-2}]$ | Force, weight, tension, thrust, friction, normal reaction, viscous/buoyant/spring/electrostatic/magnetic force |
| $[\text{ML}^2\text{T}^{-2}]$ | Work, all forms of energy (KE, PE, heat, thermal), **torque** ($\vec{r}\times\vec{F}$) |
| $[\text{ML}^{-1}\text{T}^{-2}]$ | Pressure, stress, Young's modulus, Bulk modulus, modulus of rigidity, energy density ($E/V$) |
| $[\text{MT}^{-2}]$ | **Surface tension** ($F/L$), spring constant ($k = F/x$) — *NOT tension force!* |
| $[\text{MLT}^{-1}]$ | Linear momentum, **impulse** ($\Delta p$) |
| $[\text{ML}^2\text{T}^{-1}]$ | Angular momentum ($L = mvr$), **Planck's constant** ($h = E/\nu$), angular impulse |
| $[\text{ML}^{-1}\text{T}^{-1}]$ | Coefficient of viscosity $\eta$ ($\text{Pa}\cdot\text{s}$, from $F = 6\pi\eta r v$) |
| $[\text{ML}^2\text{T}^{-3}]$ | Power ($W/t$) |
| $[\text{M}^{-1}\text{L}^3\text{T}^{-2}]$ | Universal gravitational constant $G$ |
| $[\text{L}^2\text{T}^{-2}\text{K}^{-1}]$ | Specific heat capacity $S$ ($Q = mS\Delta T$) |
| $[\text{MT}^{-3}\text{K}^{-4}]$ | Stefan's constant $\sigma$ ($P = \sigma A T^4$) |
| $[\text{M}^{-1}\text{L}^{-3}\text{T}^4\text{I}^2]$ | Permittivity of free space $\varepsilon_0$ |
| $[\text{MT}^{-2}\text{I}^{-1}]$ | Magnetic field $B$ ($F = qvB$) |
| $[\text{ML}^2\text{T}^{-3}\text{I}^{-2}]$ | Electrical resistance $R$ ($V = IR$) |
| $[\text{MLT}^{-3}\text{K}^{-1}]$ | Thermal conductivity $K$ ($P = KA\Delta T/L$) |
| $[\text{ML}^2\text{T}^{-2}\text{mol}^{-1}\text{K}^{-1}]$ | Universal gas constant $R$ ($PV = nRT$) |
| $[\text{ML}^2\text{T}^{-2}\text{K}^{-1}]$ | Boltzmann constant $k_B$ ($E = \frac{3}{2}k_B T$) |

- **Quick Operators** (`L04 p22–p23`): *"Gradient"* → **divide by $[\text{L}]$** (e.g., velocity gradient $[\text{T}^{-1}]$, pressure gradient $[\text{ML}^{-2}\text{T}^{-2}]$); *"Flux"* → **multiply by $[\text{L}^2]$** (area).

### Common Mistake / Trap
- **Surface Tension vs Tension** (`L04 p13`, `L05 p4`): Both contain the word *"tension"*, but tension is a force $[\text{MLT}^{-2}]$, while surface tension is force per unit length $[\text{MT}^{-2}]$.
- **Angular impulse vs Linear impulse** (`L05 p4`): Linear impulse $= [\text{MLT}^{-1}]$; angular impulse $= [\text{ML}^2\text{T}^{-1}]$.

---

## 3. Principle of Homogeneity & Applications of Dimensional Analysis

**Sources:** `Units and Measurements 05 Class Notes.pdf` (`p9–p21`), `Units and Measurements 06 Class Notes.pdf` (`p19–p26`), `Units and Measurements 07 Class Notes.pdf` (`p9–p12`), `Units and Measurements 08 Class Notes.pdf` (`p6–p20`), `Units and Measurements 09 Class Notes.pdf` (`p9–p23`), `Units and Measurements 10 Class Notes.pdf` (`p12–p14`)

### Principle of Homogeneity (POH)
- Only physical quantities having the **same dimensions** can be **added, subtracted, or equated** (`L05 p9–p10`). Quantities with *different* dimensions can be **multiplied or divided** (`L05 p13`).
- Arguments of **trigonometric**, **exponential**, and **logarithmic** functions — and the functions themselves — are **purely dimensionless** (`L06 p19–p26`, `L07 p9–p11`).
  - Example: In $y = A\sin(\omega t - kx)$, $[\omega t] = [kx] = 1$, $[y] = [A]$.
  - Example: In $p = p_0 e^{-\alpha t^2}$, $[\alpha t^2] = 1 \implies [\alpha] = [\text{T}^{-2}]$.

### Core Applications
1. **Finding dimensions of unknown constants** — e.g., Van der Waals equation $\left(P + \frac{an^2}{V^2}\right)(V - nb) = nRT \implies [a] = [\text{ML}^5\text{T}^{-2}\text{mol}^{-2}]$, $[b] = [\text{L}^3\text{mol}^{-1}]$, and $[ab/V^2] = [PV] = [\text{energy}]$ (`L05 p18–p19`).
2. **Checking dimensional correctness** (`L08 p6–p12`):
   - Dimensionally **incorrect** $\implies$ **definitely physically incorrect**.
   - Dimensionally **correct** $\implies$ **may or may not be physically correct** (e.g., $KE = 4mv^2$ is dimensionally valid but wrong!).
3. **Deriving relations between physical quantities:** Write $Q = k A^x B^y C^z$, match exponents of M, L, T (or new basis quantities), solve linear system.
4. **Unit conversion between systems:**
   $$n_1 \left[\text{M}_1^a \text{L}_1^b \text{T}_1^c\right] = n_2 \left[\text{M}_2^a \text{L}_2^b \text{T}_2^c\right] \implies n_2 = n_1 \left(\frac{\text{M}_1}{\text{M}_2}\right)^a \left(\frac{\text{L}_1}{\text{L}_2}\right)^b \left(\frac{\text{T}_1}{\text{T}_2}\right)^c$$
   - Key conversions: $1\text{ N} = 10^5\text{ dyne}$, $1\text{ J} = 10^7\text{ erg}$ (`L09 p19–p20`).

### Teacher Shortcut — 3×3 Determinant Test for Fundamental Quantities (`L10 p12`)
> **When to use:** Testing whether 3 physical quantities $(P, Q, R)$ can be chosen as a new set of fundamental (base) quantities (e.g., `PRO 01 Q10`, `L10 p11`).
> 1. Form the $3 \times 3$ matrix of their $[\text{M}, \text{L}, \text{T}]$ exponents as rows.
> 2. Compute its determinant $\Delta$.
> 3. If $\Delta = 0$, one quantity can be expressed in terms of the other two (**dimensionally dependent**) $\implies$ **CANNOT** form a fundamental set! If $\Delta \ne 0$, they are independent and **can** form a fundamental set.

### Limitations of Dimensional Analysis (`L10 p13–p14`, `L09 p5`)
1. Cannot uniquely identify a quantity from its dimension (e.g., torque vs work).
2. Cannot determine dimensionless proportionality constants (e.g., $2\pi$, $1/2$).
3. Cannot derive relations involving addition/subtraction (e.g., $s = ut + \frac{1}{2}at^2$).
4. Cannot derive formulas with trigonometric, logarithmic, or exponential functions.
5. In mechanics (only M, L, T), cannot uniquely derive a formula involving **more than 3** independent variables (3 equations, >3 unknowns).

---

## 4. Significant Figures, Scientific Notation, Order of Magnitude & Rounding Off

**Sources:** `Units and Measurements 10 Class Notes.pdf` (`p15–p28`), `Units and Measurements 11 Class Notes.pdf` (`p4–p28`), `Units and Measurements 12 Class Notes.pdf` (`p6–p7`), `Units and Measurements 13 Class Notes.pdf` (`p3–p4`)

### Counting Significant Figures (SF) (`L10 p17`, `L12 p6–p7`, `L13 p3`)
1. All non-zero digits are significant.
2. **Trapped zeros** (between non-zero digits) are always significant (`2003` → 4 SF).
3. **Leading zeros** (left of first non-zero digit) are **never** significant (`0.003205` → 4 SF).
4. **Trailing zeros** are significant **only if a decimal point is present** (`43004` → 5, `25300` → 3, `253.00` → 5, `30.002` → 5).
5. **Exact numbers** (counts of objects, pure formula constants like $\pi, 2, 3, 4$) have **infinite** SF (`L13 p3`).
6. Changing units or writing in scientific notation **must not change SF** (`L12 p6–p7`): e.g., $10\text{ m} = 1.0 \times 10^3\text{ cm}$ (2 SF), NOT $1000\text{ cm}$ (1 SF).

### Scientific Notation & Order of Magnitude (`L10 p20–p22`, `L11 p4`)
Write number as $a \times 10^b$ with $1 \le a < 10$:
- If $a < 5$ (i.e., $a \le 4.999\dots$): Order of magnitude $= b$.
- If $a \ge 5$: Order of magnitude $= b + 1$ (`JEE Main 2024`, `L11 p4`! Note teacher marks $a < 5 \to b$, $a \ge 5 \to b+1$; standard NCERT sometimes uses $\sqrt{10}\approx 3.16$ — **in RY Sir's notes and JEE Main 2024 `L11 p4`, threshold is $5$!**).

### Rounding Off Rules (`L10 p26–p28`, `L11 p6–p14`)
- Digit to drop $< 5$: preceding digit unchanged.
- Digit to drop $> 5$: preceding digit $+1$.
- Digit to drop **$= 5$**:
  - Followed by any **non-zero** digit: preceding digit $+1$.
  - Followed by nothing / **only zeros**: if preceding digit is **even**, leave unchanged; if **odd**, $+1$ (round-to-even). Example (`L11 p13`): `2.745` → `2.74`, `2.735` → `2.74`.

### Arithmetic Operations with SF (`L11 p15–p28`)
- **Addition / Subtraction:** Keep the **minimum number of decimal places** among the operands (e.g., $2.3\text{ kg} + 0.02015\text{ kg} + 0.02017\text{ kg} = 2.34032 \to 2.3\text{ kg}$, `L11 p27`).
- **Multiplication / Division:** Keep the **minimum number of significant figures** among the operands (e.g., $32.3 \times 1125 / 27.4 = 1326.186 \to 1330$, 3 SF, `L11 p26`).

---

## 5. Types of Errors & Error Propagation

**Sources:** `Units and Measurements 12 Class Notes.pdf` (`p8–p31`), `Units and Measurements 13 Class Notes.pdf` (`p5–p31`), `Mathematical Tools 01 Class Notes.pdf` (`p4–p13`)

### Error Types (`L12 p8–p11`)
- **Systematic (Determinate):** Shifts all readings consistently in one direction (zero error, faulty instrument, environmental conditions); reduced by calibration/better design.
- **Random (Indeterminate):** Unpredictable sign/magnitude fluctuations causing scatter; reduced by taking **many readings and averaging**.
- **Gross (Blunder):** Human carelessness (wrong scale reading, misrecording); eliminated by repeating carefully.

### Error Measures (for $n$ readings $a_1, a_2, \dots, a_n$)
- **Best estimate (mean):** $\bar{a} = \frac{1}{n}\sum_{i=1}^n a_i$
- **Individual absolute error:** $\Delta a_i = \bar{a} - a_i$
- **Mean absolute error:** $\Delta a_{\text{mean}} = \frac{1}{n}\sum_{i=1}^n |\Delta a_i|$ *(always take modulus!)*
- **Relative (fractional) error:** $\frac{\Delta a_{\text{mean}}}{\bar{a}}$
- **Percentage error:** $\frac{\Delta a_{\text{mean}}}{\bar{a}} \times 100\%$
- **Reported result:** $\bar{a} \pm \Delta a_{\text{mean}}$

### Propagation of Errors (Maximum Permissible Error)

| Operation | Formula | Maximum Error Rule |
|---|---|---|
| Addition | $C = A + B$ | $\Delta C = \Delta A + \Delta B$ |
| Subtraction | $C = A - B$ | $\Delta C = \Delta A + \Delta B$ *(errors still ADD!)* |
| Multiplication | $C = AB$ | $\frac{\Delta C}{C} = \frac{\Delta A}{A} + \frac{\Delta B}{B}$ |
| Division | $C = A / B$ | $\frac{\Delta C}{C} = \frac{\Delta A}{A} + \frac{\Delta B}{B}$ *(errors still ADD!)* |
| Power law | $Z = k \dfrac{A^p B^q}{C^r}$ | $\dfrac{\Delta Z}{Z} = p\dfrac{\Delta A}{A} + q\dfrac{\Delta B}{B} + r\dfrac{\Delta C}{C}$ |
| Parallel resistors (`L13 p23–p24`) | $\dfrac{1}{R_{\text{eq}}} = \dfrac{1}{R_1} + \dfrac{1}{R_2}$ | $\dfrac{\Delta R_{\text{eq}}}{R_{\text{eq}}^2} = \dfrac{\Delta R_1}{R_1^2} + \dfrac{\Delta R_2}{R_2^2}$ |

### Special Cases & Worked Traps
- **Stretched wire (constant volume)** (`L13 p31`, `MathTools 01 p8`, `JEE Main 2019`): $R = \rho \frac{L}{A} = \rho \frac{L^2}{V} \implies \frac{\Delta R}{R} = 2\frac{\Delta L}{L}$! A $0.5\%$ increase in length gives **$1.0\%$** increase in resistance (NOT $0.5\%$!).
- **Wire density via radius vs diameter** (`L13 p14–p16`): $V = \pi r^2 L = \frac{\pi D^2 L}{4}$; fractional error in $r^2$ or $D^2$ is $2\frac{\Delta r}{r} = 2\frac{\Delta D}{D}$.
- **Pendulum measuring $g$** (`L13 p17`, `L13 p33`): $g = 4\pi^2 \frac{L}{T^2} \implies \frac{\Delta g}{g} = \frac{\Delta L}{L} + 2\frac{\Delta T}{T}$. Note that measuring $n$ oscillations with stopwatch least count $\Delta t$ gives $\frac{\Delta T}{T} = \frac{\Delta t / n}{t / n} = \frac{\Delta t}{t}$!
- **Lens focal length** (`L13 p32`, `MathTools 01 p9`): $\frac{1}{f} = \frac{1}{v} - \frac{1}{u} \implies \Delta f = f^2\left(\frac{\Delta u}{u^2} + \frac{\Delta v}{v^2}\right)$ (by differentiating $1/x \to -dx/x^2$ and taking magnitudes).
- **Least-count uncertainty:** When no error bar is given on a measurement (e.g., $L = 1.0\text{ m}$ on a $1\text{ mm}$ scale), take $\Delta L = \text{least count} = 0.001\text{ m}$.

---

## 6. Key Worked Examples (with Exact Source Attribution)

1. **Solid Angle of a Cone (`Units and Measurements 06 Class Notes.pdf`, `p16–p18`):** Using the watermelon-slice visual, for a cone of semi-vertical angle $\theta$, $\Omega = 2\pi(1-\cos\theta)$ sr. At $\theta = 60^\circ$, $\Omega = \pi$ sr so cap area $A = \pi R^2$; for hemisphere ($\theta = 90^\circ$), $\Omega = 2\pi$ sr, $A = 2\pi R^2$.
2. **Power of a Hovering Helicopter (`PRO 01  Units and Measurements.pdf`, `p3`, `p5`, Q12–Q13):** $P \propto L^x \rho_{\text{air}}^y (g\rho_h)^z$ with $z = 3/2$. Matching $[\text{ML}^2\text{T}^{-3}] = [\text{L}]^x [\text{ML}^{-3}]^y [\text{ML}^{-2}\text{T}^{-2}]^{3/2}$ gives $y = -1/2$ ($|y| = 0.5$) and $x = 7/2$. Scaling size $L$ by $4$ multiplies power by $4^{7/2} = 128$.
3. **Parallel Resistors Error (`Units and Measurements 13 Class Notes.pdf`, `p23–p24`):** $R_1 = 5.0 \pm 0.2\ \Omega$, $R_2 = 10.0 \pm 0.1\ \Omega$. Series: $R_{\text{eq}} = 15.0 \pm 0.3\ \Omega$. Parallel: $R_{\text{eq}} = \frac{10}{3}\ \Omega$; differentiate $1/R_{\text{eq}} = 1/R_1 + 1/R_2$ (using $d(1/x)=-dx/x^2$) to get $\Delta R_{\text{eq}} = R_{\text{eq}}^2(\Delta R_1/R_1^2 + \Delta R_2/R_2^2) = \frac{100}{9}\left(\frac{0.2}{25} + \frac{0.1}{100}\right) = \frac{100}{9}\cdot\frac{0.9}{100} = 0.1\ \Omega$. Thus $R_{\text{eq}} = \frac{10}{3} \pm 0.1\ \Omega$.
4. **Order of Magnitude Trap (`Units and Measurements 11 Class Notes.pdf`, `p4`, JEE Main 2024):** In $a \times 10^b$, $b$ is the order of magnitude when $a < 5$ (if $a \ge 5$, order is $b+1$).
5. **Non-trivial Homogeneity (`Units and Measurements 07 Class Notes.pdf`, `p7`, JEE Main 2021):** Work $W = \alpha^2 \beta e^{-\beta x^2 / (k_B T)}$. Since exponent is dimensionless and $[k_B T] = [\text{energy}] = [\text{ML}^2\text{T}^{-2}]$, $[\beta] = [\text{MT}^{-2}]$. Then $[\alpha^2] = [W/\beta] = [\text{L}^2] \implies [\alpha] = [\text{L}]$.
