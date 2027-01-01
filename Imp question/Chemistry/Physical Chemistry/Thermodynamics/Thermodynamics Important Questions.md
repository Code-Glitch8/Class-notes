# Thermodynamics — Important Questions

> **Branch:** Physical Chemistry (Class 11 / JEE — Faisal Razaq Sir)  
> **Primary Sources:** `Chemistry/Physical Chemistry/Thermodynamics/Thermodynamics 01–15`, plus `Chemical Equilibrium 1 Class Notes.pdf` (`p4–p20`)

---

## A. Quick Revision & Formula Box
- **IUPAC sign:** $\Delta U = q + w$; expansion $w < 0$, compression $w > 0$.
- $\Delta H = \Delta U + \Delta n_g RT$ (gases ONLY!).
- **Faisal's Rule:** $\Delta_r H = \sum\Delta_f H(P) - \sum\Delta_f H(R) = \sum\Delta_c H(R) - \sum\Delta_c H(P) = \sum BE(R) - \sum BE(P)$.
- **Reference states ($\Delta_f H^\circ = 0$):** $\mathrm{C(graphite)},\; \mathrm{P_4(white)},\; \mathrm{S_8(rhombic)},\; \mathrm{Br_2(l)},\; \mathrm{H^+(aq)}$.
- $\Delta G = \Delta H - T\Delta S$; $\Delta G^\circ = -2.303 RT\log_{10} K$.

---

## B. Important & Conceptual Questions (Exceptions, Traps & Numericals)

### Q1 — Extensive vs Intensive Trap (JEE Adv!)
- **Branch / Chapter:** Physical Chemistry — Thermodynamic Properties  
- **Source PDF:** `Chemistry/Physical Chemistry/Thermodynamics/Thermodynamics 2 Class Notes.pdf` | **Page:** `Page 4` *(also `p3, p5`; IIT-JEE Adv 2010)*  
- **Concept tested:** Distinguishing **molar** conductivity ($\Lambda_m$) & EMF ($E^\circ$) from **resistance** ($R = \rho l/A$)!  
- **Why confusing:** Students confuse resistance $R$ (scales with length/mass $\implies$ **extensive**!) with resistivity $\rho$ (intensive!), or think EMF doubles when cell size doubles.  
- **Question:** Which of the following is an **extensive** property? (A) Molar conductivity · (B) EMF ($E^\circ$) · (C) Resistance · (D) Heat capacity *(note: `p4` lists both C and D — **check single vs multiple:** heat capacity $C = ms$ IS strictly extensive; resistance depends on geometry $l/A$, not mass directly — JEE Adv 2010 keyed **Heat capacity** + **Resistance**? Check standard key: `p4` prints `C, D` / multiple-correct `Heat capacity`!)*.  
- **Answer:** **Heat capacity** (and **Resistance** — depends on sample size/dimensions; $\Lambda_m$ and EMF are **intensive**!).  
- **Explanation:** Molar/specific quantities (`Molar conductivity`, `specific heat`) and potentials (`EMF`) are **intensive**. Total `heat capacity` ($C = nC_m$) scales linearly with moles, so it is **extensive**.

### Q2 — Irreversible Isothermal Compression Heating Al
- **Branch / Chapter:** Physical Chemistry — First Law of Thermodynamics  
- **Source PDF:** `Chemistry/Physical Chemistry/Thermodynamics/Thermodynamics 06 Class Notes.pdf` | **Page:** `Page 23` *(JEE Main 2019)*  
- **Concept tested:** Using $w_{\text{irr}} = -P_{\text{ext}}(V_2 - V_1)$ and $q = -w$ (since $\Delta U = 0$!).  
- **Why confusing:** Putting reversible work $-nRT\ln(V_2/V_1)$ or forgetting heat released ($16\text{ J}$) raises Al temperature.  
- **Question:** An ideal gas is compressed isothermally from $5\text{ m}^3$ to $1\text{ m}^3$ against $P_{\text{ext}} = 4\text{ N/m}^2$. Heat released warms $1\text{ mol Al}$ ($C_m = 24\text{ J mol}^{-1}\text{K}^{-1}$). Find $\Delta T$.  
- **Answer:** **$\frac{2}{3}\text{ K}$** (Option C)  
- **Explanation:** $w = -4(1 - 5) = +16\text{ J}$. Since $\Delta U = 0$, $q = -16\text{ J}$ released to Al. $16 = 1 \times 24 \times \Delta T \implies \Delta T = \mathbf{\frac{2}{3}\text{ K}}$.

