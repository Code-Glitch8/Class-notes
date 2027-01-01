# Units and Measurements — Important Questions

> **Subject:** Physics (Class 11 / JEE — Arjuna JEE 2.0 2027, RY Sir)  
> **Primary Sources:** `Units and Measurements 01–13 Class Notes.pdf`, `PRO 01  Units and Measurements.pdf`, `Mathematical Tools 01 Class Notes.pdf` (`p4–p13`)  
> **RY Explosive / RY Exclusive:** **0 occurrences** in this chapter's PDFs (visually verified across all 23 contact sheets).  
> **Coverage Disclosure:** Vernier Calliper & Screw Gauge are marked *"Baad mei cover"* on `L13 p2` and are absent from the source PDFs — no questions are fabricated for those instruments.

---

## SECTION 1 — Topic-Wise Quick Revision Sheet

### Topic 1: Dimensions, Homogeneity & Unit Conversion
- **Core rule:** $Q = nu \implies n_1 u_1 = n_2 u_2$; $n_2 = n_1 (M_1/M_2)^a (L_1/L_2)^b (T_1/T_2)^c$.
- **POH:** Only terms with **identical dimensions** can be added, subtracted, or equated. Trig/log/exponential **arguments AND outputs** are dimensionless.
- **3×3 Determinant Shortcut (`L10 p12`):** Put $[\text{M},\text{L},\text{T}]$ exponents of 3 candidate quantities into a $3\times 3$ matrix; if $\det = 0$, they are dependent and **cannot** form a fundamental set.
- **Traps:** Current is **scalar** (fails vector law); *surface tension* $[\text{MT}^{-2}] \ne$ *tension* $[\text{MLT}^{-2}]$; dimensionally correct $\nRightarrow$ physically correct; dimensionless $\nRightarrow$ unitless (radian, steradian).
- **Must-know groups:** Pressure = Stress = Moduli = Energy/Vol ($[\text{ML}^{-1}\text{T}^{-2}]$); Work = Energy = Torque ($[\text{ML}^2\text{T}^{-2}]$); $h$ = Angular momentum = Angular impulse ($[\text{ML}^2\text{T}^{-1}]$); Viscosity $\eta = [\text{ML}^{-1}\text{T}^{-1}]$ (`Pa·s`).

### Topic 2: Significant Figures, Order of Magnitude & Rounding Off
- **SF rules:** Non-zero = sig; trapped zeros = sig; leading zeros = **never** sig; trailing zeros = sig **only with decimal**; exact counts & $\pi, 2, 3$ = $\infty$ SF. Unit conversion **preserves SF**.
- **Order of magnitude (`L11 p4`, JEE Main 2024):** Write as $a \times 10^b$ ($1 \le a < 10$); $a < 5 \implies b$, $a \ge 5 \implies b+1$.
- **Rounding exact 5:** Followed by nonzero $\implies +1$; followed by nothing/zeros $\implies$ round to **even**.
- **Arithmetic:** Add/Sub → **min decimal places**; Mul/Div → **min SF**.

### Topic 3: Types of Errors & Error Propagation
- **Systematic** (consistent bias) vs **Random** (scatter; reduced by averaging) vs **Gross** (blunder).
- **Absolute/Relative/%:** $\bar{a} = \frac{1}{n}\sum a_i$, $\Delta a_{\text{mean}} = \frac{1}{n}\sum|\bar{a}-a_i|$, rel $= \Delta a_{\text{mean}}/\bar{a}$.
- **Max permissible error (always ADD!):**
  - $A \pm B \implies \Delta C = \Delta A + \Delta B$
  - $Z = k A^p B^q / C^r \implies \frac{\Delta Z}{Z} = p\frac{\Delta A}{A} + q\frac{\Delta B}{B} + r\frac{\Delta C}{C}$
  - Parallel resistors (`L13 p23`): $\frac{\Delta R_{eq}}{R_{eq}^2} = \frac{\Delta R_1}{R_1^2} + \frac{\Delta R_2}{R_2^2}$
  - Stretched wire ($V = \text{const}$): $R \propto L^2 \implies \frac{\Delta R}{R} = 2\frac{\Delta L}{L}$.
  - Lens formula: $\Delta f = f^2(\Delta u/u^2 + \Delta v/v^2)$.

---

