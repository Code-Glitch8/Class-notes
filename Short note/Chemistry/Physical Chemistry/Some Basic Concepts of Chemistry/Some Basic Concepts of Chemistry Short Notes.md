# Some Basic Concepts of Chemistry — Short Notes

> **Branch:** Physical Chemistry (Class 11 / JEE — Faisal Razaq Sir)  
> **Primary Source PDFs:** `Chemistry/Physical Chemistry/Some Basic Concepts of Chemistry/Some Basic Concepts of Chemistry 01` through `20 Class Notes.pdf` (20 lectures, 839 pages)  
> **Cross-chapter sources:**
> - `Chemistry/Physical Chemistry/Structure of Atom/Structure of Atom 01 Class Notes.pdf` (`p2–p3`: Gay-Lussac's Law / Laws of Chemical Combination)
> - `Chemistry/Inorganic Chemistry/Redox Reactions/Redox Reaction 3  Class Notes.pdf` (`p73`: Oleum % Labelling)

---

## 1. Classification of Matter, Atoms, Molecules & Species

**Sources:** `Some Basic Concepts of Chemistry 01–03` (`L01 p12–p24`, `L02 p5–p41`, `L03 p19–p23`)

- **Physical classification:** Solid (fixed shape & vol, max IMF) · Liquid (fixed vol only) · Gas (neither fixed, max compressibility) · **BEC** (~$0\text{ K}$, atoms lose thermal energy, `L01 p18`).
- **Chemical classification:** Pure substances (elements & compounds — fixed mass ratio, chemical separation only, properties differ from constituents!) vs Mixtures (variable composition, physical separation possible).
- **Atomic notation ${}^A_Z X$:** $p = Z$, $n = A - Z$, $e^- = Z - \text{charge}$.
  - **Isotopes:** same $Z$ (diff $A$). **Isobars:** same $A$ (diff $Z$). **Isotones:** same $n = A - Z$. **Isodiaphers:** same $(n - p) = A - 2Z$. **Isoelectronic:** same total $e^-$.
- **Important Trap (`L02 p18`):** Not every element exists as molecules (e.g., $\mathrm{Na, Fe, He}$), and not every molecule has different elements (e.g., $\mathrm{O_2, O_3, P_4, S_8}$).

---

## 2. The Mole Y-Map, Vapour Density & Average Masses

**Sources:** `Some Basic Concepts of Chemistry 04–07, 11` (`L04`, `L05 p29`, `L06 p13–p21`, `L07 p11–p36`, `L11 p7–p22`)

$$\text{moles } (n) = \frac{w\text{ (g)}}{M\text{ (g/mol)}} = \frac{N}{N_A} = \frac{V_{\text{gas}}\text{ at STP (L)}}{22.4\text{ or }22.7}$$
- **STP Convention Trap (`L07 p29`):** Old STP ($0^\circ\text{C},\; 1\text{ atm}$) $\implies 22.4\text{ L/mol}$; New IUPAC STP ($0^\circ\text{C},\; 1\text{ bar}$) $\implies \mathbf{22.7\text{ L/mol}}$ (matches `2.8375 L / 22.7 = 0.125 mol` in JEE Main 2023!).
- **Atom Counting:** Moles of atom $X$ in $n$ mol of $X_a Y_b = a \cdot n$ (watch hydrated salts like potash alum $\mathrm{K_2SO_4\cdot Al_2(SO_4)_3\cdot 24H_2O}$!).
- **Relative Density & Vapour Density (`L11 p17, p22`, `L12 p5`):**
  - $\text{Specific gravity / Relative density}$ is **unitless** (numerically equal to density in $\text{g/mL}$).
  - $\text{Vapour Density (VD)} = \dfrac{M_{\text{gas}}}{M_{\mathrm{H_2}}} = \mathbf{\dfrac{M_{\text{gas}}}{2}}$ (unitless; gases only!).
- **Average Atomic / Molar Mass (`L11 p7–p14`):**
  $$M_{\text{avg}} = \frac{\sum n_i M_i}{\sum n_i} = \frac{\sum (\%_i) M_i}{100} \qquad (\text{weighted by **moles**, NOT mass!})$$

---

## 3. Percentage Composition, Minimum Molar Mass & Empirical Formula

**Sources:** `Some Basic Concepts of Chemistry 08–10` (`L08 p19–p27`, `L09 p5–p17`, `L10 p10–p24`)

- **Percentage of element $X$:** $\%X = \dfrac{(\text{no. of } X \text{ atoms})\times M_X}{M_{\text{compound}}} \times 100$.
- **Minimum Molar Mass (`L08 p22–p25`, `L09 p10`):** Assume the molecule contains **at least $1$ atom (or unit)** of the trace element:
  $$M_{\min} = \frac{M_X \times 100}{\%X}$$
- **Empirical Formula (EF) $\to$ Molecular Formula (MF):**
  1. Divide each element's $\%$ by its atomic mass $\to$ mole ratio.
  2. Divide all by the smallest mole value $\to$ scale to nearest whole numbers $\to$ **EF**.
  3. $n = \dfrac{\text{Molecular Mass}}{\text{EF Mass}}$; **$\text{MF} = (\text{EF})_n$**.

---

## 4. Stoichiometry, Limiting Reagent, % Yield & POAC

**Sources:** `Some Basic Concepts of Chemistry 12–15, 19` (`L12 p15–p24`, `L13 p6–p25`, `L14 p18–p33`, `L15 p7–p11`, `L19 p15–p20`)

- **Limiting Reagent (LR):** Compare **$\dfrac{n_{\text{given}}}{\text{stoich coeff}}$** for each reactant — the **smallest** ratio is the LR and controls ALL product amounts!
- **Sequential Reactions & Overall % Yield (`L14 p18–p31`, `L15 p7`):** Multiply step yields: $\text{Overall yield} = y_1 \times y_2 \times \dots$ (e.g., $60\% \times 50\% = 30\%$, NOT $55\%$ or $110\%$!).
- **Principle of Atomic Conservation (POAC, `L19 p15–p20`):**
  - Moles of atom $X$ in reactant(s) $=$ Moles of atom $X$ in product(s).
  - **Key advantage:** **Does NOT require balancing the chemical equation!**
  - **Condition / Limitation:** Use POAC for atom $X$ ONLY when **100% of atom $X$** is accounted for (e.g., if C goes into both $\mathrm{CO}$ and $\mathrm{CO_2}$, write $n_{\text{C,react}} = n_{\mathrm{CO}} + n_{\mathrm{CO_2}}$!).

---

## 5. Concentration Terms & Interconversions

**Sources:** `Some Basic Concepts of Chemistry 15–19` (`L15 p56`, `L16 p5–p45`, `L17 p4–p35`, `L18 p6–p19`, `L19 p6–p14`)

| Term | Formula | Temp Dependent? | Key Conversion / Note |
|---|---|---|---|
| **Molarity ($M$)** | $\dfrac{n_{\text{solute}}}{V_{\text{solution (L)}}}$ | **YES** (volume expands!) | Dilution: $M_1 V_1 = M_2 V_2$; Mixing (non-reacting): $M_{\text{mix}} = \frac{\sum M_i V_i}{\sum V_i}$ |
| **Molality ($m$)** | $\dfrac{n_{\text{solute}}}{w_{\text{solvent (kg)}}}$ | **NO** (mass-only!) | $m = \dfrac{1000 M}{1000 d - M \cdot M_{\text{solute}}}$ ($d$ in $\text{g/mL}$) |
| **Mole Fraction ($\chi_A$)** | $\dfrac{n_A}{n_A + n_B}$ | **NO** | $\chi_A = \dfrac{m}{m + 1000/M_{\text{solvent}}}$ (for water: $\dfrac{m}{m + 55.55}$!) |
| **% w/w, % w/v, ppm** | $\frac{w_A}{w_{\text{soln}}}\times 100$, $\frac{w_A}{V_{\text{mL}}}\times 100$ | w/w, ppm: **NO**; w/v: **YES** | $M = \dfrac{10 \times (\%\text{ w/w}) \times d}{M_{\text{solute}}}$ ($d$ in $\text{g/mL}$) |

- **Solute vs Solvent Rule (`L15 p16, p19`):** If components share the same phase, the **larger mole/amount** component is solvent; otherwise the component matching the **solution's physical state** is solvent!
- **Ion Molarity Trap (`L17 p6`):** $\mathrm{Na_3PO_4 \to 3Na^+ + PO_4^{3-}} \implies [\mathrm{Na^+}] = 3M_{\text{salt}}$!

---

## 6. Laws of Chemical Combination & Oleum Labelling

**Sources:** `Some Basic Concepts of Chemistry 20 Class Notes.pdf` (`p10–p24`), `Structure of Atom 01 Class Notes.pdf` (`p2–p3`), `Redox Reaction 3  Class Notes.pdf` (`p73`)

1. **Law of Conservation of Mass (Lavoisier):** Total mass of reactants $=$ products (**Exception: fails in nuclear reactions** where $\Delta m$ converts to $E = \Delta mc^2$, `L20 p14`!).
2. **Law of Constant / Definite Proportions (Proust):** Same compound always has same mass ratio (**Converse is FALSE:** isomers like ethanol & dimethyl ether share identical mass ratio, `L20 p23`!).
3. **Law of Multiple Proportions (Dalton):** Two elements forming $\ge 2$ compounds combine with a fixed mass of one in simple whole-number ratios of the other.
4. **Gay-Lussac's Law of Combining Volumes (`Structure of Atom 01 p3`):** Gases at same $T, P$ react in simple volume ratios.
5. **Oleum Labelling (`Redox Reaction 3 p73`):** Oleum ($\mathrm{H_2SO_4 + SO_3}$) labelled **$(100 + x)\%$** means $100\text{ g}$ oleum combines with **$x\text{ g}$ of $\mathrm{H_2O}$** ($\mathrm{SO_3 + H_2O \to H_2SO_4}$, $80\text{ g SO_3} \leftrightarrow 18\text{ g H_2O}$)!
   - **Shortcut formula:** $\% \text{ free } \mathrm{SO_3} = \dfrac{80}{18}\, x = \dfrac{40}{9}\, x$!
   - *Demo (`Redox 3 p73`):* $80\%$ free $\mathrm{SO_3}$ ($80\text{ g} = 1\text{ mol}$) takes $1\text{ mol H_2O} = 18\text{ g} \implies$ label $= \mathbf{118\%}$!