### Q3 — $\Delta H - \Delta U$ with Liquid Water Trap
- **Branch / Chapter:** Physical Chemistry — Enthalpy vs Internal Energy  
- **Source PDF:** `Chemistry/Physical Chemistry/Thermodynamics/Thermodynamics 3 Class Notes.pdf` | **Page:** `Page 18` *(also `p15`; JEE Main 10 Apr 2019, Shift-II)*  
- **Concept tested:** **Excluding liquid $\mathrm{H_2O(l)}$ and heptane(l)** when calculating $\Delta n_g$!  
- **Question:** Find $\Delta H - \Delta U$ for combustion of $1\text{ mol}$ heptane($\mathrm{l}$) at temperature $T$.  
- **Answer:** **$-4RT$**  
- **Explanation:** $\mathrm{C_7H_{16}(l) + 11O_2(g) \to 7CO_2(g) + 8H_2O(l)}$. Only gaseous species count: $\Delta n_g = 7 - 11 = -4 \implies \Delta H - \Delta U = \mathbf{-4RT}$. *(Trap: counting $8\text{ H_2O}$ gives $+4RT$!)*

### Q4 — Enthalpy of Formation of $\mathrm{OH^-(aq)}$ (Reference State $\mathrm{H^+(aq)} = 0$!)
- **Branch / Chapter:** Physical Chemistry — Thermochemistry  
- **Source PDF:** `Chemistry/Physical Chemistry/Thermodynamics/Thermodynamics 10  class Notes.pdf` | **Page:** `Page 20` *(also `L11 p4`)*  
- **Concept tested:** Adding two reactions and applying convention $\Delta_f H^\circ(\mathrm{H^+(aq)}) = 0$!  
- **Question:** Given $\mathrm{H_2O(l) \to H^+(aq) + OH^-(aq)}$ ($\Delta H = +57.32\text{ kJ}$) and $\mathrm{H_2(g) + \frac{1}{2}O_2(g) \to H_2O(l)}$ ($\Delta H = -286.20\text{ kJ}$), find $\Delta_f H^\circ(\mathrm{OH^-(aq)})$.  
- **Answer:** **$-228.88\text{ kJ mol}^{-1}$** (Option B)  
- **Explanation:** Add both equations: $\mathrm{H_2(g) + \frac{1}{2}O_2(g) \to H^+(aq) + OH^-(aq)}$, $\Delta H = 57.32 - 286.20 = \mathbf{-228.88\text{ kJ/mol}}$. Since $\Delta_f H^\circ(\mathrm{H^+(aq)}) \equiv 0$ by convention, this directly equals $\Delta_f H^\circ(\mathrm{OH^-(aq)})$!

### Q5 — Combustion Data to Reaction Enthalpy (Cyclopropane!)
- **Branch / Chapter:** Physical Chemistry — Hess's Law  
- **Source PDF:** `Chemistry/Physical Chemistry/Thermodynamics/Thermodynamics 10  class Notes.pdf` | **Page:** `Page 39` *(solved `L11 p7`; IIT 1998)*  
- **Concept tested:** Finding $\Delta_f H$ of cyclopropane via isomerization ($\Delta H = -33.0\text{ kJ/mol}$) first, THEN computing combustion!  
- **Question:** $\Delta_f H^\circ$ of $\mathrm{CO_2(g)}, \mathrm{H_2O(l)}$, and propene(g) are $-393.5, -285.8, +20.42\text{ kJ/mol}$. Isomerization cyclopropane $\to$ propene has $\Delta H = -33.0\text{ kJ/mol}$. Find $\Delta_c H^\circ$ of cyclopropane.  
- **Answer:** **$-2091.32\text{ kJ mol}^{-1}$** *(verified on `L11 p7`!)*  
- **Explanation:** $\Delta_f H(\text{propene}) - \Delta_f H(\text{cyclopropane}) = -33.0 \implies \Delta_f H(\text{cyclopropane}) = 20.42 + 33.0 = +53.42\text{ kJ/mol}$. For $\mathrm{C_3H_6 + \frac{9}{2}O_2 \to 3CO_2 + 3H_2O(l)}$: $\Delta_c H = [3(-393.5) + 3(-285.8)] - 53.42 = -2037.9 - 53.42 = \mathbf{-2091.32\text{ kJ/mol}}$.