## SECTION 2 — Four Unique Important Questions per Topic

### Topic 1: Dimensions, Homogeneity & Unit Conversion

**Question 1**  
**Topic:** Dimensions & Homogeneity  
**Difficulty:** Medium  
**Concept tested:** Exponential argument + derived dimension  
**Original source PDF:** `Physics/Units and Measurements/Units and Measurements 07 Class Notes.pdf`  
**Original PDF page:** `Page 7`  
**Why this question matters:** Combines an exponential dimensionless constraint with a thermodynamic energy factor ($k_B T$) and asks for the dimension of a coefficient appearing both inside and outside the exponential.  
**Question:** In a combustion engine, the work done by a gas molecule is given by $W = \alpha^2 \beta e^{-\beta x^2 / (k_B T)}$, where $x$ is displacement, $k_B$ is Boltzmann's constant, and $T$ is temperature. If $\alpha$ and $\beta$ are constants, find the dimensions of $\alpha$. (JEE Main 2021)  
**Answer:** $[\text{M}^0\text{L}^1\text{T}^0]$ (i.e., $[\text{L}]$)  
**Explanation and solution:** Since $\frac{\beta x^2}{k_B T}$ is an exponent, it is dimensionless. Because $[k_B T] = [\text{Energy}] = [\text{ML}^2\text{T}^{-2}]$ and $[x^2] = [\text{L}^2]$, we get $[\beta] = [\text{MT}^{-2}]$. Also $e^{-\beta x^2/(k_B T)}$ is dimensionless, so $[W] = [\alpha^2 \beta] \implies [\alpha^2] = \frac{[\text{ML}^2\text{T}^{-2}]}{[\text{MT}^{-2}]} = [\text{L}^2] \implies [\alpha] = [\text{L}]$.

**Question 2**  
**Topic:** Dimensions & Homogeneity (New Fundamental System)  
**Difficulty:** Difficult  
**Concept tested:** Changing basis quantities from $(M,L,T)$ to $(F,V,A)$  
**Original source PDF:** `Physics/Units and Measurements/PRO 01  Units and Measurements.pdf`  
**Original PDF page:** `Page 2` (Q6; Answer Key `Page 5`)  
**Why this question matters:** Tests rapid algebraic conversion into non-standard mechanics basis vectors without setting up a slow $3\times 3$ system.  
**Question:** If velocity ($V$), acceleration ($A$), and force ($F$) are chosen as fundamental quantities instead of $M, L, T$, express the dimensions of Young's modulus ($Y$, where $[Y] = [\text{ML}^{-1}\text{T}^{-2}]$) in terms of $F, V, A$.  
**Answer:** $[FA^2 V^{-4}]$ (Option 1)  
**Explanation and solution:** Note that $[T] = [V/A]$ and $[L] = [VT] = [V^2 A^{-1}]$. Then pressure/Young's modulus is $Y = \text{Force}/\text{Area} = F/L^2 = F/(V^2 A^{-1})^2 = [FA^2 V^{-4}]$.

**Question 3**  
**Topic:** Dimensions & Homogeneity (Scaling + Derivation)  
**Difficulty:** Difficult  
**Concept tested:** Power-law dimensional derivation with compound variable $(g\rho_h)$  
**Original source PDF:** `Physics/Units and Measurements/PRO 01  Units and Measurements.pdf`  
**Original PDF page:** `Page 3` (Q12 & Q13; Answer Key `Page 5`)  
**Why this question matters:** Combines dimensional derivation with a non-obvious scaling ratio when a helicopter is scaled down by factor $4$.  
**Question:** The hovering power of a helicopter satisfies $P \propto L^x \rho_{\text{air}}^y (g\rho_h)^z$, where $L$ is linear size, $\rho_{\text{air}}$ is air density, $\rho_h$ is helicopter density, and $z = 3/2$. (a) Find $|y|$. (b) Find the ratio of engine power outputs if one helicopter's linear size is $1/4$ of the other (all else same).  
**Answer:** (a) $|y| = 0.5$; (b) $128$ (larger to smaller)  
**Explanation and solution:** $[\text{ML}^2\text{T}^{-3}] = [\text{L}]^x [\text{ML}^{-3}]^y [\text{ML}^{-2}\text{T}^{-2}]^{3/2}$. Matching $M$: $1 = y + 3/2 \implies y = -1/2$ ($|y| = 0.5$). Matching $L$: $2 = x - 3y - 3 = x + 3/2 - 3 \implies x = 7/2$. Matching $T$: $-3 = -3$ (consistent). Thus $P \propto L^{7/2}$, so $(L_2/L_1)^{7/2} = 4^{7/2} = 2^7 = 128$.