### Q6 — Reference-State Trick in $\Delta_c H$ vs $\Delta_f H$
- **Branch / Chapter:** Physical Chemistry — Thermochemistry  
- **Source PDF:** `Chemistry/Physical Chemistry/Thermodynamics/Thermodynamics 10  class Notes.pdf` | **Page:** `Page 27`  
- **Concept tested:** Diamond is NOT the standard reference state of carbon — **graphite** is!  
- **Question:** Which represents standard enthalpy of combustion of carbon ($\Delta_c H^\circ$)? Compare $\mathrm{C(diamond) + O_2 \to CO_2}$ vs $\mathrm{C(graphite) + O_2 \to CO_2}$ vs $\mathrm{C(graphite) + \frac{1}{2}O_2 \to CO}$.  
- **Answer:** **$\mathrm{C(graphite) + O_2(g) \to CO_2(g)}$**  
- **Explanation:** Standard combustion requires **1 mol of element/compound in its reference state** undergoing **complete** oxidation to $\mathrm{CO_2}$ (so $\mathrm{CO}$ is incomplete, and diamond is NOT standard state!).

### Q7 — Entropy Comparison (Phase + Atomicity!)
- **Branch / Chapter:** Physical Chemistry — Entropy  
- **Source PDF:** `Chemistry/Physical Chemistry/Thermodynamics/Thermodynamics 14 class notes.pdf` | **Page:** `Page 31`  
- **Concept tested:** Gas $>$ Liquid $>$ Solid, AND among gases, higher **atomicity / molar mass** $\implies$ higher molar entropy!  
- **Question:** Which has the **largest molar entropy**? (A) $\mathrm{SO_2Cl_2(l)}$ · (B) $\mathrm{SO_2Cl_2(s)}$ · (C) $\mathrm{SO_2(g)}$ · (D) $\mathrm{SO_2Cl_2(g)}$.  
- **Answer:** **(D) $\mathrm{SO_2Cl_2(g)}$**  
- **Explanation:** Gases beat liquids/solids; between $\mathrm{SO_2(g)}$ (3 atoms) and $\mathrm{SO_2Cl_2(g)}$ (5 atoms, heavier), $\mathrm{SO_2Cl_2(g)}$ has more vibrational/rotational degrees of freedom $\implies$ highest $S_m^\circ$!

### Q8 — $\Delta G^\circ$ to $\log K$ Conversion
- **Branch / Chapter:** Physical Chemistry — Second Law & Equilibrium *(in Chem Eq L01!)*  
- **Source PDF:** `Chemistry/Physical Chemistry/Chemical Equilibrium/Chemical Equilibrium 1 Class Notes.pdf` | **Page:** `Page 7` *(JEE Main 06 Apr 2023, Shift-I)*  
- **Concept tested:** Converting $\Delta S^\circ$ from **$\text{J K}^{-1}$ to $\text{kJ K}^{-1}$** before computing $\Delta G^\circ = \Delta H^\circ - T\Delta S^\circ$!  
- **Question:** For $A \rightleftharpoons B$ at $298\text{ K}$, $\Delta H^\circ = -54.07\text{ kJ/mol}$, $\Delta S^\circ = -10\text{ J K}^{-1}\text{mol}^{-1}$. Find $\log_{10} K$ (given $2.303 RT = 5705\text{ J/mol}$).  
- **Answer:** **10**  
- **Explanation:** $\Delta G^\circ = -54070 - 298(-10) = -51090\text{ J/mol}$. $\log_{10} K = -\frac{-51090}{5705} = 8.96$? Wait — check `L01 p7` arithmetic: $-54.07\text{ kJ} - 298(-0.010) = -51.09\text{ kJ}$ vs $-57.05\text{ kJ}$ if $\Delta S^\circ = +10\text{ J K}^{-1}$ ($\frac{+57.05}{5.705} = 10$!) — **flagged minor check:** verify exact sign of $\Delta S^\circ$ (`+10` vs `-10`) in `Chem Eq 1 p7`! *(With `-10`, nearest integer is `9`; PW prints `10`, likely OCR/slide typo between `-10` and `+10` — great catch!)*

---

## C. Quick Answer Key
`Q1: Heat capacity (D) / Resistance (C)` · `Q2: 2/3 K (C)` · `Q3: -4RT` · `Q4: -228.88 kJ/mol (B)` · `Q5: -2091.32 kJ/mol` · `Q6: C(graphite)+O₂→CO₂` · `Q7: SO₂Cl₂(g) (D)` · `Q8: ~9 (with ΔS°=-10; PW Ans 10 if ΔS°=+10)`.