**Question 4**  
**Topic:** Unit Conversion  
**Difficulty:** Medium  
**Concept tested:** Non-standard ancient/hypothetical system conversion  
**Original source PDF:** `Physics/Units and Measurements/PRO 01  Units and Measurements.pdf`  
**Original PDF page:** `Page 3` (Q14; Answer Key `Page 5`)  
**Why this question matters:** Multi-unit conversion combining mass, length, and hours-to-seconds traps sign flips on exponents.  
**Question:** In an ancient unit system, $1\text{ ser} = 900\text{ g}$, $1\text{ gaj} = 90\text{ cm}$, and $1\text{ kaal} = 3\text{ hr}$. Express the momentum of a $9\text{ kg}$ ball moving at $10\text{ m/s}$ in this system.  
**Answer:** $1.2 \times 10^6\text{ ser}\cdot\text{gaj}\cdot\text{kaal}^{-1}$ (Option 3)  
**Explanation and solution:** $p = 9\text{ kg}\cdot 10\text{ m/s} = 90\text{ kg}\cdot\text{m/s}$. Convert each base unit: $1\text{ kg} = \frac{1000}{900}\text{ ser} = \frac{10}{9}\text{ ser}$, $1\text{ m} = \frac{100}{90}\text{ gaj} = \frac{10}{9}\text{ gaj}$, $1\text{ s} = \frac{1}{10800}\text{ kaal}$ (so $\text{s}^{-1} = 10800\text{ kaal}^{-1}$). Multiplying: $90 \times \frac{10}{9} \times \frac{10}{9} \times 10800 = 1.2 \times 10^6\text{ ser}\cdot\text{gaj}\cdot\text{kaal}^{-1}$.

---

### Topic 2: Significant Figures, Order of Magnitude & Rounding Off

**Question 5**  
**Topic:** Significant Figures (Exact vs Measured)  
**Difficulty:** Easy  
**Concept tested:** Exact integer multiplier has infinite significant figures  
**Original source PDF:** `Physics/Units and Measurements/Units and Measurements 13 Class Notes.pdf`  
**Original PDF page:** `Page 4`  
**Why this question matters:** Students mistakenly round $7 \times 5.29$ to 1 SF because of the integer $7$.  
**Question:** The area of a single square is $5.29\text{ cm}^2$. What is the total area of $7$ such squares to the proper number of significant figures? (JEE Main 2019)  
**Answer:** $37.0\text{ cm}^2$ (Option 1)  
**Explanation and solution:** The count $7$ is an **exact** number ($\infty$ SF), while $5.29$ has 3 SF. Product $= 7 \times 5.29 = 37.03\text{ cm}^2$, rounded to 3 SF $= 37.0\text{ cm}^2$.

**Question 6**  
**Topic:** Significant Figures (Addition with Unit Conversion)  
**Difficulty:** Medium  
**Concept tested:** Least decimal places rule after converting grams to kilograms  
**Original source PDF:** `Physics/Units and Measurements/Units and Measurements 11 Class Notes.pdf`  
**Original PDF page:** `Page 27`  
**Why this question matters:** Classic JEE/NCERT trap where tiny additions disappear completely under the significant-figure addition rule.  
**Question:** The mass of a box measured on a grocer's balance is $2.3\text{ kg}$. Two gold pieces of masses $20.15\text{ g}$ and $20.17\text{ g}$ are added to the box. What is the total mass of the box to correct significant figures?  
**Answer:** $2.3\text{ kg}$ (Option 1)  
**Explanation and solution:** Total mass $= 2.3 + 0.02015 + 0.02017 = 2.34032\text{ kg}$. Because $2.3\text{ kg}$ is precise only to **1 decimal place**, the sum rounds to $2.3\text{ kg}$!

**Question 7**  
**Topic:** Rounding Off (Exact-5 Even/Odd Rule)  
**Difficulty:** Easy  
**Concept tested:** Banker's rounding (round-to-even) when dropped digit is exactly 5  
**Original source PDF:** `Physics/Units and Measurements/Units and Measurements 11 Class Notes.pdf`  
**Original PDF page:** `Page 13`  
**Why this question matters:** Tests whether students blindly "always round 5 up" instead of checking even/odd parity.  
**Question:** On rounding off the numbers $2.745$ and $2.735$ to 3 significant figures, the results will be:  
**Answer:** $2.74$ and $2.74$ (Option 4)  
**Explanation and solution:** For $2.745$, the digit before `5` is `4` (even) → leave unchanged → $2.74$. For $2.735$, the digit before `5` is `3` (odd) → increment by 1 → $2.74$.

**Question 8**  
**Topic:** Significant Figures (Multiplication/Division)  
**Difficulty:** Medium  
**Concept tested:** Retaining minimum SF in combined mul/div expression  
**Original source PDF:** `Physics/Units and Measurements/Units and Measurements 11 Class Notes.pdf`  
**Original PDF page:** `Page 26`  
**Why this question matters:** Tests keeping the trailing zero placeholder (`1330`, NOT `1326`) after division.  
**Question:** For an experimental expression $y = \frac{32.3 \times 1125}{27.4}$, where all digits are significant, how should $y$ be reported? (JEE Main 2021)  
**Answer:** $1330$ (Option 3)  
**Explanation and solution:** Exact value $\approx 1326.186$. Minimum SF among $32.3$ (3 SF), $1125$ (4 SF), $27.4$ (3 SF) is **3 SF**. Rounding $1326.186$ to 3 SF gives $1330$ (the trailing zero without a decimal point is not significant).

---

### Topic 3: Types of Errors & Error Propagation

**Question 9**  
**Topic:** Error Propagation (Power Law + Absolute Error)  
**Difficulty:** Medium  
**Concept tested:** Extracting *absolute* error $\Delta P$ after finding percentage error  
**Original source PDF:** `Physics/Units and Measurements/Units and Measurements 13 Class Notes.pdf`  
**Original PDF page:** `Page 13`  
**Why this question matters:** Most students stop at the percentage error ($14\%$) and forget to multiply by $P$ to get absolute error.  
**Question:** A physical quantity $P = \frac{4\pi^2 A^3 B^2}{\sqrt{C} D}$. Percentage errors in $A, B, C, D$ are $1\%, 3\%, 2\%, 4\%$ respectively. Find both the percentage error and the absolute error in $P$ if the calculated value is $P = 3.763$.  
**Answer:** $14\%$ and $\Delta P \approx 0.527$  
**Explanation and solution:** $\frac{\Delta P}{P}\times 100 = 3(1) + 2(3) + \frac{1}{2}(2) + 1(4) = 3 + 6 + 1 + 4 = 14\%$. (Note $4\pi^2$ is exact → 0 error!) Absolute error $\Delta P = \frac{14}{100}\times 3.763 = 0.52682 \approx 0.527$.

**Question 10**  
**Topic:** Error Propagation (Parallel Resistors)  
**Difficulty:** Difficult  
**Concept tested:** Differentiating an implicit reciprocal sum instead of applying a naive power rule  
**Original source PDF:** `Physics/Units and Measurements/Units and Measurements 13 Class Notes.pdf`  
**Original PDF page:** `Page 23` (cont. `Page 24`)  
**Why this question matters:** Applying $\Delta(R_1 R_2/(R_1+R_2))$ naively double-counts $R_1$ and $R_2$ and overestimates error!  
**Question:** Two resistances $R_1 = 5.0 \pm 0.2\ \Omega$ and $R_2 = 10.0 \pm 0.1\ \Omega$ are connected in (i) series and (ii) parallel. Find $R_{\text{eq}} \pm \Delta R_{\text{eq}}$ for both.  
**Answer:** Series: $15.0 \pm 0.3\ \Omega$; Parallel: $\frac{10}{3} \pm 0.1\ \Omega$  
**Explanation and solution:** Series: $R_s = 15.0\ \Omega$, $\Delta R_s = 0.2 + 0.1 = 0.3\ \Omega$. Parallel: $R_p = \frac{50}{15} = \frac{10}{3}\ \Omega$. Differentiate $1/R_p = 1/R_1 + 1/R_2$: $\frac{\Delta R_p}{R_p^2} = \frac{\Delta R_1}{R_1^2} + \frac{\Delta R_2}{R_2^2} \implies \Delta R_p = \frac{100}{9}\left(\frac{0.2}{25} + \frac{0.1}{100}\right) = \frac{100}{9}\cdot\frac{0.9}{100} = 0.1\ \Omega$.

**Question 11**  
**Topic:** Error Propagation (Stretched Wire — Constant Volume)  
**Difficulty:** Medium  
**Concept tested:** Eliminating hidden dependent variable ($A = V/L$) before error propagation  
**Original source PDF:** `Physics/Units and Measurements/Units and Measurements 13 Class Notes.pdf`  
**Original PDF page:** `Page 31` (also `Mathematical Tools 01 Class Notes.pdf`, `Page 8`)  
**Why this question matters:** Students forget that stretching a wire shrinks its cross-sectional area $A$ simultaneously.  
**Question:** A copper wire is stretched to make it $0.5\%$ longer. What is the percentage change in its electrical resistance if its volume remains unchanged? (JEE Main 2019)  
**Answer:** $1.0\%$ (Option 3)  
**Explanation and solution:** $R = \rho \frac{L}{A} = \rho \frac{L^2}{V}$ since $V = AL = \text{const}$. Therefore $\frac{\Delta R}{R} = 2\frac{\Delta L}{L} = 2(0.5\%) = 1.0\%$.

**Question 12**  
**Topic:** Error Propagation (Subtraction with Error Bars)  
**Difficulty:** Easy  
**Concept tested:** Absolute errors ADD even during subtraction  
**Original source PDF:** `Physics/Units and Measurements/Units and Measurements 13 Class Notes.pdf`  
**Original PDF page:** `Page 2` (HW-02 from `L12 p30`)  
**Why this question matters:** Reveals the worst-case bound $(L_2 + \Delta L_2) - (L_1 - \Delta L_1)$ intuitively.  
**Question:** A rubber band has initial length $L_1 = (12.4 \pm 0.2)\text{ cm}$ and stretched length $L_2 = (18.6 \pm 0.3)\text{ cm}$. Find the elongation with proper error limits.  
**Answer:** $(6.2 \pm 0.5)\text{ cm}$ (Option 2)  
**Explanation and solution:** Nominal elongation $= 18.6 - 12.4 = 6.2\text{ cm}$. Maximum possible elongation $= 18.9 - 12.2 = 6.7\text{ cm}$ and minimum $= 18.3 - 12.6 = 5.7\text{ cm}$. Hence $\Delta(L_2 - L_1) = 0.2 + 0.3 = 0.5\text{ cm}$, giving $(6.2 \pm 0.5)\text{ cm}$.

---

## SECTION 3 — Conceptual & Tricky Questions (4–5 per Topic)

### Topic 1: Dimensions, Homogeneity & Unit Conversion

1. **Q-C1** | **Source:** `PRO 01  Units and Measurements.pdf`, `Page 3` (Q10; Answer Key `Page 5`)  
   **Concept:** Linear/dimensional independence of base quantities.  
   **Question:** Which sets of physical quantities *cannot* be taken as fundamental quantities? (1) Energy, Power, Frequency (2) Momentum, Velocity, Energy (3) Length, Acceleration, Time (4) Mass, Acceleration, Velocity.  
   **Why students get it wrong:** They assume any 3 distinct physical quantities can serve as base units without checking for a hidden relation among them.  
   **Answer:** **(1), (2), and (3)**  
   **Reasoning:** In (1), $[\text{Power}] = [\text{Energy}][\text{Frequency}]$ ($\det=0$); in (2), $[\text{Energy}] = [\text{Momentum}][\text{Velocity}]$ ($\det=0$); in (3), $[\text{Acceleration}] = [\text{Length}][\text{Time}^{-2}]$ ($\det=0$). Only (4) Mass, Acceleration, Velocity has $\det \ne 0$ (since $L = V^2/A, T = V/A$).

2. **Q-C2** | **Source:** `Units and Measurements 08 Class Notes.pdf`, `Page 7`  
   **Concept:** Necessary vs sufficient condition of dimensional consistency.  
   **Question:** Which statements are correct? (1) A dimensionally correct equation may be correct. (2) A dimensionally correct equation may be incorrect. (3) A dimensionally incorrect equation may be incorrect. (4) A dimensionally incorrect equation is incorrect.  
   **Why students get it wrong:** Students assume option (3) is excluded or think "dimensionally correct = physically correct."  
   **Answer:** **(1), (2), and (4)** *(note: in the teacher's slide `L08 p7`, options 1, 2, and 4 are ticked because "may be incorrect" understates certainty of (4)).*  
   **Reasoning:** $KE = 4mv^2$ is dimensionally valid yet physically wrong (proves 1 & 2); any equation with mismatched dimensions violates physical law and is strictly wrong (4).

3. **Q-C3** | **Source:** `Units and Measurements 07 Class Notes.pdf`, `Page 14` & `Page 15`  
   **Concept:** Dimensionless vs unitless distinction.  
   **Question:** A dimensionless quantity: (1) never has a unit (2) always has a unit (3) may have a unit (4) does not exist. Contrast with: *"A unitless quantity ____."*  
   **Why students get it wrong:** Conflating "no dimensions" with "no units."  
   **Answer:** Dimensionless → **(3) may have a unit** (radian, steradian); Unitless → **(1) never has a nonzero dimension**.  
   **Reasoning:** Supplementary quantities ($\theta, \Omega$) are ratios of like dimensions ($L/L, L^2/L^2$) so $[\theta] = [\Omega] = [\text{M}^0\text{L}^0\text{T}^0]$, yet carry SI units (`rad`, `sr`). Conversely, having no unit guarantees zero dimensions.

4. **Q-C4** | **Source:** `Units and Measurements 05 Class Notes.pdf`, `Page 13` (also `L06 p8`)  
   **Concept:** Permitted algebraic operations on quantities with *different* dimensions.  
   **Question:** Which combinations of three dimensionally different quantities $P, Q, R$ can *never* be meaningful? (1) $PQ - R$ (2) $PQ/R$ (3) $(P - Q)/R$ (4) $(PR - Q^2)/QR$.  
   **Why students get it wrong:** Thinking $PQ - R$ is forbidden because $P, Q, R$ differ — forgetting $PQ$ *might* equal $R$ dimensionally!  
   **Answer:** **(3) $(P - Q)/R$**  
   **Reasoning:** Because $P$ and $Q$ are explicitly dimensionally different, subtracting $(P-Q)$ directly violates POH regardless of what $R$ is. Meanwhile, $PQ$ could match $R$ (e.g., $P=F, Q=v, R=\text{Power}$), and $PR$ could match $Q^2$.

5. **Q-C5** | **Source:** `Units and Measurements 09 Class Notes.pdf`, `Page 5` (T/F statement 5)  
   **Concept:** Limitation of dimensional analysis when variable count exceeds independent base dimensions.  
   **Question:** True or False: *"The method of dimensional analysis can be seamlessly used to derive a relationship involving more than three fundamental variables, provided all variables are purely mechanical."*  
   **Why students get it wrong:** Forgetting there are only 3 mechanical dimensions ($\text{M}, \text{L}, \text{T}$).  
   **Answer:** **False**  
   **Reasoning:** Equating exponents of M, L, T gives at most 3 linear equations; with 4+ independent variables (e.g., $T = 2\pi\sqrt{I/(mgd)}$), the system is underdetermined and cannot be solved uniquely.

### Topic 2: Significant Figures, Order of Magnitude & Rounding Off

1. **Q-C6** | **Source:** `Units and Measurements 12 Class Notes.pdf`, `Page 6`  
   **Concept:** Invariance of SF under unit conversion.  
   **Question:** If a length is measured as $10\text{ m}$ (or $20\text{ kg}$), which conversion preserves significant figures: $10\text{ m} = 1000\text{ cm}$ vs $1.0 \times 10^3\text{ cm}$ vs $1.00 \times 10^3\text{ cm}$?  
   **Why students get it wrong:** Blindly appending zeros during conversion, fabricating precision that the instrument never had.  
   **Answer:** **$1.0 \times 10^3\text{ cm}$** (wait — note if `10 m` is treated as 2 SF; `1 × 10^3 cm` if 1 SF — **key rule:** SF before and after conversion must match identically! On `L12 p6`, $10\text{ m}$ is written with 2 SF → $1.0 \times 10^3\text{ cm}$).  
   **Reasoning:** Unit conversion changes scale, never instrument precision. Scientific notation unambiguously shows the exact SF count.

2. **Q-C7** | **Source:** `Units and Measurements 11 Class Notes.pdf`, `Page 4`  
   **Concept:** Order-of-magnitude cutoff threshold ($a < 5$ vs $a \ge 5$).  
   **Question:** In $a \times 10^b$, for what range of $a$ is $b$ the order of magnitude? (JEE Main 2024)  
   **Why students get it wrong:** Comparing $a$ to $\sqrt{10}\approx 3.16$ vs $5$ — note `L11 p4` confirms JEE Main 2024 accepts **$a < 5$** (or $a \le 5$? Opt 2 is `a < 5`, ticked!).  
   **Answer:** **$a < 5$** (`Option 2`; if $a \ge 5$, order is $b+1$).  
   **Reasoning:** Under the standard Indian textbook / JEE Main 2024 convention taught by RY Sir, rounding $a$ to nearest power of 10 shifts the exponent when $a \ge 5$ (midpoint between 0 and 10).

3. **Q-C8** | **Source:** `Units and Measurements 11 Class Notes.pdf`, `Page 14`  
   **Concept:** Parity trap in rounding off exact 5.  
   **Question:** Round $3.845$ and $3.835$ to 3 significant figures.  
   **Why students get it wrong:** Expecting $3.845 \to 3.85$ and $3.835 \to 3.84$.  
   **Answer:** **$3.84$ and $3.84$**  
   **Reasoning:** Both end in exact `5` with no nonzero digits following. Banker's rounding makes the last kept digit **even** (`4` stays `4`, `3` goes up to `4`), eliminating systematic upward rounding bias across large datasets.

4. **Q-C9** | **Source:** `Units and Measurements 10 Class Notes.pdf`, `Page 17`  
   **Concept:** Trailing zeros with vs without decimal point.  
   **Question:** Compare SF in `25300` vs `253.00`, and `30.002` vs `0.004670`.  
   **Why students get it wrong:** Treating all zeros as insignificant or all trailing zeros as significant.  
   **Answer:** `25300` → **3 SF**; `253.00` → **5 SF**; `30.002` → **5 SF**; `0.004670` → **4 SF**.  
   **Reasoning:** Leading zeros merely locate the decimal point (never sig). Trailing zeros after a decimal point explicitly certify measurement precision; without a decimal point they are placeholders.

### Topic 3: Types of Errors & Error Propagation

1. **Q-C10** | **Source:** `Units and Measurements 13 Class Notes.pdf`, `Page 6`  
   **Concept:** Reducing relative error by timing $n$ oscillations, vs absolute error in period $T$.  
   **Question:** A student measures 100 oscillations of a pendulum four times and gets $90, 95, 92, 91\text{ s}$ using a clock of least count $1\text{ s}$. How should the mean time be reported: $92 \pm 2\text{ s}$, $92 \pm 5.0\text{ s}$, $92 \pm 1.8\text{ s}$, or $92 \pm 3\text{ s}$?  
   **Why students get it wrong:** Reporting $\Delta t_{\text{mean}} = 1.5\text{ s}$ without comparing against the clock's least count ($1\text{ s}$) and rounding convention.  
   **Answer:** **$92 \pm 2\text{ s}$** (Option 1 — note teacher solves $\Delta t_{\text{mean}} = (2+3+0+1)/4 = 1.5\text{ s}$, rounded to $1\text{ s}$ precision / nearest integer matching least count $1\text{ s}$ → $2\text{ s}$!).  
   **Reasoning:** Since the clock can only resolve to $1\text{ s}$, reporting $\pm 1.8\text{ s}$ falsely claims $0.1\text{ s}$ precision. Always match the uncertainty's decimal place to the instrument least count (here `1 s` → integer).

2. **Q-C11** | **Source:** `Units and Measurements 12 Class Notes.pdf`, `Page 23`  
   **Concept:** Why errors cannot cancel in subtraction.  
   **Question:** If $C = A - B$, why is $\Delta C_{\max} = \Delta A + \Delta B$ instead of $|\Delta A - \Delta B|$?  
   **Why students get it wrong:** Differentiating $dC = dA - dB$ and leaving the minus sign in place.  
   **Answer:** Errors can have opposite signs simultaneously ($+ \Delta A$ with $-\Delta B$), giving a worst-case spread of $\Delta A + \Delta B$.  
   **Reasoning:** We always compute the **maximum permissible error**, so every contribution takes its absolute value.

3. **Q-C12** | **Source:** `Units and Measurements 13 Class Notes.pdf`, `Page 26`  
   **Concept:** Sign of error vs maximum error in $T = 2\pi\sqrt{\ell/g}$.  
   **Question:** If fractional errors in $T$ and $\ell$ are $\pm x$ and $\pm y$, what is the fractional error in $g$?  
   **Why students get it wrong:** Writing $y - 2x$ because $T^2$ is in the denominator.  
   **Answer:** **$2x + y$** (Option 3)  
   **Reasoning:** $g = 4\pi^2 \ell / T^2$. Maximum fractional error sums magnitudes: $\frac{\Delta g}{g} = \frac{\Delta \ell}{\ell} + 2\frac{\Delta T}{T} = y + 2x$.

4. **Q-C13** | **Source:** `Units and Measurements 13 Class Notes.pdf`, `Page 27`  
   **Concept:** Hidden exponent in free-fall determination of $g$.  
   **Question:** A student measures distance $s$ (error $e_1$) and time $t$ (error $e_2$) during free fall from rest to find $g$. What is the percentage error in $g$?  
   **Why students get it wrong:** Using $v = gt$ (giving $e_1 + e_2$) instead of $s = \frac{1}{2}gt^2$.  
   **Answer:** **$e_1 + 2e_2$** (Option 1)  
   **Reasoning:** $g = 2s/t^2 \implies \frac{\Delta g}{g} = \frac{\Delta s}{s} + 2\frac{\Delta t}{t} = e_1 + 2e_2$.

---

## SECTION 4 — Final Answer Key & Revision Sheet

| Q# | Answer | Source |
|---|---|---|
| Q1 | $[\text{L}]$ | `Units 07 p7` |
| Q2 | $[FA^2V^{-4}]$ | `PRO 01 p2 (Q6)` |
| Q3 | $0.5$; $128$ | `PRO 01 p3 (Q12–13)` |
| Q4 | $1.2\times 10^6\text{ ser}\cdot\text{gaj}\cdot\text{kaal}^{-1}$ | `PRO 01 p3 (Q14)` |
| Q5 | $37.0\text{ cm}^2$ | `Units 13 p4` |
| Q6 | $2.3\text{ kg}$ | `Units 11 p27` |
| Q7 | $2.74$ and $2.74$ | `Units 11 p13` |
| Q8 | $1330$ | `Units 11 p26` |
| Q9 | $14\%$, $0.527$ | `Units 13 p13` |
| Q10 | $15.0\pm 0.3\ \Omega$; $\frac{10}{3}\pm 0.1\ \Omega$ | `Units 13 p23–24` |
| Q11 | $1.0\%$ | `Units 13 p31` |
| Q12 | $(6.2\pm 0.5)\text{ cm}$ | `Units 13 p2` |
| Q-C1 | (1), (2), (3) | `PRO 01 p3 (Q10)` |
| Q-C2 | (1), (2), (4) | `Units 08 p7` |
| Q-C3 | (3) may have unit; unitless → never nonzero dim | `Units 07 p14–15` |
| Q-C4 | (3) $(P-Q)/R$ | `Units 05 p13` |
| Q-C5 | False | `Units 09 p5` |
| Q-C6 | Preserve SF via scientific notation | `Units 12 p6` |
| Q-C7 | $a < 5$ | `Units 11 p4` |
| Q-C8 | $3.84, 3.84$ | `Units 11 p14` |
| Q-C9 | 3, 5, 5, 4 | `Units 10 p17` |
| Q-C10 | $92\pm 2\text{ s}$ | `Units 13 p6` |
| Q-C11 | Opposite error signs compound | `Units 12 p23` |
| Q-C12 | $2x + y$ | `Units 13 p26` |
| Q-C13 | $e_1 + 2e_2$ | `Units 13 p27` |

- **RY Explosive / Exclusive Recap:** None marked in this chapter. Key heuristic to remember: **3×3 Determinant test** for fundamental-set independence (`Units 10 p12`).
- **Top 3 Questions to Revisit Before Exams:** Q3 (compound hovering-power scaling), Q10 (parallel resistor error), Q11 (stretched wire constant volume).
